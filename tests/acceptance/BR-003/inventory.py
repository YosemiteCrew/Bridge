"""Pinned static surfaces. Read text and structured metadata without running the source."""

from bisect import bisect_right
from collections import Counter, defaultdict
from hashlib import sha256
from io import BytesIO
import json
from pathlib import Path
import re
import tarfile


AGENT = "packages/coding-agent/src/"
ORACLE = "73469e14f4e7c9495f6efe89600ea1b0d92a1ac198ca9e225a963eb9b6dc5565"


class Gap(Exception):
    pass


def need(ok, reason):
    if not ok:
        raise Gap(reason)


def unique(pairs):
    value = dict(pairs)
    need(len(value) == len(pairs), "duplicate-field")
    return value


def parse(raw):
    return json.loads(raw, object_pairs_hook=unique)


def canonical(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False,
                      separators=(",", ":"), allow_nan=False).encode()


def digest(data):
    return sha256(data).hexdigest()


def set_digest(values):
    return digest("".join(x + "\n" for x in sorted(set(values))).encode())


def expectations():
    data = Path(__file__).with_name("oracle.json").read_bytes()
    need(digest(data) == ORACLE, "changed-oracle")
    return parse(data)


def source_text(name):
    if name.startswith(AGENT):
        return name.endswith((".ts", ".json"))
    return (
        name == "docs/cli-reference.md" or
        name in {"packages/ai/src/api-registry.ts", "packages/utils/src/worker-host.ts"} or
        name.startswith("packages/utils/src/acp/") and name.endswith(".ts") or
        name in {"packages/catalog/src/compat/rules.json", "packages/catalog/src/models.json",
                 "packages/natives/native/index.d.ts", "crates/builtins/src/extras.rs",
                 "crates/web/src/sites/mod.rs"} or
        re.fullmatch(r"packages/[^/]+/package\.json", name)
    )


def read_archive(path, oracle):
    need(path.is_file() and not path.is_symlink() and path.stat().st_size == 105743869,
         "archive-size")
    with path.open("rb") as stream:
        data = stream.read(105743870)
    need(digest(data) == oracle["archive_sha256"], "archive-mismatch")
    names, sources = set(), {}
    with tarfile.open(fileobj=BytesIO(data), mode="r|gz") as archive:
        for entry in archive:
            if entry.isdir():
                continue
            prefix, _, name = entry.name.partition("/")
            need(prefix.endswith("-" + oracle["commit"]) and entry.isfile()
                 and name and name not in names, "source-entry")
            names.add(name)
            if source_text(name):
                with archive.extractfile(entry) as reader:
                    sources[name] = reader.read().decode("utf-8")
    need(len(names) == oracle["source_files"], "source-inventory")
    return Index(names, sources)


