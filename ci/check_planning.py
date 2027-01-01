"""Offline checks for the approved planning snapshot. No network or product execution."""

import hashlib
import json
import re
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


def verify_index():
    data = json.loads(tracked_file("docs/BACKLOG.json").read_text(encoding="utf-8"))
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
    # These two suites define the reviewed inventory for this candidate. A blank
    # Python file exits successfully, so check the inputs before launching it.
    suites = {
        "test_reference.py": "3d8ea80de974fab9e42a6c52c9b3e8d181fc91e78d0569cfc12f5c5b736e0c02",
        "test_gate.py": "5e7d9350ef7a2ec316e0150f0bd4f8982b531e226705d7df43ef7bb79e436171",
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
    verify_contract()
    verify_links()
    verify_index()
    verify_reference()
    print("Planning snapshot verified: 152 issue bindings, 377 edges, 107 R1 records, 18 R1 layers.")
