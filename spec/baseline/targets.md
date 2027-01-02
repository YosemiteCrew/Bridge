# BR-005 · Native target and channel decisions

[A01 source register](../../docs/PARITY.md#family-register) · [Distribution gate](../../docs/RELEASE-GATES.md) · [Host obligations](../../docs/backlog/r1-release.md#br-098) · [Replay files](../../tests/acceptance/BR-005/)

## Decision

**HOLD for distribution.** The eight build labels agree with the standalone compiler, release jobs, native smoke matrix, service routing and Rust triples. Six package leaves represent OS and CPU alone. The reference standalone outputs are bare executables. The formats below describe Bridge requirements. No Bridge build, package, signing record, host allocation, device test or supported product minimum exists in this baseline.

A row ID is the exact Rust triple, channel and track joined by slashes. Record the form and final signed digest separately. Distinct channels, Linux loaders and CPU variants cannot share evidence merely because their filenames match. A different revision, target, channel, signature, embedded dependency or installed wrapper invalidates affected evidence. Each target issue owns its candidate evidence. Release engineering records the first host. Independent quality owns the second receipt and release engineering reviews the join. No reviewer may approve their own work.

## Eight native qualification pairs

Use two distinct, clean environments for **each** target. A must run natively at the approved whole-product floor. B must independently acquire and verify the exact final candidate on another eligible installation. Host examples describe the reference configuration and proposed test environments only. Versions, images, CPU capabilities, available runners, costs and device consent must be separately confirmed. Every A and B allocation and every product floor is unresolved.

| Issue and Rust triple | Reference ID and smoke environment | A at reviewed floor → independent B | Bridge package and required probes |
| --- | --- | --- | --- |
| [098](../../docs/backlog/r1-release.md#br-098) · `x86_64-unknown-linux-gnu` | linux-x64 · Ubuntu 22.04 | x64 glibc floor → distinct native x64 glibc host | ELF tar, symbol versions, X11, case-sensitive files |
| [099](../../docs/backlog/r1-release.md#br-099) · `aarch64-unknown-linux-gnu` | linux-arm64 · Ubuntu 24.04 Arm | ARM64 glibc floor → separate ARM64 glibc installation | ELF tar, loader, Wayland permission, locking |
| [100](../../docs/backlog/r1-release.md#br-100) · `x86_64-unknown-linux-musl` | linux-musl-x64 · Alpine 3.22 on Ubuntu 22.04 | x64 musl floor → separate x64 Alpine system | ELF tar, loader, PTY, no glibc compatibility dependency |
| [101](../../docs/backlog/r1-release.md#br-101) · `aarch64-unknown-linux-musl` | linux-musl-arm64 · Alpine 3.22 on Ubuntu 24.04 Arm | ARM64 musl floor → separate ARM64 Alpine system | ELF tar, loader, signals, certificate paths |
| [102](../../docs/backlog/r1-release.md#br-102) · `x86_64-apple-darwin` | darwin-x64 · macOS 15 Intel | Intel Mac floor → another Intel Mac | Signed notarized package, quarantine and APFS clone |
| [103](../../docs/backlog/r1-release.md#br-103) · `aarch64-apple-darwin` | darwin-arm64 · macOS 15 | Apple silicon floor → separate native Apple silicon Mac | Signed notarized package, microphone consent and APFS recovery |
| [104](../../docs/backlog/r1-release.md#br-104) · `x86_64-pc-windows-msvc` | win32-x64 · Windows 2025 runner | native x64 Windows floor → separate eligible x64 host | Signed ZIP, ConPTY, paths and block cloning |
| [105](../../docs/backlog/r1-release.md#br-105) · `aarch64-pc-windows-msvc` | win32-arm64 · Windows 11 Arm | native ARM64 Windows floor → separate ARM64 host | Signed ARM64 payload, pipes and ProjFS fallback |

The eight issues share `scope/targets`. Reserve them serially when individually eligible. Their common dependency wave does not specify a time slot. Cross-compilation, translated processes, one machine under two labels, a container alone or a runner name cannot qualify a pair. Native Windows handheld support and future store choices need separate decisions.

## Source constraints and unknowns

- The platform definitions pin GNU addon linking to glibc 2.17. The x64 addon targets x86-64-v2. Establish the executable ISA, loader, kernel and highest imported symbol requirements independently. Musl uses distinct linkage. The reference Alpine smoke image adds libstdc++ and libgcc. No minimum musl version follows from that image.
- The macOS addon settings specify 12.0. The capture implementation distinguishes Quartz on 12 and 13. System audio requires 13 or newer. A separate optional on-device path has its own version 27 guard in the pin. Verify actual available APIs, hardware, permissions and denial paths separately. Neither a worker ping nor a denied microphone grants device coverage.
- Windows SDK 10.0.22621 is a build input. Windows 10 1809 is a system ConPTY threshold. The PowerShell installer checks for 5.1. A translated x64 shell can select x64 on ARM64. Require the native image and process architecture and verify the ProjFS fallback. These component constraints establish no product OS minimum.
- Record an approved minimum and supporting test result per OS revision, architecture, ISA, libc or runtime, device class and channel before claiming support. Include the oldest supported version, a newer host and a negative lower-boundary witness. Leave absent facts unresolved. Neither an ARM label nor a newer machine resolves a missing floor.

## Channel accounting

| Comparison surface | Rows | Scope |
| --- | ---: | --- |
| Release assets and build-service assets | 16 + 16 | Eight IDs on stable and canary. Verify track, version, architecture spelling, signature and digests independently. |
| Registry | 12 | Six native tags on two tracks. Stable maps to the default package tag. The Linux leaves do not select musl. |
| Prebuilt Nix and conditional formula | 4 + 4 | Stable review for non-musl Linux and macOS. Bind the original bytes, interpreter patch, installed executable and wrapper separately. A conditional formula job can do nothing. |
| Source review | 8 | Per-target pinned build and install obligations. Their applicability needs review in BR-088. |
| Proposed Bridge packages and conditional stores | 8 + 2 | Eight distribution forms above plus Windows MSIX only if approved. Verify channel rights, consumer prerequisites and actual installer behavior before publication. |

These **70 review rows** separate obligations and proposals. All remain blocked. They do not authorize channel activation. Compare target IDs in `BUILD.bazel` lines 16–51, `MODULE.bazel` lines 58–67, `scripts/ci-release-build-binaries.ts` lines 20–77 and `.github/workflows/ci.yml` lines 780–842 and 961–1145. Compare leaf metadata in `packages/natives/scripts/gen-npm-packages.ts` lines 51–58 and 81–103 with the loader, updater and actual CI tags at lines 1209 and 1244. Check `scripts/ci-build-upload.ts` lines 64–78, `scripts/ci-update-brew-formula.ts` lines 33–38, `nix/release.nix` lines 58–118 and CI lines 1348–1353 and 1501–1511.

All eight build legs declare the same Ubuntu 22.04 runner label. This says nothing about the number or identity of physical hosts. The separate installer job at lines 724–738 stages only linux-x64. The CLI smoke path declares 15 smoke calls, including worker probes. This is insufficient evidence of every installer, desktop session, microphone, entitlement or hardware path. Cross-check ELF interpreter detection in `scripts/host-detect.ts` against the OS markers used by the shell installer and build-service updater. Distinguish CPU as reported by the process from the physical architecture. Keep separate GNU and musl artifact directories, caches and receipts even when the addon basenames collide.

## Evidence to collect later

Before testing, bind revision, toolchain, lock, candidate and post-signing digests, channel, track, triple, approved floor, recipient rights, corresponding source, notices, SBOM and provenance. Verify signed checksums on Linux, Developer ID, nested code, notarization and quarantine on macOS, and timestamped Authenticode with the approved publisher on Windows. A checksum alone cannot establish signer identity. Conditional stores need a separate rights and entitlement decision. No signing material belongs in this record.

Both hosts verify selection, clean install, shell completion, launch, upgrade, interrupted update, rollback, preserved synthetic profile and uninstall. Compare the exact installed bytes and source offer for both the new and restored revision. Record changed effects, cancellation cleanup and tool output. Hold unknown permissions, skipped signing, missing evidence, emulation, unavailable hosts and unsupported optional hardware in their affected lanes. There is no deployment step.

## Reproduce BR-005

Use Python 3.11 or newer with the exact archive from the verification pin. Keep captures outside the checkout. The program reads archive bytes without running reference programs. It records 27 source digests.

```sh
python3 -I -B tests/acceptance/BR-005/verify.py --archive "$ARCHIVE"
python3 -I -B tests/acceptance/BR-005/verify.py --archive "$ARCHIVE" --rows > "$CAPTURE"
python3 -I -B tests/acceptance/BR-005/verify.py --archive "$ARCHIVE" --compare "$CAPTURE"
python3 -I -B tests/acceptance/BR-005/test_targets.py --archive "$ARCHIVE"
```

- **BR-005-P** compares build labels, triples, native routes, smoke, leaves and channels to the frozen [oracle](../../tests/acceptance/BR-005/oracle.json). Set digests use unique sorted strings with one UTF-8 LF per entry.
- **BR-005-N** exercises cross-build, unavailable or reused hosts, changed destination, stale source, skipped signature and unsupported device claims. The test helper `sample` supplies fictitious packet bytes for `--rehearse FILE`. Only the proposed package channel is rehearsed. The synthetic decision checks shape and equality. It cannot verify a real host, signer, independent identity or device.
- **BR-005-R** removes a target and interrupts a capture before restoring it. Require identical output after recovery.

Exit 0 means static agreement or synthetic consistency only. A gap returns 1 and invalid usage returns 2. Every path leaves release on hold. Drift in a source, floor, channel or accepted prerequisite requires reconciliation and fresh review.
