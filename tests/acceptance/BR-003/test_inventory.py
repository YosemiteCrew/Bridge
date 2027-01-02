"""Exercise the public static entry point against the real archive and damaged captures."""

import argparse
from collections import Counter, defaultdict
import copy
import hashlib
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest


HERE = Path(__file__).resolve().parent
CLI = HERE / "verify.py"
REV = "a1f4b2567db4f911da9f62486a7c2030d35055d2"
CANARY = "synthetic-only-do-not-echo"


def canonical(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode()


def hash_value(value):
    return hashlib.sha256(canonical(value)).hexdigest()


def invoke(*args, status=0, archive=None):
    result = subprocess.run([sys.executable, "-I", "-B", str(CLI), "--archive",
                             archive or ARCHIVE, *args], capture_output=True, cwd=HERE, timeout=60)
    if result.returncode != status or result.stderr:
        raise AssertionError((result.returncode, result.stdout[:200], result.stderr[:200]))
    assert CANARY.encode() not in result.stdout
    data = json.loads(result.stdout)
    assert data["runtime_verified"] is False and data["distribution_allowed"] is False
    if status:
        assert data["result"] == "GAP"
    return result.stdout


class InventoryTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.encoded = invoke("--rows")
        cls.report = json.loads(cls.encoded)
        cls.groups = defaultdict(list)
        for row in cls.report["rows"]:
            cls.groups[row["family"]].append(row)

    def keys(self, family):
        return {r["key"] for r in self.groups[family]}

    def compare(self, value, status=1):
        with TemporaryDirectory(prefix=CANARY) as directory:
            source = Path(directory) / "review.json"
            data = value if isinstance(value, bytes) else canonical(value)
            source.write_bytes(data)
            output = invoke("--compare", source, status=status)
            self.assertEqual(list(source.parent.iterdir()), [source])
            self.assertEqual(source.read_bytes(), data)
            return json.loads(output)

    def test_complete_identity_and_fingerprint(self):
        rows = self.report["rows"]
        self.assertEqual(self.report["commit"], REV)
        self.assertEqual(len(rows), self.report["observations"])
        self.assertEqual(len(rows), 27343)
        self.assertEqual(len(set(row["id"] for row in rows)), len(rows))
        self.assertEqual(self.report["rows_sha256"], hash_value(rows))
        self.assertEqual(self.report["counts"], Counter(r["family"] for r in rows))
        for row in rows:
            address = [row[key] for key in ("family", "path", "at", "key", "activation")]
            self.assertEqual(hash_value(address), row["id"])
            self.assertRegex(row["at"], r"^(L[1-9]\d*|#(?:/.*)?)$")

    def test_dispatch_raw_help_and_alias_boundaries(self):
        self.assertEqual(len(self.keys("dispatch")), 63)
        self.assertEqual(self.keys("dispatch") - self.keys("guide"),
                         {"__complete", "anonymize", "auth", "bash", "mv", "render-system",
                          "secrets", "session", "sh", "spot", "zsh"})
        self.assertEqual(self.keys("alias") - self.keys("guide-alias"), {"spotlight"})
        self.assertEqual(self.keys("raw-shell"), {"bash", "sh", "zsh"})
        self.assertEqual(self.keys("raw-positional"), {"args"})
        self.assertEqual(self.keys("launch-positional"), {"messages"})
        self.assertEqual({r["key"] for r in self.groups["dispatch"]
                          if r["activation"] == "hidden-help"}, {"launch", "__complete"})
        self.assertTrue(all(r["target"] in self.keys("dispatch") for r in self.groups["alias"]))
        self.assertEqual(len(self.keys("reserved")), 9)

    def test_root_options_are_not_subcommand_counts(self):
        self.assertEqual(len(self.keys("long")), 83)
        self.assertEqual(self.keys("long") - self.keys("launch-help"),
                         {"--resume-prefix", "--help", "--yolo", "--version"})
        self.assertEqual(self.keys("short") - self.keys("help-short"), {"-h", "-v"})
        self.assertEqual({r["key"] for r in self.groups["long"] if r["activation"] == "bootstrap-value"},
                         {"--profile", "--alias"})
        self.assertEqual(len(self.keys("one-shot")), 8)
        self.assertIn("--license", self.keys("entry") - self.keys("long"))
        self.assertIn("--smoke-test", self.keys("entry"))
        for family, expected in (("flag", (280, 51, 175)), ("positional", (72, 48, 30))):
            rows = self.groups[family]
            self.assertEqual((len(rows), len({r["path"] for r in rows}), len(self.keys(family))), expected)
            self.assertTrue(any(r["path"].endswith("/dry-balance.ts") and r["key"] == "model"
                                for r in rows))

    def test_mounts_have_independent_factory_witnesses(self):
        self.assertEqual(self.keys("tool"), self.keys("tool-factory"))
        self.assertEqual(self.keys("hidden"), self.keys("hidden-factory"))
        self.assertEqual(self.keys("hidden"), self.keys("hidden-mount"))
        self.assertEqual({r["key"]: r["activation"] for r in self.groups["hidden-mount"]},
                         {"think": "externalThinkingActive", "yield": "includeYield",
                          "goal": "goalModeActive", "video_read": "videoReadActive"})
        self.assertLessEqual(self.keys("tool-gate"), self.keys("hidden") | self.keys("tool"))
        self.assertEqual(self.keys("special"), {"resolve", "reject", "propose", "report_issue"})
        self.assertEqual(len(self.keys("scheme")), 21)
        self.assertEqual([r["key"] for r in self.groups["scheme"] if r["activation"] == "resource-fallback"],
                         ["mcp"])

    def test_pre_bootstrap_process_and_session_gates(self):
        self.assertEqual(self.keys("process-selector"), {"SHELL_PROCESS_SELECTOR"})
        self.assertEqual(self.keys("process-selector"), self.keys("process-definition"))
        policies = {r["key"]: r["activation"] for r in self.groups["tool-policy"]}
        self.assertEqual(len(policies), 12)
        self.assertEqual(policies["paired-request"], "explicit-including-restricted")
        self.assertEqual(policies["request-expansion"], "unrestricted-only")
        self.assertEqual(policies["auto-learn"], "unrestricted-top-level")
        self.assertEqual(policies["special-presentation"], "unrestricted-command-or-top-level")
        self.assertEqual(len(self.groups["worker-selector"]), 20)
        self.assertEqual(len(self.keys("worker-selector")), 19)
        gates = {row["key"]: set(row["inputs"]) for row in self.groups["tool-gate"]}
        self.assertLessEqual({"prewalkOwnsTodo", "includeYield", "cfgTodoEnabled"}, gates["todo"])
        for name in ("checkpoint", "rewind", "manage_skill", "learn"):
            self.assertLessEqual({"taskDepth", "requestedTools"}, gates[name])
        self.assertLessEqual({"goalEnabled", "restrictToolNames", "getGoalModeState"}, gates["goal"])
        self.assertIn("cfgMemoryBackend", gates["learn"])
        for gate in self.groups["tool-gate"]:
            self.assertRegex(gate["clause_sha256"], r"^[a-f0-9]{64}$")

    def test_dynamic_expansions_and_contexts(self):
        self.assertEqual(len(self.keys("slash")), 97)
        self.assertTrue({"fast", "ultrafast"} <= self.keys("slash"))
        self.assertEqual(self.keys("slash-dynamic"), {"autoresearch"})
        self.assertEqual(len(self.keys("shortcut")), 2)
        self.assertIn("force:", self.keys("slash-alias"))
        self.assertTrue(all(r["target"] in self.keys("slash") for r in self.groups["slash-alias"]))
        self.assertEqual(Counter(r["activation"] for r in self.groups["setting"]),
                         {"domain-registration": 721, "reset-window": 5, "keyword-expansion": 5})
        self.assertEqual(len(self.keys("app-key")), 69)
        self.assertEqual(len(self.keys("tui-key")), 34)

    def test_schema_vs_types_vs_routes(self):
        self.assertEqual(self.keys("rpc"), self.keys("rpc-type"))
        self.assertEqual(self.keys("rpc"), self.keys("rpc-case"))
        self.assertEqual(len(self.keys("rpc")), 79)
        self.assertEqual(len(self.keys("rpc-definition")), 332)
        self.assertLessEqual(self.keys("rpc-ui") | self.keys("rpc-event"), self.keys("rpc-definition"))
        self.assertTrue(all("ExtensionUiRequest" in row["at"] for row in self.groups["rpc-ui"]))
        self.assertEqual(self.keys("acp-method"), self.keys("acp-case"))
        self.assertEqual(Counter(r["activation"] for r in self.groups["acp-method"]),
                         {"agent-to-client": 11, "client-to-agent": 13})
        self.assertEqual(len(self.keys("acp-update")), 11)

    def test_exports_preserve_overlapping_candidates(self):
        self.assertEqual(len(self.groups["manifest"]), 16)
        self.assertEqual(len({r["path"] for r in self.groups["export"]}), 13)
        self.assertEqual(len(self.groups["export"]), 228)
        self.assertEqual(len(self.keys("export")), 192)
        self.assertEqual(sum(r["wildcard"] for r in self.groups["export"]), 111)
        self.assertEqual(len(self.groups["export-pair"]), 16061)
        self.assertEqual(len({r["target"] for r in self.groups["export-pair"]}), 3885)
        self.assertEqual(self.keys("export-missing"), {"./native/pi_natives.wasm32-wasip1.wasm"})
        self.assertEqual(sum("*" in r["target"] for r in self.groups["export-leaf"]), 210)
        self.assertTrue(any(r["activation"] == "package:bun/import" for r in self.groups["export-leaf"]))
        counts = Counter((r["path"], r["key"], r["activation"]) for r in self.groups["export-pair"])
        self.assertEqual(sum(count > 1 for count in counts.values()), 4251)

    def test_action_and_catalog_boundaries(self):
        self.assertEqual(len(self.keys("lsp-action")), 14)
        self.assertEqual(len(self.keys("lsp-read")), 9)
        self.assertEqual(len(self.keys("dap-action")), 28)
        self.assertEqual(len(self.keys("media")), 35)
        self.assertEqual(len(self.keys("utility")), 99)
        self.assertEqual(len(self.groups["model"]), 6841)
        self.assertEqual({r["provider"] for r in self.groups["model"]}, self.keys("model-slice"))
        self.assertEqual(len(self.keys("auth")), 122)
        self.assertEqual(len(self.keys("provider")), 111)
        self.assertEqual(len(self.keys("native-function")), 145)

    def test_remove_mandatory_rows_together(self):
        record = copy.deepcopy(self.report)
        targets = {"process-selector": "SHELL_PROCESS_SELECTOR", "tool-policy": "session-tools",
                   "raw-shell": "bash", "raw-positional": "args", "long": "--profile",
                   "short": "-v", "entry": "--license", "hidden-mount": "think",
                   "slash-dynamic": "autoresearch", "rpc-case": "prompt",
                   "export": next(r["key"] for r in self.groups["export"] if r["wildcard"])}
        for family, name in targets.items():
            row = next(r for r in record["rows"] if r["family"] == family and r["key"] == name)
            record["rows"].remove(row)
        record["rows_sha256"] = hash_value(record["rows"])
        outcome = self.compare(record)
        self.assertEqual(outcome["gaps"], {"missing-" + family: 1 for family in targets} |
                         {"capture-header": 1})

    def test_equal_size_replacement_does_not_pass(self):
        record = copy.deepcopy(self.report)
        row = next(r for r in record["rows"] if r["family"] == "hidden-mount")
        row["activation"] = CANARY
        record["runtime_verified"] = 0
        self.assertEqual(self.compare(record)["gaps"], {"capture-header": 1, "altered-hidden-mount": 1})

    def test_duplicate_and_unrecognized_ids(self):
        record = copy.deepcopy(self.report)
        record["rows"][0] = record["rows"][1]
        self.assertEqual(self.compare(record)["reason"], "duplicate-row")
        record["rows"][0] = {"id": "0" * 64}
        gaps = self.compare(record)["gaps"]
        self.assertEqual(gaps["unknown-row"], 1)
        self.assertEqual(sum(gaps.values()), 2)

    def test_unavailable_and_malformed_inputs(self):
        with TemporaryDirectory(prefix=CANARY) as directory:
            path = Path(directory) / "interrupted"
            invoke(archive=path, status=1)
            path.write_bytes(b"partial")
            invoke(archive=path, status=1)
        invoke("--archive", ARCHIVE, status=2)
        invoke("--rows", "--compare", "capture", status=2)
        self.assertEqual(self.compare(b'{"rows":[],"rows":[]}')["reason"], "duplicate-field")

    def test_interruption_reorder_and_exact_recovery(self):
        expected = self.compare(self.encoded, 0)
        self.compare(self.encoded[:len(self.encoded) // 2])
        reverse = dict(self.report, rows=self.report["rows"][::-1])
        self.assertEqual(self.compare(reverse, 0), expected)
        self.assertEqual(self.compare(self.encoded, 0), expected)
        self.assertEqual(invoke("--rows"), self.encoded)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--archive", required=True, type=Path)
    ARCHIVE = parser.parse_args().archive.resolve()
    result = unittest.main(argv=[sys.argv[0]], verbosity=2, exit=False).result
    valid = (result.wasSuccessful() and result.testsRun == 14 and not result.skipped
             and not result.expectedFailures and not result.unexpectedSuccesses)
    raise SystemExit(0 if valid else 1)
