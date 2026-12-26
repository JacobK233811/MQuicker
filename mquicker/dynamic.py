"""Load pages from sites that need JavaScript (optional PyQt5).

PyQt5 is optional. When it is missing, dynamic site plug-ins report a
clear error and the rest of MQuicker keeps working.
"""

import os
import sys
from itertools import zip_longest

from . import config
from .utils import parse_chapter


class DynamicError(Exception):
    """Raised when a JavaScript page cannot be loaded."""


def _use_bundled_qt_plugins():
    """Point Qt at the platform plugins that ship with PyQt5."""
    try:
        import PyQt5
    except ImportError:
        return
    plugins = os.path.join(os.path.dirname(PyQt5.__file__), "Qt5", "plugins")
    platforms = os.path.join(plugins, "platforms")
    if os.path.isdir(platforms) and not os.environ.get("QT_QPA_PLATFORM_PLUGIN_PATH"):
        os.environ["QT_QPA_PLATFORM_PLUGIN_PATH"] = platforms
    if os.path.isdir(plugins) and not os.environ.get("QT_PLUGIN_PATH"):
        os.environ["QT_PLUGIN_PATH"] = plugins


def qt_available():
    try:
        from PyQt5 import QtWebEngineWidgets  # noqa: F401
        return True
    except ImportError:
        return False


def load_html(url, timeout=30):
    """Open one page in a hidden browser and return the final HTML."""
    _use_bundled_qt_plugins()
    try:
        from PyQt5 import QtCore, QtWidgets, QtWebEngineWidgets
    except ImportError:
        raise DynamicError(
            "dynamic sources need PyQt5. Install the optional packages: "
            "pip install -r requirements-optional.txt"
        ) from None

    os.environ.setdefault("QTWEBENGINE_CHROMIUM_FLAGS", "--disable-logging")
    app = QtWidgets.QApplication.instance() or QtWidgets.QApplication(sys.argv)
    loop = QtCore.QEventLoop()
    page = QtWebEngineWidgets.QWebEnginePage()
    state = {"html": None}

    def finish(html):
        state["html"] = html
        loop.quit()

    def loaded(_ok):
        page.toHtml(finish)

    page.loadFinished.connect(loaded)
    QtCore.QTimer.singleShot(int(timeout * 1000), loop.quit)
    page.load(QtCore.QUrl(url))
    loop.exec_()
    if not state["html"]:
        raise DynamicError("page did not load (needs PyQt5?)")
    return state["html"]


def update_latest(mangas, latest_values):
    """Advance utd manga to their latest chapter and save latest.txt.

    Other statuses (yts, wip) keep the chapter the user entered.
    """
    from . import storage

    for manga, latest in zip_longest(mangas, latest_values):
        if manga is None or latest in (None, "", "9999", "-1"):
            continue
        if manga.status != config.UTD:
            continue
        value = parse_chapter(latest)
        if value > 0:
            manga.chapter = value
    storage.save_progress(mangas)
    return mangas
