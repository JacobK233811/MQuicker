"""Site plug-in for manganato.com."""

from .base import Chapter, SitePlugin
from ..utils import format_chapter, parse_chapter


class MangeloPlugin(SitePlugin):
    code = "Mangelo"
    site = "manganato.com"
    order = 1
    credit = "Manganato"
    search_url = "https://www.manganato.com/search/story/{query}"
    search_selector = "div.search-story-item h3 a"
    chapter_selector = "div.chapter-list a.chapter-name"
    page_selector = "div.container-chapter-reader img"

    def adjust_latest(self, chapter, get=None):
        # The academy link sometimes posts an empty teaser page first.
        if "academia" in chapter.url:
            try:
                return Chapter(
                    number=format_chapter(max(0, parse_chapter(chapter.number) - 1)),
                    url=chapter.url,
                    group=chapter.group,
                )
            except (TypeError, ValueError):
                return chapter
        return chapter


PLUGIN = MangeloPlugin()
