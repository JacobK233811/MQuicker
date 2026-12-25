"""Fetch the latest chapter for a manga from its source website."""

from datetime import datetime

import requests
from bs4 import BeautifulSoup

from . import config
from .utils import format_chapter, num_puller, parse_chapter

USER_AGENT = f"MQuicker/{config.VERSION}"
TIMEOUT = 15


class ScrapeError(Exception):
    """Raised when a source page cannot be read."""


def finder(content, element, method, url=""):
    """Find the latest chapter number and link in a chapter list page.

    method is a class name (str) or an index (int).
    Returns (chapter_as_text, link). chapter is "-1" when nothing was found.
    """
    parsed = BeautifulSoup(content, "html.parser")

    if isinstance(method, str):
        node = parsed.find(element, class_=method)
        tag = node.a if node is not None else None
        if tag is None:
            tag = node
    elif isinstance(method, int):
        matches = parsed.find_all(element)
        tag = matches[method] if len(matches) > method else None
    else:
        tag = None

    if tag is None:
        return "-1", url

    numbers = num_puller(tag.get_text(" "))
    chapter = str(numbers[0]) if numbers and numbers[0] >= 0 else "0"
    href = tag.get("href")
    if tag.name == "a" and href:
        return chapter, href
    return chapter, url


def psych_handler(chapter, link, source, get=None):
    """Step back one chapter when a site posts an empty teaser page."""
    get = get or requests.get
    try:
        value = float(chapter)
    except (TypeError, ValueError):
        return chapter

    try:
        page = get(link, timeout=TIMEOUT)
        soup = BeautifulSoup(page.content, "html.parser")
    except Exception:
        return format_chapter(value)

    try:
        if source == "AoT" and soup.strong.text[:14] == "We will update":
            value -= 1
    except (AttributeError, IndexError):
        pass
    try:
        if source == "MangaDex":
            warning = soup.find(
                "div",
                {"class": "col-2 col-lg-1 ml-1 text-right text-truncate order-lg-8 text-warning"},
            )
            if warning is not None and warning.text.strip()[:2] == "in":
                value -= 1
    except (AttributeError, IndexError):
        pass
    try:
        if source == "Solo" and soup.find_all("strong")[1].text[:5] == "=====":
            value -= 1
    except (AttributeError, IndexError):
        pass
    try:
        if "academia" in str(link):
            value -= 1
    except TypeError:
        pass

    return format_chapter(value)


def manga_strip(manga, get=None, timeout=TIMEOUT):
    """Return (latest_chapter, latest_link) for one manga.

    Raises ScrapeError when the page cannot be loaded or understood.
    """
    get = get or requests.get
    source_url = manga.link
    element = config.SOURCE_ELEMENTS[manga.source]
    method = config.SOURCE_METHODS[manga.source]
    headers = {"User-Agent": USER_AGENT}
    if manga.source == "ReadMng":
        headers["User-Agent"] = "MTapper" + datetime.now().strftime("%m%d%y")

    try:
        response = get(source_url, headers=headers, timeout=timeout)
    except requests.RequestException as exc:
        raise ScrapeError(f"could not reach the site ({exc.__class__.__name__})") from exc
    except TypeError:
        # Custom get functions in tests may not accept keyword arguments.
        response = get(source_url)

    status_code = getattr(response, "status_code", 200) or 200
    if status_code >= 400:
        raise ScrapeError(f"site returned HTTP {status_code}")

    latest, link = finder(response.content, element, method, url=source_url)
    if str(latest) == "-1":
        raise ScrapeError("could not find a chapter list on the page")
    link = str(link)

    if not link.startswith("https://") and not link.startswith("http://"):
        if "readmng" in source_url:
            link = source_url.rstrip("/") + "/" + link.split("/")[-1]
        elif "ww5.mangakakalot" in source_url:
            link = "https://ww5.mangakakalot.tv" + link
        else:
            link = source_url.rstrip("/") + "/" + link.lstrip("/")

    latest = psych_handler(latest, link, manga.source, get=get)
    return latest, link


def chapter_ahead(latest, previous):
    """True when latest is a real chapter number greater than previous."""
    latest_number = parse_chapter(latest)
    return latest_number > parse_chapter(previous)
