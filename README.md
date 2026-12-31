# CodeFriendly package repository

Packaging sources, maintenance tools, and the website for the CodeFriendly
package repository at `repo.codefriendly.com`.

- `packages/arch/<pkgbase>/` — Arch Linux packaging sources.
- `packages/arch/.nvchecker.toml` — upstream version checks for Arch packages.
- `scripts/` — adoption, AUR publication, and local regression tests.
- `site/` — the static repository landing page.

Packages here are not necessarily published to the AUR or the binary repository.
Inclusion does not imply that CodeFriendly is the current AUR maintainer.

## Arch packages

<!-- package-catalog:start -->
| Package | Install method | Command |
| --- | --- | --- |
| [cliamp](packages/arch/cliamp) | Signed binary repository | `sudo pacman -S cliamp` |
| [connectiq-sdk-manager](packages/arch/connectiq-sdk-manager) | [Recipe — build locally](https://repo.codefriendly.com/packages.html#local-build) | `makepkg -si` |
| [cua-hyprland-plugin-cachyos](packages/arch/cua-hyprland-plugin-cachyos) | Signed binary repository | `sudo pacman -S cua-hyprland-plugin-cachyos` |
| [elephant](packages/arch/elephant) | Signed binary repository (25 split packages) | `sudo pacman -S elephant-all` |
| [herdr](packages/arch/herdr) | Signed binary repository | `sudo pacman -S herdr` |
| [herdr-core](packages/arch/herdr-core) | Signed binary repository | `sudo pacman -S herdr-core` |
| [herdr-desktop](packages/arch/herdr-desktop) | Signed binary repository | `sudo pacman -S herdr-desktop` |
| [infinidream](packages/arch/infinidream) | Signed binary repository | `sudo pacman -S infinidream` |
| [monstar](packages/arch/monstar) | Signed binary repository | `sudo pacman -S monstar` |
| [omasnap](packages/arch/omasnap) | Signed binary repository | `sudo pacman -S omasnap` |
| [omasnap](packages/arch/omasnap) | [AUR — build locally](https://aur.archlinux.org/packages/omasnap) | `paru -S omasnap` |
| [pangolin](packages/arch/pangolin) | Signed binary repository | `sudo pacman -S pangolin` |
| [rar](packages/arch/rar) | [Recipe — build locally](https://repo.codefriendly.com/packages.html#local-build) | `makepkg -si` |
| [remanager](packages/arch/remanager) | Signed binary repository | `sudo pacman -S remanager` |
| [sononym](packages/arch/sononym) | [AUR — build locally](https://aur.archlinux.org/packages/sononym) | `paru -S sononym` |
| [strata-fm](packages/arch/strata-fm) | Signed binary repository | `sudo pacman -S strata-fm` |
| [whelk](packages/arch/whelk) | Signed binary repository | `sudo pacman -S whelk` |
| [whelk](packages/arch/whelk) | [AUR — build locally](https://aur.archlinux.org/packages/whelk) | `paru -S whelk` |
| [whelk-backgrounds](packages/arch/whelk-backgrounds) | Signed binary repository | `sudo pacman -S whelk-backgrounds` |
| [whelk-backgrounds](packages/arch/whelk-backgrounds) | [AUR — build locally](https://aur.archlinux.org/packages/whelk-backgrounds) | `paru -S whelk-backgrounds` |
| [whelk-shell](packages/arch/whelk-shell) | Signed binary repository | `sudo pacman -S whelk-shell` |
| [whelk-shell](packages/arch/whelk-shell) | [AUR — build locally](https://aur.archlinux.org/packages/whelk-shell) | `paru -S whelk-shell` |
| [zelcore](packages/arch/zelcore) | [Recipe — build locally](https://repo.codefriendly.com/packages.html#local-build) | `makepkg -si` |
<!-- package-catalog:end -->

Configure the [signed binary repository](https://repo.codefriendly.com/#arch)
before using its pacman command. AUR commands require an AUR helper such as
`paru` and build locally; review the recipe before building.

Only Sononym is currently maintained by CodeFriendly on AUR. Its vendor license
does not permit us to redistribute the application, so no Sononym binary is hosted.

Recipe packages build locally with `makepkg -si` from their package directory.
Their licenses prohibit redistribution, so each build downloads the software
from its vendor. See the [build instructions](https://repo.codefriendly.com/packages.html#local-build).

Other directories under [`packages/arch/`](packages/arch/) are **recipe only**:
their publication targets have not been reviewed. Debug packages are not hosted.
Versions here may differ from those published in Arch repositories or the AUR.

Publication targets and released versions are recorded in
[`packages/arch/manifest.toml`](packages/arch/manifest.toml). Regenerate the site
and this table with `npm --prefix site run build`; check the generated HTML,
README table and CSS with `npm --prefix site run check`. See the
[website build instructions](site/README.md) for prerequisites and templates.

## Repository website

The Jinja templates and source assets live in [`site/`](site/README.md).
Build output goes into ignored `site/dist/` for preview and deployment.
The home page documents repository setup. The Packages page has separate
repository and AUR sections, with downloads, signatures and source links.
Page publication is separate from package publication and requires explicit approval.

## Contributing

See [MAINTAINING.md](MAINTAINING.md) for maintenance and publishing instructions.

## License

CodeFriendly-authored tooling and documentation are available under the
[MIT License](LICENSE). See [NOTICE.md](NOTICE.md) for third-party material.
