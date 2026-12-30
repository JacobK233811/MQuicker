from datetime import datetime

from mquicker import config, personalize, reporting, storage, sites, ui
from mquicker.models import Manga
from mquicker.reporting import Result
from mquicker.sites.base import Chapter, ScrapeError


def fake_checks(monkeypatch, results):
    """Make check_one return the prepared result for each manga."""
    by_manga = {id(result.manga): result for result in results}
    monkeypatch.setattr(reporting, "check_one", lambda manga: by_manga[id(manga)])


def test_show_new_reports_only_new_and_opens_utd(home, monkeypatch, capsys):
    mangas = [
        Manga("Wip New", "https://e.com/w", "ReadMng", 10, "wip"),
        Manga("Utd New", "https://e.com/u", "ReadMng", 5, "utd"),
        Manga("Utd Same", "https://e.com/s", "ReadMng", 7, "utd"),
    ]
    results = [
        Result(mangas[0], "12", "https://e.com/w/chapter-12", None, "Group A"),
        Result(mangas[1], "6", "https://e.com/u/chapter-6", None, "Group B"),
        Result(mangas[2], "7", "https://e.com/s/chapter-7", None, "Group C"),
    ]
    fake_checks(monkeypatch, results)
    opened = []
    reporting.show_new(mangas, opener=opened.append)
    out = capsys.readouterr().out
    assert "Wip New: 10 -> 12 [Group A]" in out
    assert "https://e.com/w/chapter-12" in out
    assert "Utd New: 5 -> 6 [Group B]" in out
    assert "Utd Same" not in out
    assert opened == ["https://e.com/u/chapter-6"]
    assert mangas[1].chapter == 6
    assert mangas[0].chapter == 10


def test_show_all_includes_ok_and_failed(home, feed, monkeypatch, capsys):
    mangas = [
        Manga("Current", "https://e.com/c", "ReadMng", 7, "wip"),
        Manga("Broken", "https://e.com/b", "ReadMng", 1, "wip"),
    ]
    results = [
        Result(mangas[0], "7", "https://e.com/c/chapter-7", None, "Group C"),
        Result(mangas[1], None, "https://e.com/b", "site returned HTTP 500"),
    ]
    fake_checks(monkeypatch, results)
    feed("n")
    reporting.show_all(mangas, opener=lambda url: None)
    out = capsys.readouterr().out
    assert "OK   Current: 7 -> 7 [Group C]" in out
    assert "Broken" in out and "check failed" in out
    assert "1 up to date, 1 failed" in out


def test_show_all_offers_reanchor_for_failed_manga(home, feed, monkeypatch):
    mangas = [
        Manga("Good", "https://e.com/g", "ReadMng", 1, "wip"),
        Manga("Broken", "https://old.example/b", "Mangelo", 5, "wip", "Broken Site"),
    ]
    results = [
        Result(mangas[0], "1", "https://e.com/g/chapter-1", None, "Group G"),
        Result(mangas[1], None, "https://old.example/b", "site returned HTTP 500"),
    ]
    fake_checks(monkeypatch, results)
    calls = []
    monkeypatch.setattr(personalize, "offer_reanchor", lambda all_mangas, failed: calls.append((all_mangas, failed)))
    reporting.show_all(mangas, opener=lambda url: None)
    assert len(calls) == 1
    assert calls[0][0] == mangas
    assert calls[0][1] == [mangas[1]]


def test_show_new_does_not_open_when_disabled(home, monkeypatch):
    mangas = [Manga("Utd", "https://e.com/u", "ReadMng", 5, "utd")]
    results = [Result(mangas[0], "6", "https://e.com/u/chapter-6", None, "")]
    fake_checks(monkeypatch, results)
    opened = []
    reporting.show_new(mangas, open_browser=False, opener=opened.append)
    assert opened == []


def test_show_all_prints_each_result_as_soon_as_it_is_checked(home, monkeypatch, capsys):
    mangas = [
        Manga("First", "https://e.com/1", "ReadMng", 1, "wip"),
        Manga("Second", "https://e.com/2", "ReadMng", 1, "wip"),
    ]
    results = [
        Result(mangas[0], "2", "https://e.com/1/chapter-2", None, ""),
        Result(mangas[1], "2", "https://e.com/2/chapter-2", None, ""),
    ]
    by_manga = {id(result.manga): result for result in results}
    seen = []

    def fake_check(manga):
        seen.append(capsys.readouterr().out)
        return by_manga[id(manga)]

    monkeypatch.setattr(reporting, "check_one", fake_check)
    reporting.show_all(mangas, opener=lambda url: None)
    out = capsys.readouterr().out
    assert "First: 1 -> 2" not in seen[0]
    assert "First: 1 -> 2" in seen[1]
    assert "Second: 1 -> 2" not in seen[1]
    assert "Second: 1 -> 2" in out
    assert "2 new, 0 up to date, 0 failed" in out
    assert "\r" not in "".join(seen) + out


