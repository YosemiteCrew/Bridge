"""BR-002 rights evidence. Compare local inputs without granting distribution."""

import argparse
import json
from pathlib import Path
import sys
import tarfile

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bundle
import common
import reference


class Usage(Exception):
    pass


class Parser(argparse.ArgumentParser):
    def error(self, message):
        raise Usage()


def arguments(argv):
    parser = Parser(description=__doc__, allow_abbrev=False, prog="verify.py")
    commands = parser.add_subparsers(required=True, dest="command")
    source = commands.add_parser("baseline", allow_abbrev=False, help="inspect the frozen source boundary")
    source.add_argument("--base", required=True, type=Path, help="clean, separate source snapshot")
    source.add_argument("--archive", required=True, type=Path, help="pinned source tar.gz")
    source.add_argument("--notice", required=True, type=Path, help="standalone release license")
    source.add_argument("--rows", action="store_true", help="include detailed local inventory in the JSON")
    packet = commands.add_parser("packet", allow_abbrev=False, help="compare a captured rights packet")
    packet.add_argument("--input", required=True, type=Path, help="unpacked evidence directory")
    packet.add_argument("--ledger-sha256", required=True, help="digest supplied by a separate reviewer")
    words = sys.argv[1:] if argv is None else argv
    options = [arg.partition("=")[0] for arg in words if arg.startswith("--")]
    if len(options) != len(set(options)):
        raise Usage()
    return parser.parse_args(words)


def report(result, **data):
    # The decision concerns evidence consistency only, never a release approval.
    print(json.dumps(dict(result=result, distribution_allowed=False, **data),
                     sort_keys=True, ensure_ascii=True, separators=(",", ":")))


def main(argv=None):
    try:
        args = arguments(argv)
        oracle = common.frozen()
        if args.command == "baseline":
            result, ledger = reference.evaluate(args.base, args.archive, args.notice, oracle)
            if args.rows:
                result["rows"] = ledger
        else:
            result = bundle.evaluate(args.input, args.ledger_sha256, oracle)
        report("MATCH", **result)
        return 0
    except Usage:
        report("HOLD", reason="usage")
        return 2
    except common.Hold as hold:
        report("HOLD", reason=str(hold))
    except (OSError, ValueError, TypeError, KeyError, IndexError, RecursionError, OverflowError,
            EOFError, tarfile.TarError):
        report("HOLD", reason="unavailable-or-invalid-input")
    return 1


if __name__ == "__main__":
    sys.exit(main())
