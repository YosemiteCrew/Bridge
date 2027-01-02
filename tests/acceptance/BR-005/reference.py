"""Extract independent release declarations from the fixed source, without execution."""

from collections import Counter
from hashlib import sha256
from io import BytesIO
import re
import tarfile


CI = ".github/workflows/ci.yml"
CLI = "packages/coding-agent/src/cli/"
LEAVES = "packages/natives/scripts/gen-npm-packages.ts"
FILES = {
    CI, "BUILD.bazel", "MODULE.bazel", "bazel/platforms/BUILD.bazel",
    ".bazelrc", "crates/natives/BUILD.bazel", "bazel/toolchains/darwin/cc.bzl",
    "scripts/ci-release-build-binaries.ts", "scripts/ci-build-upload.ts",
    LEAVES, "packages/natives/native/loader-state.js", CLI + "update-cli.ts",
    CLI + "build-service.ts", "scripts/install.sh", "scripts/install.ps1",
    "scripts/ci-release-publish.ts", "nix/release.nix", "nix/release.sh",
    "crates/natives/src/pty/conpty.rs", "scripts/ci-update-brew-formula.ts",
    "scripts/host-detect.ts", "scripts/install-tests/run-ci.sh", "crates/iso/src/projfs.rs",
    "packages/coding-agent/src/cli.ts", "crates/natives/src/applefm/mod.rs",
    "crates/natives/src/desktop/system_audio.rs",
    "crates/natives/src/desktop/macos/capture/screen_capture_kit.rs",
}


class Gap(Exception):
    pass


def require(condition, code):
    if not condition:
        raise Gap(code)


def sha(data):
    return sha256(data).hexdigest()


def fingerprint(keys):
    return sha("".join(k + "\n" for k in sorted(set(keys))).encode())


def bounded(path, size):
    require(not path.is_symlink() and path.is_file() and 0 < path.stat().st_size <= size, "input-size")
    with path.open("rb") as stream:
        data = stream.read(size + 1)
    require(0 < len(data) <= size, "input-size")
    return data


def source(archive, oracle):
    data = bounded(archive, 105743869)
    require(sha(data) == oracle["archive_sha256"], "archive-digest")
    found, names = {}, set()
    with tarfile.open(fileobj=BytesIO(data), mode="r|gz") as stream:
        for item in stream:
            if item.isdir():
                continue
            prefix, _, path = item.name.partition("/")
            require(prefix.endswith("-" + oracle["commit"]) and item.isfile() and path
                    and path not in names and ".." not in path.split("/"), "archive-member")
            names.add(path)
            if path in FILES:
                with stream.extractfile(item) as reader:
                    found[path] = reader.read().decode()
    require(len(names) == oracle["source_files"] and set(found) == FILES, "incomplete-source")
    return found


def section(text, left, right):
    require(text.count(left) == 1, "section-start")
    body, end, _ = text.partition(left)[2].partition(right)
    require(end and body, "section-end")
    return body


def rows(body, pattern, expected, code):
    results = {}
    for match in re.finditer(pattern, body, re.M):
        key, *fields = match.groups()
        require(key not in results, "duplicate-" + code)
        results[key] = fields
    require(set(results) == set(expected), "membership-" + code)
    return results


def exact_keys(values, expected, code):
    require(Counter(values) == Counter(list(expected)), code)


def strings(text):
    return re.findall(r'"([a-zA-Z0-9_-]+)"', text)


