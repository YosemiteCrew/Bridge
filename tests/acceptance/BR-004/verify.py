"""Verify the pinned suite boundary from inert bytes. No upstream tools run."""

import argparse
from bisect import bisect_right
from collections import Counter, defaultdict
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import re
import sys
import tarfile

sys.path.insert(0, str(Path(__file__).resolve().parent))
from routing import Gap, collect, need


ORACLE = "9944b74d80a67a23b8059fd8502a9dd4e498cba424fba0f3e0653024cd30810f"
ROWS = "a2e0aa4953880578d9cc543ebd9e94fd7266d09323321c15989d003b45825321"


def digest(blob):
    return sha256(blob).hexdigest()


def encode(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, allow_nan=False,
                      separators=(",", ":")).encode()


def unique(pairs):
    fields = dict(pairs)
    need(len(fields) == len(pairs), "duplicate-key")
    return fields


def read(path, maximum):
    need(path.is_file() and not path.is_symlink() and 0 < path.stat().st_size <= maximum, "input-size")
    with path.open("rb") as stream:
        data = stream.read(maximum + 1)
    need(0 < len(data) <= maximum, "input-size")
    return data


def sources(path, oracle):
    data = read(path, 105743869)
    need(digest(data) == oracle["archive_sha256"], "archive-digest")
    files = {}
    with tarfile.open(fileobj=BytesIO(data), mode="r|gz") as tar:
        for entry in tar:
            if entry.isdir():
                continue
            root, _, key = entry.name.partition("/")
            need(root.endswith("-" + oracle["commit"]) and entry.isfile()
                 and key not in files and key and ".." not in key.split("/"), "member")
            with tar.extractfile(entry) as stream:
                files[key] = stream.read()
    need(len(files) == oracle["source_files"], "incomplete-source")
    return files


# Byte-column locators are lexical evidence only. Macros, generated rows, comments,
# nested group predicates and helper indirection still require review.
JS = {
    "case": rb"(?<![\w$.])(?:it|test)(?:\.(?:each|concurrent|serial|skipIf|runIf|if|only|skip|todo))*\s*\(",
    "group": rb"(?<![\w$.])describe(?:\.(?:each|only|skipIf|runIf|if|skip))*\s*\(",
    "predicate": rb"\b(?:test|it|describe)\.(?:skipIf|runIf|skip|if|only|todo)\b",
    "parameterized": rb"\b(?:it|test|describe)\.each\b",
    "gateway-wrapper": rb"\bdescribeCachingE2E\(",
    "profile-wrapper": rb"\btestProfileReads\(",
    "fixture-hint": rb"\b(?:fixture\w*|toMatchInlineSnapshot|toMatchSnapshot|readFileSync)\b",
    "platform": rb"\b(?:process\.platform|process\.arch|Bun\.platform|darwin|win32|linux)\b",
    "environment": rb"\b(?:process|Bun)\.env\b",
}
RUST = {
    "attribute": rb"#\[(?:tokio::)?test\b",
    "module": rb"#\[cfg\(test\)\]",
    "ignore": rb"#\[(?:ignore\b|cfg_attr\([^\n]*ignore)",
    "configuration": rb"#\[cfg(?:_attr)?\(",
    "platform": rb"\b(?:unix|windows|target_os|target_env|target_arch|target_family)\b",
    "feature": rb'\bfeature\s*=\s*"',
    "fixture-hint": rb"\b(?:include_bytes!|include_str!|fixtures?|testdata)\b",
    "doc-fence": rb"(?m)^\s*//[/!]\s*\x60{3}",
}
GO = {
    "case": rb"(?m)^func Test\w*\(",
    "predicate": rb"\.(?:Skip|Skipf|SkipNow)\(",
    "platform": rb"//go:build|runtime\.GOOS|runtime\.GOARCH",
    "environment": rb"\b(?:os\.(?:Lookupenv|Getenv)|testing\.Short)\(",
}
PYTHON = {
    "case": rb"(?m)^[ \t]*(?:async )?def test_\w+\(",
    "predicate": rb"\b(?:skipIf|skipUnless|skipTest|skip|skipif|xfail)\b",
    "platform": rb"\b(?:sys\.platform|os\.name|platform\.system|win32|posix)\b",
    "environment": rb"\bos\.(?:getenv|environ)\b",
}


def observations(path, data):
    patterns = {".rs": RUST, ".go": GO, ".py": PYTHON, ".js": JS, ".ts": JS,
                ".tsx": JS, ".jsx": JS}.get(Path(path).suffix, {})
    starts = [0, *(m.end() for m in re.finditer(b"\n", data))]
    evidence = {}
    for kind, pattern in patterns.items():
        positions = []
        for m in re.finditer(pattern, data):
            line = bisect_right(starts, m.start())
            positions.append([line, 1 + m.start() - starts[line - 1]])
        if positions:
            evidence[kind] = positions
    return evidence


