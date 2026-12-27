"""Chapter finders for newer page shapes of some source sites.

On main a source is a tag name and a class in checker.py. Some sites no
longer use the shape the app looks for:

- asura: new comic pages link chapters as /comics/<slug>/chapter/<number>
  instead of <div class="eph-num">.

Each function takes the page HTML and the page URL, and returns
(chapter, link) or None when the page does not have that shape.
"""

import re
from urllib.parse import urljoin, urlparse

from bs4 import BeautifulSoup

ASURA_CHAPTER_HREF = re.compile(
    r"/comics/(?P<slug>[^/]+)/chapter/(?P<number>\d+(?:\.\d+)?)(?:[#?].*)?$")


def _number(text):
    """Return the first number in text as int or float, or None."""
    found = re.search(r"\d[\d,]*(?:\.\d+)?", text or "")
    if not found:
        return None
    raw = found.group(0).replace(",", "")
    return float(raw) if "." in raw else int(raw)


def asura_chapter_links(html, url):
    """asura new layout: highest chapter from /comics/<slug>/chapter/<n> links."""
    soup = BeautifulSoup(html, "html.parser")
    slug = None
    parts = [part for part in urlparse(url).path.split("/") if part]
    if len(parts) >= 2 and parts[0] == "comics":
        slug = parts[1]
    best = None
    for link in soup.find_all("a", href=ASURA_CHAPTER_HREF):
        match = ASURA_CHAPTER_HREF.search(link["href"])
        if slug is not None and match.group("slug") != slug:
            continue
        number = float(match.group("number"))
        if best is None or number > best[0]:
            best = (number, match.group("number"), urljoin(url, link["href"]))
    if best is None:
        return None
    return _number(best[1]), best[2]
