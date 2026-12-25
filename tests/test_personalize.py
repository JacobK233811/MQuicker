from mquicker import config, personalize, storage
from mquicker.models import Manga


def test_format_duration():
    assert personalize.format_duration(45) == "45s"
    assert personalize.format_duration(312) == "5m 12s"
    assert personalize.format_duration(3720) == "1h 02m"


def test_first_run_setup_asks_name_and_keeps_chosen_manga(home, feed):
    feed("Jacob", "", "10", "n", "n", "n")
    kept = personalize.setup()
    assert len(kept) == 1
    assert kept[0].name == config.DEFAULT_LIST[0][0]
    assert kept[0].chapter == 10
    assert kept[0].status == "wip"
    assert storage.read_user() == ("Jacob", "0")
    assert len(storage.load_mangas()) == 1


def test_first_run_requires_name(home, feed, capsys):
    feed("", "Jacob", "", "0", "n", "n")
    kept = personalize.setup()
    assert "Please enter a name." in capsys.readouterr().out
    assert storage.read_user()[0] == "Jacob"
    assert kept[0].status == "yts"


def test_add_uses_source_menu_and_infers_status(home, feed):
    mangas = []
    feed("New Manga", "https://example.com/new", "2", "5", "n", "n")
    added = personalize.add(mangas)
    assert len(added) == 1
    assert added[0].source == "ReadMng"
    assert added[0].chapter == 5
    assert added[0].status == "wip"
    saved = storage.load_mangas()
    assert saved[0].name == "New Manga"


def test_add_can_mark_utd(home, feed):
    mangas = []
    feed("Complete", "https://example.com/c", "ReadMng", "20", "y", "n")
    added = personalize.add(mangas)
    assert added[0].status == "utd"


def test_delete_manga_needs_confirmation(home, feed):
    mangas = [
        Manga("Keep", "https://e.com/1", "ReadMng", 1, "wip"),
        Manga("Drop", "https://e.com/2", "ReadMng", 2, "wip"),
    ]
    storage.save_mangas(mangas)
    feed("n", "y", "y")
    removed = personalize.delete_manga(mangas)
    assert removed == 1
    assert [m.name for m in mangas] == ["Keep"]
    assert [m.name for m in storage.load_mangas()] == ["Keep"]


def test_delete_keeps_when_second_confirm_is_no(home, feed):
    mangas = [Manga("Drop", "https://e.com/2", "ReadMng", 2, "wip")]
    storage.save_mangas(mangas)
    feed("y", "n")
    assert personalize.delete_manga(mangas) == 0
    assert len(storage.load_mangas()) == 1


def test_change_current_updates_wip_and_logs_reading_time(home, feed):
    mangas = [
        Manga("Done", "https://e.com/1", "ReadMng", 10, "utd"),
        Manga("Reading", "https://e.com/2", "ReadMng", 5, "wip"),
    ]
    storage.save_mangas(mangas)
    storage.ensure_dirs()
    config.SESSION_FILE.write_text("2020-01-01T00:00:00", encoding="utf-8")
    feed("y", "30", "n")
    changed = personalize.change_current(mangas)
    assert changed == 1
    assert mangas[0].chapter == 10
    assert mangas[1].chapter == 30
    assert config.READING_LOG.exists()


def test_change_current_skips_utd(home, feed):
    mangas = [Manga("Done", "https://e.com/1", "ReadMng", 10, "utd")]
    storage.save_mangas(mangas)
    feed()
    assert personalize.change_current(mangas) == 0


def test_rate_collects_values(home, feed):
    mangas = [Manga("Demo", "https://e.com/1", "ReadMng", 1, "wip")]
    feed("y", "8", "7", "6", "5", "4", "9", "y", "n")
    rated = personalize.rate(mangas)
    assert len(rated) == 1
    assert rated[0][0] == "Demo"
    assert rated[0][1:7] == [8.0, 7.0, 6.0, 5.0, 4.0, 9.0]
    assert rated[0][7:] == [1.0, 0.0]


def test_empty_list_actions(home, capsys):
    assert personalize.change_current([]) == 0
    assert personalize.delete_manga([]) == 0
    assert personalize.rate([]) == []
    assert "empty" in capsys.readouterr().out
