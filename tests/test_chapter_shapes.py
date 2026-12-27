import sys
import unittest
from pathlib import Path

from bs4 import BeautifulSoup

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import source_finder

FIXTURES = Path(__file__).resolve().parent / "fixtures"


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


if __name__ == "__main__":
    unittest.main()
