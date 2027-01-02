"""Contract and CLI tests for the source-only suite register."""

import argparse
from collections import Counter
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
import verify


def run(*arguments, status=0, source=None):
    result = subprocess.run([sys.executable, "-I", "-B", str(HERE / "verify.py"),
                             "--archive", source or ARCHIVE, *arguments], timeout=60,
                            capture_output=True, cwd=HERE)
    if result.returncode != status or result.stderr:
        raise AssertionError((result.returncode, result.stderr[:90], result.stdout[:150]))
    record = json.loads(result.stdout)
    if (record["runtime_verified"] is not False or record["distribution_allowed"] is not False
            or b"private-synthetic-input" in result.stdout or status and record["result"] != "GAP"):
        raise AssertionError("unsafe verdict")
    return result.stdout


class Suites(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.raw = run("--rows")
        cls.report = json.loads(cls.raw)
        cls.rows = {r["path"]: r for r in cls.report["rows"]}

    def paths(self, key):
        return {p for p, row in self.rows.items() if key in row["groups"]}

    def test_all_fingerprints_and_membership(self):
        self.assertEqual(len(self.rows), len(self.report["rows"]))
        oracle = json.loads((HERE / "oracle.json").read_bytes())
        self.assertEqual(self.report["commit"], oracle["commit"])
        self.assertEqual(self.report["observations"], 5860)
        self.assertEqual(set(self.report["counts"]), set(oracle["groups"]))
        for key, expected in oracle["groups"].items():
            paths = sorted(self.paths(key))
            fingerprint = sha256(("\n".join(paths) + "\n").encode()).hexdigest()
            self.assertEqual([len(paths), fingerprint], expected, key)
            self.assertEqual(len(paths), self.report["counts"][key])
        self.assertEqual({k for row in self.rows.values() for k in row["groups"]}, set(oracle["groups"]))

    def test_exact_partition_and_fallback(self):
        parts = [self.paths(n) for n in ("workspace", "integration", "native", "runtime", "singleton", "ui")]
        self.assertEqual(set.union(*parts), self.paths("selected"))
        self.assertEqual(sum(map(len, parts)), 3545)
        self.assertEqual(set.union(*parts[2:]), self.paths("agent"))
        self.assertEqual(self.paths("js") - set.union(*parts), self.paths("omitted"))
        self.assertEqual(Counter(self.rows[p]["reason"] for p in parts[2]),
                         {"agent-matched": 1033, "agent-fallback": 339})

    def test_all_exclusions_are_still_open(self):
        omitted = [self.rows[k] for k in self.paths("omitted")]
        self.assertEqual(Counter(row["reason"] for row in omitted),
                         {"outside-collector": 1, "wrong-suffix": 73, "excluded-benchmark-input": 43,
                          "unlisted-package": 68, "unlisted-script": 4})
        self.assertEqual(Counter(Path(row["path"]).suffix for row in omitted
                                 if row["reason"] == "wrong-suffix"), {".tsx": 72, ".js": 1})
        self.assertTrue(all(row["route"] == "none" for row in omitted))
        self.assertTrue(all(row["state"] == "open" and row["executed"] is False
                            and row["fixture_use"] == "hold" and row["replacement"]
                            for row in self.rows.values()))

    def test_rust_workspace_and_integration_boundaries(self):
        self.assertEqual(Counter(p.split("/")[1] for p in self.paths("roots")),
                         {"edit": 15, "shell": 41, "vcs": 1})
        self.assertEqual(self.paths("explicit"), {"crates/shell/tests/" + stem + ".rs"
                                                  for stem in ("minimizer_fixtures", "session_commands", "vfs")})
        self.assertEqual(self.paths("other_roots"), self.paths("roots") - self.paths("explicit"))
        self.assertEqual(Counter(self.rows[p]["reason"] for p in self.paths("rust_integration")),
                         {"explicit-rule": 3, "no-explicit-rule": 54, "nested-module": 7})
        self.assertEqual(Counter(self.rows[p]["reason"] for p in self.paths("vendor")),
                         {"vendor-exclusion": 18, "crate-rule": 7})
        self.assertFalse(self.paths("cfg_only") & self.paths("rust"))
        self.assertEqual(sum(len(r["locators"].get("attribute", [])) for r in self.rows.values()), 9790)
        self.assertEqual(len(self.paths("ignore_policy") - self.paths("ignored_rust")), 4)

    def test_directory_union_does_not_hide_support_files(self):
        primary = set.union(*(self.paths(k) for k in ("js", "first_party", "rust_integration", "sdk", "fixtures")))
        self.assertEqual(len(primary), 5505)
        self.assertEqual(self.paths("baseline"), primary | self.paths("test_tree"))
        self.assertEqual(self.paths("residual"), self.paths("test_tree") - primary)
        self.assertEqual(len(self.paths("fixtures") - self.paths("test_tree")), 268)
        self.assertEqual(len(self.paths("js") - self.paths("named_tree")), 7)

    def test_sdk_helpers_and_manual_cases(self):
        self.assertEqual(Counter(Path(k).suffix for k in self.paths("sdk")), {".rs": 4, ".go": 8, ".py": 4})
        helper, = [r for r in self.rows.values() if r["reason"] == "sdk-helper"]
        self.assertEqual(Path(helper["path"]).name, "fake_test.go")
        rust, = self.paths("sdk_inline")
        self.assertTrue(rust.endswith("/frame.rs"))
        smoke, = [self.rows[k] for k in self.paths("sdk") if k.endswith("/smoke.rs")]
        self.assertEqual(len(smoke["locators"]["ignore"]), 2)
        self.assertTrue(all(self.rows[k]["route"] == "none" for k in self.paths("sdk")))

    def test_inline_aliases_and_helper_wrappers(self):
        for flag, expected in (("gateway-wrapper", 4), ("profile-wrapper", 2)):
            hits = {p for p in self.paths("js") if flag in self.rows[p]["locators"]}
            self.assertEqual(len(hits), expected)
            self.assertTrue(hits.isdisjoint(self.paths("conditional")))
        self.assertIn([290, 2], self.rows["packages/ai/test/helpers/tai7.ts"]["locators"]["predicate"])
        types, = [p for p in self.paths("js") if self.rows[p]["reason"] == "type-only"]
        self.assertTrue(types.endswith("/infer.test.ts"))
        for basename in ("audio-video-understanding.test.ts", "browsers.test.ts"):
            self.assertTrue(any(p.endswith("/" + basename) for p in self.paths("conditional")))

    def test_changed_selectors_rejected_with_equal_counts(self):
        candidate = deepcopy(self.report)
        for group in ("omitted", "other_roots", "conditional", "fixtures", "sdk_inline"):
            path = min(self.paths(group))
            row = next(r for r in candidate["rows"] if r["path"] == path)
            row["reason"] = "invented"
        self.assertEqual(verify.compare(self.report, candidate), {"changed-record": 5})

    def test_duplicate_path_and_type_confusion(self):
        candidate = deepcopy(self.report)
        candidate["rows"][0]["executed"] = 0
        candidate["executed"] = False
        self.assertEqual(verify.compare(self.report, candidate), {"changed-record": 1, "capture-metadata": 1})
        candidate["rows"][0] = candidate["rows"][1]
        with self.assertRaisesRegex(verify.Gap, "duplicate-path"):
            verify.compare(self.report, candidate)

    def test_wrong_archive_and_options(self):
        with TemporaryDirectory(prefix="private-synthetic-input") as folder:
            bad = Path(folder) / "private-synthetic-input"
            bad.write_bytes(b"not a tarball")
            run(status=1, source=bad)
            run("--archive", bad, status=2)
            run("--compare", bad, "--rows", status=2)
            run("--private-synthetic-input", status=2)

    def test_capture_interruption_and_restoration(self):
        with TemporaryDirectory(prefix="private-synthetic-input") as folder:
            file = Path(folder) / "capture"
            file.write_bytes(self.raw[:len(self.raw) // 2])
            run("--compare", file, status=1)
            partial = deepcopy(self.report)
            partial["rows"] = [row for row in partial["rows"] if row["reason"] != "no-explicit-rule"]
            file.write_bytes(verify.encode(partial))
            self.assertEqual(json.loads(run("--compare", file, status=1))["gaps"], {"missing-path": 54})
            file.write_bytes(self.raw)
            self.assertEqual(json.loads(run("--compare", file))["result"], "STATIC_MATCH")
            self.assertEqual(file.read_bytes(), self.raw)
            self.assertEqual(run("--rows"), self.raw)
            self.assertEqual(list(Path(folder).iterdir()), [file])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(allow_abbrev=False)
    parser.add_argument("--archive", required=True, type=Path)
    ARCHIVE = parser.parse_args().archive.resolve()
    unittest.main(argv=[sys.argv[0]], verbosity=2)