def build_and_smoke(files, targets):
    graph = files["BUILD.bazel"]
    labels = rows(section(graph, "_ADDONS = {", "\n}"),
                  r'"([^"]+)": \("//bazel/platforms:([^"]+)", "([^"]+)"\)', targets, "graph")
    group = section(graph, 'name = "natives-all"', "]")
    exact_keys(re.findall(r'":natives-([^"]+)"', group), targets, "all-group")
    platforms = rows(files["bazel/platforms/BUILD.bazel"],
                     r'platform\(\s+name = "([^"]+)",([^)]*)\)', targets, "platform")
    compile_targets = section(files["scripts/ci-release-build-binaries.ts"], "const targets: BinaryTarget[] = [", "];")
    compiler = rows(compile_targets, r'id: "([^"]+)",\s+platform: "([^"]+)",\s+arch: "([^"]+)",'
                    r'\s+target: "([^"]+)",\s+outfile: "([^"]+)"', targets, "compiler")
    ci = files[CI]
    jobs = section(ci, "\n   release_binary:", "\n   release_smoke:")
    require("runs-on: ubuntu-22.04" in jobs, "build-host")
    build = rows(jobs, r'platform: [\w-]+,\s+target_id: ([\w-]+),\s+binary_path: ([^,]+),'
                 r'\s+native_targets: ([\w-]+),', targets, "binary")
    smoke_job = section(ci, "\n   release_smoke:", "\n   release_native_leaves:")
    smoke = rows(smoke_job, r'target_id: ([\w-]+), binary: ([\w.-]+)(, alpine: true)? }',
                 targets, "smoke")
    runners = re.findall(r'- { os: ([\w.-]+), target_id: ([\w-]+),', smoke_job)
    exact_keys([key for _, key in runners], targets, "runner-keys")
    require(all(token in smoke_job for token in ("alpine:3.22", "libstdc++ libgcc", "--version",
                "--smoke-test", "Get-AuthenticodeSignature", "codesign", "matrix.alpine")), "smoke-steps")
    assets = rows(section(files["scripts/ci-build-upload.ts"], "const ASSETS:", "\n};"),
                  r'"([^"]+)": { platform: "([^"]+)", arch: "([^"]+)" }',
                  [v[0] for v in smoke.values()], "service")
    require(len(assets) == len(targets), "binary-alias")
    module = files["MODULE.bazel"]
    triples = strings(section(module, "extra_target_triples = [", "]"))
    exact_keys(triples, [t["triple"] for t in targets.values()], "triples")
    output_names = Counter()
    for runner, key in runners:
        t = targets[key]
        os, _, arch = key.partition("-")
        arch = arch.removeprefix("musl-")
        platform, cpu, compiler_id, outfile = compiler[key]
        basename, alpine = smoke[key]
        require(platform == os and cpu == arch and build[key] == [outfile, key]
                and outfile.split("/")[-1] == basename and runner == t["runner"], "artifact-routing")
        require(re.search(r"platform: " + os + r",\s+target_id: " + key + ",", jobs), "job-os")
        musl = t["abi"] == "musl"
        require(bool(alpine) == musl, "container")
        file_id = key.replace("win32-", "windows-") + (".exe" if os == "win32" else "")
        require(basename.endswith("-" + file_id), "binary-name")
        require("-".join(assets[basename]) == t["service"], "service-route")
        engine = "bun-" + os.replace("win32", "windows") + "-" + arch
        if arch == "x64" and os != "darwin":
            engine += "-baseline"
        require(compiler_id == engine + ("-musl" if musl else ""), "compiler-flavor")
        label, addon = labels[key]
        require(label == key and addon.endswith("." + key.replace("-musl", "") + ".node"), "addon")
        output_names[addon] += 1
        specs, = platforms[key]
        if os == "linux":
            tag = "amd64" if cpu == "x64" else "arm64"
            require("linux_" + tag + ("_musl" if musl else "_gnu.2.17") in specs, "libc-parent")
        else:
            host_cpu = "x86_64" if cpu == "x64" else ("arm64" if os == "darwin" else "aarch64")
            require("//cpu:" + host_cpu + '"' in specs and "//os:" + t["os"].lower() + '"' in specs,
                    "platform-constraints")
    require(sorted(output_names.values()) == [1, 1, 1, 1, 2, 2], "addon-collisions")


