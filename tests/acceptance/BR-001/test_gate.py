"""Regression cases for the execution boundary under the first reference reservation."""

from copy import deepcopy
import json
from pathlib import Path
import runpy
import sys
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[3]
CHECK = runpy.run_path(str(ROOT / "ci" / "check_planning.py"))
BACKLOG = json.loads((ROOT / "docs" / "BACKLOG.json").read_bytes())


class Authorization(unittest.TestCase):
    def rejected(self, change):
        data = deepcopy(BACKLOG)
        change(data)
        with patch.object(json, "loads", return_value=data):
            with self.assertRaises(SystemExit) as error:
                CHECK["verify_index"]()
        self.assertTrue(str(error.exception).startswith("FAIL: "))

    def test_reviewed_snapshot_has_one_reservation(self):
        CHECK["verify_index"]()
        reserved = [row["id"] for row in BACKLOG["items"] if row["claim"] is not None]
        self.assertEqual(reserved, ["BR-001"])
        self.assertFalse(any(row["status"] in ("ready", "done") for row in BACKLOG["items"]))

    def test_no_implicit_release_expansion(self):
        for key, value in (("authorized_items", ["BR-001", "BR-002"]), ("authorized_items", []),
                           ("execution_enabled", 1), ("active_release", None), ("active_release", "R2")):
            with self.subTest(key=key, value=value):
                self.rejected(lambda data: data.update({key: value}))

    def test_missing_or_changed_claim(self):
        self.rejected(lambda data: data["items"][1].update(claim=None))
        for key, value in (("epoch", True), ("epoch", 2), ("owner_role", "another-role"),
                           ("expires_at_utc", "2099-01-01T00:00:00Z"), ("base_sha", "a" * 40),
                           ("branch", "other"), ("concurrency_group", "unknown"),
                           ("write_scope", ["spec/"])):
            with self.subTest(key=key, value=value):
                self.rejected(lambda data: data["items"][1]["claim"].update({key: value}))

    def test_scope_and_acceptance_remain_independent(self):
        for change in ({"priority": "P1"}, {"write_scope": ["tests/"]},
                       {"concurrency_group": "other"}, {"wave": 2}, {"status": "done"}):
            with self.subTest(change=change):
                self.rejected(lambda data: data["items"][1].update(change))
        for number in (1, 2, 107, 108, 151):
            with self.subTest(row=number):
                self.rejected(lambda data: data["items"][number]["acceptance"].update(accepted=True))
                self.rejected(lambda data: data["items"][number]["acceptance"].update(reviewer_required=False))

    def test_no_parallel_claim_or_premature_successor(self):
        for number in (0, 2, 3, 4, 5, 108, 151):
            with self.subTest(row=number):
                self.rejected(lambda data: data["items"][number].update(status="ready"))
                self.rejected(lambda data: data["items"][number].update(claim={"epoch": 2}))
        self.rejected(lambda data: data["items"][2].update(blocked_by=[]))
        self.rejected(lambda data: data["items"][108]["blocked_by"].remove("active-release"))


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromModule(sys.modules[__name__])
    if suite.countTestCases() < 5:
        raise SystemExit("Incomplete test inventory")
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    raise SystemExit(0 if result.wasSuccessful() and not result.skipped else 1)
