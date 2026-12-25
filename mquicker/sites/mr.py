"""Site plug-in for MangaRead family sites (mangaread, mangaeffect, ...)."""

from .base import SitePlugin


class MrPlugin(SitePlugin):
    code = "MR"
    site = "mangaread.org, mangaeffect.com, ..."
    order = 4
    credit = "MangaRead"
    dynamic = True
    search_url = "https://www.mangaread.org/?s={query}&post_type=wp-manga"
    search_selector = "div.c-tabs-item__content h3 a"
    chapter_selector = "li.wp-manga-chapter"
    group_selector = "span.chapter-group"
    page_selector = "div.reading-content img"


PLUGIN = MrPlugin()
