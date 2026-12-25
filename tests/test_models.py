from mquicker.models import Manga, parse_latest_line


def test_from_list_line_reads_old_pipe_format():
    line = "Solo Leveling (1)|https://example.com/solo|asura|\n"
    manga = Manga.from_list_line(line, "150 wip\n")
    assert manga.name == "Solo Leveling (1)"
    assert manga.link == "https://example.com/solo"
    assert manga.source == "asura"
    assert manga.site_title == ""
    assert manga.chapter == 150
    assert manga.status == "wip"


def test_from_list_line_reads_site_title():
    line = "Solo|https://example.com/solo|asura|Solo Leveling|\n"
    manga = Manga.from_list_line(line, "150 wip\n")
    assert manga.name == "Solo"
    assert manga.site_title == "Solo Leveling"


def test_from_list_line_without_progress_defaults_to_yts():
    manga = Manga.from_list_line("Kingdom|https://example.com/k|ReadMng|\n")
    assert manga.chapter == 0
    assert manga.status == "yts"


def test_to_lines_round_trip():
    manga = Manga("Yuan Zun", "https://example.com/y", "WP", 25.5, "wip", "Yuan Zun Site")
    assert manga.to_list_line() == "Yuan Zun|https://example.com/y|WP|Yuan Zun Site|\n"
    assert manga.to_latest_line() == "25.5 wip\n"
    again = Manga.from_list_line(manga.to_list_line(), manga.to_latest_line())
    assert again == manga


def test_parse_latest_line_falls_back_to_inferred_status():
    assert parse_latest_line("0 yts") == (0, "yts")
    assert parse_latest_line("10 unknown") == (10, "wip")
    assert parse_latest_line("") == (0, "yts")


def test_dynamic_source_flag():
    assert Manga("a", "b", "WP").uses_dynamic_source is True
    assert Manga("a", "b", "ReadMng").uses_dynamic_source is False
    assert Manga("a", "b", "NoSuchSite").uses_dynamic_source is False
