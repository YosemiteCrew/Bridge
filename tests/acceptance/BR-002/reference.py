"""Build the rights review inventory without installing or extracting reference code."""

from collections import Counter
from io import BytesIO
from pathlib import PurePosixPath
import re
import tarfile
import tomllib

from common import canonical, file_data, inventory, parse, require, scan, sha, token


SOURCE_SET = "ab997dc68893875d578ae545bf648f17ff69f1d6af717b2336ae0ce132a983ad"
LOCK_SHA = "64d41a9232a6d4971689fc3ab068468c6db931250ca69bcf49f2b0ed57ea682e"
NOTICE = re.compile(r"LICENSE(?:[-.].+)?|UNLICENSE|NOTICE|THIRD-PARTY-NOTICES\.txt|.+-(?:NOTICE|TERMS)\.txt")
MANIFEST = {"Cargo.lock", "Cargo.toml", "package.json", "pyproject.toml", "bun.lock"}
REVIEW_ONLY = "excluded-pending-component-review"


def load_archive(path, pin):
    # Compare the complete archive before parsing even one header. Only this pin
    # may be read. Size bounds below are for this one known fixture.
    raw = file_data(path, pin["archive_bytes"], expected_size=pin["archive_bytes"])
    require(sha(raw) == pin["archive_sha256"], "archive-identity")
    records, metadata = {}, {}
    total = 0
    with tarfile.open(fileobj=BytesIO(raw), mode="r|gz") as archive:
        for member in archive:
            if member.isdir():
                continue
            prefix, _, name = member.name.partition("/")
            require(prefix.endswith("-" + pin["commit"]) and member.isfile()
                    and 0 <= member.size <= 11000000, "archive-entry")
            require(name and ".." not in name.split("/") and not name.startswith("/")
                    and name not in records, "archive-path")
            total += member.size
            require(total <= pin["bytes"] and len(records) < pin["files"], "archive-budget")
            with archive.extractfile(member) as handle:
                data = handle.read(member.size + 1)
            require(len(data) == member.size, "archive-truncated")
            records[name] = {"sha256": sha(data), "size": member.size}
            base = name.rsplit("/", 1)[-1]
            if base in MANIFEST or NOTICE.fullmatch(base):
                metadata[name] = data
    hashes = {name: item["sha256"] for name, item in records.items()}
    require(len(records) == pin["files"] and total == pin["bytes"]
            and inventory(hashes) == SOURCE_SET, "archive-manifest")
    return records, metadata


def check_notices(metadata, released, pin):
    notices = {name: data for name, data in metadata.items()
               if NOTICE.fullmatch(name.rsplit("/", 1)[-1])}
    hashes = {name: sha(data) for name, data in notices.items()}
    require(len(hashes) == pin["notice_files"] and len(set(hashes.values())) == pin["notice_digests"]
            and sum(map(len, notices.values())) == pin["notice_bytes"]
            and inventory(hashes) == pin["notice_inventory_sha256"], "notice-inventory")
    require(hashes["LICENSE"] == pin["license_sha256"]
            and len(released) == pin["license_bytes"] and released == notices["LICENSE"],
            "release-notice")
    # This is a hold, even though the conflicting version really is in the
    # current reference. Removing the conflict requires a fresh comparison.
    terms = notices["packages/coding-agent/THIRD-PARTY-NOTICES.txt"]
    require(b"axe-core 4.14.1" in terms and b"axe-core 4.13.0" in terms
            and b"axe-core/tree/v4.13.0" in terms, "notice-source-link")
    require(b"Gemma 3" in notices["packages/natives/THIRD-PARTY-NOTICES.txt"]
            and "crates/natives/data/gemma3-TERMS.txt" in notices, "tokenizer-terms")
    return hashes


def toml(data):
    return tomllib.loads(data.decode("utf-8"))


