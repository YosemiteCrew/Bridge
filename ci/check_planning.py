"""Offline checks for the approved planning snapshot. No network or product execution."""

import argparse
from copy import deepcopy
from datetime import datetime
import hashlib
import json
import re
import runpy
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LICENSE_SHA256 = "0d96a4ff68ad6d4b6f1f30f713b18d5184912ba8dd389f86aa7710db079abcb0"
# Change pins only after reviewing the complete file and its trigger and permission rules.
TEMPLATES = {
    "cache-prime.yml": "ef7de0e3fa30712c173830233542cb977e8cae7367ab12e51905258ef49ca06b",
    "companions.yml": "47d9170f46576eb4b9715ca37f1d24121012086b6c0ae9999846a7b113b6ab65",
    "native.yml": "a63d29118e917fb8c4165839e511abf333c4fb45262298a8f73cf30f788ab1b4",
    "rust-pr.yml": "370497d183e71fd51e49cd8a191a5f3f7f2e223b48384e586926c5c4830dbcde",
    "signed-rehearsal.yml": "8cc143995ee45eeb644fc1032a8d8cb0ee6176b46f6df96d064f0c7c7d102bb0",
    "sonar.yml": "966819ca9dc7b0e053568effb41e3a7cbe296eea980023b5a789849d0bfe07b2"
}


def require(condition, reason):
    if not condition:
        raise SystemExit("FAIL: " + reason)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def tracked_file(path):
    absolute = (ROOT / path).resolve()
    require(absolute.is_relative_to(ROOT) and absolute.is_file(), "missing or unsafe path")
    return absolute


def verify_links():
    for file in ROOT.rglob("*.md"):
        if ".git" in file.parts:
            continue
        text = file.read_text(encoding="utf-8")
        for url in re.findall(r"\]\(([^)\s]+)\)", text):
            if url.startswith("https://"):
                continue
            path, _, anchor = url.partition("#")
            dest = (file.parent / path).resolve() if path else file
            require(dest.is_relative_to(ROOT) and dest.exists(), "broken local link in " + file.name)
            if anchor:
                target = dest.read_text(encoding="utf-8")
                headings = re.findall(r"^#+ (.+)$", target, re.M)
                anchors = {re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in headings}
                require(anchor in anchors, "broken heading link in " + file.name)


def verify_authorization(row, number):
    """Only BR-001 can be reserved in this checkpoint. A snapshot never renews a claim."""
    key = row["id"]
    require(row["acceptance"].get("reviewer_required") is True or number == 0, "missing reviewer " + key)
    if number == 1:
        expected = {
            "owner_role": "reference-maintainer",
            "epoch": 1,
            "expires_at_utc": "2027-01-02T21:15:00Z",
            "base_sha": "4869af51add89365fd9bcd7cc6392fe22dee946a",
            "branch": "r1/br-001-reference",
            "concurrency_group": "scope/baseline",
            "write_scope": ["spec/baseline/pin.md", "tests/acceptance/BR-001/"],
        }
        require(row["status"] == "claimed" and row["blocked_by"] == [] and not row["depends_on"],
                "invalid reference claim")
        require(row["priority"] == "P0" and row["release"] == "R1" and row["wave"] == 1,
                "wrong claim priority or release")
        require(row["claim"] == expected and type(row["claim"]["epoch"]) is int,
                "unreviewed claim change")
        require(all(row[k] == expected[k] for k in ("write_scope", "concurrency_group")),
                "reference scope mismatch")
        return
    expected_state = "blocked" if 2 <= number <= 107 or number == 151 else "planned"
    require(row["status"] == expected_state and row["claim"] is None, "unsafe state " + key)
    if 2 <= number <= 150:
        barriers = ["execution-authorization"]
        if number > 107:
            barriers.append("active-release")
        require(row["blocked_by"] == barriers + row["depends_on"], "invalid blockers " + key)


