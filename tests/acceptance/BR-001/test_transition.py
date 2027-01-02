"""Check reference evidence, eligibility, conflict fencing and checkpoint recovery."""

from copy import deepcopy
import json
from pathlib import Path
import runpy
import sys
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[3]
CHECK = runpy.run_path(str(ROOT / "ci/check_planning.py"))
ELIGIBILITY = CHECK["ELIGIBILITY"]
DATA = CHECK["read_record"]("docs/BACKLOG.json")
PRIOR = CHECK["previous_snapshot"](DATA)
HERE = Path(__file__).resolve().parent
PROOF = CHECK["read_record"](HERE / "independent.json")
NEXT = ["BR-002", "BR-003", "BR-004", "BR-005"]


class Transition(unittest.TestCase):
    def reject(self, change):
        data = deepcopy(DATA)
        change(data)
        with self.assertRaises(SystemExit):
            CHECK["previous_snapshot"](data)

    def test_exact_predecessor_and_successor_boundary(self):
        CHECK["verify_reservation"](PRIOR)
        forecast = CHECK["verify_index"]()
        self.assertEqual(forecast["order"], NEXT)
        self.assertFalse(forecast["claim_granted"])
        self.assertEqual([r["id"] for r in DATA["items"] if r["status"] == "ready"], NEXT)
        self.assertEqual([r["id"] for r in DATA["items"] if r["acceptance"]["accepted"]], ["BR-001"])
        self.assertFalse(any(r["claim"] is not None for r in DATA["items"]))
        self.assertEqual(DATA["items"][6:], PRIOR["items"][6:])

    def test_no_hidden_scope_changes(self):
        for position in (0, 1, 2, 5, 6, 107, 108, 151):
            with self.subTest(position=position):
                self.reject(lambda d: d["items"][position].update(write_scope=["docs/"]))
                self.reject(lambda d: d["items"][position].update(claim={"epoch": 42}))
        self.reject(lambda d: d["items"][2].update(depends_on=[]))
        self.reject(lambda d: d["items"][3].update(status="done"))
        self.reject(lambda d: d["items"][5]["acceptance"].update(accepted=True))
        self.reject(lambda d: d["items"][1]["acceptance"].update(accepted=1))
        self.reject(lambda d: d["authorized_items"].append("BR-006"))
        self.reject(lambda d: d["authorized_items"].reverse())
        self.reject(lambda d: d.update(execution_enabled=1))

    def test_review_claim_and_merge_cannot_be_substituted(self):
        for field in DATA["reference_transition"]["review"]:
            with self.subTest(field=field):
                self.reject(lambda d: d["reference_transition"]["review"].update({field: None}))
        self.reject(lambda d: d["reference_transition"]["prior_claim"].update(epoch=True))
        self.reject(lambda d: d["reference_transition"].update(receipt_sha256="0" * 64))

    def test_receipt_content_and_recovery(self):
        load = CHECK["read_record"]

        def probe(rows):
            def supplied(file):
                return rows if Path(file).name == "independent.json" else load(file)
            with patch.dict(CHECK["verify_reproduction"].__globals__, {"read_record": supplied}):
                CHECK["verify_reproduction"](HERE)

        for key, value in (("observed", {}), ("verifier_role", None), ("outcome", "BLOCKED"),
                           ("candidate_sha", "a" * 40), ("artifact_digest", "changed"),
                           ("fixture_digest", "changed"), ("source", "a" * 40),
                           ("observed_at_utc", "2026-12-01T10:00:00Z"),
                           ("gaps", ["unresolved"]), ("case", "BR-001-R")):
            with self.subTest(field=key):
                changed = deepcopy(PROOF)
                changed[0][key] = value
                with self.assertRaises(SystemExit):
                    probe(changed)
        for incomplete in ([], PROOF[1:], PROOF[::-1], PROOF + PROOF[:1]):
            with self.assertRaises(SystemExit):
                probe(incomplete)
        changed = deepcopy(PROOF)
        changed[1]["observed"]["wrong_revision_refusals"] = 8.0
        with self.assertRaises(SystemExit):
            probe(changed)
        probe(PROOF)

    def test_readable_queue_cannot_drift(self):
        text = (ROOT / "docs" / "EXECUTION.md").read_text(encoding="utf-8")
        check = CHECK["verify_execution_table"]
        check(DATA, text)
        for old, new in (("| ready |", "| done |"), ("issues/3)", "issues/4)"),
                         ("| baseline/pin |", "| other |"),
                         ("| priority before ID | BR-022 |", "| priority before ID | BR-015 |")):
            with self.subTest(old=old):
                with self.assertRaises(SystemExit):
                    check(DATA, text.replace(old, new, 1))

    def test_duplicate_json_key(self):
        with self.assertRaises(SystemExit):
            json.loads('{"epoch":1,"epoch":2}', object_pairs_hook=CHECK["unique_fields"])


