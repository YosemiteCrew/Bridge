"""Shared, offline-only input checks for BR-002. No raw input values in errors."""

import hashlib
import json
import os
from pathlib import Path
import re
import stat
import unicodedata


class Hold(Exception):
    """A stable reason code, safe to include in a report."""


def require(condition, code):
    if not condition:
        raise Hold(code)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def canonical(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"),
                      allow_nan=False).encode("utf-8")


def unique_fields(pairs):
    record = dict(pairs)
    require(len(record) == len(pairs), "duplicate-field")
    return record


def reject_constant(_):
    raise Hold("nonfinite-value")


def parse(data):
    return json.loads(data.decode("utf-8"), object_pairs_hook=unique_fields,
                      parse_constant=reject_constant)


def fields(value, keys):
    require(type(value) is dict and set(value) == set(keys.split()), "schema")


def token(value, pattern):
    return type(value) is str and re.fullmatch(pattern, value, re.ASCII) is not None


def digest(value):
    return token(value, r"[0-9a-f]{64}")


def revision(value):
    return token(value, r"[0-9a-f]{40}") and value != "0" * 40


def path_key(name):
    """Require an unambiguous portable relative filename, including on Windows."""
    require(type(name) is str and 0 < len(name) <= 1024, "path")
    require(unicodedata.normalize("NFC", name) == name, "path-normalization")
    require(all(ord(c) >= 32 and c not in '\\:*?"<>|\x7f' for c in name), "path")
    for part in name.split("/"):
        require(part not in ("", ".", "..") and part.rstrip(" .") == part, "path")
        require(part.casefold() != ".git", "metadata")
        device = part.split(".")[0].strip().casefold()
        require(not re.fullmatch(r"con|prn|aux|nul|com[0-9]|lpt[0-9]", device), "device")
    return name.casefold()


def file_data(path, limit, *, expected_size=None):
    """Read bounded regular files. Reject links and changes during capture."""
    info = path.lstat()
    require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1, "file-type")
    require(0 < info.st_size <= limit, "file-size")
    if expected_size is not None:
        require(info.st_size == expected_size, "file-size")
    with path.open("rb") as stream:
        require(os.path.samestat(info, os.fstat(stream.fileno())), "input-drift")
        data = stream.read(limit + 1)
        end = os.fstat(stream.fileno())
    require(len(data) == info.st_size == end.st_size and info.st_mtime_ns == end.st_mtime_ns
            and info.st_ctime_ns == end.st_ctime_ns, "input-drift")
    return data


def inventory(rows):
    """Canonical UTF-8 lines of relative path, tab, lowercase SHA-256 and LF."""
    return sha(b"".join(path.encode() + b"\t" + rows[path].encode("ascii") + b"\n"
                        for path in sorted(rows)))


def ordinary_directory(path):
    require(stat.S_ISDIR(path.lstat().st_mode), "directory-type")


def scan(root, *, checkout=False):
    """Read literal files only. Never expand, evaluate, import or run the inputs."""
    ordinary_directory(root)
    seen, records = set(), {}
    pending = [root]
    total = 0
    while pending:
        directory = pending.pop()
        for path in sorted(directory.iterdir()):
            name = path.relative_to(root).as_posix()
            if checkout and name == ".git":
                continue
            key = path_key(name)
            require(key not in seen, "path-collision")
            seen.add(key)
            require(len(seen) <= 10000 and len(path.relative_to(root).parts) <= 64, "file-count")
            meta = path.lstat()
            if stat.S_ISDIR(meta.st_mode):
                pending.append(path)
                continue
            require(stat.S_ISREG(meta.st_mode), "file-type")
            if checkout:
                require(meta.st_mode & 0o111 == 0, "executable-base")
            total += meta.st_size
            require(total <= 128 * 1024 * 1024, "byte-budget")
            data = file_data(path, 32 * 1024 * 1024)
            records[name] = {"sha256": sha(data), "size": len(data)}
    require(records, "empty-inventory")
    return records


def frozen():
    data = file_data(Path(__file__).with_name("oracle.json"), 16384)
    require(sha(data) == "a679b9642f7140eb1f06b77ea4a432099f33fa9be25cfc2e1237a10629231787",
            "oracle-drift")
    return parse(data)
