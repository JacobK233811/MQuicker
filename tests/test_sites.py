from pathlib import Path

import pytest
import requests

from mquicker import sites
from mquicker.sites.base import ScrapeError

FIXTURES = Path(__file__).parent / "fixtures" / "sites"
SERIES_URLS = {
    "MangaDex": "https://mangadex.org/title/11111111-1111-1111-1111-111111111111",
}
CHAPTER_URLS = {
    "MangaDex": "https://mangadex.org/chapter/22222222-2222-2222-2222-222222222222",
}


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
    for ext in ("html", "json"):
        path = FIXTURES / f"{plugin.code.lower()}_{kind}.{ext}"
        if path.exists():
            return path.read_text(encoding="utf-8")
    raise FileNotFoundError(f"no saved page for {plugin.code} {kind}")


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
    url = SERIES_URLS.get(plugin.code, "https://example.com/series")
    chapters = plugin.list_chapters(url, get=page_get(html))
    assert [chapter.number for chapter in chapters] == ["31", "30"]
    assert all(chapter.url.startswith("http") for chapter in chapters)
    assert all(chapter.group for chapter in chapters)


@pytest.mark.parametrize("plugin", sites.plugins(), ids=lambda plugin: plugin.code)
def test_chapter_pages_uses_saved_page(plugin):
    html = fixture(plugin, "chapter")
    url = CHAPTER_URLS.get(plugin.code, "https://example.com/chapter-31")
    pages = plugin.chapter_pages(url, get=page_get(html))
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


def test_mangadex_reads_scanlation_group():
    plugin = sites.get("MangaDex")
    chapters_html = fixture(plugin, "chapters")
    chapters = plugin.list_chapters(SERIES_URLS["MangaDex"], get=page_get(chapters_html))
    assert [chapter.number for chapter in chapters] == ["31", "30"]
    assert chapters[0].group == "Scans Group"


def test_asura_reads_number_from_epcur_span_and_link_from_inepcx_anchor():
    plugin = sites.get("asura")
    html = fixture(plugin, "chapters")
    chapters = plugin.list_chapters("https://asurascans.com/comics/demo-story", get=page_get(html))
    # The anchor text has no number, so the number must come from the span.
    assert [chapter.number for chapter in chapters] == ["31", "30"]
    # The link must come from div.inepcx a.
    assert chapters[0].url == "https://asurascans.com/comics/demo-story/chapter-31"
    assert chapters[0].group == "Asura Team"


def test_asura_reads_chapters_from_comics_chapter_links():
    plugin = sites.get("asura")
    html = (FIXTURES / "asura_chapters_new.html").read_text(encoding="utf-8")
    # New asurascans.com layout: no div.inepcx and no div.eph-num.
    # The slug in the links carries a changing hex token (-6e0e08db here).
    for page_url in (
        "https://asurascans.com/comics/demo-story",
        "https://asurascans.com/comics/demo-story-c987e2a8",
        "https://asurascans.com/manga/4569947261-demo-story/",
    ):
        chapters = plugin.list_chapters(page_url, get=page_get(html))
        assert [chapter.number for chapter in chapters] == ["200", "199"]
        assert chapters[0].url == (
            "https://asurascans.com/comics/demo-story-6e0e08db/chapter/200"
        )
        assert chapters[1].url == (
            "https://asurascans.com/comics/demo-story-6e0e08db/chapter/199"
        )
        assert all(chapter.group == "Asura Scans" for chapter in chapters)


def test_mangelo_academia_link_steps_back():
    plugin = sites.get("Mangelo")
    html = (
        '<div class="chapter-list">'
        '<a class="chapter-name" href="https://www.manganato.com/academia/chapter-31">'
        "Chapter 31</a></div>"
    )
    chapters = plugin.list_chapters("https://www.manganato.com/academia", get=page_get(html))
    assert chapters[0].number == "30"
