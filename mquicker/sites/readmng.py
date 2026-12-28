"""Site plug-in for readmng.com."""

from .base import SitePlugin


class ReadMngPlugin(SitePlugin):
    code = "ReadMng"
    site = "readmng.com"
    order = 2
    credit = "ReadMng"
    search_url = "https://www.readmng.com/search?q={query}"
    search_selector = "div.list-category h2 a"
    chapter_selector = "a.chnumber"
    page_selector = "div#vungdoc img"


PLUGIN = ReadMngPlugin()
