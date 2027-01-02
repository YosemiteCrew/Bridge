"""Compare static target declarations or rehearse inert receipt checks. Never qualify a build."""

import argparse
from collections import Counter
import json
from pathlib import Path
import re
import sys
import tarfile

sys.path.insert(0, str(Path(__file__).resolve().parent))
from reference import Gap, bounded, reconcile, require, sha, source


ORACLE = "0afaa90ae04bdefa8c6272b05932aad7e06c92f4ef3f262e39f607221e9a5081"
SIGNED = {
    "Linux": ["verified artifact signature", "signed checksums and provenance"],
    "macOS": ["Developer ID", "notarization", "quarantine launch", "nested code identities"],
    "Windows": ["Authenticode", "approved publisher", "trusted timestamp", "nested code identities"],
}
COMPONENT = {
    "glibc": "native addon linked for glibc 2.17",
    "musl": "no universal musl minimum established",
    "libSystem": "native addon deployment setting 12.0",
    "MSVC": "SDK 10.0.22621 is a build input only",
}
ACTIONS = ["clean-install", "completion", "launch", "upgrade", "interruption",
           "rollback", "profile-preserved", "uninstall"]


def render(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False, allow_nan=False).encode()


def unique(pairs):
    data = dict(pairs)
    require(len(data) == len(pairs), "duplicate-key")
    return data


def read_json(data):
    return json.loads(data, object_pairs_hook=unique)


def oracle():
    data = bounded(Path(__file__).with_name("oracle.json"), 8192)
    require(sha(data) == ORACLE, "changed-oracle")
    return read_json(data)


def slot(t, role):
    return {
        "role": role,
        "receipt_owner": "release-engineering" if role == "first" else "independent-quality",
        "host": t["triple"],
        "native_required": True,
        "environment": "approved minimum" if role == "first" else "distinct clean supported installation",
        "allocation": "unverified",
        "executed": False,
    }


def target(t):
    key, os, abi = t["id"], t["os"], t["abi"]
    return {
        **t,
        "cpu": t["triple"].split("-")[0],
        "reference_component_constraint": COMPONENT[abi],
        "reference_cpu_constraint": "x86-64-v2 addon" if key.endswith("-x64") else "native arm64",
        "reference_container": "Alpine 3.22 with libstdc++ and libgcc" if abi == "musl" else None,
        "reference_installer_job": key == "linux-x64",
        "reference_legacy_leaf": None if abi == "musl" else key,
        "product_floor": {"os": None, "abi": None, "cpu": None, "approved": False},
        "first": slot(t, "first"),
        "second": slot(t, "second"),
        "signing_required": SIGNED[os],
        "channel_rights": "unreviewed",
        "device_coverage": "unverified",
        "package_qualification": "blocked",
    }


def channels(t):
    # A reference delivery route is an obligation to evaluate, not an authorized release.
    for track in ("stable", "canary"):
        yield "release-asset", track, "bare-executable"
        yield "build-service", track, "signed-manifest-asset"
        if t["reference_legacy_leaf"]:
            yield "registry", track, "native-leaf"
    if t["nix"]:
        yield "nix", "stable", "prebuilt-wrapper"
        yield "formula", "stable", "conditional-formula"
    yield "source", "pinned", "source-install-review"
    yield "bridge-package", "proposed", t["form"]
    if t["os"] == "Windows":
        yield "store", "conditional", "MSIX-if-approved"


def matrix(files, baseline):
    source_targets = reconcile(files, baseline)
    targets = [target(t) for t in source_targets.values()]
    rows = []
    for t in targets:
        for channel, track, form in channels(t):
            key = "/".join((t["triple"], channel, track))
            rows.append({"id": key, "target": t["id"], "owner": t["owner"], "channel": channel,
                         "track": track, "form": form, "post_install_digest_required": True,
                         "state": "blocked", "executed": False})
    require(len({r["id"] for r in rows}) == len(rows), "colliding-channel")
    counts = Counter(r["channel"] for r in rows)
    require(counts == {"release-asset": 16, "build-service": 16, "registry": 12, "nix": 4,
                       "formula": 4, "source": 8, "bridge-package": 8, "store": 2}, "channel-coverage")
    return {"schema": 1, "commit": baseline["commit"], "archive_sha256": baseline["archive_sha256"],
            "sources": {k: sha(v.encode()) for k, v in files.items()},
            "targets": targets, "rows": sorted(rows, key=lambda r: r["id"]), "counts": counts,
            "observations": len(rows), "required_actions": ACTIONS, "runtime_verified": False,
            "executed": 0, "distribution_allowed": False}


