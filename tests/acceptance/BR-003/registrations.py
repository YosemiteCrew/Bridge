"""Pinned declaration readers. All input is data, never executable modules."""

import posixpath
import re

from inventory import AGENT, digest, need


def cli(index):
    path = AGENT + "cli-commands.ts"
    group, start = index.part(path, "export const commands: CommandEntry[] = [", "\n];")
    sections = list(re.finditer(r'^\t\tname: "([^"]+)",', group, re.M))
    for n, match in enumerate(sections):
        last = sections[n + 1].start() if n + 1 < len(sections) else len(group)
        record = group[match.start():last]
        load = re.search(r'load: .*?import\("([^"]+)"\)', record)
        need(load, "loader")
        target = AGENT + load[1].removeprefix("./") + ".ts"
        need(target in index.names, "command-file")
        key = match[1]
        context = "ordinary-dispatch"
        if key in {"zsh", "bash", "sh"}:
            context = "raw-before-framework"
        elif key in {"__complete", "launch"}:
            context = "hidden-help"
        index.add("dispatch", key, path, start + match.start(), context, target=target)
        aliases = re.search(r'aliases: \[([^\]]+)\]', record)
        if aliases:
            for alias in re.findall(r'"([^"]+)"', aliases[1]):
                index.add("alias", alias, path, start + match.start() + aliases.start(), context, target=key)
    index.extract("reserved", path, r'^\t(\w+):', "top-level-hint",
                  "const RESERVED_TOP_LEVEL_WORDS:", "\n};")
    index.extract("raw-shell", AGENT + "cli/native-shell.ts", r'(\w+): true', "arguments-unchanged",
                  "export const NATIVE_SHELLS:", "};")
    raw = AGENT + "cli/command-help.ts"
    index.extract("raw-positional", raw, r'^\t\t\t(args):', "variadic-passthrough",
                  "export function nativeShellHelp", "satisfies CommandMetadata")
    need("multiple: true" in index.part(raw, "export function nativeShellHelp",
                                      "satisfies CommandMetadata")[0], "raw-variadic")
    entry = AGENT + "cli.ts"
    index.extract("entry", entry, r'resolvedArgv\[0\] === "([^"]+)"', "early-entry")
    index.extract("worker-selector", entry, r'arg === ([A-Z_]+_ARG)\b', "internal-selection-only")
    index.extract("process-selector", entry, r'argv\[0\] === ([A-Z_]+_SELECTOR)\b', "pre-bootstrap")
    need(index.values["process-selector"] == {"SHELL_PROCESS_SELECTOR"}, "process-selector")
    index.extract("process-definition", "packages/utils/src/worker-host.ts",
                  r'const (SHELL_PROCESS_SELECTOR) = "', "private-process-selector")
    index.equal("process-selector", "process-definition")
    need("isNativeShell(" in index.read(entry), "raw-dispatch")
    guide = "docs/cli-reference.md"
    for number, line in enumerate(index.read(guide).splitlines(), 1):
        if 332 <= number <= 383:
            names = re.findall(r'\x60([^\x60]+)\x60', line.split("|")[1])
            for i, name in enumerate(names):
                index.add("guide-alias" if i else "guide", name, guide, f"L{number}",
                          "documented", target=names[0])

    flags = AGENT + "cli/flag-tables.ts"
    contexts = [("STRING_FIELDS", "string"), ("LIST_FIELDS", "list"),
                ("BOOLEAN_FIELDS", "boolean"), ("STRING_SETTERS", "parsed"),
                ("OPTIONAL_FLAGS", "optional"), ("ONE_SHOT_LAUNCH_FLAGS", "one-shot")]
    starts = [(index.read(flags).index("const " + table), label) for table, label in contexts]
    for match, at in index.matches(flags, r'^\t"(-{1,2}[\w-]+)":'):
        context = [label for offset, label in starts if offset <= at][-1]
        family = "long" if match[1].startswith("--") else "short"
        index.add("one-shot" if context == "one-shot" else family, match[1], flags, at, context)
    index.extract("long", AGENT + "cli/args.ts", r'arg === "(--(?:profile|alias))"',
                  "bootstrap-value", end="result[arg ===")
    help_path = AGENT + "commands/launch-help.ts"
    index.extract("launch-help", help_path, r'^[ \t]*"?([\w-]+)"?: Flags\.', "launch", prefix="--")
    index.extract("help-short", help_path, r'char: "([a-zA-Z])"', "launch", prefix="-")
    index.extract("launch-positional", help_path, r'^\t\t(\w+): Args\.', "launch")
    for filename in sorted(index.sources):
        if filename.startswith(AGENT + "commands/") and filename.endswith(".ts") and filename != help_path:
            for match, at in index.matches(filename, r'^[ \t]*"?([\w-]+)"?: (Flags|Args)\.(\w+)'):
                index.add("flag" if match[2] == "Flags" else "positional", match[1], filename, at,
                          "command-local", parser=match[3])


