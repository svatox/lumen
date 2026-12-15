![Lumen icon](docs/images/icon-128.png)

# Lumen · 流明

A PotPlayer-style media player for Linux. Drop a video on it, load a subtitle, forget about codecs.

[简体中文](README.md) | **English**

[![License: GPL-3.0-or-later](https://img.shields.io/badge/license-GPL--3.0--or--later-blue)](LICENSE) ![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue) ![Linux (Wayland & X11)](https://img.shields.io/badge/platform-Linux%20(Wayland%20%26%20X11)-lightgrey)

![Lumen playing a video with a Persian subtitle and the playlist open](docs/images/screenshot-en.png)

Lumen gives Linux the player many people miss after leaving Windows: the compact dark window, the
mouse habits (click to pause, double-click for full screen, wheel for volume, drag to move), the
right-click menu with everything in it, and the keyboard shortcuts your fingers already know.
Playback is done by [libmpv](https://mpv.io), so it plays whatever mpv plays, with hardware decoding
and proper subtitle rendering. The window and controls are Qt 6.

Lumen (流明) is a renamed, Chinese-localized fork of [Samovar Lite](https://github.com/AliMilani/samovar-lite)
by Ali Milani. The original project, its code and documentation are his work; this fork adds the
Simplified Chinese interface (with a Chinese-first README), a new name and a new icon. The Chinese
interface is shown in [README.md](README.md).

## Features

- **Drop to play.** Drop files, folders or URLs on the window. Drop a subtitle on a playing video to
  load it. Hold Ctrl, or drop on the playlist, to queue instead.
- **Subtitles that just work.** A subtitle next to the video loads by itself. UTF-8 is read as UTF-8,
  everything else as Windows-1256 (Arabic/Persian) by default, switchable from the menu. Sync, size and
  position have shortcuts; a second subtitle can be shown at the same time.
- **English and 简体中文 interface.** Follows the system language by default; switch under
  Preferences > General > Interface language. Qt's file dialogs and buttons are translated too.
- **Familiar controls.** About a hundred PotPlayer-compatible shortcuts, which keep working while a
  non-Latin keyboard layout is active.
- **Playlist** that queues the other episodes of a show automatically, with repeat and shuffle.
- **Remembers where you stopped** in every file.
- **Control panel** with a 10-band equalizer, picture controls, subtitle and speed sliders.
- **Full screen done right**: controls, title bar and playlist appear at the screen edges; subtitles
  move out of the way of the controls.
- Frame stepping, A-B repeat, speed control, chapters, zoom and pan, rotation, aspect ratios,
  screenshots to file or clipboard, audio and subtitle stream selection, audio output selection.
- Native **Wayland** and **X11**. A second launch hands its files to the window that is already open.

## Install

On Ubuntu or Debian:

```sh
git clone https://github.com/svatox/lumen.git
cd lumen
./install.sh
```

That builds a private Python environment in the folder, adds a `lumen` command and a menu entry with
"Open With" support. Nothing is installed system-wide, except that the script asks for `sudo` once if
the libmpv library is missing. `./install.sh --remove` undoes it.

Other distributions: install Python 3.10+, libmpv (`mpv-libs`, `libmpv`, `mpv` depending on the
distribution) and run the same script; or build a wheel (`uv build`, or `pipx run build`) and install
it with `pipx install <wheel>`.

Installing Lumen also removes the old `samovar-lite` command, menu entry and icons. Settings from
Samovar Lite (`~/.config/samovar-lite/settings.json`) are picked up on first launch and saved under
`~/.config/lumen/`; the old file is left in place.

## Use

```sh
lumen                      # empty window: drop something on it
lumen movie.mkv            # play a file
lumen movie.mkv subs.srt   # ... with a specific subtitle
lumen ~/Videos/Show/       # queue a folder
lumen https://...          # play a URL (sites like YouTube need yt-dlp)
```

Options: `-f` full screen, `--x11` run through XWayland (enables always-on-top), `--new` open a second
window, `--verbose` print engine messages.

**Mouse on the video:** click = play/pause, double-click = full screen, drag = move the window,
wheel = volume, middle click = full screen, right click = menu, back/forward buttons = previous/next
file. In full screen, move to the bottom edge for the controls, the top edge for the title bar and the
right edge for the playlist.

<details>
<summary><b>Keyboard shortcuts</b></summary>

| Keys | Action |
|------|--------|
| Space | Play / pause |
| Enter | Full screen (Esc leaves) |
| Left / Right | Seek 5 s (Ctrl: 30 s, Shift: 1 min, Ctrl+Alt: 5 min) |
| Up / Down | Volume; M mutes |
| PgUp / PgDn | Previous / next file (Shift: chapter) |
| Backspace | Play from the beginning |
| F / D | Next / previous frame |
| C / X / Z | Faster / slower / normal speed |
| G | Go to time |
| [ &nbsp; ] &nbsp; \ | A-B repeat: start, end, clear |
| , &nbsp; . &nbsp; / | Subtitle sync -0.5 s / +0.5 s / reset |
| Shift+, &nbsp; Shift+. &nbsp; Shift+/ | Audio sync -0.05 s / +0.05 s / reset |
| Alt+O | Load subtitle |
| Alt+H / Alt+L / L | Hide subtitles / next subtitle / subtitle menu |
| A / Shift+A | Audio stream menu / next audio stream |
| Alt+PgUp, Alt+PgDn, Alt+Up, Alt+Down | Subtitle size and position |
| Ctrl+O, F3 / F2 / Ctrl+U | Open files / folder / URL |
| F4 | Close playback |
| F5 / F6 / F7 | Preferences / playlist / control panel |
| Tab / Ctrl+F1 | Playback info overlay / full info window |
| Ctrl+E, Ctrl+C | Save / copy the current frame (Ctrl+Alt: with subtitles) |
| 1 2 3 4 | Window size 50 / 100 / 150 / 200 % |
| W E, R T, Y U, I O, Q | Brightness, contrast, saturation, hue, reset |
| Numpad 9 1 / 4 6 8 2 / 5 | Zoom / pan / reset |
| Alt+K, Ctrl+Z, Ctrl+V | Rotate, flip horizontally, flip vertically |
| Ctrl+T | Always on top |
| Ctrl+Q, Alt+F4 | Exit |

</details>

Settings are stored in `~/.config/lumen/settings.json`.

## Limits

- **Always on top** does not exist on native Wayland. Start with `--x11`, or switch it on under
  Preferences > General.
- Window position is not restored on Wayland; the compositor places windows.
- Not implemented: skins, filter management, TV and capture devices, 3D, bookmarks, and media-key
  control while the window is not focused (MPRIS).
- Tested on Ubuntu with GNOME on Wayland and under X11. Other desktops should work but are less
  travelled; issues in the base player can go to
  [upstream Samovar Lite](https://github.com/AliMilani/samovar-lite/issues).

## Troubleshooting

- **Hardware decoding** uses copy-back decoders, which work on every GPU and session type. With
  Intel or AMD graphics VA-API is tried first. If the badge in the control bar says `S/W`, or a laptop
  wakes its NVIDIA GPU for video, install the VA-API driver (`sudo apt install intel-media-va-driver`
  on Intel).
- **Black horizontal stripes on Intel graphics.** Mesa's Intel driver can corrupt the lookup textures
  of mpv's high-quality scalers when the video size changes. Lumen avoids those scalers on Intel
  renderers; `LUMEN_NO_GPU_WORKAROUNDS=1` turns that off if you want mpv's defaults back.
- **libmpv** is taken from the system (`sudo apt install libmpv2`). `LUMEN_LIBMPV=/path/to/libmpv.so.2`
  selects a specific build.
- `lumen --verbose` prints engine messages; Ctrl+F1 shows the most recent ones.
- The old `SAMOVAR_LITE_*` environment variable spellings are still accepted.

## Development

```sh
./install.sh --no-desktop                    # environment only
uv pip install --python .venv/bin/python pytest ruff   # or: .venv/bin/python -m pip install pytest ruff
.venv/bin/python -m pytest                   # unit tests
.venv/bin/python tests/smoke.py              # end-to-end test, drives the real window
ruff check . && ruff format --check .
```

The code is small: `lumen/app.py` is the window and its actions, `engine.py` wraps libmpv and
renders into an OpenGL widget, `widgets.py` and `skin.py` draw the controls, `menus.py`, `playlist.py`
and `dialogs.py` are what their names say, and `i18n.py` / `zh_cn.py` hold the interface language
selection and its Simplified Chinese catalog. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License and credits

Lumen is free software under the [GNU General Public License, version 3 or later](LICENSE). It is a
renamed fork of [Samovar Lite](https://github.com/AliMilani/samovar-lite) by Ali Milani; the original
copyright and license are unchanged. The "Lumen" / "流明" name, the Simplified Chinese translation and
the application artwork added in this fork are not part of the upstream project.

It stands on [mpv](https://mpv.io) and [FFmpeg](https://ffmpeg.org) for playback,
[Qt for Python](https://doc.qt.io/qtforpython-6/) for the interface and
[python-mpv](https://github.com/jaseg/python-mpv) to connect the two.

Lumen is an independent project. It is not affiliated with or endorsed by Kakao Corp.; PotPlayer is
their product and trademark, mentioned here only to describe what Lumen feels like to use. All
controls are drawn by the project's own code.
