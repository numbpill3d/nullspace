# NULLSPACE // 1-BIT

A **sway / SwayFX** session for coding and hacking. Ink on black, dithered.
Nine neutral greys, 4×4 Bayer grain instead of glow, and exactly one colour —
a dark violet that only appears when something is **urgent**.

![desktop](screenshots/desktop.png)

| tiled | welcome card (`Mod+/`) |
|---|---|
| ![tiled](screenshots/tiled.png) | ![welcome](screenshots/welcome.png) |

## Rules of the palette

```
void   #000000   panel  #070707   panel2 #101010   line #262626   grain #3a3a3a
dim    #5a5a5a   ink    #8c8c8c   text   #a6a6a6   bright #e6e6e6
omen   #7b3fe4   ONLY: urgent windows/workspaces, critical battery,
                 critical notifications, wrong lock password, ~1 in 12 title sweeps
```

Hot states get **brighter and denser dither**, never a hue. Focus is a grey edge.

## What's in it

- **Glyph panes** (`ns-glyphs`) — layer-shell ASCII windows pinned under your
  windows, all live data: block-digit clock, per-core waterfall, a torus whose
  spin follows CPU load, a TCP radar of real peers, Game of Life seeded by
  network packets, a memory defrag map, top processes, and the journal typed
  out as it arrives. They slow to 0.5 fps when windows cover the desktop.
  `Mod+D` toggles, `Mod+Shift+D` restarts.
- **Bar** — two waybars fed by `ns-bar`: CPU / mem / temp / net / battery
  sparklines on top; a journal ticker, ECG line (beat rate = CPU load), disk and
  load along the bottom. Dither tiles in `dither/` are the only texture.
- **Welcome card** (`ns-welcome`) — boot / keys / tools / config tabs, with a
  grey sweep across the title.
- `ns-drop` drop-down terminal, `ns-lock`, `ns-power`, `ns-shot`,
  generated wallpaper (`src/wallpaper.py`: moon, tower, figure, 8×8 Bayer).

## Performance

Built for a Surface Go 3 (UHD 615). SwayFX blur is **off**: a two-pass blur
re-ran on every bar/pane redraw and was the main source of lag. Shadows and
inactive dimming stay. Pane chrome and the radar dial are drawn once and cached,
and the panes and bar feeds run at `nice 10` so they never take CPU from real apps.
`NS_GLYPHS_PROF=1 ns-glyphs` prints per-pane render time.

## Keys (highlights)

| key | does |
|---|---|
| `Mod+/` | welcome card |
| `Mod+Return` · `Mod+Space` · ``Mod+` `` | terminal · launcher · drop-down terminal |
| `Mod+1…0` | workspaces `sh src www net ops log lab vm tmp null` |
| `Mod+H/J/K/L` | focus (shift = move) |
| `Mod+W` · `Mod+S` · `Mod+E` | tabbed · stacked · toggle split |
| `Mod+D` · `Mod+Shift+D` | toggle · restart glyph panes |
| `Mod+Shift+V` | clipboard history |
| `Mod+Escape` · `Mod+Shift+E` | lock · power menu |

## Layout

```
home/
  .config/nullspace/      sway config + fx includes, waybar, foot, fuzzel, mako,
                          dither tiles, wallpaper + generator, PALETTE
  .config/sway/config     just includes the NULLSPACE config
  .local/bin/             nullspace-session, ns-*
  nullspace-setup.sh      (sudo) sway, portals, optional SwayFX, session entry
system/nullspace.desktop  login-screen entry → /usr/share/wayland-sessions/
screenshots/
install.sh                symlink (or copy) everything into $HOME
sync.sh                   pull the live files back into the repo
```

## Install

```sh
./install.sh
sudo cp system/nullspace.desktop /usr/share/wayland-sessions/
```

Needs: `sway` (or `swayfx` — picked automatically at login), `waybar`, `foot`,
`fuzzel`, `mako`, `swayidle`, `swaylock`, `cliphist`, `grim`/`slurp`,
Python 3 with PyGObject + `gtk-layer-shell` + numpy, and JetBrainsMono Nerd Font.
Startup also calls `mc-session plasma` from the companion
[MANIACRUCIBLE](../maniacrucible) niri rice to undo its light styling; it's
harmless if that's missing.