def verify_reservation(data):
    require(data["schema_version"] == 2 and data["active_release"] == "R1", "wrong release")
    require(data["execution_enabled"] is True and data["authorized_items"] == ["BR-001"],
            "only the reference freeze is authorized")
    ids = [f"BR-{n:03d}" for n in range(152)]
    rows = {item["id"]: item for item in data["items"]}
    require(len(data["items"]) == len(rows) == 152 and list(rows) == ids, "invalid record set")
    require(len({row["title"] for row in rows.values()}) == 152, "duplicate title")
    require(sum(len(r["depends_on"]) for r in rows.values()) == 377, "unexpected edge count")
    layers = data["engineering_waves"]
    require([layer["wave"] for layer in layers] == list(range(1, 27)), "invalid waves")
    order = [key for layer in layers for key in layer["ids"]]
    require(sorted(order) == ids[1:151], "missing, duplicate or extra engineering item")
    for layer in layers:
        require(all(rows[key]["wave"] == layer["wave"] for key in layer["ids"]), "index and wave disagree")
    seen = {}
    for number, key in enumerate(ids):
        row = rows[key]
        expected = "https://github.com/YosemiteCrew/Bridge/issues/" + str(number + 1)
        require(row["issue_url"] == expected and row["title"].startswith("[" + key + "] "), "binding " + key)
        verify_authorization(row, number)
        require(row["acceptance"]["accepted"] is False, "unexpected acceptance " + key)
        if number == 0:
            require(not row["depends_on"] and row["wave"] == 0, "tracker is outside the graph")
            continue
        deps = row["depends_on"]
        require(len(set(deps)) == len(deps) and all(d in seen for d in deps), "unresolved or cyclic " + key)
        require(row["wave"] == 1 + max((rows[d]["wave"] for d in deps), default=0), "level " + key)
        reverse = {i for i in ids if key in rows[i]["depends_on"]}
        require(sorted(reverse) == sorted(row["dependents"]), "reverse edges " + key)
        seen[key] = {key}.union(*(seen[d] for d in deps))
        spec, anchor = row["specification"].split("#")
        page = tracked_file(spec).read_text(encoding="utf-8")
        marker = "## " + key + "\n"
        require(anchor == key.lower() and page.count(marker) == 1, "spec " + key)
        section = page.split(marker, 1)[1].split("\n## ", 1)[0]
        require(all(key + "-" + suffix in section for suffix in ("P", "N", "R")), "evidence " + key)
        require(all(s in section for s in deps + row["write_scope"]), "scope or dependency " + key)
    r1 = {i for i in ids if rows[i]["release"] == "R1"}
    require(r1 == set(ids[1:108]) == seen["BR-107"], "R1 closure")
    require({rows[i]["wave"] for i in r1} == set(range(1, 19)), "R1 depth")
    require(all("BR-107" in seen[i] for i in ids[108:151]), "future release bypass")
    require(seen["BR-151"] == {"BR-151"}, "owner review must stay separate")


# The predecessor is the complete canonical v2 object reviewed in PR 154.
# The reverse transition changes only explicitly validated fields. No graph,
# scope, case, fixture or gate may move silently with the acceptance change.
VERSION_TWO = "f41f3b20da9343569e80483fd5a3ca297b84db6c6b669c51d6e71f76190e7487"
WAVE_TWO = ["BR-002", "BR-003", "BR-004", "BR-005"]
REVIEW = {
    "review_id": 6586272429,
    "reviewed_at": "2027-01-01T21:52:29Z",
    "reviewed_head": "c94a411be7fbdd741c964a3ecf820f5a39442f34",
    "merge": "ebefb29702ccd977c2f67ee377485ec572ae2e53",
    "merged_at": "2027-01-01T21:53:15Z",
    "tree": "69594ca6d84c55645551de5e664a137d0a854736",
    "candidate": "ad936477eba2c63b16a37f60eceb84db94dc85ce",
    "candidate_tree": "efe1b62cc9b48ed6156afd2c0490bc26501146ca"
}
INDEPENDENT_DIGEST = "f8264399f668855bfcb4f6c46c87db17209c84314ef47404bd62ba00c2dc6fa8"
ORIGINAL_DIGEST = "5af3c7ab9bdd9c41db0116d4294a1d88a1607dcb3e4d4b236327af98ab5d9db0"
ELIGIBILITY = runpy.run_path(str(ROOT / "ci" / "eligibility.py"))


def canonical(data):
    return json.dumps(data, sort_keys=True, ensure_ascii=False, separators=(",", ":"), allow_nan=False)


def unique_fields(pairs):
    record = dict(pairs)
    require(len(record) == len(pairs), "duplicate JSON field")
    return record


def read_record(path):
    return json.loads(tracked_file(path).read_bytes(), object_pairs_hook=unique_fields)


