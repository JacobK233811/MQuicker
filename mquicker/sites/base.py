"""Shared interface and helpers for site plug-ins.

Each site is one module in this folder with a ``PLUGIN`` object. A plug-in
does three jobs and nothing else:

- ``search(title)`` finds matching series on the site. Returns a list of
  ``Series(title, url, source)``.
- ``list_chapters(url)`` returns ``Chapter(number, url, group)`` entries,
  newest chapter first.
- ``chapter_pages(url)`` returns the reader page links for one chapter.

A plug-in must not talk to the user. It raises ``ScrapeError`` with a
short message when a page cannot be loaded or understood.
"""

from dataclasses import dataclass
from urllib.parse import quote_plus, urljoin

import requests
from bs4 import BeautifulSoup

from .. import config
from ..utils import format_chapter, num_puller, parse_chapter

USER_AGENT = f"MQuicker/{config.VERSION}"
TIMEOUT = 15


class ScrapeError(Exception):
    """Raised when a site page cannot be loaded or understood."""


@dataclass(frozen=True)
class Series:
    """One search result on a site."""

    title: str
    url: str
    source: str = ""


@dataclass(frozen=True)
class Chapter:
    """One chapter in a site's chapter list."""

    number: str
    url: str
    group: str = ""


def fetch_html(url, get=None, timeout=TIMEOUT, headers=None):
    """Return (html_text, final_url). ``get`` lets tests inject a fake."""
    request_headers = {"User-Agent": USER_AGENT}
    if headers:
        request_headers.update(headers)
    if get is not None:
        try:
            response = get(url, headers=request_headers, timeout=timeout)
        except TypeError:
            # Custom get functions in tests may not accept keyword arguments.
            response = get(url)
        except requests.RequestException as exc:
            raise ScrapeError(f"could not reach the site ({exc.__class__.__name__})") from exc
    else:
        try:
            response = requests.get(url, headers=request_headers, timeout=timeout)
        except requests.RequestException as exc:
            raise ScrapeError(f"could not reach the site ({exc.__class__.__name__})") from exc

    status_code = getattr(response, "status_code", 200) or 200
    if status_code >= 400:
        raise ScrapeError(f"site returned HTTP {status_code}")

    content = getattr(response, "content", None)
    if content is None:
        content = getattr(response, "text", "")
    if isinstance(content, bytes):
        content = content.decode("utf-8", errors="ignore")
    return content, getattr(response, "url", "") or url


class SitePlugin:
    """Default plug-in based on CSS selectors.

    A site file usually only sets these attributes. Override a method when
    a site needs special handling.
    """

    code = ""
    site = ""
    order = 99
    credit = ""
    dynamic = False
    search_url = ""
    search_selector = ""
    chapter_selector = ""
    group_selector = ""
    page_selector = ""

    def __repr__(self):
        return f"<SitePlugin {self.code}>"

    def get_html(self, url, get=None):
        """Load a page. Dynamic sites use the optional PyQt5 browser."""
        if get is None and self.dynamic:
            from ..dynamic import DynamicError, load_html

            try:
                return load_html(url), url
            except DynamicError as exc:
                raise ScrapeError(str(exc)) from exc
        return fetch_html(url, get=get)

    def _find_anchor(self, node):
        if node.name == "a":
            return node
        anchor = node.find("a")
        if anchor is not None:
            return anchor
        return node if node.get("href") else None

    def search(self, title, get=None):
        """Search the site by title and return matching series."""
        if not self.search_url or not self.search_selector:
            return []
        url = self.search_url.format(query=quote_plus(title))
        html, page_url = self.get_html(url, get=get)
        soup = BeautifulSoup(html, "html.parser")
        results = []
        seen = set()
        for node in soup.select(self.search_selector):
            anchor = self._find_anchor(node)
            if anchor is None:
                continue
            href = anchor.get("href")
            if not href or href.startswith("javascript:") or href.startswith("#"):
                continue
            full_url = urljoin(page_url, href)
            if full_url in seen:
                continue
            seen.add(full_url)
            name = (anchor.get("title") or anchor.get_text(" ", strip=True)).strip()
            if not name:
                continue
            results.append(Series(title=name, url=full_url, source=self.code))
            if len(results) >= 15:
                break
        return results

    def _group(self, node, anchor):
        if self.group_selector:
            found = node.select_one(self.group_selector) or anchor.select_one(self.group_selector)
            if found is not None:
                text = found.get_text(" ", strip=True)
                if text:
                    return text
        return self.credit or self.site or self.code

    def adjust_latest(self, chapter, get=None):
        """Hook for sites that post a teaser chapter first."""
        return chapter

    def list_chapters(self, url, get=None):
        """Return the chapter list for a series page, newest first."""
        if not self.chapter_selector:
            raise ScrapeError("this source has no chapter list rule")
        html, page_url = self.get_html(url, get=get)
        soup = BeautifulSoup(html, "html.parser")
        chapters = []
        seen = set()
        for node in soup.select(self.chapter_selector):
            anchor = self._find_anchor(node)
            if anchor is None:
                continue
            href = anchor.get("href")
            if not href or href.startswith("javascript:") or href.startswith("#"):
                continue
            full_url = urljoin(page_url, href)
            if full_url in seen:
                continue
            numbers = num_puller(node.get_text(" ", strip=True))
            number = numbers[0] if numbers and numbers[0] >= 0 else -1
            if number < 0:
                numbers = num_puller(href)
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

    def chapter_pages(self, url, get=None):
        """Return the reader page links for one chapter."""
        if not self.page_selector:
            raise ScrapeError("this source has no chapter page rule")
        html, page_url = self.get_html(url, get=get)
        soup = BeautifulSoup(html, "html.parser")
        pages = []
        seen = set()
        for node in soup.select(self.page_selector):
            if node.name == "img":
                src = node.get("data-src") or node.get("src") or ""
            else:
                src = node.get("href") or node.get("src") or ""
            src = str(src).strip()
            if not src or src.startswith("data:"):
                continue
            full_url = urljoin(page_url, src)
            if full_url in seen:
                continue
            if any(word in full_url.lower() for word in ("logo", "banner", "favicon", "ads.")):
                continue
            seen.add(full_url)
            pages.append(full_url)
        if not pages:
            raise ScrapeError("could not find chapter pages on the page")
        return pages
