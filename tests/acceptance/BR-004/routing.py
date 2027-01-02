"""Static selector replay. All selector inputs are data from the one reviewed archive."""

from collections import defaultdict
import json
import re
import tomllib


class Gap(Exception):
    pass


def need(condition, code):
    if not condition:
        raise Gap(code)


def strings(source, variable):
    match = re.search(r"^const " + re.escape(variable) + r" = \[(.*?)\];", source, re.M | re.S)
    need(match is not None, "missing-selector-data")
    # Restrict the accepted syntax to JSON strings. Do not interpret JS expressions.
    parts = match[1].strip().removesuffix(",")
    values = json.loads("[" + parts + "]")
    need(values and len(set(values)) == len(values) and all(isinstance(v, str) and v for v in values),
         "selector-array")
    return values


class Partition:
    """Translate path predicates independently. Only literal marker lists come from the pin."""

    def __init__(self, source):
        self.markers = {name: strings(source, "codingAgent" + name.title() + "ContentMarkers")
                        for name in ("native", "singleton", "ui", "runtime")}

    def bucket(self, relative, text):
        parts = relative.removesuffix(".test.ts").split("/")
        stem = parts[-1]
        folder = "/".join(parts[1:-1])
        top = not folder
        native = ("ask", "gh", "irc", "task", "eval", "search", "read", "edit", "ast",
                  "resolve", "sqlite", "fetch", "image", "ssh")
        host = ("bash", "native", "browser", "cmux", "mnemopi", "hindsight", "memory")
        ui = ("interactive-mode", "main-interactive", "input-controller", "streaming",
              "status-line", "keybindings", "editor", "hook", "theme", "setup-wizard",
              "job-renderer", "tool-args-reveal", "tool-execution")
        state = ("settings", "config", "fast-mode-scope", "autocomplete-max-visible")
        runtime = ("agent-session", "acp", "mcp", "rpc", "sdk", "session", "extension",
                   "plugin", "autolearn", "skills", "marketplace", "model", "compaction")
        subtrees = {"session", "session-manager", "task", "collab", "internal-urls",
                    "extensibility", "discovery", "tool-discovery", "goals", "marketplace"}

        def mentions(key):
            return any(x in text for x in self.markers[key])

        if (any(x in stem.lower() for x in host)
                or (top and any(x in stem for x in (*native, "write", "tool")))
                or (folder == "tools" and any(x in stem for x in native))
                or (folder == "core" and (stem.startswith("python-") or "executor" in stem))
                or relative.startswith(("test/tools/web-scrapers/", "test/web/", "test/ssh/"))
                or mentions("native")):
            return "native", "matched"
        if (parts[1] == "modes" or (top and stem.startswith(ui)) or mentions("ui")):
            return "ui", "matched"
        env = r"(?:process|Bun)\.env"
        member = r"(?:\.\w+|\[[^]]+\])"
        if ((top and (stem.startswith(state)
                      or any(x in stem for x in ("singleton", "global-state", "fake-timer"))))
                or mentions("singleton")
                or re.search(r"(?<![\w$.])" + env + member + r"\s*=", text, re.ASCII)
                or re.search(r"delete\s+" + env + member, text, re.ASCII)
                or re.search(r"Object\.assign\(" + env + ",", text)):
            return "singleton", "matched"
        if ((top and (stem.startswith(runtime) or "oauth" in stem))
                or parts[1] in subtrees or mentions("runtime")):
            return "runtime", "matched"
        return "native", "fallback"


