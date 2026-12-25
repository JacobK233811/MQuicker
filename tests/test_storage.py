from mquicker import config, dynamic, storage
from mquicker.models import Manga


def test_first_run_has_no_mangas(home):
    assert storage.load_mangas() == []


def test_save_and_load_round_trip(home):
    mangas = [
        Manga("One", "https://example.com/one", "ReadMng", 10, "wip", "One Site"),
        Manga("Two", "https://example.com/two", "WP", 2.5, "utd", "Two Site"),
    ]
    storage.save_mangas(mangas)
    assert config.LIST_FILE.exists()
    assert config.LATEST_FILE.exists()
    loaded = storage.load_mangas()
    assert loaded == mangas


def test_load_handles_missing_progress_line(home):
    storage.ensure_dirs()
    config.LIST_FILE.write_text("One|https://example.com/one|ReadMng|\n", encoding="utf-8")
    loaded = storage.load_mangas()
    assert loaded[0].chapter == 0
    assert loaded[0].status == "yts"


def test_update_latest_only_advances_utd(home):
    mangas = [
        Manga("utd", "https://e.com/a", "ReadMng", 10, "utd"),
        Manga("wip", "https://e.com/b", "ReadMng", 5, "wip"),
        Manga("yts", "https://e.com/c", "ReadMng", 0, "yts"),
        Manga("failed", "https://e.com/d", "ReadMng", 10, "utd"),
    ]
    dynamic.update_latest(mangas, ["12", "30", "4", None])
    assert mangas[0].chapter == 12
    assert mangas[1].chapter == 5
    assert mangas[2].chapter == 0
    assert mangas[3].chapter == 10
    assert "12 utd" in config.LATEST_FILE.read_text(encoding="utf-8")


def test_read_write_user(home):
    assert storage.read_user() == (None, None)
    storage.write_user("Jacob", "7")
    assert storage.read_user() == ("Jacob", "7")


def test_reading_session_logs_time(home):
    storage.ensure_dirs()
    config.SESSION_FILE.write_text("2020-01-01T00:00:00", encoding="utf-8")
    seconds = storage.finish_reading_session()
    assert seconds > 0
    assert not config.SESSION_FILE.exists()
    text = config.READING_LOG.read_text(encoding="utf-8")
    assert text.strip().split(",")[1].isdigit()
    assert storage.total_reading_seconds() == seconds


def test_finish_reading_session_without_session(home):
    assert storage.finish_reading_session() == 0
