"""Test exact matrix discovery and failure paths. All host evidence here is invented."""

import argparse
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import reference
import verify


def invoke(*args, status=0, source=None):
    result = subprocess.run([sys.executable, "-I", "-B", str(HERE / "verify.py"),
                             "--archive", source or ARCHIVE, *args], cwd=HERE,
                            capture_output=True, timeout=60)
    if result.returncode != status or result.stderr or b"private-synthetic-input" in result.stdout:
        raise AssertionError((result.returncode, result.stdout[:160], result.stderr[:100]))
    data = json.loads(result.stdout)
    if (data["distribution_allowed"] is not False or data["runtime_verified"] is not False
            or data["executed"] != 0 or status and data["result"] != "GAP"):
        raise AssertionError("invalid verdict")
    return result.stdout


def digest(label):
    return sha256(("synthetic-only/" + label).encode()).hexdigest()


def sample(t):
    cell = t["triple"] + "/bridge-package/proposed"
    art = digest(cell + "/sample-candidate")
    src = digest(art + "/source")
    packet = {"synthetic": True, "cell": cell, "candidate": "sample-candidate", "artifact": art,
              "source": src, "hosts": [], "optional_device": "denied"}
    for phase, role in [("first", "release-engineering"), ("second", "independent-quality")]:
        packet["hosts"].append({
            "id": "sample-host-" + phase, "role": role, "native": True, "available": True,
            "translation": "none", "execution": "native-install", "candidate": "sample-candidate",
            "artifact": art, "source": src, "installed": digest(art + "/installed/" + phase),
            "target": t["triple"], "cpu": t["triple"].split("-")[0], "os": t["os"], "abi": t["abi"],
            "floor": "synthetic-" + phase, "signing": "synthetic-verified",
            "rights": "synthetic-reviewed", "probe": t["probe"],
            "checks": ["clean-install", "completion", "launch", "upgrade", "interruption",
                       "rollback", "profile-preserved", "uninstall"],
        })
    return packet


