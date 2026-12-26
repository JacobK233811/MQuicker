"""Site plug-in for asurascans.com."""

from urllib.parse import urljoin

from bs4 import BeautifulSoup

from ..utils import format_chapter, num_puller, parse_chapter
from .base import Chapter, ScrapeError, SitePlugin


class AsuraPlugin(SitePlugin):
    code = "asura"
    site = "asurascans.com"
    order = 7
    credit = "Asura Scans"
    dynamic = True
    search_url = "https://asurascans.com/?s={query}"
    search_selector = "div.list-item a"
    chapter_selector = "div.inepcx"
    number_selector = "span.epcur.epcurlast"
    group_selector = "span.chapter-group"
    page_selector = "div.reading-content img"

    def list_chapters(self, url, get=None):
        """Read the chapter number from span.epcur.epcurlast and the link from div.inepcx a."""
        html, page_url = self.get_html(url, get=get)
        soup = BeautifulSoup(html, "html.parser")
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
        if not chapters:
            raise ScrapeError("could not find a chapter list on the page")
        chapters.sort(key=lambda chapter: parse_chapter(chapter.number), reverse=True)
        chapters[0] = self.adjust_latest(chapters[0], get=get)
        return chapters


PLUGIN = AsuraPlugin()
