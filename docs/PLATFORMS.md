# Distribution matrix

## R1 standalone native targets

| Target | Rust triple | Candidate | Required checks |
| --- | --- | --- | --- |
| Linux glibc x64 | x86_64-unknown-linux-gnu | ELF tar archive | glibc floor, X11 and case sensitivity |
| Linux glibc arm64 | aarch64-unknown-linux-gnu | ELF tar archive | arm64 loaders, Wayland permissions and file locks |
| Linux musl x64 | x86_64-unknown-linux-musl | musl tar archive | Alpine loader, PTY and no glibc assumption |
| Linux musl arm64 | aarch64-unknown-linux-musl | musl tar archive | Alpine arm64, signals and certificate paths |
| macOS Intel | x86_64-apple-darwin | signed and notarized package | Intel host, minimum supported OS and APFS clone |
| macOS Apple Silicon | aarch64-apple-darwin | signed and notarized package | native arm64, microphone permission and APFS recovery |
| Windows x64 | x86_64-pc-windows-msvc | signed ZIP payload and MSIX where approved | Authenticode, ConPTY, paths and block cloning |
| Windows arm64 | aarch64-pc-windows-msvc | signed ARM64 payload and MSIX where approved | native ARM64 host, pipe handling and ProjFS fallback |

Runner labels are provisional. Confirm real OS, CPU, architecture and available capacity before scheduling. A Linux GNU host can prepare a musl build but final proof requires a real Alpine environment on matching hardware. Verify all optional desktop and isolation paths separately. Compare macOS 12/13 and 14+ capabilities where supported, X11 and Wayland portal with PipeWire, Windows UI Automation and unavailable hardware. Addon minimums do not establish whole-product minimums. Verify the six npm leaves separately, shell completions, source builds, Nix where applicable, managed installation, upgrade and rollback.

## After R1

| Channel | Prepare and test | Evidence before separate promotion |
| --- | --- | --- |
| iOS | Pinned macOS and Xcode, deterministic dependencies, Release simulator tests, physical-device matrix, unsigned archive | Isolated approved identity and profile, signed IPA export, entitlements, privacy declarations, build-number and digest check. [App Store Connect processing](https://developer.apple.com/help/app-store-connect/manage-builds/upload-builds/) and [TestFlight](https://developer.apple.com/testflight/) acceptance precede separate App Review, phased release and halt or corrective build |
| Android | Pinned JDK, SDK and verified wrapper, lint, emulator and physical devices, APK and AAB | [Separate upload and Play signing](https://developer.android.com/studio/publish/app-signing), version code and split APK identity, [internal track](https://support.google.com/googleplay/android-developer/answer/9845334?hl=en) readback, production review, rollout halt and higher-version recovery |
| Windows handheld | Decision required between current Windows on supported touch hardware and an [installable PWA](https://learn.microsoft.com/en-us/microsoft-edge/progressive-web-apps-chromium/landing/). Confirm device, OS, CPU, input, offline and suspend behavior | For native, validate [signed MSIX](https://learn.microsoft.com/en-us/windows/msix/package/signing-package-overview), identity, upgrade and optional [Store](https://learn.microsoft.com/en-us/windows/apps/publish/) certification. For PWA, verify browser install, service worker and offline rollback. No legacy mobile OS claim |
| Web | Immutable compressed assets with digest index, source revision, accessibility, cache controls and browser checks | Local staging validates headers, previous and new manifests, offline state, smoke, rollback, service-worker invalidation and serving digest. Deployments require separate approval |

[Microsoft ended Windows 10 Mobile support](https://learn.microsoft.com/en-us/lifecycle/announcements/windows-10-mobile-end-of-support) in 2019. Do not assume a legacy SDK or store. The supported form factor remains an explicit owner decision. No channel is currently qualified.

## Per-channel rights

Apply [license acceptance](LICENSING.md) independently to the actual distributed package, signing format, installation requirements and channel terms. Check each IPA, AAB and resulting APK split, desktop bundle, MSIX and web build. Apple permits [custom license agreements](https://developer.apple.com/help/app-store-connect/manage-app-information/provide-a-custom-license-agreement). That setting alone cannot resolve compatibility. Test the source and notice links for both promotion and rollback. A passing planning check does not qualify any store.
