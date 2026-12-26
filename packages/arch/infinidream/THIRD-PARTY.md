# Third-party material in infinidream

infinidream itself is distributed under GPL-2.0 (upstream `LICENSE`, "GPL-2.0"
on GitHub; most source files carry no header, and a few inherited
Electric Sheep files say "version 2 or any later version"). This package
declares it as GPL-2.0-only. The upstream copyright holder is e-dream, inc.

License texts for the identifiers below are in `/usr/share/licenses/spdx/`
(Arch `licenses` package), except the OFL, which `ttf-lato` installs.

## Bundled in this package

- **Dear ImGui** (compiled in) - MIT. Copyright (c) 2014-2026 Omar Cornut.
  Full text: `imgui-LICENSE.txt` in this directory.
- **On-screen-display and keyboard-help icons** (`osd-*.png`, `play-*.png`,
  `keys-arrows.png`, `keys-speed.png`), drawn from icon sets as documented in
  upstream `client_generic/osd-icons/README.md`:
  - Font Awesome Free 5 (Fa* icons) - CC-BY-4.0, https://fontawesome.com.
    Changes: stretched, recoloured and rasterised. The arrow-key illustration
    uses Font Awesome thumbs and step arrows.
  - Lucide (Lu* icons and Repeat) - ISC, https://lucide.dev. The speed-key
    illustration uses Lucide's turtle and rabbit.
  - Material icons (replay_10 / forward_10, redrawn) - Apache-2.0,
    https://github.com/google/material-design-icons. Digits are outlines of
    Lato Black.
  - FlyingBird and PlaylistPlay are upstream's own drawings; the play
    triangle in PlaylistPlay is Font Awesome's, CC-BY-4.0.

## Not bundled

- **Lato Regular** (OFL-1.1, copyright 2011-2015 tyPoland Lukasz Dziedzic,
  Reserved Font Name "Lato") is provided by Arch's `ttf-lato`, which
  ships the OFL text. `/usr/lib/infinidream/Lato-Regular.ttf` is a symlink to it.
