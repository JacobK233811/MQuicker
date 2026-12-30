"""Site plug-in for lhtranslation.net."""

from .base import SitePlugin


class LhPlugin(SitePlugin):
    code = "lh"
    site = "lhtranslation.net"
    order = 6
    credit = "LHTranslation"
    search_url = "https://lhtranslation.net/?s={query}"
    search_selector = "div.bs div.bsx a"
    chapter_selector = "a.chapter"
    page_selector = "div.reading-content img"


PLUGIN = LhPlugin()
