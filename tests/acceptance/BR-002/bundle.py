"""Compare an independently pinned policy, recipient capture and clean packet.

This is an offline consistency check. Its result never grants redistribution.
A product release additionally needs a trusted reviewer, build proof, the
channel decision, actual recipient access and the release-specific source gate.
"""

from pathlib import PurePosixPath
from urllib.parse import urlsplit

from common import (digest, fields, file_data, inventory, ordinary_directory,
                    parse, path_key, require, revision, scan, sha, token)


# Identifiers actually exercised by the frozen source review. Other terms
# need their own reviewed handling. Never treat an unknown branch as MIT.
TERMS = frozenset({"MIT", "Apache-2.0", "Unlicense", "AGPL-3.0-only"})
META = "schema revision channel target artifact_sha256"
COMPONENT = "name version origin revision kind license changes files notices"
SOURCE = "revision url source_sha256 notice_sha256 materials"
KINDS = {"original", "reference", "dependency", "font", "tokenizer", "codec",
         "grammar", "model", "media", "patch", "tool", "generated"}
BODY = {"files", "notices", "source"}
CAPTURES = {"ledger.json", "bom.json", "offer.json"}


def identity(record):
    require(type(record["schema"]) is int and record["schema"] == 1, "schema")
    require(revision(record["revision"]) and digest(record["artifact_sha256"]), "identity")
    for key in ("channel", "target"):
        require(token(record[key], r"[a-z0-9][a-z0-9_.-]{0,95}"), "identity")
    return {key: record[key] for key in META.split()}


def file_index(values):
    require(type(values) is dict and 0 < len(values) <= 10000, "file-map")
    folded = set()
    for name, fingerprint in values.items():
        key = path_key(name)
        require(key not in folded and digest(fingerprint), "file-map")
        folded.add(key)
    return values


def measured(directory):
    return {path: data["sha256"] for path, data in scan(directory).items()}


def source_link(url, commit):
    require(type(url) is str and url.isascii() and len(url) <= 1024
            and all(32 < ord(c) < 127 for c in url), "source-url")
    parts = urlsplit(url)
    require(parts.scheme == "https" and parts.netloc == parts.hostname
            and token(parts.hostname, r"[a-z0-9]+(?:[.-][a-z0-9]+)+")
            and not parts.query and not parts.fragment
            and parts.geturl() == url and parts.path.startswith("/"), "source-url")
    segments = parts.path[1:].split("/")
    require(all(token(segment, r"[A-Za-z0-9_-][A-Za-z0-9_.-]*") for segment in segments)
            and segments.count(commit) == 1, "source-revision")
    require([segment for segment in segments if revision(segment)] == [commit], "source-revision")


def check_source(ledger, observed, contents):
    # Model the specific reviewed arrangement, never a blanket inference from
    # the mere presence of a URL. A retrievable URL is insufficient on its own.
    fields(observed, META + " source")
    require(identity(observed) == identity(ledger), "offer-target")
    proof = observed["source"]
    fields(proof, SOURCE)
    require(proof == ledger["source"] and proof["revision"] == ledger["revision"], "offer-drift")
    source_link(proof["url"], ledger["revision"])
    require(proof["source_sha256"] == inventory(contents["source"])
            and proof["notice_sha256"] == inventory(contents["notices"]), "source-bytes")
    materials = proof["materials"]
    fields(materials, "build install interfaces")
    for names in materials.values():
        require(type(names) is list and names and all(type(name) is str for name in names)
                and len(set(names)) == len(names), "source-materials")
        require(all(name in contents["source"] for name in names), "source-materials")
    # No attempt is made to infer completeness from filenames. The pinned
    # source digest and independent reviewer own the full build recipe.
    for name in contents["source"]:
        parts = set(PurePosixPath(name.casefold()).parts)
        require(not parts.intersection({".env", ".ssh", ".aws", "credentials", "environment.dump",
                                        "customer-data", "user-data", "secrets"}),
                "excluded-source-material")


