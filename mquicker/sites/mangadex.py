"""Site plug-in for mangadex.org."""

from bs4 import BeautifulSoup

from .base import Chapter, ScrapeError, SitePlugin
from ..utils import format_chapter, parse_chapter


class MangaDexPlugin(SitePlugin):
    code = "MangaDex"
    site = "mangadex.org"
    order = 10
    credit = "MangaDex"
    dynamic = True
    search_url = "https://mangadex.org/search?title={query}"
    search_selector = "a.manga-title"
    chapter_selector = "div.chapter-item"
    group_selector = "span.chapter-group"
    page_selector = "div.page img"

    def adjust_latest(self, chapter, get=None):
        # Step back one chapter when the newest entry is not out yet.
        try:
            html, _ = self.get_html(chapter.url, get=get)
            soup = BeautifulSoup(html, "html.parser")
            warning = soup.select_one("div.text-warning")
        except (ScrapeError, AttributeError):
            return chapter
        if warning is not None and warning.get_text(strip=True).lower().startswith("in"):
            try:
                number = max(0, parse_chapter(chapter.number) - 1)
            except (TypeError, ValueError):
                return chapter
            return Chapter(number=format_chapter(number), url=chapter.url, group=chapter.group)
        return chapter


PLUGIN = MangaDexPlugin()
