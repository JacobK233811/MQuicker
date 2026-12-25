from mquicker import prompts
from mquicker.sites.base import Series


def test_choose_source_by_number(feed):
    feed("3")
    assert prompts.choose_source() == "WP"


def test_choose_source_by_code(feed):
    feed("ReadMng")
    assert prompts.choose_source() == "ReadMng"


def test_choose_source_blank_uses_default(feed):
    feed("")
    assert prompts.choose_source(default="MR") == "MR"


def test_choose_source_retries_bad_input(feed, capsys):
    feed("nope", "99", "2")
    assert prompts.choose_source() == "ReadMng"
    assert "Please choose a source" in capsys.readouterr().out


def test_ask_chapter_zero_is_yts(feed):
    feed("")
    assert prompts.ask_chapter("Demo") == (0, "yts")


def test_ask_chapter_infers_wip(feed):
    feed("12")
    assert prompts.ask_chapter("Demo", ask_utd=False) == (12, "wip")


def test_ask_chapter_infers_utd_from_latest(feed):
    feed("20")
    assert prompts.ask_chapter("Demo", latest="20") == (20, "utd")


def test_ask_chapter_can_mark_utd(feed):
    feed("20", "y")
    assert prompts.ask_chapter("Demo") == (20, "utd")


def test_ask_chapter_retries_bad_chapter(feed, capsys):
    feed("abc", "12.5")
    assert prompts.ask_chapter("Demo", ask_utd=False) == (12.5, "wip")
    assert "Please enter a chapter number" in capsys.readouterr().out


def test_confirm_defaults(feed):
    feed("")
    assert prompts.confirm("Sure?", default=True) is True
    feed("")
    assert prompts.confirm("Sure?", default=False) is False
    feed("yes")
    assert prompts.confirm("Sure?", default=False) is True


def test_choose_source_unknown_default_falls_back_to_first(feed):
    feed("")
    assert prompts.choose_source(default="NoSuchSite") == "Mangelo"


def test_choose_match_by_number(feed):
    matches = [Series("One", "https://e.com/1", "ReadMng"), Series("Two", "https://e.com/2", "ReadMng")]
    feed("2")
    assert prompts.choose_match(matches) == ("Two", "https://e.com/2")


def test_choose_match_accepts_pasted_link(feed):
    feed("https://e.com/manual")
    assert prompts.choose_match([], default_title="Demo") == ("Demo", "https://e.com/manual")


def test_choose_match_cancel_and_retry(feed, capsys):
    feed("nope", "")
    assert prompts.choose_match([], default_title="Demo") is None
    assert "Please choose a match number" in capsys.readouterr().out


def test_ask_number_retries(feed, capsys):
    feed("11", "x", "7")
    assert prompts.ask_number("Score? ", 1, 10) == 7
    assert "Please enter a number" in capsys.readouterr().out