def tools(index):
    names = AGENT + "tools/builtin-names.ts"
    registry = AGENT + "tools/registry.ts"
    for family, prefix in (("tool", "BUILTIN"), ("hidden", "HIDDEN")):
        index.extract(family, names, r'"([\w-]+)"', "registered", f"const {prefix}_TOOL_NAMES = [", "]")
        for match, at in index.matches(registry, r'^\t([\w-]+): (.+)', f"const {prefix}_TOOLS:", "\n};"):
            index.add(family + "-factory", match[1], registry, at, "session-factory",
                      conditional_factory="createIf" in match[2])
    for match, at in index.matches(registry, r'\.\.\.\((\w+) \? \["(\w+)"\] : \[\]\)'):
        index.add("hidden-mount", match[2], registry, at, match[1])
    # These are condition locators. Dynamic effects still require runtime tests.
    body, start = index.part(registry, "export function resolveBuiltinToolPlan", "export function createToolCommandState")
    gates = list(re.finditer(r'^[ \t]*if \(name ===', body, re.M))
    for i, gate in enumerate(gates):
        stop = gates[i + 1].start() if i + 1 < len(gates) else body.index(";", gate.start()) + 1
        clause = body[gate.start():stop]
        # Preserve the full clause fingerprint even when the input summary
        # groups accessor calls and property references under the same key.
        clause_hash = digest(clause.encode())
        inputs = sorted(set(re.findall(r'\b(?:cfg[A-Z]\w*|[a-z]\w*Enabled|[a-z]\w*Active|allow\w+|enable\w+|canUse\w+|restrict\w+|editDisabled|prewalkOwnsTodo|includeYield|taskDepth|requestedTools|getGoalModeState)\b', clause)))
        for token in re.finditer(r'name === "(\w+)"', clause):
            index.add("tool-gate", token[1], registry, start + gate.start() + token.start(),
                      "session-and-settings", inputs=inputs, clause_sha256=clause_hash)
    # These blocks act before or after individual tool checks. Record the
    # phase and exact source span so consumers cannot collapse them into a
    # single enabled bit or confuse command mounts with top-level tools.
    phases = [
        ("session-inputs", 745, 760, "session", ["restrictToolNames", "includeYield", "goalModeActive"]),
        ("backend-choice", 761, 795, "eval", ["allowPython", "allowJs", "evalRequested"]),
        ("paired-request", 796, 802, "explicit-including-restricted", ["checkpoint", "rewind"]),
        ("request-expansion", 805, 857, "unrestricted-only", ["!restrictToolNames", "requestedTools"]),
        ("auto-learn", 848, 856, "unrestricted-top-level", ["taskDepth", "cfgAutolearnEnabled"]),
        ("requested-yield", 915, 918, "yield-required", ["includeYield", "requestedTools"]),
        ("implicit-find", 919, 929, "creation-filter", ["initialAutoFind", "isAllowedForCreation"]),
        ("video-read", 939, 941, "model-capability", ["requestedTools", "videoReadActive"]),
        ("session-tools", 1005, 1016, "advertised-only", ["advertiseVibeTools", "createVibeTools"]),
        ("command-mode", 1020, 1021, "unrestricted-and-enabled-with-shell",
         ["!restrictToolNames", "cfgToolsCommands", "bash"]),
        ("builtin-mount", 1023, 1034, "implicit-tool-set", ["mountBuiltinTools", "isMountableAsToolCommand"]),
        ("special-presentation", 1035, 1048, "unrestricted-command-or-top-level",
         ["!restrictToolNames", "planModeEnabled", "toolCommandsEnabled", "specialToolApplies"]),
    ]
    lines = index.read(registry).splitlines()
    for label, first, end, context, tokens in phases:
        span = "\n".join(lines[first - 1:end])
        need(all(token in span for token in tokens), "tool-policy-" + label)
        index.add("tool-policy", label, registry, "L" + str(first), context, end_line=end,
                  inputs=tokens, clause_sha256=digest(span.encode()))
    special = AGENT + "tools/special-tools.ts"
    declarations = {}
    for filename in ("tools/details/resolve.ts", "tools/report-issue-command.ts"):
        file = AGENT + filename
        for match, at in index.matches(file, r'const (\w+_COMMAND_NAME) = "([^"]+)"'):
            declarations[match[1]] = match[2]
    for match, at in index.matches(special, r'^\t(\w+_COMMAND_NAME),', "SPECIAL_TOOL_NAMES:", "]);"):
        name = declarations[match[1]]
        condition = {"resolve": "deferrable", "reject": "deferrable", "propose": "plan-mode",
                     "report_issue": "default"}[name]
        index.add("special", name, special, at, condition)
    for family, name, field in (("vibe", "tools/vibe.ts", "VIBE_TOOL_NAMES"),
                                ("experiment", "autoresearch/index.ts", "EXPERIMENT_TOOL_NAMES")):
        index.extract(family, AGENT + name, r'"([\w-]+)"', family + "-enabled", "const " + field + " = [", "]")
    index.extract("embedded-agent", AGENT + "task/agents.ts", r'fileName: "([^"]+)\.md"', "embedded-definition")
    index.extract("role", AGENT + "config/model-roles.ts", r'^\t([\w-]+):', "model-route",
                  "export const MODEL_ROLES:", "\n};")
    handlers = {}
    for path in sorted(index.sources):
        if path.startswith(AGENT + "internal-urls/") and path.endswith("-protocol.ts"):
            for match, at in index.matches(path, r'(?:readonly )?scheme\s*=\s*"([^"]+)"'):
                classes = re.findall(r'class (\w+ProtocolHandler)', index.read(path)[:at])
                need(classes, "scheme-class")
                handlers[classes[-1]] = (match[1], path, index.line(path, at))
    router = AGENT + "internal-urls/router.ts"
    for match, at in index.matches(router, r'this\.register\((?:new (\w+ProtocolHandler)|(?:resourceFallback))'):
        name, source, line = handlers[match[1] or "McpProtocolHandler"]
        index.add("scheme", name, router, at, "resource-fallback" if not match[1] else "registered",
                  declared_in=source, declaration=line)
    need(len(handlers) == len(index.values["scheme"]), "unmounted-scheme")


