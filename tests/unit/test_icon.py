"""The bundled application icon must cover every size the installer and runtime use."""

from __future__ import annotations

import ast
import pathlib
import struct

ROOT = pathlib.Path(__file__).resolve().parents[2]
ASSETS = ROOT / "lumen" / "assets"
SIZES = (16, 22, 24, 32, 36, 48, 64, 72, 96, 128, 192, 256, 512)


def _png_size(path: pathlib.Path) -> tuple[int, int]:
    data = path.read_bytes()[:24]
    assert data[:8] == b"\x89PNG\r\n\x1a\n", path
    return struct.unpack(">II", data[16:24])


def _assigned_in(filename: str, name: str):
    tree = ast.parse((ROOT / filename).read_text(encoding="utf-8"))
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == name for t in node.targets):
            return ast.literal_eval(node.value)
    raise AssertionError("%s not assigned in %s" % (name, filename))


def test_master_icon_exists_and_is_square():
    width, height = _png_size(ASSETS / "app-icon.png")
    assert width == height
    assert width >= 512


def test_every_installed_size_exists_and_matches():
    for size in SIZES:
        path = ASSETS / "icons" / ("%d.png" % size)
        assert path.exists(), path
        assert _png_size(path) == (size, size)


def test_installer_ships_every_size():
    script = (ROOT / "install.sh").read_text(encoding="utf-8")
    line = next(line for line in script.splitlines() if line.startswith('ICON_SIZES="'))
    sizes = tuple(int(item) for item in line.split('"')[1].split())
    assert sizes == SIZES


def test_runtime_and_installer_size_lists_match():
    assert tuple(_assigned_in("lumen/skin.py", "APP_ICON_SIZES")) == SIZES
