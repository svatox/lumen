# Contributing to Lumen

Thanks for wanting to help. Bug reports, fixes, and reports of "this is not how PotPlayer behaves" are
all welcome.

## Reporting a problem

Open an [issue](https://github.com/AliMilani/samovar-lite/issues/new/choose) (the upstream tracker) and include what the form asks
for. The text from **Ctrl+F1** (Playback/System Info, "Copy All") answers most of the questions about
your system and the file at once.

For security problems, see [SECURITY.md](SECURITY.md) instead of opening a public issue.

## Setting up

```sh
./install.sh --no-desktop
uv pip install --python .venv/bin/python pytest ruff
```

Run from the checkout with `.venv/bin/lumen`. It reads your normal settings
(`~/.config/lumen/settings.json`; an older `~/.config/samovar-lite/settings.json` is picked up if the
new file does not exist yet); point `XDG_CONFIG_HOME` somewhere else if you want a clean slate.

## Before you open a pull request

```sh
ruff check . && ruff format .        # style; CI fails on either
.venv/bin/python -m pytest           # unit tests, no display needed
.venv/bin/python tests/smoke.py      # drives the real window; needs ffmpeg and a display
```

Without a display, the smoke test runs under a virtual one, exactly as CI does:

```sh
QT_QPA_PLATFORM=xcb LIBGL_ALWAYS_SOFTWARE=1 xvfb-run -a -s "-screen 0 1920x1080x24" \
    .venv/bin/python tests/smoke.py
```

## What makes a change easy to merge

- **One topic per pull request**, with a description of what changes for the user.
- **Behaviour first.** When PotPlayer has an established behaviour for something, Lumen follows it
  unless Linux makes that impossible. Say so in the description if you deviate.
- **No third-party artwork beyond the bundled icon.** The application icon under `lumen/assets/` is the
  bundled exception. Every other glyph is drawn in `lumen/skin.py` from primitives. Do not add icons,
  skins or other assets taken from PotPlayer or anywhere else.
- **Tests** for logic that can be tested without a window (`tests/unit`), and a line in the smoke test
  when you fix something a user could see.
- **A changelog entry** under "Unreleased" in [CHANGELOG.md](CHANGELOG.md).
- Commit messages follow [Conventional Commits](https://www.conventionalcommits.org/)
  (`feat: ...`, `fix: ...`, `docs: ...`).

## Where things are

| File | What lives there |
|------|------------------|
| `lumen/app.py` | Main window, keyboard and mouse handling, every user action, entry point |
| `lumen/engine.py` | libmpv wrapper and the OpenGL video widget |
| `lumen/widgets.py` | Title bar, seek bar, volume bar, control row, on-screen display |
| `lumen/skin.py` | Colours, metrics, glyph drawing and the bundled app icon |
| `lumen/menus.py` | The right-click menu, rebuilt from live state each time it opens |
| `lumen/playlist.py` | Playlist panel |
| `lumen/dialogs.py` | Control panel, preferences and the small dialogs |
| `lumen/settings.py`, `lumen/util.py` | Settings file and helpers without Qt dependencies |
| `lumen/i18n.py`, `lumen/zh_cn.py` | Interface language selection and the Simplified Chinese catalog |

By contributing you agree that your work is licensed under the project's license,
[GPL-3.0-or-later](LICENSE).
