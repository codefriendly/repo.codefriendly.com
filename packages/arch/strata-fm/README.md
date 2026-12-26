# Strata source package

The package name is `strata-fm`. The command and desktop application remain
`strata` and Strata. The recipe uses a checksummed stable release archive and
retains attribution to the AUR `strata-fm-git` recipe.

From the repository root, run:

```bash
scripts/build arch strata-fm --output /tmp/strata-build
```

This command needs Docker, not host build dependencies or sudo prompts.
The build does not sign, upload, or publish anything.

## Features and licensing

This package disables upstream's default `rar` feature. RAR extraction and CBR
cover previews are unavailable; PDF and other archive previews remain available.
The build, tests, and Rust license report use `--no-default-features`.

Strata 1.5.1 uses Rune instead of GTK and uses Darkline's `reader-core` instead of
Poppler. The Rune UI can render on the CPU when Vulkan is unavailable. Rune
plays audio without GStreamer; some previews still need FFmpeg, and audio
playback needs PulseAudio (including `pipewire-pulse`) or ALSA. Strata and the
new UI and PDF code use permissive licenses; the previous Poppler/GPL terms are
not carried forward to this binary.

The compiled Luau runtime can load the five plugins installed by this package
and ones you install separately. None of the bundled plugins are enabled by
default. Community plugins and integrations are managed in Settings and are
not pacman-owned. KDE Connect and LocalSend integrations, previously bundled
upstream, are now available from the community list. The install-source marker
still identifies `strata-fm` as pacman-managed; the in-app updater cannot replace
the package-owned binary. File-manager and portal integration remain per-user
opt-ins.

Each build exports a matching `.src.tar.zst` archive beside the binary package.
It includes the application workspace, locked vendored Cargo dependencies
(including Git-pinned Rune, Darkline and patched Hayro/zune-jpeg crates), the
Rune and Darkline root notices, and the exact package recipe. The vendor tree
retains optional dependencies for the full lockfile, including UnRAR, but the
build does not compile them. The Rune font notices are included separately;
Strata uses its own fonts rather than embedding Rune's Inter and IBM Plex Mono
in the release binary. Publish the source archive with the binary. Do not
treat the generated Rust report alone as complete source delivery.

Cargo's vendor tree also carries Rune Kit's unused RaTeX WebAssembly and KaTeX
font pack. The Strata build does not enable Rune Kit's `math` feature. The source
archive includes their notices but does not bundle the separate regeneration
workspace; see Rune at `13c3fb5fa7fa2832750038710c40b3d07cf7cb9c`,
[`tools/ratex-math-wasm/` and its `Cargo.lock`](https://github.com/anomalyco/rune/tree/13c3fb5fa7fa2832750038710c40b3d07cf7cb9c/tools/ratex-math-wasm).
RaTeX's mhchem tables derive from KaTeX's MIT adaptation of the Apache-2.0
MathJax extension (copyright 2011–2015 The MathJax Consortium and 2015–2018
Martin Hensel; license text in `data/licenses/MathJax-Apache-2.0.txt`).
Review this source-only distribution before publication.

To rebuild from the source archive on Arch Linux, extract it into an empty
directory. Run these commands there. Dependency installation needs sudo.

```bash
mkdir src
cp -a strata-1.5.1 src/
cp README.md Rune-LICENSE Darkline-LICENSE-{MIT,APACHE} src/
makepkg --noextract --clean --syncdeps --noconfirm
```

`--noextract` retains the supplied vendored dependencies and generated notices.
The build and tests run with Cargo's frozen mode.

## Automated checks

- `prepare()` compares the application and bundled-asset notice files with
  `license-files.sha256`. A changed, missing, or added file stops the build.
- Cargo fetches the locked dependencies before compilation. The build and tests
  use `--frozen`, so they cannot change the lockfile or fetch missing dependencies.
- `cargo-about` generates `RUST-LICENSES.md` for the selected native dependency
  graph. `about.toml` defines the reviewed license choices; unaccepted licenses
  stop the build. Checksum-verified clarifications retrieve omitted notices
  from the crate's published Git commit. `rust-licenses.py` preserves the
  notices and rejects unreviewed generic fallbacks.
- `check()` validates the desktop entry, checks the release version and verifies
  that the release dependency graph does not include UnRAR. It runs the
  workspace's ordinary Rust tests in the documented headless environment with
  an isolated home and software Vulkan for GPU-rendering tests. The separate
  compositor and scripted QA suites are not run
  in packaging.
- `package()` installs the application, asset and generated Rust notices. It
  exports the source archive and its checksum; the builder exports metadata,
  a file inventory, a checksum and an advisory Namcap report.

## Updates

Update `pkgver` and the source archive checksum. Regenerate `.SRCINFO`, then run
the same build command. Do not refresh `license-files.sha256` just to pass a
failed build. Review changed notice text or a new bundled component first.
Changes outside the Rust license policy also require review. This gate does not
establish that upstream metadata is complete or replace a source-code audit.

The UnRAR notice remains installed because the upstream third-party summary
links to it. No UnRAR code is compiled into this build. Each architecture still
needs its own native build test.
