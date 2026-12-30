"""Site plug-in for asurascans.com."""

import re
from urllib.parse import urljoin, urlparse

from bs4 import BeautifulSoup

from ..utils import format_chapter, num_puller, parse_chapter
from .base import Chapter, ScrapeError, SitePlugin, fetch_html

CHAPTER_PATH = re.compile(
    r"/comics/(?P<slug>[^/]+)/chapter/(?P<number>\d+(?:\.\d+)?)(?:[#?].*)?$"
)
# The series slug can end in a short hex token that changes over time.
SLUG_TOKEN = re.compile(r"-[0-9a-f]{6,12}$")
# The new site blocks the Qt browser with a Cloudflare check. A plain request
# with these headers gets the full page.
BROWSER_HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
    ),
    "Accept": "text/html,application/xhtml+xml",
    "Accept-Language": "en-US,en;q=0.9",
}
BLOCK_TITLES = ("Just a moment", "Attention Required", "Checking your browser")


def _base_slug(slug):
    """Drop a leading site id and the changing hex token from a series slug."""
    slug = re.sub(r"^\d{6,}-", "", slug or "")
    return SLUG_TOKEN.sub("", slug)


class AsuraPlugin(SitePlugin):
    code = "asura"
    site = "asurascans.com"
    order = 7
    credit = "Asura Scans"
    dynamic = True
    search_url = "https://asurascans.com/?s={query}"
    search_selector = "div.bsx a"
    chapter_selector = "div.inepcx"
    number_selector = "span.epcur.epcurlast"
    group_selector = "span.chapter-group"
    page_selector = "div#readerarea img"

    def get_html(self, url, get=None):
        """Load the page with a plain request first, then the Qt browser."""
        if get is not None:
            return fetch_html(url, get=get)
        try:
            html, page_url = fetch_html(url, headers=BROWSER_HEADERS)
        except ScrapeError:
            html, page_url = "", url
        if html and not any(title in html[:3000] for title in BLOCK_TITLES):
            return html, page_url
        from ..dynamic import DynamicError, load_html

        try:
            return load_html(url), url
        except DynamicError as exc:
            raise ScrapeError(str(exc)) from exc

    def list_chapters(self, url, get=None):
        """Read /comics/<slug>/chapter/<n> links, or the old div.inepcx rule."""
        html, page_url = self.get_html(url, get=get)
        soup = BeautifulSoup(html, "html.parser")
        chapters = self._new_chapters(soup, page_url)
        if not chapters:
            chapters = self._old_chapters(soup, page_url)
        if not chapters:
            raise ScrapeError("could not find a chapter list on the page")
        chapters.sort(key=lambda chapter: parse_chapter(chapter.number), reverse=True)
        chapters[0] = self.adjust_latest(chapters[0], get=get)
        return chapters

    def _slug(self, page_url):
        """Return the series slug from a /comics/<slug> or /manga/<slug> URL."""
        parts = [part for part in urlparse(page_url).path.split("/") if part]
        if len(parts) >= 2 and parts[0] in ("comics", "manga"):
            return parts[1]
        return None

    def _new_chapters(self, soup, page_url):
        """asurascans.com layout: chapter links are /comics/<slug>/chapter/<n>.

        Match links on the slug without its site id or changing hex token.
        This skips chapter links to other series in sidebars.
        """
        base = _base_slug(self._slug(page_url))
        chapters = []
        seen = set()
        for anchor in soup.find_all("a", href=True):
            href = anchor["href"]
            match = CHAPTER_PATH.search(href)
            if match is None:
                continue
            if base is not None and _base_slug(match.group("slug")) != base:
                continue
            clean_href = href.split("#", 1)[0]
            full_url = urljoin(page_url, clean_href)
            if full_url in seen:
                continue
            number = float(match.group("number"))
            seen.add(full_url)
            chapters.append(
                Chapter(
                    number=format_chapter(number),
                    url=full_url,
                    group=self._group(anchor, anchor),
                )
            )
        return chapters

    def _old_chapters(self, soup, page_url):
        """Old asurascanz.com shape: chapter number in span.epcur.epcurlast."""
        chapters = []
        seen = set()
        for node in soup.select(self.chapter_selector):
            anchor = node.select_one("a[href]")
            if anchor is None:
                continue
            href = anchor["href"]
            if not href or href.startswith(("javascript:", "#")):
                continue
            full_url = urljoin(page_url, href)
            if full_url in seen:
                continue
            span = node.select_one(self.number_selector)
            if span is None:
                continue
            numbers = num_puller(span.get_text(" ", strip=True))
            number = numbers[0] if numbers and numbers[0] >= 0 else -1
            if number < 0:
                continue
            seen.add(full_url)
            chapters.append(
                Chapter(
                    number=format_chapter(number),
                    url=full_url,
                    group=self._group(node, anchor),
                )
            )
        return chapters


PLUGIN = AsuraPlugin()