class Selection(unittest.TestCase):
    def setUp(self):
        self.rows = deepcopy(DATA["items"])

    def decide(self, **changes):
        args = dict(items=self.rows, release="R1", enabled=True, authorized=NEXT,
                    verified={"BR-001"}, reservations=[], available=set(NEXT))
        args.update(changes)
        result = ELIGIBILITY["decide"](**args)
        self.assertIs(result["claim_granted"], False)
        return result["next"]

    def test_existing_synthetic_cases(self):
        self.assertEqual(len(DATA["selection_fixtures"]), 12)
        for fixture in DATA["selection_fixtures"]:
            with self.subTest(name=fixture["name"]):
                self.assertEqual(ELIGIBILITY["fixture_decision"](DATA, fixture), fixture["expected"])

    def test_no_implicit_permissions(self):
        for field, value in (("release", None), ("enabled", 1), ("authorized", []),
                             ("verified", set()), ("available", set()), ("reservations", None)):
            with self.subTest(field=field):
                self.assertIsNone(self.decide(**{field: value}))

    def test_ambiguous_permissions_fail_closed(self):
        for field, key in (("authorized", "BR-002"), ("verified", "BR-001"), ("available", "BR-002")):
            for value in ({key: False}, key, key + "9", [key, key], [key, "BR-999"], [key, None]):
                with self.subTest(field=field, value=value):
                    self.assertIsNone(self.decide(**{field: value}))
        for group in ("scope/baseline ", "scope//baseline", "scope\\baseline", "unknown "):
            self.assertIsNone(self.decide(reservations=[{"group": group, "paths": ["other"]}]))

    def test_predecessor_must_remain_accepted(self):
        row = self.rows[1]
        row["acceptance"]["accepted"] = False
        self.assertIsNone(self.decide())
        row["acceptance"]["accepted"] = True
        row["status"] = "blocked"
        self.assertIsNone(self.decide())
        row["status"] = "done"
        row["depends_on"] = ["BR-001"]
        self.assertIsNone(self.decide())
        row["depends_on"] = ["BR-999"]
        self.assertIsNone(self.decide())

    def test_expired_or_ambiguous_owner_never_unlocks_a_group(self):
        for state in ("active", "expired", "unknown"):
            held = [{"group": "scope/baseline", "paths": ["unrelated/file"], "state": state}]
            with self.subTest(state=state):
                self.assertIsNone(self.decide(reservations=held))
        for invalid in (None, {}, {"paths": []}, {"group": "other", "paths": ["../other"]}):
            self.assertIsNone(self.decide(reservations=[invalid]))

    def test_path_conflicts_are_segment_based(self):
        for path in ("spec/baseline/rights.md", "SPEC/BASELINE/RIGHTS.MD",
                     "tests/acceptance/BR-002/suite.py"):
            with self.subTest(path=path):
                self.assertEqual(self.decide(reservations=[{"group": "x", "paths": [path]}]), "BR-003")
        self.assertIsNone(self.decide(reservations=[{"group": "x", "paths": ["spec/baseline"]}]))
        for path in ("spec/baseline-other", "tests/acceptance/BR-002-extra"):
            self.assertEqual(self.decide(reservations=[{"group": "x", "paths": [path]}]), "BR-002")

    def test_priority_cannot_override_review(self):
        self.rows[2]["acceptance"]["reviewer_required"] = False
        self.assertEqual(self.decide(), "BR-003")
        self.rows[1]["acceptance"]["reviewer_required"] = False
        self.assertIsNone(self.decide())

    def test_only_the_matching_lane_is_skipped(self):
        self.assertEqual(self.decide(available={"BR-004", "BR-005"}), "BR-004")
        self.assertEqual(self.decide(items=list(reversed(self.rows))), "BR-002")
        self.rows[2]["claim"] = {"state": "unknown"}
        self.assertIsNone(self.decide())
        with self.assertRaises(ValueError):
            self.decide(items=self.rows + self.rows[:1])


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromModule(sys.modules[__name__])
    if suite.countTestCases() < 14:
        raise SystemExit("Incomplete transition test inventory")
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    raise SystemExit(0 if result.wasSuccessful() and not result.skipped else 1)
