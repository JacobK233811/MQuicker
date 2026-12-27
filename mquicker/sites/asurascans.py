"""Site plug-in for asurascans.com (new page layout)."""

from urllib.parse import quote_plus, urljoin

from bs4 import BeautifulSoup

from ..utils import parse_chapter
from .base import Series, SitePlugin


class AsuraScansPlugin(SitePlugin):
    code = "asurascans"
    site = "asurascans.com"
    order = 7
    credit = "Asura Scans"
    dynamic = True
    search_url = "https://asurascans.com/browse?search={query}"
    search_selector = "a[href^='/comics/']"
    chapter_selector = "a[href*='/chapter/']"
    page_selector = 'img[src*="/asura-images/chapters/"]'

    def search(self, title, get=None):
        """Read the title from the cover image alt text, not the rating text."""
        if not self.search_url or not self.search_selector:
            return []
        url = self.search_url.format(query=quote_plus(title))
        html, page_url = self.get_html(url, get=get)
        soup = BeautifulSoup(html, "html.parser")
        results = []
        seen = set()
        for anchor in soup.select(self.search_selector):
            href = anchor.get("href")
            if not href or href in seen:
                continue
            seen.add(href)
            cover = anchor.select_one("img[alt]")
            name = (cover.get("alt") if cover is not None else "") or anchor.get_text(" ", strip=True)
            name = name.strip()
            if not name:
                continue
            results.append(
                Series(
                    title=name,
                    url=urljoin(page_url, href),
                    source=self.code,
                )
            )
            if len(results) >= 15:
                break
        return results

    def list_chapters(self, url, get=None):
        """Drop the "/chapter/0#resume" link; it is not a chapter."""
        chapters = super().list_chapters(url, get=get)
        return [chapter for chapter in chapters if parse_chapter(chapter.number) > 0]


PLUGIN = AsuraScansPlugin()
