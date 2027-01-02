"""Read-only eligibility checks for a reviewed backlog. Never create a lease or run a task."""

from functools import lru_cache
from pathlib import Path
import re
import unicodedata

ROOT = Path(__file__).resolve().parents[1]
PRIORITY = ("P0", "P1", "P2", "P3")


def exact_ids(values, rows):
    if type(values) not in (tuple, list, set, frozenset):
        return frozenset()
    if any(type(v) is not str or not re.fullmatch(r"BR-[0-9]{3}", v) or v not in rows for v in values):
        return frozenset()
    return frozenset(values) if len(values) == len(set(values)) else frozenset()


def valid_group(value):
    return type(value) is str and re.fullmatch(r"[a-z0-9_-]+(?:/[a-z0-9_-]+)*", value) is not None


def path_key(value):
    """Resolve aliases inside this checkout and reject ambiguous portable paths."""
    if not isinstance(value, str) or not value or "\\" in value or ":" in value:
        raise ValueError("invalid repository path")
    parts = value.removesuffix("/").split("/")
    if any(part in ("", ".", "..") or part.rstrip(" .") != part
           or any(ord(c) < 32 for c in part) for part in parts):
        raise ValueError("ambiguous repository path")
    path = ROOT.joinpath(*parts).resolve()
    if not path.is_relative_to(ROOT) or path == ROOT:
        raise ValueError("outside repository")
    return tuple(unicodedata.normalize("NFC", part).casefold()
                 for part in path.relative_to(ROOT).parts)


def conflicts(candidate, reservations):
    # Expired and unknown owners remain fenced. No clock or age can grant ownership.
    try:
        group = candidate["concurrency_group"]
        if not isinstance(candidate.get("write_scope"), list):
            return True
        own = [path_key(value) for value in candidate["write_scope"]]
        if not own or not valid_group(group):
            return True
        for held in reservations:
            if not isinstance(held, dict):
                return True
            if not valid_group(held.get("group")):
                return True
            if held["group"] == group:
                return True
            if not isinstance(held.get("paths"), list) or not held["paths"]:
                return True
            for path in held["paths"]:
                other = path_key(path)
                for key in own:
                    length = min(len(other), len(key))
                    if key[:length] == other[:length]:
                        return True
    except (KeyError, TypeError, ValueError, OSError, RuntimeError):
        return True
    return False


def decide(items, release, enabled, authorized, verified, reservations, available):
    """Return an ordered preview. Missing checks are never assumed to have succeeded."""
    rows = {row["id"]: row for row in items}
    if len(rows) != len(items):
        raise ValueError("duplicate work item")
    authorized = exact_ids(authorized, rows)
    verified = exact_ids(verified, rows)
    available = exact_ids(available, rows)
    # Reserve both the declared footprint and any conflicting observed footprint.
    held = list(reservations) if isinstance(reservations, (list, tuple)) else [None]
    for item in items:
        if item["claim"] is not None or item["status"] == "claimed":
            held.append({"group": item["concurrency_group"], "paths": item["write_scope"]})
            claim = item["claim"]
            if isinstance(claim, dict) and ("write_scope" in claim or "concurrency_group" in claim):
                held.append({"group": claim.get("concurrency_group"), "paths": claim.get("write_scope")})
    decisions = {}
    eligible = []

    checking = set()

    @lru_cache(maxsize=None)
    def complete(key):
        if key in checking or key not in rows or not verified or key not in verified:
            return False
        row = rows[key]
        if (row["status"] != "done" or row["claim"] is not None or row["blocked_by"] != []
                or row["acceptance"].get("accepted") is not True
                or row["acceptance"].get("reviewer_required") is not True):
            return False
        checking.add(key)
        try:
            return all(complete(dep) for dep in row["depends_on"])
        finally:
            checking.remove(key)

    for key, row in rows.items():
        if key in ("BR-000", "BR-151"):
            decisions[key] = "non-engineering"
        elif enabled is not True or not release or release != row["release"]:
            decisions[key] = "release"
        elif not authorized or key not in authorized:
            decisions[key] = "outside-scope"
        elif (row["status"] != "ready" or row["claim"] is not None or row["blocked_by"] != []
              or row["acceptance"].get("accepted") is not False
              or row["acceptance"].get("reviewer_required") is not True):
            decisions[key] = "state"
        elif not all(complete(dep) for dep in row["depends_on"]):
            decisions[key] = "predecessor"
        elif not available or key not in available:
            decisions[key] = "unavailable"
        elif conflicts(row, held):
            decisions[key] = "reservation"
        else:
            decisions[key] = "candidate"
            eligible.append((PRIORITY.index(row["priority"]), row["wave"], int(key[3:]), key))
    ordered = [entry[-1] for entry in sorted(eligible)]
    return {"next": ordered[0] if ordered else None, "order": ordered,
            "decisions": decisions, "claim_granted": False}


def fixture_decision(snapshot, case):
    """Synthetic fixtures explicitly assume all unmentioned predecessors have passed."""
    catalog = {row["id"]: row for row in snapshot["items"]}
    candidates = case["mock_candidates"]
    rows, held, available = [], [], set()
    for key, override in candidates.items():
        template = catalog[key]
        rows.append(dict(template, status=override["status"], blocked_by=[], claim=None,
                         depends_on=override.get("unaccepted", []),
                         acceptance={"accepted": False, "reviewer_required": True}))
        if override.get("available", True) is True:
            available.add(key)
        if "conflicting_path" in override:
            held.append({"group": "fixture/other", "paths": [override["conflicting_path"]]})
        if "conflicting_group" in override:
            held.append({"group": override["conflicting_group"], "paths": ["synthetic/other"]})
        if "overlap_claim" in override:
            held.append({"group": template["concurrency_group"], "paths": template["write_scope"],
                         "state": override["overlap_claim"]})
    return decide(rows, case["active_release"], True, set(candidates), set(), held, available)["next"]
