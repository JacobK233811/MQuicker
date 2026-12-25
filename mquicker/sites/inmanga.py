"""Site plug-in for inmanga.com."""

from .base import SitePlugin


class InMangaPlugin(SitePlugin):
    code = "InManga"
    site = "inmanga.com"
    order = 11
    credit = "InManga"
    dynamic = True
    search_url = "https://inmanga.com/search?query={query}"
    search_selector = "div.list-group a"
    chapter_selector = "a.list-group-item"
    page_selector = "div.reader img"


PLUGIN = InMangaPlugin()
