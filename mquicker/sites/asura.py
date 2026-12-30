"""Site plug-in for asurascans.com."""

import re
from urllib.parse import urljoin, urlparse

from bs4 import BeautifulSoup

from ..utils import format_chapter, num_puller, parse_chapter
from .base import Chapter, ScrapeError, SitePlugin

CHAPTER_PATH = re.compile(
    r"/comics/(?P<slug>[^/]+)/chapter/(?P<number>\d+(?:\.\d+)?)(?:[#?].*)?$"
)
# The series slug can end in a short hex token that changes over time.
SLUG_TOKEN = re.compile(r"-[0-9a-f]{6,12}$")


def _base_slug(slug):
    """Drop the changing hex token from a series slug, if it has one."""
    return SLUG_TOKEN.sub("", slug) if slug else slug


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
        """Return the series slug when the page URL is /comics/<slug>."""
        parts = [part for part in urlparse(page_url).path.split("/") if part]
        if len(parts) >= 2 and parts[0] == "comics":
            return parts[1]
        return None

    def _new_chapters(self, soup, page_url):
        """asurascans.com layout: chapter links are /comics/<slug>/chapter/<n>.

        Match links on the slug without its changing hex token. When no link
        matches the page slug, use the series with the most links on the page.
        This skips chapter links to other series in sidebars.
        """
        base = _base_slug(self._slug(page_url))
        matches = []
        counts = {}
        for anchor in soup.find_all("a", href=True):
            href = anchor["href"]
            match = CHAPTER_PATH.search(href)
            if match is None:
                continue
            slug = match.group("slug")
            matches.append((anchor, match))
            counts[slug] = counts.get(slug, 0) + 1
        if not matches:
            return []
        keep = {
            slug for slug in counts
            if base is not None and _base_slug(slug) == base
        }
        if not keep:
            keep = {max(counts, key=counts.get)}
        chapters = []
        seen = set()
        for anchor, match in matches:
            if match.group("slug") not in keep:
                continue
            href = anchor["href"]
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
