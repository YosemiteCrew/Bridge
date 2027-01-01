"""End-to-end BR-001 tests. All proposed inputs are inert temporary files."""

import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

HERE = Path(__file__).resolve().parent
CLI = HERE / "verify.py"
LOCK = HERE / "reference.lock.json"
PIN = "a1f4b2567db4f911da9f62486a7c2030d35055d2"
TREE = "fd64feb37a8e37542fac988b9c66a7dc87a11ca9"
TAG = "v19.9.1"
RUN = 52841237630
TARGETS = {
    "darwin-arm64": 974257096, "darwin-x64": 974257103,
    "linux-arm64": 974257095, "linux-x64": 974257107,
    "linux-musl-arm64": 974257110, "linux-musl-x64": 974257094,
    "win32-arm64": 974257093, "win32-x64": 974257097,
}


def synthetic_capture():
    # Reconstruct API shapes locally. Genuine captures must be compared separately.
    lock = json.loads(LOCK.read_text(encoding="utf-8"))
    jobs = []

    def job(number, name):
        jobs.append(dict(id=number, name=name, run_id=RUN, head_sha=PIN, run_attempt=2,
                         status="completed", conclusion="success"))

    for item in lock["targets"]:
        job(item["build_job"], "Release binary: " + item["target"])
        job(item["smoke_job"], "Smoke release binary: " + item["target"])
    job(163592903942, "Publish GitHub release")
    run = dict(id=RUN, event="push", head_sha=PIN, path=".github/workflows/ci.yml",
               repository={"id": 1125856365}, status="completed")
    return {
        "tag": {"ref": "refs/tags/" + TAG, "object": {"type": "commit", "sha": PIN}},
        "tagged": {"sha": PIN, "commit": {"tree": {"sha": TREE}}},
        "commit": {"sha": PIN, "tree": {"sha": TREE}},
        "release": {"id": 504557449, "published_at": "2026-12-30T21:49:17Z",
                    "target_commitish": "main", "draft": False, "prerelease": False,
                    "immutable": False, "tag_name": TAG, "assets": lock["assets"]},
        "assets": list(reversed(lock["assets"])),
        "first": dict(run, run_attempt=1, conclusion="failure"),
        "run": dict(run, run_attempt=2, conclusion="success"),
        "jobs": {"total_count": len(jobs), "jobs": jobs},
    }


def fingerprint(directory):
    return {path.relative_to(directory): hashlib.sha256(path.read_bytes()).hexdigest()
            for path in directory.rglob("*") if path.is_file()}