class Index:
    """A row is one observation, qualified by origin and activation context."""

    def __init__(self, names, sources):
        self.names = sorted(names)
        self.sources = sources
        self.lines = {}
        self.rows = []
        self.values = defaultdict(set)
        self.identities = set()

    def read(self, path):
        if path not in self.sources:
            raise Gap("missing-source")
        return self.sources[path]

    def line(self, path, offset):
        if path not in self.lines:
            self.lines[path] = [m.start() for m in re.finditer("\n", self.read(path))]
        return "L" + str(1 + bisect_right(self.lines[path], offset))

    def add(self, family, key, path, at, context, **attrs):
        need(isinstance(key, str) and key and context, "incomplete-row")
        self.read(path)
        location = self.line(path, at) if isinstance(at, int) else at
        identity = [family, path, location, key, context]
        uid = digest(canonical(identity))
        need(uid not in self.identities, "duplicate-" + family)
        self.identities.add(uid)
        self.rows.append({"id": uid, "family": family, "key": key, "path": path,
                          "at": location, "activation": context, **attrs})
        self.values[family].add(key)

    def part(self, path, begin=None, end=None):
        text = self.read(path)
        start = text.index(begin) + len(begin) if begin else 0
        stop = text.index(end, start) if end else len(text)
        return text[start:stop], start

    def matches(self, path, pattern, begin=None, end=None):
        text, offset = self.part(path, begin, end)
        for match in re.finditer(pattern, text, re.M):
            yield match, offset + match.start()

    def extract(self, family, path, pattern, activation, begin=None, end=None, prefix=""):
        for match, offset in self.matches(path, pattern, begin, end):
            self.add(family, prefix + match[1], path, offset, activation)

    def equal(self, left, right):
        need(self.values[left] and self.values[left] == self.values[right],
             "set-difference-" + left + "-" + right)

    def check(self, oracle):
        counts = Counter(row["family"] for row in self.rows)
        for family, target in oracle["totals"].items():
            need(counts[family] == target, "population-" + family)
        for family, expected in oracle["sets"].items():
            tokens = [(row["path"] + "\t" if family in oracle["qualified"] else "") + row["key"]
                      for row in self.rows if row["family"] == family]
            need(len(tokens) == len(set(tokens)) and set_digest(tokens) == expected,
                 "identifier-" + family)
        for actual, guide, gap in (("dispatch", "guide", "dispatch-guide"),
                                   ("alias", "guide-alias", "alias-guide"),
                                   ("long", "launch-help", "long-help")):
            need(self.values[guide] <= self.values[actual] and
                 sorted(self.values[actual] - self.values[guide]) == oracle["exceptions"][gap],
                 "difference-" + gap)
        need(self.values["raw-shell"] == {"bash", "zsh", "sh"} <= self.values["dispatch"],
             "raw-entry")
        need(self.values["hidden"] == {"think", "yield", "goal", "video_read"}, "hidden-set")
        for a, b in [("tool", "tool-factory"), ("hidden", "hidden-factory"),
                     ("hidden", "hidden-mount"), ("rpc", "rpc-type"), ("rpc", "rpc-case")]:
            self.equal(a, b)
        need(self.values["short"] == self.values["help-short"] | {"-h", "-v"}, "short-help")
        need({"--license", "--smoke-test", "--help", "--version", "-h", "-v"} <=
             self.values["entry"], "early-entry")
        need(self.values["export-missing"] == set(oracle["exceptions"]["export-unbuilt"]),
             "unbuilt-target")
        return dict(counts)


def pointer(*parts):
    return "#/" + "/".join(str(p).replace("~", "~0").replace("/", "~1") for p in parts)


def flatten(tree, conditions=()):
    if isinstance(tree, str):
        yield conditions, tree
    else:
        need(type(tree) is dict and tree, "unsupported-export-shape")
        for key, target in tree.items():
            yield from flatten(target, conditions + (key,))


def manifest_rows(index):
    # Keep all candidates, including overlapping rules. This is a path expansion
    # for review. The actual consumer and its condition order decide resolution.
    public = set()
    matches = Counter()
    targets = set()
    for path in sorted(index.sources):
        if not re.fullmatch(r"packages/[^/]+/package\.json", path):
            continue
        item = parse(index.read(path))
        base = path.removesuffix("package.json")
        names = [name[len(base):] for name in index.names if name.startswith(base)]
        index.add("manifest", item["name"], path, "#", "workspace", version=item["version"])
        for key, value in item.get("bin", {}).items():
            index.add("bin", key, path, pointer("bin", key), "package-install", target=value)
        for key, value in item.get("exports", {}).items():
            index.add("export", key, path, pointer("exports", key), "package-consumer",
                      wildcard="*" in key)
            for conditions, target in flatten(value):
                anchor = pointer("exports", key, *conditions)
                when = "package:" + "/".join(conditions or ["unconditional"])
                index.add("export-leaf", key, path, anchor, when, target=target)
                need(target.startswith("./") and target.count("*") <= 1, "unsupported-target")
                literal = target[2:]
                candidates = []
                if "*" in literal:
                    start, end = literal.split("*")
                    for name in names:
                        if name.startswith(start) and name.endswith(end) and len(name) > len(start) + len(end):
                            part = name[len(start):len(name)-len(end)]
                            candidates.append((key.replace("*", part), base + name))
                elif literal in names:
                    candidates.append((key, base + literal))
                if not candidates:
                    index.add("export-missing", target, path, anchor, when, status="unbuilt")
                for spelling, file in candidates:
                    public.add((path, spelling))
                    targets.add(file)
                    matches[(path, spelling, when)] += 1
                    index.add("export-pair", spelling, path, anchor, when, target=file)
    need(len(public) == 7453 and len(targets) == 3885 and
         sum(1 for n in matches.values() if n > 1) == 4251, "expansion-reconciliation")
    return {"public_paths": len(public), "target_files": len(targets),
            "overlapping_condition_groups": sum(n > 1 for n in matches.values())}
