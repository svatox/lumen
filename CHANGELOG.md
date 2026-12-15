# Changelog

All notable changes to Lumen (formerly Samovar Lite) are recorded here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- English and Simplified Chinese interface. The language follows the system locale by default and
  can be changed under Preferences > General > Interface language; the switch applies immediately,
  including the playlists, dialogs, OSD messages and menus. Qt's own file dialogs and standard
  buttons use Qt's bundled `qtbase_zh_CN` translation.
- Unit tests that keep the Simplified Chinese catalog in sync with the UI strings, and smoke-test
  checks for switching languages at runtime.

### Changed

- New application icon (green play tile), bundled as a 1024 px master plus 13 exact sizes
  (16-512 px) instead of being drawn at run time, and installed into every hicolor size.
- The custom title bar now shows the application mark before the "Lumen" menu label.
- Bilingual READMEs: `README.md` is now Simplified Chinese (the default), with `README.en.md` for
  English; both use fresh Lumen screenshots (`docs/images/screenshot-zh.png`,
  `docs/images/screenshot-en.png`). The old Samovar Lite screenshot and animated demo were removed.
- Renamed the application from Samovar Lite to **Lumen (流明)**: window title, title bar and idle
  logo, About dialog, desktop entry (`lumen.desktop`), command (`lumen`), Python package and
  distribution (`lumen`, `lumen-player`), configuration folder (`~/.config/lumen`, migrating
  `~/.config/samovar-lite/settings.json` and the earlier `fast-pot-player` settings), icon theme
  name (`lumen`) and D-Bus names. The installer removes the old command, menu entry and icons.
  Upstream attribution is kept in the About dialog, README, LICENSE and the changelog below.

### Fixed

- Window, dock and Alt-Tab icon: a multi-size `QIcon` is now used, so the window's `_NET_WM_ICON` is
  populated (a single 256 px pixmap left it empty).
- The application-menu icon: `install.sh` now installs all icon sizes and refreshes the user icon
  cache with `gtk-update-icon-cache`, so `lumen` resolves in the icon theme immediately.

## [1.0.0] - 2026-10-09

First public release.

### Added

- Frameless dark player window with title bar, seek bar, volume bar and control row, drawn entirely
  by the application; idle screen; application icon.
- Playback through libmpv with copy-back hardware decoding (VA-API or NVDEC, chosen by the GPU that
  draws the window) and software fallback.
- Drag and drop of files, folders, URLs and subtitles; Ctrl+drop and drops on the playlist queue.
- Subtitles: automatic loading of files next to the video, UTF-8 detection with a configurable
  fallback code page (Windows-1256 by default), sync, size and position controls, secondary subtitle,
  encoding menu.
- PotPlayer-compatible keyboard shortcuts that also work with non-Latin keyboard layouts, and mouse
  actions on the video (click, double-click, drag, wheel, middle and side buttons).
- Right-click menu covering opening, playback, subtitles, video, audio, capture and window options.
- Playlist panel with automatic queuing of similar files, sorting, repeat modes and shuffle.
- Full screen with controls, title bar and playlist appearing at the screen edges, and subtitles that
  move above the controls.
- Control panel (10-band equalizer, picture, subtitles, speed), preferences, go-to-time, URL and
  information dialogs; playback information overlay.
- Per-file resume, recent files, window auto-fit to the video, screenshots to file and clipboard.
- Single-instance behaviour: a second launch hands its files to the running window.
- Screen-saver inhibition while a video plays.
- `install.sh` for a per-user installation with a menu entry.

### Fixed

- Black horizontal stripes on Intel graphics after the video size changed, by avoiding scalers that
  need lookup textures on Mesa's Intel driver.
- Window left at the wrong size when a file opened while a full-screen transition was in progress
  on Wayland.

[Unreleased]: https://github.com/AliMilani/samovar-lite/compare/v1.0.0...HEAD
[1.0.0]: https://github.com/AliMilani/samovar-lite/releases/tag/v1.0.0
