"""Chapter finders for newer page shapes of some source sites.

On main a source is a tag name and a class in checker.py. Some sites no
longer use the shape the app looks for:

- asura: new comic pages link chapters as /comics/<slug>/chapter/<number>
  instead of <div class="eph-num">.
- MangaDex: chapters are <a class="chapter-grid"> links to /chapter/<uuid>;
  the chapter label is in <span class="chapter-link">.
- InManga: the chapter list is <select id="ChapList"> with one <option>
  per chapter (value is the chapter id, text is the chapter number).

Each function takes the page HTML and the page URL, and returns
(chapter, link) or None when the page does not have that shape.
"""

import re
from urllib.parse import urljoin, urlparse

from bs4 import BeautifulSoup

ASURA_CHAPTER_HREF = re.compile(
    r"/comics/(?P<slug>[^/]+)/chapter/(?P<number>\d+(?:\.\d+)?)(?:[#?].*)?$")
MANGADEX_CHAPTER_HREF = re.compile(r"/chapter/[0-9A-Fa-f-]{8,}")


def _number(text):
    """Return the first number in text as int or float, or None."""
    found = re.search(r"\d[\d,]*(?:\.\d+)?", text or "")
    if not found:
        return None
    raw = found.group(0).replace(",", "")
    return float(raw) if "." in raw else int(raw)


def _asura_base_slug(slug):
    """Drop a leading site id and the changing hex token from a series slug."""
    slug = re.sub(r"^\d{6,}-", "", slug or "")
    return re.sub(r"-[0-9a-f]{6,12}$", "", slug)


def asura_chapter_links(html, url):
    """asura new layout: highest chapter from /comics/<slug>/chapter/<n> links.

    Match links on the slug without its site id or changing hex token. This
    skips chapter links to other series in sidebars.
    """
    soup = BeautifulSoup(html, "html.parser")
    parts = [part for part in urlparse(url).path.split("/") if part]
    base = None
    if len(parts) >= 2 and parts[0] in ("comics", "manga"):
        base = _asura_base_slug(parts[1])
    best = None
    for link in soup.find_all("a", href=ASURA_CHAPTER_HREF):
        match = ASURA_CHAPTER_HREF.search(link["href"])
        if base is not None and _asura_base_slug(match.group("slug")) != base:
            continue
        number = float(match.group("number"))
        if best is None or number > best[0]:
            best = (number, match.group("number"), urljoin(url, link["href"]))
    if best is None:
        return None
    return _number(best[1]), best[2]


def mangadex_chapter_links(html, url):
    """MangaDex: highest chapter from a.chapter-grid rows with span.chapter-link."""
    soup = BeautifulSoup(html, "html.parser")
    best = None
    for link in soup.select("a.chapter-grid[href]"):
        href = link["href"]
        if not MANGADEX_CHAPTER_HREF.search(href):
            continue
        label = link.select_one("span.chapter-link")
        if label is None:
            continue
        number = _number(label.get_text(" ", strip=True))
        if number is None:
            continue
        if best is None or number > best[0]:
            best = (number, urljoin(url, href))
    return best


def inmanga_chap_list(html, url):
    """InManga: newest chapter from the select#ChapList options."""
    soup = BeautifulSoup(html, "html.parser")
    select = soup.find("select", id="ChapList")
    if select is None:
        return None
    options = select.find_all("option")
    if not options:
        return None
    last = options[-1]
    number = _number(last.get_text(" ", strip=True))
    chapter_id = (last.get("value") or "").strip()
    if number is None:
        return None
    parts = urlparse(url)
    segments = [part for part in parts.path.split("/") if part]
    # Reader page: /ver/manga/<name>/<chapter>/<chapter id>
    if chapter_id and len(segments) >= 3 and segments[:2] == ["ver", "manga"]:
        name = segments[2]
        link = f"{parts.scheme}://{parts.netloc}/ver/manga/{name}/{number}/{chapter_id}"
    else:
        link = url
    return number, link