def rust(metadata, pin):
    root = toml(metadata["Cargo.toml"])
    versions = root["workspace"]["package"]
    members = root["workspace"]["members"]
    patches = root["patch"]["crates-io"]
    require(versions["version"] == pin["version"] and versions["license"] == "MIT",
            "workspace-license")
    locked = toml(metadata["Cargo.lock"])["package"]
    counts = Counter()
    local = set()
    entries = []
    for package in locked:
        name, version = package["name"], package["version"]
        source = package.get("source", "local")
        kind = source.partition("+")[0]
        counts[kind] += 1
        if kind == "local":
            local.add((name, version))
        elif kind == "registry":
            require(token(package["checksum"], r"[0-9a-f]{64}"), "registry-digest")
        elif kind == "git":
            require(token(source.rpartition("#")[2], r"[0-9a-f]{40}"), "git-revision")
        else:
            require(False, "unrecognized-resolution")
        entries.append({"ecosystem": "cargo", "name": name, "version": version,
                        "source_kind": kind, "resolution_sha256": sha(canonical(package)),
                        "decision": REVIEW_ONLY})
    require(dict(counts) == pin["lock_entries"] and len(local) == counts["local"], "cargo-lock")
    components, vendors = {}, {}
    for directory in members:
        path = directory + "/Cargo.toml"
        data = toml(metadata[path])["package"]
        name = data["name"]
        resolved = {key: versions[key] if data[key] == {"workspace": True} else data[key]
                    for key in ("version", "license")}
        require((name, resolved["version"]) in local and name not in components, "crate-version")
        if directory.startswith("crates/vendor/"):
            vendors[name] = {"path": directory}
        else:
            require(resolved == {"version": pin["version"], "license": "MIT"}, "crate-license")
        components[name] = dict(resolved, name=name, manifest=path, decision=REVIEW_ONLY)
    require(patches == vendors and len(vendors) == pin["cargo_vendored"], "crate-patches")
    require(len(components) == len(local) == len(members) == pin["cargo_members"], "cargo-members")
    return list(components.values()), entries


def bun_data(data):
    # The pinned text lock uses trailing commas. Do not edit commas in strings.
    text = data.decode("utf-8")
    pieces = re.split(r'("(?:[^"\\]|\\.)*")', text)
    for i in range(0, len(pieces), 2):
        pieces[i] = re.sub(r",(?=\s*[}\]])", "", pieces[i])
    return parse("".join(pieces).encode("utf-8"))


def javascript(metadata, records, pin):
    lock = bun_data(metadata["bun.lock"])
    workspaces = lock["workspaces"]
    members = {path.rsplit("/", 1)[0] for path in metadata
               if re.fullmatch(r"packages/[^/]+/package\.json", path)}
    require(set(workspaces) == members | {""} and len(members) == pin["js_members"],
            "workspace-inventory")
    rows, entries = [], []
    for directory in sorted(members):
        path = directory + "/package.json"
        item = parse(metadata[path])
        require(item["name"] == workspaces[directory]["name"] and item["license"] == "MIT"
                and item["version"] == workspaces[directory]["version"], "js-version")
        if directory == "packages/coding-agent":
            require(any(item.get(key, {}).get("axe-core") == "4.14.1"
                        for key in ("dependencies", "devDependencies", "optionalDependencies")),
                    "accessibility-manifest")
        rows.append({"name": item["name"], "version": item["version"], "license": item["license"],
                     "manifest": path, "decision": REVIEW_ONLY})
    require(sum(x["version"] == pin["version"] for x in rows) == pin["js_matching_version"],
            "js-version-distribution")
    require(len(lock["packages"]) == pin["bun_lock_entries"]
            and lock["packages"]["axe-core"][0] == "axe-core@4.14.1", "js-lock")
    for key, value in sorted(lock["packages"].items()):
        entries.append({"ecosystem": "bun", "key": key, "locator": value[0],
                        "resolution_sha256": sha(canonical(value)), "decision": REVIEW_ONLY})
    for locator, patch in lock["patchedDependencies"].items():
        require(patch in records and any(row["locator"] == locator for row in entries),
                "js-patches")
    return rows, entries


def auxiliary(metadata):
    result = []
    for path, data in sorted(metadata.items()):
        if path.startswith("sdk/") and path.endswith(("/Cargo.toml", "/pyproject.toml")):
            package = toml(data)["project" if path.endswith("pyproject.toml") else "package"]
            require(package["version"] == "0.1.0" and package["license"] == "MIT", "sdk-version")
        elif path in ("site/package.json", "site/vendor/stencil-ui/package.json"):
            package = parse(data)
            require("license" not in package, "site-license")
        else:
            continue
        result.append({"manifest": path, "name": package["name"], "version": package["version"],
                       "license": package.get("license"), "decision": REVIEW_ONLY})
    require(len(result) == 4, "auxiliary-inventory")
    return result


