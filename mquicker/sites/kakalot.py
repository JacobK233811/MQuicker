"""Site plug-in for mangakakalot.com."""

from .base import SitePlugin


class KakalotPlugin(SitePlugin):
    code = "Kakalot"
    site = "mangakakalot.com"
    order = 5
    credit = "Mangakakalot"
    search_url = "https://www.mangakakalot.com/search/story/{query}"
    search_selector = "div.story_item h3 a"
    chapter_selector = "div.chapter-list a"
    page_selector = "div.container-chapter-reader img"


PLUGIN = KakalotPlugin()