def slash(index):
    path = AGENT + "slash-commands/builtin-registry.ts"
    text = index.read(path)
    imports = dict(re.findall(r'import \{ (BUILTIN_\w+_SLASH_COMMANDS)[^}]*\} from "\./([-\w]+)"', text))
    mounts = list(index.matches(path, r'\.\.\.(BUILTIN_\w+_SLASH_COMMANDS),',
                               "const BUILTIN_SLASH_COMMAND_REGISTRY:", "\n];"))
    need(len(mounts) == 8, "slash-mount")
    for token, site in mounts:
        field = token[1]
        source = AGENT + "slash-commands/" + imports[field] + ".ts"
        index.add("slash-group", field, path, site, "interactive", target=source)
        body, start = index.part(source, "export const " + field + ":", "\n];")
        names = list(re.finditer(r'^\t(?:\tname: |speedToggle\()"([^"]+)"', body, re.M))
        for i, name in enumerate(names):
            end = names[i + 1].start() if i + 1 < len(names) else len(body)
            index.add("slash", name[1], source, start + name.start(), "interactive", group=field)
            aliases = re.search(r'^\t\taliases: \[([^\]]+)\]', body[name.start():end], re.M)
            if aliases:
                for alias in re.findall(r'"([^"]+)"', aliases[1]):
                    index.add("slash-alias", alias, source, start + name.start() + aliases.start(),
                              "interactive", target=name[1])
    dynamic = AGENT + "autoresearch/index.ts"
    index.extract("slash-dynamic", dynamic, r'api\.registerCommand\("([^"]+)"', "extension-loaded")
    index.extract("shortcut", dynamic, r'api\.registerShortcut\("([^"]+)"', "extension-loaded")


def settings(index):
    path = AGENT + "config/all-settings.ts"
    mods = list(index.matches(path, r'import \* as (\w+) from "([^"]+)"'))
    need(len(mods) == 44, "settings-domains")
    for match, at in mods:
        module = posixpath.normpath(posixpath.join(AGENT + "config", match[2])) + ".ts"
        index.add("setting-domain", match[1], path, at, "registry-import", target=module)
        index.extract("setting", module, r'\bregister\(\{\s*id:\s*"([\w.-]+)"', "domain-registration")
    modes = AGENT + "modes/settings.ts"
    need("magicKeywords." in index.read(modes), "generated-settings")
    index.extract("setting", AGENT + "modes/magic-keywords.ts", r'\bid: "([^"]+)"',
                  "keyword-expansion", "export const MAGIC_KEYWORDS =", prefix="magicKeywords.")
    index.extract("setting", AGENT + "session/settings.ts", r'resetWindowSetting\(\s*"([^"]+)"',
                  "reset-window")
    for group in ["app", "tui"]:
        source = AGENT + "config/keybindings/" + group + "-keybindings.ts"
        index.extract(group + "-key", source, r'^\t"([^"]+)":', group + "-context", "KEYBINDINGS = {")