def commands(files):
    script = files["scripts/ci-test-ts.ts"].decode()
    workflow = files[".github/workflows/ci.yml"].decode()
    commands = json.loads(files["package.json"])["scripts"]
    modes = ["workspace", "native", "coding-agent-native", "coding-agent-ui",
             "coding-agent-singleton", "coding-agent-runtime"]
    for mode in modes:
        task = "ci:test:" + (mode.replace("agent-", "agent:") if "-" in mode else "ts:" + mode)
        need(commands[task] == "bun scripts/ci-test-ts.ts " + mode
             and "run: bun run " + task + "\n" in workflow, "missing-ci-mode")
    need('case "local-ts"' in script and 'case "local"' in script
         and commands["test"] == "bun scripts/ci-test-ts.ts local"
         and 'command: ["bun", "test", ...extraArgs]' in script, "root-task")
    fast = set(strings(script, "fastWorkspacePackages"))
    native = set(strings(script, "nativeAndIntegrationPackages"))
    need(len(fast) == 7 and len(native) == 4 and not fast & native, "package-router")
    tool, = re.findall(r'"[.]/([^"]+/tests/[^"]+\.test\.ts)"', script)
    need(tool in files, "project-test")
    for base in ("", "packages/metaharness/"):
        config = tomllib.loads(files[base + "bunfig.toml"].decode())["test"]
        need(any(base + glob == "packages/metaharness/adapters/scope/tasks/**"
                 for glob in config["pathIgnorePatterns"]), "benchmark-config")
    return fast, native, tool, Partition(script)


def javascript(files, sets, routes):
    fast, native, tool, partition = commands(files)
    for path, data in files.items():
        if not re.search(r"\.(?:test|spec)\.[cm]?[jt]sx?$", path):
            if path.endswith((".ts", ".tsx", ".js", ".jsx")) and b"bun:test" in data:
                sets["extra_imports"].add(path)
            continue
        sets["js"].add(path)
        if re.search(rb"\b(?:it|test|describe)\.(?:skip|skipIf|if|runIf)\b", data):
            sets["conditional"].add(path)
        root = "/".join(path.split("/")[:2])
        if root in fast:
            sets["workspace"].add(path)
            routes[path] = ("package-discovery", "workspace")
        elif root in native or path == tool:
            sets["integration"].add(path)
            routes[path] = ("explicit-project" if path == tool else "package-discovery", "integration")
        elif path.startswith("packages/coding-agent/test/") and path.endswith(".test.ts"):
            sets["agent"].add(path)
            label, reason = partition.bucket(path[len(root) + 1:], data.decode())
            sets[label].add(path)
            routes[path] = ("agent-" + reason, label)
        elif path.startswith("packages/metaharness/adapters/scope/tasks/"):
            sets["benchmark"].add(path)
            routes[path] = ("excluded-benchmark-input", "none")
        elif root == "packages/coding-agent":
            why = "wrong-suffix" if "/test/" in path else "outside-collector"
            routes[path] = (why, "none")
        else:
            routes[path] = ("unlisted-package" if root.startswith("packages/") else "unlisted-script",
                            "none")
    sets["selected"] = sets["agent"] | sets["workspace"] | sets["integration"]
    sets["omitted"] = sets["js"] - sets["selected"]
    sets["named_tree"] = sets["js"] & sets["test_tree"]
    need(sum(routes[p] == ("agent-fallback", "native") for p in sets["agent"]) == 339,
         "bucket-fallback")


def rust_controls(files):
    configs = tomllib.loads(files["Cargo.toml"].decode())["workspace"]["members"]
    task = files["scripts/run-rs-task.ts"].decode()
    block = task.split("const VENDORED_FORK_EXCLUDES = [", 1)[1].split("];", 1)[0]
    excluded = set(re.findall(r'"--exclude",\s*"([^"]+)"', block))
    need(len(excluded) == 5 and '"nextest"' in task and '"--doc"' in task, "rust-task")
    workflow = re.split(r"(?m)^ +rust_validate:\s*$", files[".github/workflows/ci.yml"].decode())[1]
    need("github.event_name != 'pull_request'" in workflow[:240], "rust-event")
    need(" test //crates/..." in workflow, "rust-targets")
    roots, explicit = {}, set()
    for member in configs:
        manifest = tomllib.loads(files[member + "/Cargo.toml"].decode())
        package = manifest["package"]
        need("test" not in manifest, "manual-integration")
        local = package["name"] not in excluded
        graph = files.get(member + "/BUILD.bazel", b"").decode()
        roots[member] = (local, graph.count("rust_test("), package.get("autotests", True))
        for suffix in re.findall(r'"(tests/[^"*]+\.rs)"', graph):
            path = member + "/" + suffix
            need(path in files, "unresolved-test-source")
            explicit.add(path)
    need(len(roots) == 19 and sum(not v[0] for v in roots.values()) == 5, "rust-workspace")
    need(sum(row[1] for row in roots.values()) == 18, "test-rule-count")
    return roots, explicit


