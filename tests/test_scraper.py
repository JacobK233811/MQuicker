import pytest
import requests

from mquicker.models import Manga
from mquicker.scraper import ScrapeError, chapter_ahead, finder, manga_strip, psych_handler


class FakeResponse:
    def __init__(self, content, status_code=200, url=""):
        self.content = content.encode() if isinstance(content, str) else content
        self.status_code = status_code
        self.url = url


CHAPTER_HTML = """
<html><body>
  <a class="chnumber" href="/manga/demo/chapter-31">Chapter 31</a>
  <span class="chnumber other"><a href="/manga/demo/chapter-31">Chapter 31</a></span>
  <div class="wp-manga-chapter"><a href="https://example.com/chapter-30/">Chapter 30</a></div>
</body></html>
"""


def test_finder_by_class():
    chapter, link = finder(CHAPTER_HTML, "span", "chnumber", url="https://example.com/demo")
    assert chapter == "31"
    assert link == "/manga/demo/chapter-31"


def test_finder_wp_style():
    chapter, link = finder(CHAPTER_HTML, "div", "wp-manga-chapter", url="https://example.com/demo")
    assert chapter == "30"
    assert link == "https://example.com/chapter-30/"


def test_finder_by_index():
    chapter, link = finder(CHAPTER_HTML, "a", 0)
    assert chapter == "31"
    assert link == "/manga/demo/chapter-31"


def test_finder_missing_returns_minus_one():
    assert finder("<html></html>", "span", "chnumber", url="https://example.com") == ("-1", "https://example.com")


def test_manga_strip_resolves_relative_readmng_link():
    calls = []

    def fake_get(url, **kwargs):
        calls.append(url)
        return FakeResponse(CHAPTER_HTML, url=url)

    manga = Manga("Demo", "https://www.readmng.com/demo", "ReadMng")
    latest, link = manga_strip(manga, get=fake_get)
    assert latest == "31"
    assert link == "https://www.readmng.com/demo/chapter-31"
    assert calls[0] == "https://www.readmng.com/demo"


def test_manga_strip_raises_on_http_error():
    def fake_get(url, **kwargs):
        return FakeResponse("", status_code=404)

    manga = Manga("Demo", "https://example.com/demo", "ReadMng")
    with pytest.raises(ScrapeError):
        manga_strip(manga, get=fake_get)


def test_manga_strip_raises_on_connection_error():
    def fake_get(url, **kwargs):
        raise requests.ConnectionError("offline")

    manga = Manga("Demo", "https://example.com/demo", "ReadMng")
    with pytest.raises(ScrapeError):
        manga_strip(manga, get=fake_get)


def test_manga_strip_raises_when_no_chapters_found():
    def fake_get(url, **kwargs):
        return FakeResponse("<html><body>nothing</body></html>")

    manga = Manga("Demo", "https://example.com/demo", "ReadMng")
    with pytest.raises(ScrapeError):
        manga_strip(manga, get=fake_get)


def test_psych_handler_steps_back_teaser():
    def fake_get(url, **kwargs):
        return FakeResponse("<html><strong>We will update soon</strong></html>")

    assert psych_handler("150", "https://example.com/aot/150", "AoT", get=fake_get) == "149"
    assert psych_handler("150", "https://example.com/other/150", "ReadMng", get=fake_get) == "150"


def test_chapter_ahead():
    assert chapter_ahead("12", 10.5) is True
    assert chapter_ahead("10", 10) is False
    assert chapter_ahead("10.5", 10) is True