def detail(path, groups, blob, route):
    role, lane = route or ("unresolved-helper", "none")
    marks = observations(path, blob)
    if groups & {"fixtures", "secondary", "corpus", "benchmark"}:
        plan = "invent-new-input"
        if not route:
            role = "data-or-fixture-code"
    elif groups & {"sdk", "sdk_inline"}:
        plan = "local-wire-peer"
        if path.endswith("_test.go") and "case" not in marks:
            role = "sdk-helper"
    elif path.endswith("/infer.test.ts") and blob.startswith(b"import type"):
        role, plan = "type-only", "compile-assertion"
    elif "rust_integration" in groups:
        plan = "isolated-process"
    elif "rust" in groups:
        plan = "rust-unit-contract"
    elif "js" in groups:
        plan = {"ui": "scripted-terminal", "singleton": "fresh-profile",
                "runtime": "state-replay", "native": "local-process"}.get(lane, "offline-behavior")
    else:
        plan = "resolve-consumer"
    if "gateway-wrapper" in marks:
        plan = "synthetic-peer"
    return {"path": path, "sha256": digest(blob), "groups": sorted(groups),
            "reason": role, "route": lane, "locators": marks, "replacement": plan,
            "state": "open", "fixture_use": "hold", "executed": False}


def inventory(path):
    data = read(Path(__file__).with_name("oracle.json"), 16384)
    need(digest(data) == ORACLE, "oracle-digest")
    oracle = json.loads(data, object_pairs_hook=unique)
    files = sources(path, oracle)
    groups, routes = collect(files)
    need(set(groups) == set(oracle["groups"]), "group-membership")
    by_path = defaultdict(set)
    for name, paths in groups.items():
        fingerprint = digest("".join(x + "\n" for x in sorted(paths)).encode())
        need([len(paths), fingerprint] == oracle["groups"][name], "set-" + name)
        for key in paths:
            by_path[key].add(name)
    need(set(routes) <= set(by_path), "unknown-route")
    rows = [detail(p, by_path[p], files[p], routes.get(p)) for p in sorted(by_path)]
    checks = Counter(row["reason"] for row in rows)
    counts = Counter()
    for row in rows:
        counts.update({k: len(v) for k, v in row["locators"].items()})
    row_digest = digest(encode(rows))
    need(row_digest == ROWS, "row-digest")
    return {"schema": 1, "commit": oracle["commit"], "archive_sha256": oracle["archive_sha256"],
            "rows_sha256": row_digest, "observations": len(rows), "counts": {k: len(s) for k, s in groups.items()},
            "locators": counts, "reasons": checks, "runtime_verified": False, "distribution_allowed": False,
            "executed": 0, "rows": rows}


def compare(expected, supplied):
    need(type(supplied) is dict and type(supplied.get("rows")) is list, "capture-type")
    actual = {}
    for row in supplied["rows"]:
        need(type(row) is dict and type(row.get("path")) is str, "row-type")
        need(row["path"] not in actual, "duplicate-path")
        actual[row["path"]] = row
    gaps = Counter()
    for row in expected["rows"]:
        candidate = actual.pop(row["path"], None)
        if candidate is None:
            gaps["missing-path"] += 1
        elif encode(row) != encode(candidate):
            gaps["changed-record"] += 1
    if actual:
        gaps["extra-path"] = len(actual)
    if encode({k: v for k, v in supplied.items() if k != "rows"}) != encode(
            {k: v for k, v in expected.items() if k != "rows"}):
        gaps["capture-metadata"] += 1
    return gaps


class Usage(Exception):
    pass


class Parser(argparse.ArgumentParser):
    def error(self, message):
        raise Usage()


def main():
    parser = Parser(prog="verify.py", description=__doc__, allow_abbrev=False)
    parser.add_argument("--archive", type=Path, required=True)
    option = parser.add_mutually_exclusive_group()
    option.add_argument("--rows", action="store_true")
    option.add_argument("--compare", type=Path)
    try:
        keys = [v.partition("=")[0] for v in sys.argv[1:] if v.startswith("--")]
        if len(keys) != len(set(keys)):
            raise Usage()
        args = parser.parse_args()
        report = inventory(args.archive)
        if args.compare:
            supplied = json.loads(read(args.compare, 16777216), object_pairs_hook=unique)
            gaps = compare(report, supplied)
            if gaps:
                return 1, failure("capture-differences", gaps=gaps)
        if not args.rows:
            report.pop("rows")
            report.update(result="STATIC_MATCH", compared=bool(args.compare))
        return 0, report
    except Usage:
        return 2, failure("usage")
    except Gap as error:
        return 1, failure(str(error))
    except (ValueError, TypeError, OSError, RecursionError, IndexError, KeyError, AttributeError,
            EOFError, OverflowError, tarfile.TarError):
        return 1, failure("unavailable-or-invalid-input")


def failure(reason, **fields):
    return dict(result="GAP", reason=reason, runtime_verified=False, distribution_allowed=False, **fields)


if __name__ == "__main__":
    status, record = main()
    sys.stdout.buffer.write(encode(record) + b"\n")
    sys.exit(status)
