"""Black-box replay requiring the independently obtained public archive and notice."""

import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


CLI = Path(__file__).resolve().with_name("verify.py")
REVISION = "de85451bd585a0f42c4df83c0e88ed5bac895f7e"
REFERENCE = "a1f4b2567db4f911da9f62486a7c2030d35055d2"


def checksum(data):
    return hashlib.sha256(data).hexdigest()


def catalog(rows):
    entries = {row["path"]: row["sha256"] for row in rows}
    if len(entries) != len(rows):
        raise AssertionError("duplicate inventory path")
    return checksum("".join(f"{path}\t{entries[path]}\n" for path in sorted(entries)).encode())


def fingerprint(directory):
    return {str(file.relative_to(directory)): checksum(file.read_bytes())
            for file in directory.rglob("*") if file.is_file()}


def arguments():
    parser = argparse.ArgumentParser()
    for field in ["base", "archive", "notice"]:
        parser.add_argument("--" + field, type=Path, required=True)
    return parser.parse_args()


class BaselineTest(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory(prefix="rights-synthetic-")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.base = shutil.copytree(INPUTS.base, self.root / "base", symlinks=True,
                                    ignore=shutil.ignore_patterns(".git"))
        self.archive = INPUTS.archive.resolve()
        self.notice = self.root / "release-notice"
        self.notice.write_bytes(INPUTS.notice.read_bytes())

    def run_cli(self, status=1, reason=None, rows=False):
        args = [sys.executable, "-I", "-B", str(CLI), "baseline", "--base", self.base,
                "--archive", self.archive, "--notice", self.notice]
        if rows:
            args.append("--rows")
        before = fingerprint(self.root)
        result = subprocess.run(args, cwd=self.root, capture_output=True, check=False, timeout=90)
        self.assertEqual(fingerprint(self.root), before)
        self.assertEqual(result.returncode, status, result.stdout[:300])
        self.assertEqual(result.stderr, b"")
        self.assertNotIn(b"rights-synthetic-", result.stdout)
        body = json.loads(result.stdout)
        self.assertIs(body["distribution_allowed"], False)
        self.assertEqual(body["result"], "HOLD" if status else "MATCH")
        if reason:
            self.assertEqual(body["reason"], reason)
        return result.stdout

    def test_independent_source_and_notice_sets(self):
        report = json.loads(self.run_cli(0, rows=True))
        rows = report.pop("rows")
        canonical = json.dumps(rows, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()
        self.assertEqual(report["ledger_sha256"], checksum(canonical))
        self.assertEqual(report["base"], REVISION)
        self.assertEqual(len(rows["bridge"]), 56)
        self.assertEqual(len(rows["reference"]), 13061)
        self.assertEqual(catalog(rows["bridge"]),
                         "d47f37f64ed0b6102b2f414b6637fe69314599bb66883cf75a72988867804ab9")
        self.assertEqual(catalog(rows["reference"]),
                         "ab997dc68893875d578ae545bf648f17ff69f1d6af717b2336ae0ce132a983ad")
        self.assertEqual(sum(x["size"] for x in rows["reference"]), 252937787)
        self.assertEqual(sum(x["size"] for x in rows["bridge"]), 791564)
        self.assertEqual({x["origin"] for x in rows["reference"]}, {REFERENCE})
        self.assertEqual({x["origin"] for x in rows["bridge"]}, {REVISION})
        self.assertFalse({x["sha256"] for x in rows["bridge"]} &
                         {x["sha256"] for x in rows["reference"]})
        self.assertTrue(all(x["decision"] == "excluded-pending-component-review"
                            for k in ("reference", "members", "resolutions") for x in rows[k]))
        notices = [row for row in rows["reference"] if row["kind"] == "notice"]
        self.assertEqual(len(notices), 42)
        self.assertEqual(catalog(notices),
                         "61839aa9586517702f1deb727b50c5391334e154ff8fbf25cdfc6c8ec4f633b8")
        self.assertEqual(len({x["sha256"] for x in notices}), 23)
        self.assertEqual(sum(x["size"] for x in notices), 948228)
        self.assertEqual(len(rows["release"]), 12)
        self.assertTrue(all(row["source_offer"] == "unassessed" and
                            row["modifications"] == "none-imported" and
                            row["decision"] == "comparison-only" for row in rows["release"]))
        self.assertEqual(sum(x["size"] for x in rows["release"]), 3033845985)
        compared = [x for x in rows["release"] if x["bytes_checked_here"]]
        self.assertEqual([x["name"] for x in compared], ["LICENSE"])
        self.assertEqual(compared[0]["sha256"], checksum(self.notice.read_bytes()))
        self.assertTrue(report["release_notice_match"])
        self.assertIn("no-product-bundle", report["holds"])
        self.assertIn("conflicting-source-link", report["holds"])
        self.assertIn("tokenizer-terms", report["holds"])
        kinds = report["classifications"]
        self.assertEqual((kinds["font"], kinds["token-table"], kinds["webassembly"]), (4, 16, 1))
        self.assertEqual(kinds["patch"], 9)

    def test_versions_are_observed_not_inherited_from_tag(self):
        rows = json.loads(self.run_cli(0, rows=True))["rows"]
        members = {x["manifest"]: x for x in rows["members"]}
        self.assertEqual(len(members), 39)
        external = {k: v["version"] for k, v in members.items()
                    if k.startswith("packages/") and v["version"] != "19.9.1"}
        self.assertEqual(external, {
            "packages/browser-relay/package.json": "0.1.0",
            "packages/collab-web/package.json": "16.3.6",
            "packages/metaharness/package.json": "0.0.1",
            "packages/typescript-edit-benchmark/package.json": "0.0.1",
        })
        vendors = {v["name"]: v["version"] for k, v in members.items() if k.startswith("crates/vendor/")}
        self.assertEqual(vendors, {"candle-metal-kernels": "0.9.2", "grep-searcher": "0.1.18",
                                   "jaq-core": "3.1.2", "jaq-json": "2.0.3", "jaq-std": "3.0.4",
                                   "napi": "3.16.3", "tree-sitter-go": "0.25.0"})
        self.assertEqual(members["crates/vendor/candle-metal-kernels/Cargo.toml"]["license"],
                         "MIT OR Apache-2.0")
        self.assertEqual(members["crates/vendor/grep-searcher/Cargo.toml"]["license"], "Unlicense OR MIT")
        self.assertIsNone(members["site/vendor/stencil-ui/package.json"]["license"])
        self.assertEqual(Counter(row.get("source_kind", row["ecosystem"]) for row in rows["resolutions"]),
                         {"local": 19, "git": 25, "registry": 940, "bun": 358})
        self.assertIn("axe-core@4.14.1", [row.get("locator") for row in rows["resolutions"]])

    def test_reject_changed_base_or_unlisted_asset(self):
        path = self.base / "LICENSE"
        original = path.read_bytes()
        path.write_bytes(original[:-1] + b"!")
        self.run_cli(reason="base-inventory")
        path.write_bytes(original)
        asset = self.base / "unexpected.font"
        asset.write_bytes(b"inert")
        self.run_cli(reason="base-inventory")
        asset.unlink()
        path.unlink()
        self.run_cli(reason="base-inventory")

    def test_license_change_invalidates_proof_and_recovers(self):
        expected = self.run_cli(0)
        data = self.notice.read_bytes()
        self.notice.write_bytes(data[:-1] + bytes([data[-1] ^ 1]))
        self.run_cli(reason="release-notice")
        self.notice.write_bytes(data)
        self.assertEqual(self.run_cli(0), expected)

    def test_truncated_archive_and_substitution(self):
        good = self.archive
        self.archive = self.root / "partial.tar.gz"
        self.archive.write_bytes(b"interrupted")
        self.run_cli(reason="file-size")
        shutil.copyfile(good, self.archive)
        with self.archive.open("r+b") as handle:
            handle.seek(-1, 2)
            byte = handle.read(1)
            handle.seek(-1, 2)
            handle.write(bytes([byte[0] ^ 1]))
        self.run_cli(reason="archive-identity")
        self.archive = good
        self.run_cli(0)

    def test_missing_required_input(self):
        self.notice.unlink()
        self.run_cli(reason="unavailable-or-invalid-input")


if __name__ == "__main__":
    INPUTS = arguments()
    result = unittest.main(argv=[sys.argv[0]], verbosity=2, exit=False).result
    valid = (result.wasSuccessful() and result.testsRun == 6 and not result.skipped
             and not result.expectedFailures and not result.unexpectedSuccesses)
    raise SystemExit(0 if valid else 1)
