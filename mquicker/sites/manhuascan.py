"""Site plug-in for manhuascan.com."""

from .base import SitePlugin


class ManhuaScanPlugin(SitePlugin):
    code = "ManhuaScan"
    site = "manhuascan.com"
    order = 9
    credit = "ManhuaScan"
    search_url = "https://manhuascan.com/search.html?keyword={query}"
    search_selector = "div.item h3 a"
    chapter_selector = "span.title"
    page_selector = "div.chapter-content img"


PLUGIN = ManhuaScanPlugin()