def compare(reference, capture):
    require(type(capture) is dict, "invalid-capture")
    for section in ("targets", "rows"):
        require(type(capture.get(section)) is list, "missing-list")
        received = {}
        for row in capture[section]:
            require(type(row) is dict and type(row.get("id")) is str, "invalid-row")
            require(row["id"] not in received, "duplicate-id")
            received[row["id"]] = row
        expected = {r["id"]: r for r in reference[section]}
        require(set(received) == set(expected), "incomplete-" + section)
        require(render(received) == render(expected), "changed-" + section)
    fields = lambda doc: {k: v for k, v in doc.items() if k not in ("targets", "rows")}
    require(render(fields(capture)) == render(fields(reference)), "changed-header")


def synthetic(value):
    return isinstance(value, str) and re.fullmatch("sample-[a-z0-9-]{1,40}", value)


def sample_digest(name):
    return sha(("synthetic-only/" + name).encode())


def rehearse(reference, packet):
    """Model an independent two-host proof with deterministic fake identities and bytes."""
    require(type(packet) is dict and set(packet) == {"synthetic", "cell", "candidate", "artifact",
            "source", "hosts", "optional_device"} and packet["synthetic"] is True, "synthetic-only")
    matches = [r for r in reference["rows"] if r["id"] == packet["cell"]]
    require(len(matches) == 1, "unlisted-route")
    route, = matches
    require(route["channel"] == "bridge-package", "rehearsal-route")
    t, = [t for t in reference["targets"] if t["id"] == route["target"]]
    require(packet["candidate"] == "sample-candidate", "candidate")
    artifact = sample_digest(packet["cell"] + "/sample-candidate")
    require(packet["artifact"] == artifact and packet["source"] == sample_digest(artifact + "/source"),
            "source-or-artifact")
    require(type(packet["hosts"]) is list and len(packet["hosts"]) == 2, "two-hosts")
    require(packet["optional_device"] in ("unavailable", "denied", "unverified"),
            "device-evidence-separate")
    hosts = set()
    for key, host in zip(("first", "second"), packet["hosts"], strict=True):
        require(type(host) is dict and synthetic(host.get("id")), "host-id")
        require(host["id"] not in hosts, "reused-host")
        hosts.add(host["id"])
        expected = {
            "id": host["id"], "role": t[key]["receipt_owner"], "native": True,
            "available": True, "execution": "native-install", "translation": "none",
            "candidate": packet["candidate"], "artifact": artifact, "source": packet["source"],
            "installed": sample_digest(artifact + "/installed/" + key),
            "target": t["triple"], "os": t["os"], "abi": t["abi"], "cpu": t["cpu"],
            "floor": "synthetic-" + key, "signing": "synthetic-verified",
            "rights": "synthetic-reviewed", "checks": ACTIONS, "probe": t["probe"],
        }
        require(render(host) == render(expected), "host-evidence-" + key)
    return "SYNTHETIC_MATCH"


class Usage(Exception):
    pass


class Parser(argparse.ArgumentParser):
    def error(self, message):
        raise Usage()


def main():
    try:
        parser = Parser(prog="verify.py", description=__doc__, allow_abbrev=False)
        parser.add_argument("--archive", type=Path, required=True)
        modes = parser.add_mutually_exclusive_group()
        modes.add_argument("--rows", action="store_true")
        modes.add_argument("--compare", type=Path)
        modes.add_argument("--rehearse", type=Path)
        keys = [v.partition("=")[0] for v in sys.argv[1:] if v.startswith("--")]
        if len(set(keys)) != len(keys):
            raise Usage()
        args = parser.parse_args()
        expected = oracle()
        report = matrix(source(args.archive, expected), expected)
        if args.rows:
            return 0, report
        result = "STATIC_MATCH"
        if args.compare:
            compare(report, read_json(bounded(args.compare, 262144)))
        if args.rehearse:
            result = rehearse(report, read_json(bounded(args.rehearse, 16384)))
        return 0, {"result": result, "targets": len(report["targets"]), "counts": report["counts"],
                   "observations": report["observations"], "matrix_sha256": sha(render(report)),
                   "runtime_verified": False, "device_verified": False, "distribution_allowed": False,
                   "executed": 0, "release": "HOLD", "product_floor_approved": False}
    except Usage:
        return 2, hold("usage")
    except Gap as error:
        return 1, hold(str(error))
    except (ValueError, TypeError, KeyError, OSError, OverflowError, EOFError, RecursionError,
            IndexError, AttributeError, tarfile.TarError):
        return 1, hold("unavailable-or-invalid-input")


def hold(reason):
    return dict(result="GAP", reason=reason, runtime_verified=False, device_verified=False,
                distribution_allowed=False, release="HOLD", executed=0)


if __name__ == "__main__":
    status, record = main()
    sys.stdout.buffer.write(render(record) + b"\n")
    sys.exit(status)
