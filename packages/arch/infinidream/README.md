# infinidream source package

Built from the upstream `0.17.6` tag of https://github.com/e-dream-ai/client
with its Dear ImGui submodule (MIT) at the pinned commit.
Upstream's Linux release is an AppImage; this recipe builds from source against
Arch's own FFmpeg, OpenSSL, curl and Vulkan libraries instead.

- Upstream has no install rules and loads its assets relative to the working
  directory, so the program is installed in `/usr/lib/infinidream/` and
  `/usr/bin/infinidream` is a wrapper that changes into that directory.
- Tag archives contain no git metadata, so the version is passed as
  `-DAPP_VERSION`.
- libdecor is a hard dependency: with Wayland enabled but libdecor absent,
  upstream's DisplayVulkan.cpp references members the header only declares
  under HAVE_LIBDECOR, and compilation fails.
- vcpkg and the macOS/Windows submodules are not used.
- `infinidream-icons.tar.gz` holds `icons/infinidream-<size>.png`, prebuilt from upstream's 1024x1024
  `Runtime/logo.png` (sha256 514e2638...3364) with
  `magick logo.png -filter Lanczos -resize <n>x<n> -strip PNG32:infinidream-<n>.png`
  for each standard hicolor size (16-512). hicolor has no 1024x1024 directory,
  so the original is installed only as a runtime asset, not a desktop icon.
- Lato Regular (OFL-1.1) is not bundled: `ttf-lato` provides the same
  version (2.015) with its license, and `Lato-Regular.ttf` is a symlink to it.
  Upstream's copy is skipped. The HUD uses the symlinked font; Settings and
  the sign-in wizard use it if no preferred system font is found.
- License: GPL-2.0-only. Upstream's `LICENSE` is GPLv2 with no "or later" grant
  for most files. Arch's ffmpeg (GPL-3.0-only) and OpenSSL (Apache-2.0) are
  system libraries linked at runtime; a hosted binary has not had a legal review (the owner chose to host it). See `THIRD-PARTY.md` for bundled assets and their attributions.

## Corresponding source

Distribute `infinidream-0.17.6-1.src.tar.zst` next to the binary package. It
contains the unmodified upstream tag archive and Dear ImGui archive, the
prebuilt icon archive, and this recipe. The upstream tag contains macOS-only
Sparkle files that are not built or installed; their license is included in
the source bundle. No patches are applied. Extract it, then run `makepkg` as a
non-root user in that directory to rebuild.