class Matrix(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.raw = invoke("--rows")
        cls.data = json.loads(cls.raw)
        cls.expected = json.loads((HERE / "oracle.json").read_bytes())
        cls.files = reference.source(ARCHIVE, cls.expected)
        cls.targets = {t["id"]: t for t in cls.data["targets"]}

    def test_direct_correspondence_with_bridge_contract(self):
        self.assertEqual(len(self.data["targets"]), 8)
        self.assertEqual({t["owner"] for t in self.targets.values()}, {f"BR-{i:03}" for i in range(98, 106)})
        for t in self.expected["targets"]:
            current = self.targets[t["id"]]
            self.assertEqual({k: current[k] for k in t}, t)
            self.assertEqual(current["first"]["host"], t["triple"])
            self.assertNotEqual(current["first"]["receipt_owner"], current["second"]["receipt_owner"])
            self.assertFalse(current["product_floor"]["approved"])
            self.assertIsNone(current["product_floor"]["os"])
            self.assertTrue(current["signing_required"] and current["probe"])
            self.assertTrue(all(not current[k]["executed"] for k in ["first", "second"]))
        self.assertEqual([k for k, t in self.targets.items() if t["reference_installer_job"]], ["linux-x64"])

    def test_tracks_and_package_consumers(self):
        rows = self.data["rows"]
        self.assertEqual(len(rows), 70)
        self.assertEqual(len({r["id"] for r in rows}), len(rows))
        self.assertTrue(all(r["state"] == "blocked" and r["executed"] is False for r in rows))
        for t in self.targets.values():
            routes = {(r["channel"], r["track"]) for r in rows if r["target"] == t["id"]}
            expected = {("source", "pinned"), ("bridge-package", "proposed")}
            expected |= {(c, track) for c in ["release-asset", "build-service"] for track in ["stable", "canary"]}
            if t["abi"] != "musl":
                expected |= {("registry", "stable"), ("registry", "canary")}
            else:
                self.assertIsNone(t["reference_legacy_leaf"])
                self.assertIn("Alpine 3.22", t["reference_container"])
            if t["abi"] in ("glibc", "libSystem"):
                expected |= {("nix", "stable"), ("formula", "stable")}
            if t["os"] == "Windows":
                expected.add(("store", "conditional"))
            self.assertEqual(routes, expected)

    def test_source_binding(self):
        self.assertEqual(self.data["sources"], {n: sha256(s.encode()).hexdigest() for n, s in self.files.items()})
        self.assertEqual(len(self.files), 27)
        self.assertEqual(json.loads(invoke())["matrix_sha256"], sha256(self.raw[:-1]).hexdigest())

    def test_declaration_drift(self):
        for path, old, new in [
            ("BUILD.bazel", '"linux-musl-x64":', '"linux-x64":'),
            ("MODULE.bazel", '"aarch64-pc-windows-msvc"', '"x86_64-pc-windows-msvc"'),
            ("bazel/platforms/BUILD.bazel", "_gnu.2.17", "_gnu.2.31"),
            (reference.CI, "ubuntu-22.04, target_id: linux-x64", "windows-2025, target_id: linux-x64"),
            (reference.CI, ", alpine: true", ""),
            (reference.CI, "native_targets: darwin-arm64", "native_targets: darwin-x64"),
            (reference.LEAVES, 'cpu: "x64"', 'cpu: "arm64"'),
            ("scripts/ci-build-upload.ts", 'platform: "linux-musl"', 'platform: "linux"'),
            ("scripts/ci-release-build-binaries.ts", '"bun-linux-x64-baseline-musl"', '"bun-linux-x64"'),
            ("scripts/ci-update-brew-formula.ts", "macos-x86_64", "macos-arm64"),
            ("nix/release.nix", "aarch64-linux", "x86_64-linux"),
            (reference.CLI + "update-cli.ts", '"win32-arm64",', '"win32-x64",'),
            ("packages/natives/native/loader-state.js", '"linux-arm64",', '"linux-musl-arm64",'),
        ]:
            with self.subTest(path=path, change=old):
                mutated = self.files.copy()
                self.assertIn(old, mutated[path])
                mutated[path] = mutated[path].replace(old, new, 1)
                with self.assertRaises(reference.Gap):
                    reference.reconcile(mutated, self.expected)

    def test_captures_are_exact_and_order_independent(self):
        both = deepcopy(self.data)
        both["rows"].reverse()
        both["targets"].reverse()
        verify.compare(self.data, both)
        for field, key, value in [("rows", "state", "pass"), ("rows", "executed", 0),
                                  ("targets", "runner", "other"), ("targets", "cpu", "other")]:
            payload = deepcopy(self.data)
            payload[field][0][key] = value
            with self.assertRaises(reference.Gap):
                verify.compare(self.data, payload)
        both["rows"][0] = both["rows"][1]
        with self.assertRaisesRegex(reference.Gap, "duplicate-id"):
            verify.compare(self.data, both)

    def test_rehearsal_never_qualifies(self):
        for t in self.targets.values():
            self.assertEqual(verify.rehearse(self.data, sample(t)), "SYNTHETIC_MATCH")
        with TemporaryDirectory() as folder:
            f = Path(folder) / "example"
            d = sample(self.targets["win32-arm64"])
            f.write_bytes(verify.render(d))
            verdict = json.loads(invoke("--rehearse", f))
            self.assertEqual(verdict["result"], "SYNTHETIC_MATCH")
            self.assertFalse(verdict["device_verified"] or verdict["product_floor_approved"])
            self.assertEqual(verdict["release"], "HOLD")
            d["hosts"][1]["translation"] = "emulated"
            f.write_bytes(verify.render(d))
            self.assertEqual(json.loads(invoke("--rehearse", f, status=1))["reason"], "host-evidence-second")

    def test_invalid_proof_in_either_slot(self):
        for idx in range(2):
            for field, value in [
                ("execution", "cross-build"), ("translation", "emulated"), ("available", False),
                ("native", 1), ("cpu", "x86_64"), ("abi", "glibc"), ("installed", "old"),
                ("target", "linux-arm64"), ("candidate", "unexpected"), ("signature", True),
                ("source", "stale"), ("signing", "skipped"), ("rights", "pending"),
                ("floor", "unresolved"), ("artifact", "renamed"), ("checks", ["launch"]),
            ]:
                with self.subTest(slot=idx, field=field):
                    data = sample(self.targets["linux-musl-arm64"])
                    data["hosts"][idx][field] = value
                    with self.assertRaises(reference.Gap):
                        verify.rehearse(self.data, data)

    def test_no_reuse_of_one_host_or_reviewer(self):
        for key in ("id", "role", "installed"):
            packet = sample(self.targets["darwin-arm64"])
            packet["hosts"][1][key] = packet["hosts"][0][key]
            with self.assertRaises(reference.Gap):
                verify.rehearse(self.data, packet)
        packet["hosts"].pop()
        with self.assertRaises(reference.Gap):
            verify.rehearse(self.data, packet)

    def test_optional_hardware_and_bad_artifact_cannot_be_promoted(self):
        for field, value in [("synthetic", False), ("source", "unrelated"), ("artifact", "wrong"),
                             ("optional_device", "verified"), ("optional_device", "worker-ping"),
                             ("cell", "unsupported/registry/stable")]:
            packet = sample(self.targets["linux-x64"])
            packet[field] = value
            with self.assertRaises(reference.Gap):
                verify.rehearse(self.data, packet)

    def test_interruption_and_repeat(self):
        with TemporaryDirectory(prefix="private-synthetic-input") as folder:
            f = Path(folder) / "capture"
            f.write_bytes(self.raw[:len(self.raw) // 2])
            invoke("--compare", f, status=1)
            payload = deepcopy(self.data)
            payload["targets"].pop()
            f.write_bytes(verify.render(payload))
            self.assertEqual(json.loads(invoke("--compare", f, status=1))["reason"], "incomplete-targets")
            f.write_bytes(self.raw)
            self.assertEqual(json.loads(invoke("--compare", f))["result"], "STATIC_MATCH")
            self.assertEqual(f.read_bytes(), self.raw)
            self.assertEqual(invoke("--rows"), self.raw)
            self.assertEqual(list(Path(folder).iterdir()), [f])

    def test_malformed_options_archive_and_duplicate_fields(self):
        with TemporaryDirectory(prefix="private-synthetic-input") as folder:
            f = Path(folder) / "bad"
            f.write_bytes(b'{"key":1,"key":2}')
            invoke(source=f, status=1)
            invoke("--compare", f, "--rows", status=2)
            invoke("--archive", f, status=2)
            invoke("--private-synthetic-input", status=2)
            self.assertEqual(json.loads(invoke("--rehearse", f, status=1))["reason"], "duplicate-key")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(allow_abbrev=False)
    parser.add_argument("--archive", required=True, type=Path)
    ARCHIVE = parser.parse_args().archive.resolve()
    unittest.main(argv=[sys.argv[0]], verbosity=2)