def test_check_shows_progress_line_on_a_terminal(home, monkeypatch, capsys):
    mangas = [Manga("Only", "https://e.com/o", "ReadMng", 1, "wip")]
    results = [Result(mangas[0], "2", "https://e.com/o/chapter-2", None, "")]
    fake_checks(monkeypatch, results)
    monkeypatch.setattr(ui, "is_live", lambda: True)
    reporting.show_all(mangas, opener=lambda url: None)
    out = capsys.readouterr().out
    assert "Checking 1/1: Only..." in out
    assert "\r\x1b[K" in out
    assert out.index("Checking 1/1: Only...") < out.index("NEW  Only: 1 -> 2")


def test_check_all_uses_anchor_site_only(monkeypatch):
    calls = []

    class FakePlugin:
        def __init__(self, code):
            self.code = code

        def list_chapters(self, link):
            calls.append((self.code, link))
            if self.code == "Broken":
                raise ScrapeError("site returned HTTP 500")
            return [
                Chapter("12", f"{link}/chapter-12", f"{self.code} Group"),
                Chapter("11", f"{link}/chapter-11", f"{self.code} Group"),
            ]

    monkeypatch.setattr(sites, "get", lambda code: FakePlugin(code))
    mangas = [
        Manga("One", "https://one.example/demo", "Mangelo", 10, "wip"),
        Manga("Two", "https://two.example/demo", "ReadMng", 5, "wip"),
        Manga("Bad", "https://bad.example/demo", "Broken", 1, "wip"),
    ]
    results = reporting.check_all(mangas)
    assert calls == [
        ("Mangelo", "https://one.example/demo"),
        ("ReadMng", "https://two.example/demo"),
        ("Broken", "https://bad.example/demo"),
    ]
    assert results[0].latest == "12"
    assert results[0].group == "Mangelo Group"
    assert results[0].link == "https://one.example/demo/chapter-12"
    assert results[2].error == "site returned HTTP 500"
    assert results[2].link == "https://bad.example/demo"


def test_save_results_writes_file(home, monkeypatch, capsys):
    mangas = [
        Manga("New One", "https://e.com/n", "ReadMng", 10, "wip"),
        Manga("Old One", "https://e.com/o", "ReadMng", 7, "wip"),
    ]
    results = [
        Result(mangas[0], "12", "https://e.com/n/chapter-12", None, "Scans Group"),
        Result(mangas[1], "7", "https://e.com/o/chapter-7", None, ""),
    ]
    fake_checks(monkeypatch, results)
    path = reporting.save_results(mangas)
    assert path == config.SAVED_DIR / f"{datetime.now().strftime('%m%d%y')}.txt"
    text = path.read_text(encoding="utf-8")
    assert "NEW New One: 10 -> 12 [Scans Group] + Link: https://e.com/n/chapter-12" in text
    assert "Old One: 7 -> 7" in text
    assert "Saved 1 new chapter" in capsys.readouterr().out


def test_view_saved_shows_chosen_file(home, feed, capsys):
    storage.ensure_dirs()
    (config.SAVED_DIR / "010125.txt").write_text("first file\n", encoding="utf-8")
    (config.SAVED_DIR / "010226.txt").write_text("second file\n", encoding="utf-8")
    feed("1")
    chosen = reporting.view_saved()
    out = capsys.readouterr().out
    assert chosen is not None
    assert "010125.txt" in out or "010226.txt" in out
    assert chosen.read_text(encoding="utf-8") in out


def test_view_saved_cancel_and_empty(home, feed, capsys):
    assert reporting.view_saved() is None
    assert "No saved results" in capsys.readouterr().out
    storage.ensure_dirs()
    (config.SAVED_DIR / "010125.txt").write_text("data\n", encoding="utf-8")
    feed("")
    assert reporting.view_saved() is None
    assert "Cancelled" in capsys.readouterr().out


def test_list_saved_files_excludes_data_files(home):
    storage.save_mangas([Manga("A", "https://e.com/a", "ReadMng", 0, "yts")])
    (config.SAVED_DIR / "010125.txt").write_text("data\n", encoding="utf-8")
    names = [path.name for path in reporting.list_saved_files()]
    assert names == ["010125.txt"]


def test_chapter_ahead():
    assert reporting.chapter_ahead("12", 10.5) is True
    assert reporting.chapter_ahead("10", 10) is False
    assert reporting.chapter_ahead("10.5", 10) is True