def release_assets(root, pin):
    source = root / "tests/acceptance/BR-001/reference.lock.json"
    data = file_data(source, 65536)
    require(sha(data) == LOCK_SHA, "reference-lock")
    lock = parse(data)
    assets = lock["assets"]
    require(lock["commit"] == pin["commit"] and len(assets) == pin["release_files"]
            and sum(item["size"] for item in assets) == pin["release_bytes"], "release-inventory")
    require([item["digest"] for item in assets if item["name"] == "LICENSE"]
            == ["sha256:" + pin["license_sha256"]], "release-license-id")
    return [{"origin": pin["commit"], "release_id": lock["release"]["id"],
             "asset_id": item["id"], "name": item["name"], "sha256": item["digest"][7:],
             "size": item["size"], "decision": "comparison-only",
             "notice": "root-only-verified" if item["name"] == "LICENSE" else "unassessed",
             "modifications": "none-imported", "source_offer": "unassessed",
             "bytes_checked_here": item["name"] == "LICENSE"} for item in assets]


def bridge(root, base):
    records = scan(root, checkout=True)
    identities = {name: data["sha256"] for name, data in records.items()}
    require(len(records) == base["files"] and sum(x["size"] for x in records.values()) == base["bytes"]
            and inventory(identities) == base["inventory_sha256"], "base-inventory")
    require(identities["LICENSE"] == base["license_sha256"], "base-license")
    # This comparison applies to this exact clean source tree only.
    rows = []
    for name, data in sorted(records.items()):
        license_text = name == "LICENSE"
        rows.append(dict(data, path=name, origin=base["revision"], modifications="none-at-base",
                         license="verbatim-license-document" if license_text else base["license"],
                         notice="LICENSE", source="in-tree", decision="source-inventory-only"))
    return rows


def flags(path):
    name = PurePosixPath(path)
    if NOTICE.fullmatch(name.name):
        return "notice"
    if path.endswith((".ttf.zst", ".woff2")):
        return "font"
    if path.startswith("crates/natives/data/") and path.endswith(".bin.zst"):
        return "token-table"
    if path.endswith((".model", ".tiktoken")):
        return "token-input"
    if name.suffix == ".patch":
        return "patch"
    if name.suffix == ".wasm":
        return "webassembly"
    if name.suffix in (".png", ".webp", ".svg", ".jpg", ".gif", ".mp3", ".wav", ".mp4"):
        return "media"
    return "other-reference"


def evaluate(root, archive, notice, oracle):
    pin = oracle["reference"]
    ours = bridge(root, oracle["base"])
    release = release_assets(root, pin)
    records, metadata = load_archive(archive, pin)
    notices = check_notices(metadata, file_data(notice, 4096), pin)
    copies = {row["sha256"] for row in ours} & {row["sha256"] for row in records.values()}
    require(not copies and oracle["base"]["bundled_reference_files"] == 0, "unexpected-reuse")
    crates, cargo = rust(metadata, pin)
    packages, bun = javascript(metadata, records, pin)
    extra = auxiliary(metadata)
    candidates = [dict(row, path=name, origin=pin["commit"], kind=flags(name),
                       decision=REVIEW_ONLY) for name, row in sorted(records.items())]
    kinds = Counter(x["kind"] for x in candidates)
    require(kinds["patch"] == pin["patches"] and kinds["token-table"] == 16
            and kinds["font"] == 4 and kinds["webassembly"] == 1, "asset-boundary")
    ledger = {"bridge": ours, "reference": candidates, "members": crates + packages + extra,
              "resolutions": cargo + bun, "release": release}
    summary = {"scope": "frozen-source", "base": oracle["base"]["revision"],
               "source_files": len(ours), "reference_files": len(records), "identical_files": len(copies),
               "notices": len(notices), "release_notice_match": True, "release_records": len(release),
               "cargo_members": len(crates), "cargo_resolutions": len(cargo),
               "js_members": len(packages), "bun_resolutions": len(bun), "auxiliary": len(extra),
               "classifications": dict(kinds), "ledger_sha256": sha(canonical(ledger)),
               "holds": ["conflicting-source-link", "tokenizer-terms", "third-party-review",
                         "no-product-bundle", "no-approved-binary-channel"]}
    return summary, ledger
