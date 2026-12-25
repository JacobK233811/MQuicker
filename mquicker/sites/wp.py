"""Site plug-in for WordPress manga sites (manhuaplus, pmscans, ...)."""

from .base import SitePlugin


class WpPlugin(SitePlugin):
    code = "WP"
    site = "manhuaplus.com, pmscans.com, isekaiscanmanga.com, ..."
    order = 3
    credit = "WP Manga"
    dynamic = True
    search_url = "https://manhuaplus.com/?s={query}&post_type=wp-manga"
    search_selector = "div.c-tabs-item__content h3 a"
    chapter_selector = "li.wp-manga-chapter"
    group_selector = "span.chapter-group"
    page_selector = "div.reading-content img"


PLUGIN = WpPlugin()