def package_routes(files, targets, leaves):
    code = files[LEAVES]
    info = rows(section(code, "const LEAF_TARGETS: readonly LeafTarget[] = [", "];"),
                r'{ tag: "([^"]+)", os: "([^"]+)", cpu: "([^"]+)" }', leaves, "leaf")
    require("os: [os]" in code and "cpu: [cpu]" in code and "libc:" not in code, "leaf-dimensions")
    for key, parts in info.items():
        require("-".join(parts) == key, "leaf-route")
    loader = section(files["packages/natives/native/loader-state.js"], "const SUPPORTED_PLATFORMS = [", "]")
    updater = section(files[CLI + "update-cli.ts"], "const SUPPORTED_NATIVE_TAGS: ReadonlySet<string> = new Set([", "]")
    confirmed, = re.findall(r"^\s*targets: (linux-x64 linux-arm64 darwin-x64 darwin-arm64 win32-x64 win32-arm64)\s*$",
                            section(files[CI], "\n   release_native_leaves:", "\n   release_github:"), re.M)
    actual_tags, = re.findall(r"^\s*tags=\(([\w -]+)\)$", files[CI], re.M)
    for tags in (strings(loader), strings(updater), confirmed.split(), actual_tags.split()):
        exact_keys(tags, leaves, "package-consumers")
    nix = [t["nix"] for t in targets.values() if t["nix"]]
    exact_keys(strings(section(files["nix/release.nix"], "platforms = [", "]")), nix, "nix")
    formula = strings(section(files["scripts/ci-update-brew-formula.ts"], "const FORMULA_TARGETS = {", "} as const"))
    exact_keys(formula, [t["service"] for t in targets.values() if t["nix"]], "formula")
    require("channel != 'canary'" in files[CI].partition("\n   release_brew:")[2][:320], "brew-track")
    require("(linux|darwin)-(x64|arm64)" in files["nix/release.sh"]
            and "channel == 'stable'" in section(files[CI], "\n   release_nix:", "\n   release_build:"), "nix-track")
    require('return "canary"' in files["scripts/ci-release-publish.ts"]
            and 'return "latest"' in files["scripts/ci-release-publish.ts"]
            and 'version.includes("-canary.")' in files["scripts/ci-build-upload.ts"], "tracks")


def controls(files):
    stage = section(files[CI], "\n   install_methods:", "run: bun run ci:test:install-methods")
    require(re.findall(r"^\s*targets: (.+)$", stage, re.M) == ["linux-x64"], "installer-scope")
    calls = re.findall(r"\bawait (smokeTest\w+)\(", files["packages/coding-agent/src/cli.ts"])
    require(len(calls) == len(set(calls)) == 15, "smoke-calls")
    checks = {
        "scripts/host-detect.ts": ["ELF_MAGIC", "/ld-musl-"],
        "scripts/install-tests/run-ci.sh": ["smoke_cli", "source", "tarball"],
        "nix/release.nix": ["patchelf --set-interpreter", "wrapProgram"],
        "crates/iso/src/projfs.rs": ["x64_under_arm64_emulation()"],
        "crates/natives/src/applefm/mod.rs": ["MIN_MACOS_MAJOR: u32 = 27"],
        "crates/natives/src/desktop/system_audio.rs": ["< 13"],
        "crates/natives/src/desktop/macos/capture/screen_capture_kit.rs": ["macOS 12/13", "Quartz"],
        ".bazelrc": ["--macos_minimum_os=12.0"],
        "bazel/toolchains/darwin/cc.bzl": ['_DEPLOYMENT_FLOOR = "12.0"'],
        "crates/natives/BUILD.bazel": ["-Ctarget-cpu=x86-64-v2", "-crt-static", "+crt-static"],
        "MODULE.bazel": ['sdk_version = "10.0.22621"'],
        "crates/natives/src/pty/conpty.rs": ["Windows 10 1809"],
        "scripts/install.sh": ["linux-musl", "ldd --version", "alpine-release", "TARGET_ARCH="],
        "scripts/install.ps1": ['[version]"5.1"', "PROCESSOR_ARCHITEW6432", "windows-x86_64", "windows-arm64"],
        CLI + "build-service.ts": ['darwin: ["macos", "darwin"]', 'win32: ["windows", "windows"]',
                                    'x64: "x86_64", arm64: "arm64"', "linux-musl", "alpineRelease", "lddOutput"],
    }
    for name, tokens in checks.items():
        require(all(t in files[name] for t in tokens), "missing-constraint")


def reconcile(files, oracle):
    targets = {row["id"]: row for row in oracle["targets"]}
    leaves = {k for k, row in targets.items() if row["abi"] != "musl"}
    require(len(oracle["targets"]) == len(targets) == 8 and len(leaves) == 6, "oracle-size")
    require(fingerprint(targets) == oracle["ids_sha256"] and fingerprint(leaves) == oracle["leaves_sha256"]
            and fingerprint(t["triple"] for t in targets.values()) == oracle["triples_sha256"], "fingerprints")
    build_and_smoke(files, targets)
    package_routes(files, targets, leaves)
    controls(files)
    return targets
