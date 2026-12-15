"""The Simplified Chinese catalog must cover every translatable string in the UI code.

These tests parse the sources instead of importing the Qt UI modules, so they run in the plain
unit-test environment where PySide6 is not installed.
"""

from __future__ import annotations

import ast
import pathlib

import pytest

from lumen import i18n
from lumen.zh_cn import CATALOG

PACKAGE = pathlib.Path(__file__).resolve().parents[2] / "lumen"
SKIP = {"i18n.py", "zh_cn.py"}

# Labels that reach tr() through variables or loops, so the literal-argument scan cannot see them.
DYNAMIC_LABELS = {
    # menus.py loop labels
    "Current File",
    "Off",
    "Playlist",
    "Never",
    "Always",
    "While Playing",
    "Keep Aspect Ratio",
    "Fill Window (Crop)",
    "Stretch to Window",
    "Original Size",
    "Default",
    # dialogs.py loop labels and combo items
    "Open",
    "Add to Playlist",
    "Preset...",
    "Flat",
    "Bass Boost",
    "Treble Boost",
    "Vocal",
    "Rock",
    "Pop",
    "Classical",
    "Movie",
    "Brightness",
    "Contrast",
    "Saturation",
    "Hue",
    "Gamma",
    "Reset",
    "Set A",
    "Set B",
    "Clear",
    "Left / Right",
    "Ctrl + Left / Right",
    "Shift + Left / Right",
    "Ctrl + Alt + Left / Right",
    "Same name as the video",
    "Names containing the video name",
    "Every subtitle in the folder",
    "Do not load automatically",
    # playlist.py
    "Add",
    "Del",
    "Sort",
    "Repeat: off",
    "Repeat: current file",
    "Repeat: playlist",
    "Close playlist (F6)",
    "Shuffle",
    # app.py state fragments and mode labels
    "Keep aspect ratio",
    "Fill window (crop)",
    "Stretch to window",
    "Original size",
    "On top: never",
    "On top: always",
    "On top: while playing",
    "Subtitle",
    "Audio",
    "Video",
    "on",
    "off",
    "show",
    "hide",
    "start",
    "end",
    "subtitle",
    "audio",
    "video",
    "sub",
    "default",
    "forced",
    "external",
    "Track",
    "hardware (%s)",
    "software",
}


def _calls(*names: str):
    for path in sorted(PACKAGE.glob("*.py")):
        if path.name in SKIP:
            continue
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in names:
                yield path.name, node


def _literal_keys(call, indices) -> list[str]:
    keys = []
    for index in indices:
        if index < len(call.args):
            arg = call.args[index]
            if isinstance(arg, ast.Constant) and isinstance(arg.value, str):
                keys.append(arg.value)
    return keys


def _node_of(filename: str, name: str):
    tree = ast.parse((PACKAGE / filename).read_text(encoding="utf-8"))
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == name for t in node.targets):
            return node.value
    raise AssertionError("%s not assigned in %s" % (name, filename))


def _assigned(filename: str, name: str):
    return ast.literal_eval(_node_of(filename, name))


def _dict_keys(filename: str, name: str) -> list[str]:
    node = _node_of(filename, name)
    assert isinstance(node, ast.Dict)
    return [key.value for key in node.keys if isinstance(key, ast.Constant) and isinstance(key.value, str)]


def test_tr_and_tn_keys_are_translated():
    missing = []
    for filename, call in _calls("tr", "tn"):
        indices = (0, 1) if call.func.id == "tn" else (0,)
        for key in _literal_keys(call, indices):
            if key not in CATALOG:
                missing.append((filename, call.lineno, key))
    assert not missing


def test_menu_labels_are_translated():
    missing = []
    for filename, call in _calls("_add", "_menu"):
        for key in _literal_keys(call, (1,)):
            if key not in CATALOG:
                missing.append((filename, call.lineno, key))
    assert not missing


def test_dynamic_label_sets_are_translated():
    langs = _assigned("menus.py", "LANGS")
    encodings = _assigned("menus.py", "ENCODINGS")
    eq_presets = _dict_keys("dialogs.py", "EQ_PRESETS")
    repeat_tips = _assigned("playlist.py", "_REPEAT_TIPS")
    extra = (
        set(DYNAMIC_LABELS)
        | set(langs.values())
        | {label for label, _code in encodings}
        | set(eq_presets)
        | set(repeat_tips.values())
    )
    assert [key for key in sorted(extra) if key not in CATALOG] == []


def test_catalog_values_are_non_empty_strings():
    bad = [(key, value) for key, value in CATALOG.items() if not isinstance(value, str) or not value.strip()]
    assert bad == []


def test_language_switch_changes_strings():
    try:
        i18n.set_language("en")
        assert i18n.language() == "en"
        assert i18n.tr("Open") == "Open"
        assert i18n.tn("%d item", "%d items", 1) == "1 item"
        assert i18n.tn("%d item", "%d items", 3) == "3 items"
        assert i18n.language_label("auto") == "Follow system"

        i18n.set_language("zh_CN")
        assert i18n.language() == "zh_CN"
        assert i18n.tr("Open") == "打开"
        assert i18n.tr("not a known key") == "not a known key"
        assert i18n.tn("%d item", "%d items", 1) == "1 项"
        assert i18n.tn("%d item", "%d items", 3) == "3 项"
        assert i18n.tr("Speed: %.1fx") % 1.5 == "速度：1.5x"
        assert i18n.tr("Shuffle: %s") % i18n.tr("on") == "随机播放：开"
        assert i18n.language_label("auto") == "跟随系统"
        assert i18n.language_label("en") == "English"
        assert i18n.language_label("zh_CN") == "简体中文"
    finally:
        i18n.set_language("en")


@pytest.mark.parametrize("preference", ["auto", "en", "zh_CN"])
def test_language_preferences_resolve(preference):
    assert i18n.resolve(preference) in ("en", "zh_CN")
