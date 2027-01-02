"""Create or compare a reviewer-local BR-003 inventory. No reference code runs."""

import argparse
from collections import Counter
import json
from pathlib import Path
import re
import sys
import tarfile

sys.path.insert(0, str(Path(__file__).resolve().parent))
import contracts
import inventory as inv
import registrations


# Secondary regression guard over the materialized rows. The independent set
# oracles, source comparisons and candidate verification remain separate.
ROW_DIGEST = "ccb6ce2ea21f085814de84d333d5e530d40dcf9f8e272612bee28964597eeb5e"


class Usage(Exception):
    pass


class Parser(argparse.ArgumentParser):
    def error(self, message):
        raise Usage()


def arguments(words):
    parser = Parser(prog="verify.py", description=__doc__, allow_abbrev=False)
    parser.add_argument("--archive", type=Path, required=True)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--rows", action="store_true", help="write the complete local record set to stdout")
    modes.add_argument("--compare", type=Path, help="check another local inventory, ignoring only row order")
    keys = [word.partition("=")[0] for word in words if word.startswith("--")]
    if len(set(keys)) != len(keys):
        raise Usage()
    return parser.parse_args(words)


def collect(archive):
    oracle = inv.expectations()
    index = inv.read_archive(archive, oracle)
    registrations.cli(index)
    registrations.tools(index)
    registrations.slash(index)
    registrations.settings(index)
    expansion = inv.manifest_rows(index)
    contracts.protocols(index)
    contracts.catalog(index)
    contracts.actions(index)
    counts = index.check(oracle)
    rows = sorted(index.rows, key=lambda row: row["id"])
    fingerprint = inv.digest(inv.canonical(rows))
    inv.need(fingerprint == ROW_DIGEST, "changed-observations")
    return {"schema": 1, "commit": oracle["commit"], "archive_sha256": oracle["archive_sha256"],
            "rows_sha256": fingerprint, "counts": counts, "observations": len(rows),
            "known_differences": oracle["exceptions"], "exports": expansion,
            "runtime_verified": False, "distribution_allowed": False, "rows": rows}


def compare(reference, other):
    inv.need(type(other) is dict and type(other.get("rows")) is list, "capture-schema")
    actual = {}
    for row in other["rows"]:
        inv.need(type(row) is dict and type(row.get("id")) is str
                 and re.fullmatch("[0-9a-f]{64}", row["id"]), "capture-row")
        inv.need(row["id"] not in actual, "duplicate-row")
        actual[row["id"]] = row
    gaps = Counter()
    for row in reference["rows"]:
        observed = actual.pop(row["id"], None)
        if observed is None:
            gaps["missing-" + row["family"]] += 1
        elif inv.canonical(row) != inv.canonical(observed):
            gaps["altered-" + row["family"]] += 1
    if actual:
        gaps["unknown-row"] = len(actual)
    left = {k: v for k, v in reference.items() if k != "rows"}
    right = {k: v for k, v in other.items() if k != "rows"}
    if inv.canonical(left) != inv.canonical(right):
        gaps["capture-header"] += 1
    return dict(gaps)


def capture(path):
    limit = 32 * 1024 * 1024
    inv.need(not path.is_symlink() and path.is_file() and 0 < path.stat().st_size <= limit,
             "capture-size")
    with path.open("rb") as stream:
        data = stream.read(limit + 1)
    inv.need(len(data) <= limit, "capture-size")
    return inv.parse(data)


def output(record):
    sys.stdout.buffer.write(inv.canonical(record) + b"\n")


def hold(reason, **values):
    output({"result": "GAP", "reason": reason, "runtime_verified": False,
            "distribution_allowed": False, **values})


def main(argv=None):
    try:
        args = arguments(sys.argv[1:] if argv is None else argv)
        catalog = collect(args.archive)
        if args.rows:
            output(catalog)
            return 0
        if args.compare:
            gaps = compare(catalog, capture(args.compare))
            if gaps:
                hold("capture-differences", gaps=gaps)
                return 1
        del catalog["rows"]
        output(dict(catalog, result="STATIC_MATCH", compared=bool(args.compare)))
        return 0
    except Usage:
        hold("usage")
        return 2
    except inv.Gap as error:
        hold(str(error))
    except (ValueError, TypeError, OSError, OverflowError, IndexError, KeyError,
            EOFError, RecursionError, AttributeError, tarfile.TarError):
        hold("unavailable-or-invalid-input")
    return 1


if __name__ == "__main__":
    sys.exit(main())
