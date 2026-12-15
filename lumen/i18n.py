"""Interface language handling: English source strings plus a Simplified Chinese catalog.

The interface is built imperatively and much of it is hand-drawn, so a plain string catalog keyed
by the English source text is simpler than Qt's .ts/.qm tooling.  Qt's own strings (file dialogs,
standard buttons) are translated by loading Qt's bundled ``qtbase_zh_CN`` catalog.

This module deliberately imports Qt lazily: the catalog helpers also work in unit tests that do
not install Qt, where ``auto`` falls back to the process locale from the environment.
"""

from __future__ import annotations

import os

AUTO = "auto"
ENGLISH = "en"
CHINESE = "zh_CN"

# Preferences choices: (setting value, English label, Chinese label).  Language names are shown in
# their own language, so only "Follow system" has to be translated.
LANGUAGES = (
    (AUTO, "Follow system", "跟随系统"),
    (ENGLISH, "English", "English"),
    (CHINESE, "简体中文", "简体中文"),
)

_catalog: dict[str, str] = {}
_language = ENGLISH
_qt_translator = None


def _system_language() -> str:
    try:
        from PySide6.QtCore import QLocale

        name = QLocale.system().name()
    except Exception:
        name = os.environ.get("LC_ALL") or os.environ.get("LC_MESSAGES") or os.environ.get("LANG") or ""
    return CHINESE if name.lower().startswith("zh") else ENGLISH


def resolve(preference: str) -> str:
    """Map the stored preference (auto / en / zh_CN) to the language to display."""
    if preference in (ENGLISH, CHINESE):
        return preference
    return _system_language()


def _install_qt_translator():
    """Load Qt's own Chinese catalog so standard dialogs and buttons are translated too."""
    global _qt_translator
    try:
        from PySide6.QtCore import QCoreApplication, QLibraryInfo, QTranslator
    except ImportError:
        return
    app = QCoreApplication.instance()
    if app is None:
        return
    if _qt_translator is not None:
        app.removeTranslator(_qt_translator)
        _qt_translator = None
    if _language != CHINESE:
        return
    translator = QTranslator(app)
    path = QLibraryInfo.path(QLibraryInfo.LibraryPath.TranslationsPath)
    if translator.load("qtbase_zh_CN", path):
        app.installTranslator(translator)
        _qt_translator = translator


def set_language(preference: str) -> str:
    """Activate the interface language and Qt's translations for it; returns the active code."""
    global _catalog, _language
    _language = resolve(preference)
    if _language == CHINESE:
        from .zh_cn import CATALOG

        _catalog = CATALOG
    else:
        _catalog = {}
    _install_qt_translator()
    return _language


def language() -> str:
    """The active interface language code (``"en"`` or ``"zh_CN"``)."""
    return _language


def language_label(value: str) -> str:
    """Native label for a language preference value, in the active interface language."""
    for code, english, chinese in LANGUAGES:
        if code == value:
            return chinese if _language == CHINESE else english
    return value


def tr(text: str) -> str:
    """Translate one English source string; anything unknown falls back to the source."""
    return _catalog.get(text, text)


def tn(singular: str, plural: str, count: int) -> str:
    """Translate and format a count-dependent message (``"%d item"`` / ``"%d items"``)."""
    return tr(singular if count == 1 else plural) % count
