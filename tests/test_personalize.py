from mquicker import config, personalize, storage
from mquicker.models import Manga
from mquicker.sites.base import ScrapeError, Series


class FakePlugin:
    def __init__(self, matches=None, error=None):
        self.matches = matches or []
        self.error = error

    def search(self, title):
        if self.error:
            raise ScrapeError(self.error)
        return self.matches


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


def test_add_searches_chosen_site_and_stores_site_title(home, feed, monkeypatch):
    plugin = FakePlugin([Series("Site New", "https://www.readmng.com/newsite", "ReadMng")])
    monkeypatch.setattr(personalize.sites, "get", lambda code: plugin)
    mangas = []
    feed("New Manga", "2", "1", "5", "n", "n")
    added = personalize.add(mangas)
    assert len(added) == 1
    assert added[0].source == "ReadMng"
    assert added[0].link == "https://www.readmng.com/newsite"
    assert added[0].site_title == "Site New"
    assert added[0].chapter == 5
    assert added[0].status == "wip"
    saved = storage.load_mangas()
    assert saved[0].site_title == "Site New"


def test_add_can_mark_utd(home, feed, monkeypatch):
    plugin = FakePlugin([Series("Complete Site", "https://www.readmng.com/c", "ReadMng")])
    monkeypatch.setattr(personalize.sites, "get", lambda code: plugin)
    mangas = []
    feed("Complete", "ReadMng", "1", "20", "y", "n")
    added = personalize.add(mangas)
    assert added[0].status == "utd"


def test_add_without_match_asks_for_link(home, feed, monkeypatch, capsys):
    monkeypatch.setattr(personalize.sites, "get", lambda code: FakePlugin([]))
    mangas = []
    feed("Dango", "ReadMng", "https://www.readmng.com/dango", "", "n")
    added = personalize.add(mangas)
    assert added[0].link == "https://www.readmng.com/dango"
    assert added[0].site_title == "Dango"
    assert "No matches found" in capsys.readouterr().out


def test_add_search_failure_falls_back_to_link(home, feed, monkeypatch, capsys):
    plugin = FakePlugin(error="site returned HTTP 500")
    monkeypatch.setattr(personalize.sites, "get", lambda code: plugin)
    mangas = []
    feed("Dango", "ReadMng", "https://www.readmng.com/dango", "0", "n")
    added = personalize.add(mangas)
    assert len(added) == 1
    out = capsys.readouterr().out
    assert "Search failed" in out


def test_add_cancel_does_not_save(home, feed, monkeypatch, capsys):
    monkeypatch.setattr(personalize.sites, "get", lambda code: FakePlugin([]))
    mangas = []
    feed("Dango", "ReadMng", "", "n")
    added = personalize.add(mangas)
    assert added == []
    assert "Add cancelled" in capsys.readouterr().out


def test_reanchor_one_moves_site_and_keeps_progress(home, feed, monkeypatch):
    plugin = FakePlugin([Series("Site Demo", "https://www.readmng.com/demo", "ReadMng")])
    monkeypatch.setattr(personalize.sites, "get", lambda code: plugin)
    manga = Manga("Demo", "https://old.example/demo", "Mangelo", 5, "wip", "Site Demo")
    feed("ReadMng", "1")
    assert personalize.reanchor_one(manga) is True
    assert manga.source == "ReadMng"
    assert manga.link == "https://www.readmng.com/demo"
    assert manga.site_title == "Site Demo"
    assert manga.chapter == 5
    assert manga.status == "wip"


def test_reanchor_one_cancel_keeps_anchor(home, feed, monkeypatch):
    plugin = FakePlugin([Series("Site Demo", "https://www.readmng.com/demo", "ReadMng")])
    monkeypatch.setattr(personalize.sites, "get", lambda code: plugin)
    manga = Manga("Demo", "https://old.example/demo", "Mangelo", 5, "wip", "Site Demo")
    feed("ReadMng", "")
    assert personalize.reanchor_one(manga) is False
    assert manga.source == "Mangelo"
    assert manga.link == "https://old.example/demo"


def test_offer_reanchor_saves_the_full_list(home, feed, monkeypatch):
    plugin = FakePlugin([Series("Site Demo", "https://www.readmng.com/demo", "ReadMng")])
    monkeypatch.setattr(personalize.sites, "get", lambda code: plugin)
    good = Manga("Good", "https://e.com/good", "ReadMng", 3, "wip")
    broken = Manga("Broken", "https://old.example/demo", "Mangelo", 5, "wip", "Site Demo")
    mangas = [good, broken]
    storage.save_mangas(mangas)
    feed("y", "ReadMng", "1")
    assert personalize.offer_reanchor(mangas, [broken]) == 1
    saved = storage.load_mangas()
    assert [manga.name for manga in saved] == ["Good", "Broken"]
    assert saved[1].link == "https://www.readmng.com/demo"
    assert saved[1].chapter == 5


def test_reanchor_command_asks_each_manga(home, feed, monkeypatch):
    plugin = FakePlugin([Series("Site Demo", "https://www.readmng.com/demo", "ReadMng")])
    monkeypatch.setattr(personalize.sites, "get", lambda code: plugin)
    keep = Manga("Keep", "https://e.com/keep", "Mangelo", 1, "wip", "Keep")
    move = Manga("Move", "https://e.com/move", "Mangelo", 2, "wip", "Move")
    storage.save_mangas([keep, move])
    feed("n", "y", "ReadMng", "1")
    assert personalize.reanchor([keep, move]) == 1
    assert keep.source == "Mangelo"
    assert move.source == "ReadMng"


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
    assert personalize.reanchor([]) == 0
    assert "empty" in capsys.readouterr().out