def previous_snapshot(data):
    previous = deepcopy(data)
    require(type(previous["schema_version"]) is int and previous["schema_version"] == 3,
            "unexpected transition version")
    require(previous["authorized_items"] == WAVE_TWO and previous["execution_enabled"] is True,
            "invalid reference successors")
    previous.update(schema_version=2, authorized_items=["BR-001"])
    transition = previous.pop("reference_transition")
    require(set(transition) == {"prior_claim", "review", "receipt_sha256"}, "unknown transition")
    require(canonical(transition["review"]) == canonical(REVIEW), "review or ancestry mismatch")
    require(transition["receipt_sha256"] == INDEPENDENT_DIGEST, "wrong evidence binding")
    original = previous["items"][1]
    require(original["id"] == "BR-001" and original["status"] == "done"
            and original["claim"] is None and original["acceptance"]["accepted"] is True
            and original["acceptance"]["receipt"] == "BR-001/independent.json",
            "reference acceptance drift")
    original.update(status="claimed", claim=transition["prior_claim"])
    original["acceptance"].update(accepted=False, receipt="BR-001/receipt.json")
    for number, key in enumerate(WAVE_TWO, 2):
        row = previous["items"][number]
        require(row["id"] == key and row["status"] == "ready" and row["blocked_by"] == []
                and row["depends_on"] == ["BR-001"] and row["claim"] is None,
                "unreviewed successor " + key)
        row.update(status="blocked", blocked_by=["execution-authorization", "BR-001"])
    require(hashlib.sha256(canonical(previous).encode()).hexdigest() == VERSION_TWO,
            "unexpected change outside the reviewed transition")
    return previous


def verify_reproduction(directory):
    historical = tracked_file(directory / "receipt.json")
    require(digest(historical) == ORIGINAL_DIGEST, "original observation changed")
    original = read_record(historical)
    proof = tracked_file(directory / "independent.json")
    require(0 < proof.stat().st_size <= 65536, "missing independent evidence")
    cases = read_record(proof)
    require(isinstance(cases, list) and len(cases) == len(original) == 3, "wrong case inventory")
    for previous, case in zip(original, cases):
        for field in ("schema", "issue", "case", "requirement", "source", "candidate_sha",
                      "artifact_digest", "fixture_digest", "expected"):
            require(canonical(case[field]) == canonical(previous[field]), "different input " + field)
        require(case["outcome"] == "PASS" and case["gaps"] == [] and
                case["verifier_role"] == "independent-quality-verifier",
                "independent verification incomplete")
        require(canonical(case["observed"]) == canonical(previous["expected"]),
                "unexpected independent observation")
        require(case["environment"]["target"] and case["environment"]["channel"] and
                case["environment"]["python"], "missing environment")
        require(datetime.strptime(case["observed_at_utc"], "%Y-%m-%dT%H:%M:%SZ") >
                datetime.strptime(REVIEW["merged_at"], "%Y-%m-%dT%H:%M:%SZ"),
                "reproduction predates the reviewed merge")
    require(digest(proof) == INDEPENDENT_DIGEST, "independent record drift")


def verify_execution_table(data, text):
    rows = {row["id"]: row for row in data["items"]}
    order = [key for wave in data["engineering_waves"] for key in wave["ids"]]
    actual = [line[2:-2].split(" | ") for line in text.splitlines()
              if re.match(r"^\| [0-9]+ \| ", line)]
    require(len(actual) == len(order), "execution table inventory")
    for key, cells in zip(order, actual):
        row = rows[key]
        link = "[{}]({}) · [spec]({})".format(
            key, row["issue_url"], row["specification"].removeprefix("docs/"))
        expected = [str(row["wave"]), row["release"], row["priority"], link,
                    row["status"], row["workstream"], ", ".join(row["depends_on"]) or "None",
                    ", ".join(row["dependents"]) or "None"]
        require(expected == cells, "execution table drift " + key)
    for case in data["selection_fixtures"]:
        line = "| {} | {} |".format(case["name"], case["expected"] or "Select none")
        require(text.splitlines().count(line) == 1, "fixture table drift")


