from datetime import datetime

from mquicker import config, reporting, storage
from mquicker.models import Manga
from mquicker.reporting import Result


def test_show_new_reports_only_new_and_opens_utd(home, monkeypatch, capsys):
    mangas = [
        Manga("Wip New", "https://e.com/w", "ReadMng", 10, "wip"),
        Manga("Utd New", "https://e.com/u", "ReadMng", 5, "utd"),
        Manga("Utd Same", "https://e.com/s", "ReadMng", 7, "utd"),
    ]
    results = [
        Result(mangas[0], "12", "https://e.com/w/chapter-12", None),
        Result(mangas[1], "6", "https://e.com/u/chapter-6", None),
        Result(mangas[2], "7", "https://e.com/s/chapter-7", None),
    ]
    monkeypatch.setattr(reporting, "check_all", lambda m: results)
    opened = []
    reporting.show_new(mangas, opener=opened.append)
    out = capsys.readouterr().out
    assert "Wip New: 10 -> 12" in out
    assert "https://e.com/w/chapter-12" in out
    assert "Utd New: 5 -> 6" in out
    assert "Utd Same" not in out
    assert opened == ["https://e.com/u/chapter-6"]
    assert mangas[1].chapter == 6
    assert mangas[0].chapter == 10


def test_show_all_includes_ok_and_failed(home, monkeypatch, capsys):
    mangas = [
        Manga("Current", "https://e.com/c", "ReadMng", 7, "wip"),
        Manga("Broken", "https://e.com/b", "ReadMng", 1, "wip"),
    ]
    results = [
        Result(mangas[0], "7", "https://e.com/c/chapter-7", None),
        Result(mangas[1], None, "https://e.com/b", "site returned HTTP 500"),
    ]
    monkeypatch.setattr(reporting, "check_all", lambda m: results)
    reporting.show_all(mangas, opener=lambda url: None)
    out = capsys.readouterr().out
    assert "OK   Current: 7 -> 7" in out
    assert "Broken" in out and "check failed" in out
    assert "1 up to date, 1 failed" in out


def test_show_new_does_not_open_when_disabled(home, monkeypatch):
    mangas = [Manga("Utd", "https://e.com/u", "ReadMng", 5, "utd")]
    results = [Result(mangas[0], "6", "https://e.com/u/chapter-6", None)]
    monkeypatch.setattr(reporting, "check_all", lambda m: results)
    opened = []
    reporting.show_new(mangas, open_browser=False, opener=opened.append)
    assert opened == []


def test_save_results_writes_file(home, monkeypatch, capsys):
    mangas = [
        Manga("New One", "https://e.com/n", "ReadMng", 10, "wip"),
        Manga("Old One", "https://e.com/o", "ReadMng", 7, "wip"),
    ]
    results = [
        Result(mangas[0], "12", "https://e.com/n/chapter-12", None),
        Result(mangas[1], "7", "https://e.com/o/chapter-7", None),
    ]
    monkeypatch.setattr(reporting, "check_all", lambda m: results)
    path = reporting.save_results(mangas)
    assert path == config.SAVED_DIR / f"{datetime.now().strftime('%m%d%y')}.txt"
    text = path.read_text(encoding="utf-8")
    assert "NEW New One: 10 -> 12 + Link: https://e.com/n/chapter-12" in text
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