class Reference(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.root = Path(work.name)
        self.raw = synthetic_capture()
        for name in self.raw:
            self.save(name)

    def save(self, key):
        path = self.root / (key + ".json")
        path.write_text(json.dumps(self.raw[key]), encoding="utf-8")
        return path

    def invoke(self, *args, code=0, reason=None, script=CLI):
        result = subprocess.run([sys.executable, "-I", "-B", script, *args], cwd=self.root,
                                capture_output=True, timeout=10, check=False)
        self.assertEqual(result.returncode, code, result.stderr[:250])
        self.assertEqual(result.stdout if code else result.stderr, b"")
        output = result.stderr if code else result.stdout
        self.assertNotIn(str(self.root).encode(), output)
        self.assertNotIn(b"do-not-report", output)
        self.assertEqual(output.count(b"\n"), 1)
        report = json.loads(output)
        self.assertIs(report["execution_allowed"], False)
        self.assertEqual(report["decision"], {0: "match", 1: "refuse", 2: "invalid-usage"}[code])
        if reason:
            self.assertEqual(report["reason"], reason)
        return output

    def capture(self, **kwargs):
        return self.invoke("--capture", self.root, **kwargs)

    def test_locked_reference(self):
        data = LOCK.read_bytes()
        lock = json.loads(data)
        self.assertEqual(hashlib.sha256(data).hexdigest(), "64d41a9232a6d4971689fc3ab068468c6db931250ca69bcf49f2b0ed57ea682e")
        self.assertEqual({t["target"]: t["asset_id"] for t in lock["targets"]}, TARGETS)
        self.assertEqual(sum(a["size"] for a in lock["assets"]), 3033845985)
        report = json.loads(self.invoke())
        self.assertEqual(report["checked"], ["lock", "manifest-reconstruction"])
        self.assertEqual(report["commit"], PIN)
        self.assertIsNone(report["target"])

    def test_capture_order_independent_and_read_only(self):
        initial = fingerprint(self.root)
        report = json.loads(self.capture())
        self.assertEqual(report["checked"], ["lock", "manifest-reconstruction", "capture"])
        self.assertEqual(initial, fingerprint(self.root))

    def test_reject_even_coordinated_lock_changes(self):
        script = shutil.copyfile(CLI, self.root / "copy.py")
        changed = json.loads(LOCK.read_bytes())
        changed["commit"] = "a" * 40
        (self.root / LOCK.name).write_text(json.dumps(changed), encoding="utf-8")
        self.invoke(script=script, code=1, reason="lock-drift")

    def test_capture_drift(self):
        mutations = [
            ("tag", ("ref",), "refs/tags/newer", "tag-name"),
            ("tag", ("object", "type"), "tag", "tag-resolution"),
            ("tag", ("object", "sha"), "b" * 40, "tag-resolution"),
            ("tagged", ("sha",), "c" * 40, "commit-drift"),
            ("commit", ("tree", "sha"), "d" * 40, "tree-drift"),
            ("tagged", ("commit", "tree", "sha"), "e" * 40, "tree-drift"),
            ("release", ("draft",), 0, "release-drift"),
            ("release", ("prerelease",), True, "release-drift"),
            ("release", ("tag_name",), "v19.9.2", "release-drift"),
            ("release", ("assets", 0, "size"), 123, "asset-drift"),
            ("assets", (0, "state"), "pending", "asset-drift"),
            ("assets", (1, "digest"), "sha256:" + "0" * 64, "asset-drift"),
            ("assets", (1, "name"), "do-not-report", "asset-drift"),
            ("first", ("conclusion",), "success", "run-drift"),
            ("run", ("head_sha",), "0" * 40, "run-drift"),
            ("run", ("repository", "id"), 99, "repository-drift"),
            ("run", ("run_attempt",), 2.0, "run-drift"),
            ("jobs", ("total_count",), 99, "partial-jobs"),
            ("jobs", ("jobs", 0, "run_id"), 12, "job-origin"),
            ("jobs", ("jobs", 0, "conclusion"), "skipped", "job-result"),
            ("jobs", ("jobs", 1, "name"), "other target", "job-result"),
        ]
        for file, path, value, reason in mutations:
            with self.subTest(file=file, path=path):
                self.raw = synthetic_capture()
                record = self.raw[file]
                for field in path[:-1]:
                    record = record[field]
                record[path[-1]] = value
                self.save(file)
                self.capture(code=1, reason=reason)
                self.raw = synthetic_capture()
                self.save(file)

    def test_asset_identity_and_cardinality(self):
        self.raw["assets"].pop()
        self.save("assets")
        self.capture(code=1, reason="asset-set")
        self.raw["assets"].append(self.raw["assets"][0])
        self.save("assets")
        self.capture(code=1, reason="duplicate-or-invalid-asset")

    def test_complete_job_set(self):
        data = self.raw["jobs"]
        published = data["jobs"].pop()
        data["total_count"] -= 1
        self.save("jobs")
        self.capture(code=1, reason="missing-job")
        data["jobs"].extend([published, dict(published, id=123)])
        data["total_count"] += 2
        self.save("jobs")
        self.capture(code=1, reason="unexpected-job")

    def test_corrupt_files_are_refused_without_leaking_input(self):
        path = self.root / "tag.json"
        for content in (b'{"ref":1,"ref":2}', b'{"ref":NaN}', b'[]', b"\xff", b"do-not-report"):
            with self.subTest(content=content):
                path.write_bytes(content)
                self.capture(code=1)
        path.unlink()
        self.capture(code=1, reason="unavailable-or-malformed")
        path.mkdir()
        self.capture(code=1, reason="input-size-or-type")

    def test_no_implicit_authority_from_build_claim(self):
        example = self.root / "do-not-report"
        example.write_bytes(b"synthetic v19.9.1")
        for target in TARGETS:
            with self.subTest(target=target):
                args = ("--target", target, "--binary", example, "--build-commit")
                self.invoke(*args, "1" * 40, code=1, reason="build-revision")
                self.invoke(*args, PIN, code=1, reason="byte-mismatch")
        self.invoke("--target", "unsupported", "--binary", example, "--build-commit", PIN,
                    code=1, reason="unknown-target")
        self.invoke("--cached-addon", example, code=1, reason="unproven-addon")
        self.invoke("--archive", example, code=1, reason="byte-mismatch")

    def test_checksum_list_binding(self):
        items = sorted(self.raw["assets"], key=lambda item: item["name"])
        content = "".join("{}  {}\n".format(a["digest"][7:], a["name"])
                          for a in items if not a["name"].startswith("SHA256SUMS.")).encode()
        path = self.root / "manifest"
        path.write_bytes(content)
        self.assertEqual(len(content), 844)
        result = json.loads(self.invoke("--capture", self.root, "--checksums", path))
        self.assertEqual(result["checked"][-2:], ["capture", "checksum-bytes"])
        path.write_bytes(b"f" + content[1:])
        self.invoke("--capture", self.root, "--checksums", path, code=1, reason="byte-mismatch")
        path.write_bytes(content + b"x")
        self.invoke("--checksums", path, code=1, reason="input-size-or-type")

    def test_invalid_usage_is_distinct_and_redacted(self):
        for args in (("--target", "do-not-report"), ("--unknown", "do-not-report"),
                     ("--archive", "a", "--archive", "b"), ("--bin", "a"),
                     ("--binary", "a", "--target", "linux-x64")):
            with self.subTest(args=args):
                self.invoke(*args, code=2)

    def test_interrupted_capture_recovery(self):
        initial = fingerprint(self.root)
        before = self.capture()
        path = self.root / "jobs.json"
        complete = path.read_bytes()
        path.write_bytes(complete[:7])
        self.capture(code=1, reason="unavailable-or-malformed")
        path.write_bytes(complete)
        self.assertEqual(before, self.capture())
        self.assertEqual(initial, fingerprint(self.root))


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromModule(sys.modules[__name__])
    if suite.countTestCases() < 11:
        raise SystemExit("Incomplete test inventory")
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    raise SystemExit(0 if result.wasSuccessful() and not result.skipped else 1)
