"""Site plug-in for asurascans.com."""

from .base import SitePlugin


class AsuraPlugin(SitePlugin):
    code = "asura"
    site = "asurascans.com"
    order = 7
    credit = "Asura Scans"
    dynamic = True
    search_url = "https://asurascans.com/?s={query}"
    search_selector = "div.list-item a"
    chapter_selector = "div.eph-num"
    group_selector = "span.chapter-group"
    page_selector = "div.reading-content img"


PLUGIN = AsuraPlugin()
