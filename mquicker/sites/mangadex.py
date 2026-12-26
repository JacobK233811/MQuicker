"""Site plug-in for mangadex.org (public API)."""

import json
import re
from urllib.parse import quote_plus

from ..utils import format_chapter, parse_chapter
from .base import Chapter, ScrapeError, Series, SitePlugin

API = "https://api.mangadex.org"
UUID_RE = re.compile(
    r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}"
)


class MangaDexPlugin(SitePlugin):
    code = "MangaDex"
    site = "mangadex.org"
    order = 10
    credit = "MangaDex"

    def _json(self, url, get=None):
        html, _ = self.get_html(url, get=get)
        try:
            return json.loads(html)
        except ValueError:
            raise ScrapeError("site returned bad JSON") from None

    @staticmethod
    def _id_from_url(url):
        match = UUID_RE.search(url or "")
        if match is None:
            raise ScrapeError("MangaDex link has no id")
        return match.group(0)

    def search(self, title, get=None):
        """Search the MangaDex API by title."""
        url = f"{API}/manga?title={quote_plus(title)}&limit=15&order[relevance]=desc"
        data = self._json(url, get=get)
        results = []
        for item in data.get("data", []) or []:
            attrs = item.get("attributes", {}) or {}
            titles = attrs.get("title", {}) or {}
            name = titles.get("en") or next(iter(titles.values()), "")
            if not name:
                for alt in attrs.get("altTitles", []) or []:
                    if "en" in alt:
                        name = alt["en"]
                        break
            if not name:
                continue
            results.append(
                Series(
                    title=name,
                    url=f"https://mangadex.org/title/{item['id']}",
                    source=self.code,
                )
            )
        return results

    def list_chapters(self, url, get=None):
        """Read the chapter feed for one manga id."""
        manga_id = self._id_from_url(url)
        chapters = []
        offset = 0
        while True:
            feed = (
                f"{API}/manga/{manga_id}/feed?limit=100&offset={offset}"
                "&translatedLanguage[]=en&order[volume]=desc&order[chapter]=desc"
                "&includes[]=scanlation_group&includeFutureUpdates=0"
            )
            data = self._json(feed, get=get)
            items = data.get("data", []) or []
            for item in items:
                attrs = item.get("attributes", {}) or {}
                number = attrs.get("chapter")
                if number in (None, ""):
                    continue
                groups = []
                for rel in item.get("relationships", []) or []:
                    if rel.get("type") == "scanlation_group":
                        name = (rel.get("attributes") or {}).get("name")
                        if name:
                            groups.append(name)
                chapters.append(
                    Chapter(
                        number=format_chapter(parse_chapter(number)),
                        url=f"https://mangadex.org/chapter/{item['id']}",
                        group=", ".join(groups) or self.credit,
                    )
                )
            total = int(data.get("total", 0) or 0)
            offset += len(items)
            if not items or offset >= total:
                break
        if not chapters:
            raise ScrapeError("could not find a chapter list on the page")
        chapters.sort(key=lambda chapter: parse_chapter(chapter.number), reverse=True)
        return chapters

    def chapter_pages(self, url, get=None):
        """Ask the at-home API for the page links of one chapter."""
        chapter_id = self._id_from_url(url)
        data = self._json(f"{API}/at-home/server/{chapter_id}", get=get)
        base = data.get("baseUrl") or ""
        chapter = data.get("chapter", {}) or {}
        hash_ = chapter.get("hash") or ""
        pages = [
            f"{base}/data/{hash_}/{name}"
            for name in chapter.get("data", []) or []
            if name
        ]
        if not pages:
            raise ScrapeError("could not find chapter pages on the page")
        return pages


PLUGIN = MangaDexPlugin()
