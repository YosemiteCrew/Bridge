"""Compare inert local evidence with the reviewed BR-001 reference. No network or execution."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import stat
import sys

HERE = Path(__file__).resolve().parent
LOCK_SHA256 = "64d41a9232a6d4971689fc3ab068468c6db931250ca69bcf49f2b0ed57ea682e"
JSON_LIMIT = 8 * 1024 * 1024


class Mismatch(Exception):
    """Static failure label only. Never include untrusted values or local paths."""


def require(condition, reason):
    if not condition:
        raise Mismatch(reason)


def unique(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, "duplicate-field")
        result[key] = value
    return result


def bad_number(_):
    raise Mismatch("invalid-number")


def chunks(path, maximum):
    # Only ordinary, bounded files. Do not follow a final symlink or read a pipe.
    before = path.lstat()
    require(stat.S_ISREG(before.st_mode) and before.st_size <= maximum, "input-size-or-type")
    flags = os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_NONBLOCK", 0)
    with os.fdopen(os.open(path, flags | getattr(os, "O_BINARY", 0)), "rb") as stream:
        opened = os.fstat(stream.fileno())
        require(stat.S_ISREG(opened.st_mode) and os.path.samestat(before, opened), "changed-file")
        size = 0
        while block := stream.read(1024 * 1024):
            size += len(block)
            require(size <= maximum, "input-too-large")
            yield block
        after = os.fstat(stream.fileno())
        require(size == before.st_size == after.st_size and before.st_mtime_ns == after.st_mtime_ns
                and os.path.samestat(after, path.lstat()), "changed-file")


def read_json(path, *, pinned=False):
    data = b"".join(chunks(path, JSON_LIMIT))
    if pinned:
        require(hashlib.sha256(data).hexdigest() == LOCK_SHA256, "lock-drift")
    return json.loads(data.decode("utf-8"), object_pairs_hook=unique, parse_constant=bad_number)


def compare_bytes(path, size, digest):
    total = 0
    actual = hashlib.sha256()
    for block in chunks(path, size):
        total += len(block)
        actual.update(block)
    require(total == size and actual.hexdigest() == digest, "byte-mismatch")


def match(record, expected, reason):
    # JSON booleans and numeric IDs must remain distinct even on Python.
    require(isinstance(record, dict), reason)
    for key, wanted in expected.items():
        value = record.get(key)
        require(type(value) is type(wanted) and value == wanted, reason)


def index(rows, reason):
    require(isinstance(rows, list), reason)
    result = {}
    for row in rows:
        require(isinstance(row, dict) and type(row.get("id")) is int, reason)
        require(row["id"] not in result, reason)
        result[row["id"]] = row
    return result


def reference():
    lock = read_json(HERE / "reference.lock.json", pinned=True)
    assets = index(lock["assets"], "asset-id")
    names = {row["name"]: row for row in assets.values()}
    mapping = {row["target"]: row["asset_id"] for row in lock["targets"]}
    require(len(assets) == len(names) == 12 and len(mapping) == len(set(mapping.values())) == 8,
            "inventory")
    require(set(mapping.values()) <= assets.keys(), "target-binding")
    manifest = names["SHA256SUMS.txt"]
    payload = sorted(names.keys() - {"SHA256SUMS.txt", "SHA256SUMS.txt.p7s"})
    rebuilt = "".join(names[name]["digest"].removeprefix("sha256:") + "  " + name + "\n"
                      for name in payload).encode("utf-8")
    require(len(payload) == 10 and len(rebuilt) == manifest["size"] and
            "sha256:" + hashlib.sha256(rebuilt).hexdigest() == manifest["digest"], "manifest")
    return lock, assets, mapping, manifest


def check_assets(rows, expected):
    actual = index(rows, "duplicate-or-invalid-asset")
    require(actual.keys() == expected.keys(), "asset-set")
    for key, item in expected.items():
        match(actual[key], item, "asset-drift")


def check_jobs(data, lock):
    flow = lock["workflow"]
    jobs = index(data["jobs"], "duplicate-or-invalid-job")
    match(data, {"total_count": len(jobs)}, "partial-jobs")
    required = {flow["publish_job"]: "Publish GitHub release"}
    for row in lock["targets"]:
        required[row["build_job"]] = "Release binary: " + row["target"]
        required[row["smoke_job"]] = "Smoke release binary: " + row["target"]
    require(len(required) == 17 and required.keys() <= jobs.keys(), "missing-job")
    for job_id, job in jobs.items():
        match(job, {"run_id": flow["id"], "run_attempt": flow["attempt"],
                    "head_sha": lock["commit"]}, "job-origin")
        if job_id in required:
            match(job, {"name": required[job_id], "status": "completed", "conclusion": "success"},
                  "job-result")
        else:
            require(isinstance(job.get("name"), str) and not job["name"].startswith(("Release binary: ", "Smoke release binary: ",
                                                "Publish GitHub release")), "unexpected-job")


def check_capture(directory, lock, assets):
    def read(name):
        return read_json(directory / (name + ".json"))

    tag = read("tag")
    match(tag, {"ref": "refs/tags/" + lock["tag"]}, "tag-name")
    match(tag["object"], {"type": "commit", "sha": lock["commit"]}, "tag-resolution")
    tagged = read("tagged")
    commit = read("commit")
    for record in (tagged, commit):
        match(record, {"sha": lock["commit"]}, "commit-drift")
    for tree in (tagged["commit"]["tree"], commit["tree"]):
        match(tree, {"sha": lock["tree"]}, "tree-drift")

    release = read("release")
    match(release, dict(lock["release"], tag_name=lock["tag"]), "release-drift")
    check_assets(release["assets"], assets)
    check_assets(read("assets"), assets)

    flow = lock["workflow"]
    for file, attempt, result in (("first", 1, flow["prior_attempt"]),
                                  ("run", flow["attempt"], "success")):
        run = read(file)
        match(run, {"id": flow["id"], "path": flow["path"], "event": "push",
                    "head_sha": lock["commit"], "run_attempt": attempt,
                    "status": "completed", "conclusion": result}, "run-drift")
        match(run["repository"], {"id": lock["repository_id"]}, "repository-drift")
    check_jobs(read("jobs"), lock)


def verify(args):
    lock, assets, targets, manifest = reference()
    checks = ["lock", "manifest-reconstruction"]
    require(args.cached_addon is None, "unproven-addon")
    if args.capture is not None:
        check_capture(args.capture, lock, assets)
        checks.append("capture")
    if args.archive is not None:
        archive = lock["archive"]
        compare_bytes(args.archive, archive["size"], archive["sha256"])
        checks.append("archive-bytes")
    if args.checksums is not None:
        compare_bytes(args.checksums, manifest["size"], manifest["digest"].removeprefix("sha256:"))
        checks.append("checksum-bytes")
    if args.binary is not None:
        require(args.build_commit == lock["commit"], "build-revision")
        require(args.target in targets, "unknown-target")
        item = assets[targets[args.target]]
        compare_bytes(args.binary, item["size"], item["digest"].removeprefix("sha256:"))
        checks.append("binary-bytes")
    return {"decision": "match", "checked": checks, "target": args.target,
            "commit": lock["commit"], "lock_sha256": LOCK_SHA256, "execution_allowed": False}


class Parser(argparse.ArgumentParser):
    def error(self, message):
        self.exit(2, '{"decision":"invalid-usage","execution_allowed":false}\n')


class Once(argparse.Action):
    def __call__(self, parser, namespace, values, option_string=None):
        if getattr(namespace, self.dest) is not None:
            parser.error("duplicate argument")
        setattr(namespace, self.dest, values)


def main():
    parser = Parser(description=__doc__, allow_abbrev=False)
    for name in ("capture", "archive", "checksums", "binary", "cached-addon"):
        parser.add_argument("--" + name, type=Path, action=Once)
    parser.add_argument("--build-commit", action=Once)
    parser.add_argument("--target", action=Once)
    args = parser.parse_args()
    count = sum(item is not None for item in (args.binary, args.target, args.build_commit))
    if count not in (0, 3):
        parser.error("incomplete binary comparison")
    try:
        result = verify(args)
    except Mismatch as error:
        reason = str(error)
    except (OSError, ValueError, TypeError, KeyError, RecursionError, OverflowError):
        reason = "unavailable-or-malformed"
    else:
        print(json.dumps(result, sort_keys=True))
        return 0
    print(json.dumps({"decision": "refuse", "reason": reason, "execution_allowed": False},
                     sort_keys=True), file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