def required_notice(component, oracle):
    fingerprints = set(component["notices"].values())
    kind = component["kind"]
    if kind == "original":
        require(component["license"] == oracle["base"]["license"]
                and oracle["base"]["license_sha256"] in fingerprints, "original-rights")
    ref = oracle["reference"]
    if (kind == "reference" or component["origin"].casefold() == "pinned-reference"
            or component["revision"] == ref["commit"]):
        require(kind == "reference" and component["origin"] == "pinned-reference"
                and component["version"] == ref["version"] and component["revision"] == ref["commit"]
                and component["license"] == "MIT" and ref["license_sha256"] in fingerprints,
                "reference-rights")
        # The current reviewed import set is empty. The root MIT notice alone
        # cannot clear a vendored patch, a native asset or a partial copy.
        require(False, "reference-import-not-cleared")
    # A release must not resolve an open reference conflict by copying it into
    # an otherwise well-formed packet. New evidence needs a reviewed rule.
    if component["name"].casefold().split("/")[-1] == "axe-core":
        require(False, "conflicting-covered-source")


def contributions(rows, oracle, *, policy):
    require(type(rows) is list and 0 < len(rows) <= 4096, "component-list")
    components, files, notices = {}, {}, {}
    for row in rows:
        fields(row, COMPONENT + (" decision review_sha256" if policy else ""))
        if policy:
            require(row["decision"] == "reviewed" and digest(row["review_sha256"])
                    and row["review_sha256"] != "0" * 64, "component-hold")
        require(token(row["origin"], r"[A-Za-z0-9][A-Za-z0-9-]{0,159}"), "component-origin")
        for key in ("name", "version"):
            require(token(row[key], r"[A-Za-z0-9@][A-Za-z0-9@_./+-]{0,159}"), "component-id")
        require(row["kind"] in KINDS and revision(row["revision"]), "component-id")
        require(token(row["license"], r"[A-Za-z0-9][A-Za-z0-9.+-]*(?: (?:OR|AND) [A-Za-z0-9.+-]+)*")
                and all(term in TERMS for term in row["license"].split(" ")[::2]),
                "component-license")
        require(row["changes"] == "unmodified"
                or (digest(row["changes"]) and row["changes"] != "0" * 64), "changes")
        key = (row["name"].casefold(), row["version"], row["origin"].casefold())
        require(key not in components, "duplicate-component")
        components[key] = {field: row[field] for field in COMPONENT.split()}
        for path, value in file_index(row["files"]).items():
            require(path not in files, "unexplained-ownership")
            files[path] = value
        for path, value in file_index(row["notices"]).items():
            require(notices.setdefault(path, value) == value, "conflicting-notice")
        required_notice(row, oracle)
    return components, files, notices


def evaluate(root, expected_digest, oracle):
    ordinary_directory(root)
    require({item.name for item in root.iterdir()} == BODY | CAPTURES, "packet-members")
    raw = file_data(root / "ledger.json", 4 * 1024 * 1024)
    require(digest(expected_digest) and sha(raw) == expected_digest, "unreviewed-ledger")
    ledger = parse(raw)
    fields(ledger, META + " components source")
    clean = parse(file_data(root / "bom.json", 4 * 1024 * 1024))
    fields(clean, META + " components")
    require(identity(ledger) == identity(clean), "candidate-drift")
    approved, expected_files, expected_notices = contributions(ledger["components"], oracle, policy=True)
    actual, file_map, notice_map = contributions(clean["components"], oracle, policy=False)
    require(approved == actual, "component-drift")
    require(all(row["revision"] == ledger["revision"] for row in actual.values()
                if row["kind"] == "original"), "original-revision")
    contents = {name: measured(root / name) for name in sorted(BODY)}
    require(contents["files"] == file_map == expected_files, "file-coverage")
    require(contents["notices"] == notice_map == expected_notices, "notice-coverage")
    # The artifact for this offline format is the unpacked payload map.
    # A packaged archive needs separate digest and installation evidence.
    require(inventory(file_map) == ledger["artifact_sha256"], "artifact-drift")
    offer = parse(file_data(root / "offer.json", 65536))
    check_source(ledger, offer, contents)
    return {"scope": "offline-packet", "components": len(approved), "files": len(file_map),
            "notices": len(notice_map), "source_files": len(contents["source"]),
            "ledger_sha256": expected_digest, "artifact_sha256": ledger["artifact_sha256"],
            "revision": ledger["revision"], "holds": ["external-review", "channel-verification"]}
