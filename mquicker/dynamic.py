"""Handle sources that load their chapter list with JavaScript.

PyQt5 is optional. When it is missing, dynamic sources are reported as
unavailable and the rest of MQuicker keeps working.
"""

import os
import sys
from itertools import zip_longest

from bs4 import BeautifulSoup

from . import config, storage
from .utils import num_puller, parse_chapter


def qt_available():
    try:
        from PyQt5 import QtWebEngineWidgets  # noqa: F401
        return True
    except ImportError:
        return False


def fetch_dynamic(mangas):
    """Load each manga link in a hidden browser and read its chapter list.

    Returns a list aligned with mangas of (chapter_text, link) pairs.
    A failed page gives (None, None).
    """
    results = [(None, None) for _ in mangas]
    if not mangas:
        return results

    try:
        from PyQt5 import QtCore, QtWidgets, QtWebEngineWidgets
    except ImportError:
        print("Dynamic sources need PyQt5. Install the optional packages:")
        print("  pip install -r requirements-optional.txt")
        return results

    os.environ.setdefault("QTWEBENGINE_CHROMIUM_FLAGS", "--disable-logging")
    app = QtWidgets.QApplication.instance() or QtWidgets.QApplication(sys.argv)

    class WebPage(QtWebEngineWidgets.QWebEnginePage):
        def __init__(self):
            super().__init__()
            self.loadFinished.connect(self.handle_load_finished)
            self._mangas = list(mangas)
            self._results = results
            self._index = 0

        def start(self):
            self.load(QtCore.QUrl(self._mangas[0].link))

        def javaScriptConsoleMessage(self, level, msg, line, source_id):
            pass

        def handle_load_finished(self):
            self.toHtml(self.process_page)

        def process_page(self, html):
            index = self._index
            manga = self._mangas[index]
            try:
                soup = BeautifulSoup(html, "html.parser")
                element = config.SOURCE_ELEMENTS[manga.source]
                method = config.SOURCE_METHODS[manga.source]
                node = soup.find(element, class_=method)
                tag = node.a if node is not None else None
                if tag is None:
                    tag = node
                if tag is None:
                    raise AttributeError("chapter list not found")
                numbers = num_puller(tag.get_text(" "))
                chapter = numbers[0] if numbers and numbers[0] >= 0 else None
                link = tag.get("href") or manga.link
                if chapter is not None and manga.chapter and manga.chapter < chapter - 5:
                    # Point wip entries near their next unread chapter.
                    head, sep, tail = str(link).rstrip("/").rpartition("-")
                    if sep and tail.isdigit():
                        link = f"{head}-{int(manga.chapter) + 1}/"
                self._results[index] = (str(chapter) if chapter is not None else None, link)
            except Exception:
                self._results[index] = (None, None)

            self._index += 1
            if self._index < len(self._mangas):
                self.load(QtCore.QUrl(self._mangas[self._index].link))
            elif app is not None:
                QtWidgets.qApp.quit()

    page = WebPage()  # noqa: F841 - keep a reference until the loop ends
    page.start()
    app.exec_()
    return results


def update_latest(mangas, latest_values):
    """Advance utd manga to their latest chapter and save latest.txt.

    Other statuses (yts, wip) keep the chapter the user entered.
    """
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