def rust(files, sets, routes):
    members, explicit = rust_controls(files)
    sets["explicit"] = explicit
    for path, data in files.items():
        if not path.endswith(".rs"):
            continue
        direct = re.search(rb"#\[(?:tokio::)?test\b", data)
        if path.startswith("crates/") and not path.startswith("crates/vendor/"):
            if b"#[cfg(test)]" in data and not direct:
                sets["cfg_only"].add(path)
            if re.search(rb"#\[(?:ignore\b|cfg_attr\([^\n]*ignore)", data):
                sets["ignore_policy"].add(path)
        if direct:
            sets["rust"].add(path)
            if re.search(rb"#\[\s*ignore\b", data):
                sets["ignored_rust"].add(path)
            if path.startswith("sdk/"):
                if "/src/" in path:
                    sets["sdk_inline"].add(path)
                continue
            sets["vendor" if path.startswith("crates/vendor/") else "first_party"].add(path)
        if not path.startswith("crates/"):
            continue
        parts = path.split("/")
        member = "/".join(parts[:3 if parts[1] == "vendor" else 2])
        local, rules, auto = members.get(member, (False, 0, False))
        if parts[2] == "tests":
            sets["rust_integration"].add(path)
            if len(parts) == 4:
                sets["roots"].add(path)
                need(local and auto, "integration-outside-workspace")
                routes[path] = ("explicit-rule" if path in explicit else "no-explicit-rule",
                                "cargo-integration")
            else:
                routes[path] = ("nested-module", "none")
        elif path in sets["rust"]:
            if local:
                routes[path] = ("crate-rule" if rules else "no-crate-rule", "cargo-candidate")
            else:
                routes[path] = ("vendor-exclusion", "none")
    need(explicit <= sets["roots"], "explicit-outside-roots")


def collect(files):
    sets = defaultdict(set)
    routes = {}
    for path in files:
        parts = path.split("/")[:-1]
        if "test" in parts or "tests" in parts:
            sets["test_tree"].add(path)
        if "corpus" in parts:
            sets["corpus"].add(path)
        if "fixtures" in parts:
            sets["fixtures"].add(path)
        if set(parts) & {"fixture", "testdata", "__snapshots__", "snapshots"} or path.endswith(".snap"):
            sets["secondary"].add(path)
        if path.startswith("sdk/") and (path.endswith("_test.go")
                or "/tests/" in path and (path.endswith(".rs") or re.search(r"/test_[^/]+\.py$", path))):
            sets["sdk"].add(path)
        if path.startswith("scripts/") and re.search(r"/test_[^/]+\.py$", path):
            sets["standalone_python"].add(path)
    javascript(files, sets, routes)
    rust(files, sets, routes)
    for path in sets["sdk"] | sets["sdk_inline"]:
        routes[path] = ("separate-sdk", "none")
    for path in sets["standalone_python"]:
        routes[path] = ("standalone-python", "none")
    named = set.union(*(sets[g] for g in ("js", "first_party", "rust_integration", "sdk", "fixtures")))
    sets["residual"] = sets["test_tree"] - named
    sets["baseline"] = sets["test_tree"] | named
    sets["other_roots"] = sets["roots"] - sets["explicit"]
    return sets, routes
