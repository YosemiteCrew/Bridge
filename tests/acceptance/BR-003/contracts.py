"""Static protocol, model and extension registration evidence. No service calls."""

import re

from inventory import AGENT, need, parse, pointer


def protocols(index):
    base = AGENT + "modes/rpc/"
    wire = base + "wire/rpc-wire.schema.json"
    schema = parse(index.read(wire))
    definitions = schema["$defs"]
    for name in definitions:
        index.add("rpc-definition", name, wire, pointer("$defs", name), "schema")
    for number, item in enumerate(schema["x-rpc"]["commands"]):
        index.add("rpc", item["name"], wire, pointer("x-rpc", "commands", number),
                  "schema-command", params=item.get("params"), result=item.get("result"))
    for kind, key in (("rpc-event", "RpcAgentEvent"), ("rpc-ui", "ExtensionUiRequest")):
        for i, member in enumerate(definitions[key]["anyOf"]):
            name = member["$ref"].removeprefix("#/$defs/")
            need(name in definitions, "dangling-schema-ref")
            index.add(kind, name, wire, pointer("$defs", key, "anyOf", i), "wire-variant")
    index.extract("rpc-type", base + "rpc-types.ts", r'\btype: "([^"]+)"',
                  "discriminated-union", "export type RpcCommand =", "export interface RpcSessionState")
    dispatcher = base + "rpc-mode.ts"
    switches = list(index.matches(dispatcher, r'switch \(command\.type\)'))
    need(len(switches) == 3, "rpc-switches")
    body = index.read(dispatcher)
    offset = switches[-1][1]
    for match in re.finditer(r'^\t\t\tcase "([^"]+)"', body[offset:], re.M):
        index.add("rpc-case", match[1], dispatcher, offset + match.start(), "main-command-switch")

    transport = "packages/utils/src/acp/connection.ts"
    text = index.read(transport)
    for match, site in index.matches(transport, r'\.(request|notify|requestCancellable)(?:<[^>]+>)?\(\s*"([^"]+)"'):
        side = "agent-to-client" if site < text.index("export class ClientSideConnection") else "client-to-agent"
        if match[2] not in index.values["acp-method"]:
            index.add("acp-method", match[2], transport, site, side, transport=match[1])
        index.add("acp-call", match[2], transport, site, side, transport=match[1])
    for match, site in index.matches(transport, r'case "([^"]+)"'):
        direction = "client-to-agent" if site < text.index("async function dispatchClient") else "agent-to-client"
        index.add("acp-case", match[1], transport, site, direction)
    index.equal("acp-method", "acp-case")
    for kind in ("acp-method", "acp-case"):
        routes = {(row["key"], row["activation"]) for row in index.rows if row["family"] == kind}
        if kind == "acp-method":
            sent = routes
        else:
            need(sent == routes, "acp-directions")
    protocol = "packages/utils/src/acp/protocol.ts"
    for match, site in index.matches(protocol, r'sessionUpdate: ([^;\n]+)'):
        for key in re.findall(r'"([^"]+)"', match[1]):
            index.add("acp-update", key, protocol, site, "session-update")


def catalog(index):
    index.extract("api", "packages/ai/src/api-registry.ts", r'"([^"]+)"', "registered-api",
                  "const BUILTIN_API_IDS = [", "]")
    registry = "packages/catalog/src/compat/rules.json"
    rules = parse(index.read(registry))
    for name in rules["providers"]:
        index.add("provider", name, registry, pointer("providers", name), "catalog-entry")
    for n, row in enumerate(rules["auth"]["providers"]):
        index.add("auth", row["id"], registry, pointer("auth", "providers", n), "declaration-only")
    source = "packages/catalog/src/models.json"
    models = parse(index.read(source))
    for n, (provider, _, entries) in enumerate(models["providers"]):
        index.add("model-slice", provider, source, pointer("providers", n), "bundled-catalog")
        for m, entry in enumerate(entries):
            index.add("model", entry[0], source, pointer("providers", n, 2, m), "bundled-catalog",
                      provider=provider)
    need(set(models["providerHashes"]) == index.values["model-slice"], "catalog-slices")
    web = AGENT + "web/search/provider.ts"
    for family, start in [("search", "const PROVIDER_LOADERS:"), ("grounded", "const GROUNDED_PROVIDER_LOADERS:")]:
        index.extract(family, web, r'^\t"?([\w-]+)"?:', "provider-dependent", start, "\n};")
    index.extract("reader", "crates/web/src/sites/mod.rs", r'^\t(\w+)::SITE,', "specialized-site",
                  "pub static SITES:", "\n];")


def actions(index):
    for group in ("lsp", "dap"):
        file = AGENT + group + "/defaults.json"
        for key in parse(index.read(file)):
            index.add(group + "-profile", key, file, pointer(key), "host-required")
    lsp = AGENT + "lsp/types.ts"
    for match, loc in index.matches(lsp, r'"(\x27diagnostics\x27 [^"]+)"'):
        for verb in re.findall(r"\x27(\w+)\x27", match[1]):
            index.add("lsp-action", verb, lsp, loc, "server-capability")
    index.extract("lsp-read", AGENT + "lsp/servers.ts", r'"(\w+)"', "read-only",
                  "const LSP_READONLY_ACTIONS:", "]);")
    need(index.values["lsp-read"] <= index.values["lsp-action"], "lsp-policy")
    index.extract("dap-action", AGENT + "tools/debug.ts", r'"([\w-]+)"', "adapter-capability",
                  "const debugActionSchema = type.enumerated(", ");")
    media = AGENT + "tools/media/prelude-definition.ts"
    for match, loc in index.matches(media, r'^register\(\s*"(\w+)",\s*(MEDIA_\w+_ACTIONS),'):
        group, field = match.groups()
        name = AGENT + "tools/media/" + group + ".ts"
        for token, source in index.matches(name, r'"(\w+)"', "const " + field + " = [", "]"):
            index.add("media", group + "." + token[1], name, source, "host-and-entitlement",
                      mount=media, registration=index.line(media, loc))
    utilities = "crates/builtins/src/extras.rs"
    for match, loc in index.matches(utilities, r'^\s*(?:async_utility|utility|process) \[([^\]]+)\] "([^"]+)"'):
        index.add("utility", match[2], utilities, loc, "build-conditional",
                  condition=" ".join(match[1].split()))
    native = "packages/natives/native/index.d.ts"
    pattern = r'^export (?:declare )?(?:const )?(function|class|enum|interface|type) ([\w$]+)'
    for match, loc in index.matches(native, pattern):
        index.add("native-" + match[1], match[2], native, loc, "addon-declaration")