def verify_index():
    data = read_record("docs/BACKLOG.json")
    verify_reservation(previous_snapshot(data))
    verify_execution_table(data, tracked_file("docs/EXECUTION.md").read_text(encoding="utf-8"))
    verify_reproduction(ROOT / "tests/acceptance/BR-001")
    for case in data["selection_fixtures"]:
        actual = ELIGIBILITY["fixture_decision"](data, case)
        require(actual == case["expected"], "selection fixture " + case["name"])
    forecast = ELIGIBILITY["decide"](
        data["items"], data["active_release"], data["execution_enabled"],
        data["authorized_items"], {"BR-001"}, [], set(WAVE_TWO))
    require(forecast["order"] == WAVE_TWO and forecast["claim_granted"] is False,
            "unexpected static review order")
    return forecast


def verify_contract():
    require(digest(tracked_file("LICENSE")) == LICENSE_SHA256, "license changed")
    for name in ("README.md", "docs/LICENSING.md"):
        require("AGPL-3.0-only" in tracked_file(name).read_text(encoding="utf-8"), "license scope")
    templates = ROOT / ".github/workflow-templates"
    require({f.name for f in templates.iterdir()} == set(TEMPLATES), "template inventory")
    for name, expected in TEMPLATES.items():
        require(digest(templates / name) == expected, "review template change " + name)
    active = ROOT / ".github/workflows"
    reviewed = {
        "planning.yml": "c3b9dab1550fc92b581dad51c8a45276eec658d5327179acffabf10f5eaaed2e",
        "promotion.yml": "59bc78d2ac77cfc82cde12e1b0307f0006af2df3bb29dab13ea423c1776a268b"
    }
    require({p.name for p in active.iterdir()} == set(reviewed), "unexpected workflow")
    for name, expected in reviewed.items():
        require(digest(active / name) == expected, "review workflow change " + name)


def verify_reference_inputs(directory):
    # These suites define the reviewed inventory for this candidate. A blank
    # Python file exits successfully, so check the inputs before launching it.
    suites = {
        "test_reference.py": "3d8ea80de974fab9e42a6c52c9b3e8d181fc91e78d0569cfc12f5c5b736e0c02",
        "test_gate.py": "c7b486f11ca824036a198b58c63800d148e94bc9a1f9b3ff25e916570f6865ec",
        "test_transition.py": "9ccbf6474ca0a961648f132c110ead20fc2a6c28551935b9b9ef0586c67e3b35",
    }
    for name, expected in suites.items():
        require(digest(tracked_file(directory / name)) == expected, "reference test inventory " + name)

    artifact = "sha256:" + digest(tracked_file(directory / "verify.py"))
    fixture = "sha256:" + digest(tracked_file(directory / "reference.lock.json"))
    receipt = tracked_file(directory / "receipt.json")
    require(0 < receipt.stat().st_size <= 65536, "invalid receipt size")
    cases = json.loads(receipt.read_text(encoding="utf-8"))
    require(isinstance(cases, list) and len(cases) == 3, "missing case evidence")
    for suffix, case in zip(("P", "N", "R"), cases):
        require(case["schema"] == 1 and case["issue"] == "BR-001" and
                case["case"] == "BR-001-" + suffix, "wrong evidence identity")
        require(case["candidate_sha"] == "ad936477eba2c63b16a37f60eceb84db94dc85ce"
                and case["source"] == "a1f4b2567db4f911da9f62486a7c2030d35055d2"
                and case["artifact_digest"] == artifact and case["fixture_digest"] == fixture,
                "stale reference evidence")
        require(case["outcome"] == "BLOCKED" and case["gaps"] and case["verifier_role"] is None,
                "reference acceptance requires a separate review")
        require(case["expected"] and case["observed"] == case["expected"] and
                case["observed"]["execution_allowed"] is False, "reference observation mismatch")
    return suites


def verify_reference():
    # Keep these checks on the existing unprivileged, anonymous planning job.
    directory = ROOT / "tests/acceptance/BR-001"
    for filename in verify_reference_inputs(directory):
        script = tracked_file(directory / filename)
        subprocess.run([sys.executable, "-I", "-B", str(script)], cwd=ROOT, check=True, timeout=60)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--explain-next", action="store_true",
                        help="emit a non-authorizing preview assuming available hosts and no active leases")
    options = parser.parse_args()
    verify_contract()
    verify_links()
    forecast = verify_index()
    verify_reference()
    if options.explain_next:
        print(json.dumps({"mode": "preview", "requires_live_reconciliation": True,
                          "claim_granted": False, "order": forecast["order"]}, sort_keys=True))
    else:
        print("Verified 152 issue bindings, 377 edges, 107 R1 records, 18 R1 layers and BR-001 evidence.")
