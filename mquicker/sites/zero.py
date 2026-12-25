"""Site plug-in for zeroscans.com."""

from .base import SitePlugin


class ZeroPlugin(SitePlugin):
    code = "Zero"
    site = "zeroscans.com"
    order = 8
    credit = "Zero Scans"
    dynamic = True
    search_url = "https://zeroscans.com/search?q={query}"
    search_selector = "div.search-result a"
    chapter_selector = "div.col-md-6.col-12"
    group_selector = "span.chapter-group"
    page_selector = "div.reading-content img"


PLUGIN = ZeroPlugin()
