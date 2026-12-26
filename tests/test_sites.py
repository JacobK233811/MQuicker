from pathlib import Path

import pytest
import requests

from mquicker import sites
from mquicker.sites.base import ScrapeError

FIXTURES = Path(__file__).parent / "fixtures" / "sites"


class FakeResponse:
    def __init__(self, content, status_code=200, url=""):
        self.content = content.encode() if isinstance(content, str) else content
        self.status_code = status_code
        self.url = url


def page_get(html):
    """Fake requests.get that always returns the given HTML."""

    def fake_get(url, **kwargs):
        return FakeResponse(html, url=url)

    return fake_get


def fixture(plugin, kind):
    return (FIXTURES / f"{plugin.code.lower()}_{kind}.html").read_text(encoding="utf-8")


def test_registry_lists_sites_in_menu_order():
    assert sites.codes() == [
        "Mangelo",
        "ReadMng",
        "WP",
        "MR",
        "Kakalot",
        "lh",
        "asura",
        "Zero",
        "ManhuaScan",
        "MangaDex",
        "InManga",
    ]


def test_unknown_source_raises():
    with pytest.raises(ScrapeError):
        sites.get("NoSuchSite")


@pytest.mark.parametrize("plugin", sites.plugins(), ids=lambda plugin: plugin.code)
def test_search_uses_saved_page(plugin):
    html = fixture(plugin, "search")
    matches = plugin.search("Demo Story", get=page_get(html))
    assert matches
    assert matches[0].title == "Demo Story"
    assert matches[0].url.startswith("http")
    assert matches[0].source == plugin.code


@pytest.mark.parametrize("plugin", sites.plugins(), ids=lambda plugin: plugin.code)
def test_list_chapters_uses_saved_page(plugin):
    html = fixture(plugin, "chapters")
    chapters = plugin.list_chapters("https://example.com/series", get=page_get(html))
    assert [chapter.number for chapter in chapters] == ["31", "30"]
    assert all(chapter.url.startswith("http") for chapter in chapters)
    assert all(chapter.group for chapter in chapters)


@pytest.mark.parametrize("plugin", sites.plugins(), ids=lambda plugin: plugin.code)
def test_chapter_pages_uses_saved_page(plugin):
    html = fixture(plugin, "chapter")
    pages = plugin.chapter_pages("https://example.com/chapter-31", get=page_get(html))
    assert len(pages) == 2
    assert all(page.startswith("http") and page.endswith(".jpg") for page in pages)


def test_search_resolves_relative_link():
    plugin = sites.get("ReadMng")
    html = fixture(plugin, "search")
    matches = plugin.search("Demo Story", get=page_get(html))
    # The fixture link is relative, so it resolves against the search URL.
    assert matches[0].url == "https://www.readmng.com/demo-story"


def test_http_error_raises_scrape_error():
    plugin = sites.get("ReadMng")
    with pytest.raises(ScrapeError) as exc:
        plugin.list_chapters(
            "https://www.readmng.com/demo",
            get=lambda url, **kwargs: FakeResponse("", status_code=404),
        )
    assert "HTTP 404" in str(exc.value)


def test_connection_error_raises_scrape_error():
    plugin = sites.get("ReadMng")

    def offline(url, **kwargs):
        raise requests.ConnectionError("offline")

    with pytest.raises(ScrapeError) as exc:
        plugin.list_chapters("https://www.readmng.com/demo", get=offline)
    assert "could not reach the site" in str(exc.value)


def test_empty_page_raises_scrape_error():
    plugin = sites.get("ReadMng")
    with pytest.raises(ScrapeError) as exc:
        plugin.list_chapters("https://www.readmng.com/demo", get=page_get("<html></html>"))
    assert "chapter list" in str(exc.value)


def test_mangadex_steps_back_when_latest_is_not_out_yet():
    plugin = sites.get("MangaDex")
    chapters_html = fixture(plugin, "chapters")
    teaser_html = '<div class="text-warning">in 2 days</div>'

    def fake_get(url, **kwargs):
        if "chapter/310" in url:
            return FakeResponse(teaser_html, url=url)
        return FakeResponse(chapters_html, url=url)

    chapters = plugin.list_chapters("https://mangadex.org/title/abc/demo-story", get=fake_get)
    assert chapters[0].number == "30"


def test_asura_reads_number_from_epcur_span_and_link_from_inepcx_anchor():
    plugin = sites.get("asura")
    html = fixture(plugin, "chapters")
    chapters = plugin.list_chapters("https://asurascans.com/comics/demo-story", get=page_get(html))
    # The anchor text has no number, so the number must come from the span.
    assert [chapter.number for chapter in chapters] == ["31", "30"]
    # The link must come from div.inepcx a.
    assert chapters[0].url == "https://asurascans.com/comics/demo-story/chapter-31"
    assert chapters[0].group == "Asura Team"


def test_mangelo_academia_link_steps_back():
    plugin = sites.get("Mangelo")
    html = (
        '<div class="chapter-list">'
        '<a class="chapter-name" href="https://www.manganato.com/academia/chapter-31">'
        "Chapter 31</a></div>"
    )
    chapters = plugin.list_chapters("https://www.manganato.com/academia", get=page_get(html))
    assert chapters[0].number == "30"
