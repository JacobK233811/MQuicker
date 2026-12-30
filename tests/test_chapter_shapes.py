"""Tests for the new-shape finders in source_finder.py.

All tests read saved HTML files from tests/fixtures/. No test uses the
network.
"""

import unittest
from pathlib import Path

from bs4 import BeautifulSoup

import source_finder

FIXTURES = Path(__file__).parent / "fixtures"


def fixture(name):
    return (FIXTURES / name).read_text(encoding="utf-8")


class AsuraShapeTests(unittest.TestCase):
    def test_new_layout_finds_highest_chapter_link(self):
        html = fixture("asura_new.html")
        found = source_finder.asura_chapter_links(
            html, "https://asurascans.com/comics/solo-leveling-6e0e08db")
        self.assertEqual(
            found,
            (200, "https://asurascans.com/comics/solo-leveling-6e0e08db/chapter/200"))

    def test_slug_token_does_not_hide_the_chapter_links(self):
        html = fixture("asura_new.html")
        for url in (
            "https://asurascans.com/comics/solo-leveling",
            "https://asurascans.com/comics/solo-leveling-c987e2a8",
            "https://asurascans.com/manga/4569947261-solo-leveling/",
        ):
            found = source_finder.asura_chapter_links(html, url)
            self.assertEqual(
                found,
                (200, "https://asurascans.com/comics/solo-leveling-6e0e08db/chapter/200"))

    def test_old_layout_is_not_a_new_link_page(self):
        html = fixture("asura_old.html")
        self.assertIsNone(
            source_finder.asura_chapter_links(
                html, "https://asurascanz.com/manga/eleceed/"))

    def test_old_eph_num_shape_still_parses(self):
        soup = BeautifulSoup(fixture("asura_old.html"), "html.parser")
        tag = soup.find("div", class_="eph-num").a
        self.assertEqual(tag.attrs["href"], "https://asurascanz.com/solo-leveling-chapter-432/")
        self.assertIn("432", tag.text)


class MangaDexShapeTests(unittest.TestCase):
    def test_chapter_grid_finds_highest_chapter_link(self):
        html = fixture("mangadex_chapters.html")
        found = source_finder.mangadex_chapter_links(
            html, "https://mangadex.org/title/a2c1d849-af05-4bbc-b2a7-866ebb10331f/")
        self.assertEqual(
            found,
            (12, "https://mangadex.org/chapter/c86e006a-6a9f-4b4d-b61b-b79819087189"))

    def test_page_without_chapter_grid_returns_none(self):
        self.assertIsNone(
            source_finder.mangadex_chapter_links(
                fixture("asura_new.html"), "https://mangadex.org/title/x/"))


class InMangaShapeTests(unittest.TestCase):
    def test_chap_list_takes_last_option_and_builds_link(self):
        html = fixture("inmanga_chap_list.html")
        url = "https://inmanga.com/ver/manga/One-Piece/1201/70a3be08-5df2-4f5e-a624-103d957da5c9"
        found = source_finder.inmanga_chap_list(html, url)
        self.assertEqual(
            found,
            (1202, "https://inmanga.com/ver/manga/One-Piece/1202/5ac0f206-5483-40b9-b581-ad5a4a04a2d7"))

    def test_page_without_chap_list_returns_none(self):
        self.assertIsNone(
            source_finder.inmanga_chap_list(
                fixture("asura_old.html"), "https://inmanga.com/ver/manga/x/"))


if __name__ == "__main__":
    unittest.main()
