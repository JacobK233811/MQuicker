import pytest

from mquicker import cli, ui


def test_parser_accepts_every_command():
    parser = cli.build_parser()
    for command in cli.COMMANDS:
        assert parser.parse_args([command]).command == command


def test_parser_rejects_unknown_command(capsys):
    parser = cli.build_parser()
    with pytest.raises(SystemExit) as exc:
        parser.parse_args(["nope"])
    assert exc.value.code == 2
    assert "invalid choice" in capsys.readouterr().err


def test_version_option(capsys):
    parser = cli.build_parser()
    with pytest.raises(SystemExit) as exc:
        parser.parse_args(["--version"])
    assert exc.value.code == 0
    assert "MQuicker" in capsys.readouterr().out


def test_help_lists_commands(capsys):
    parser = cli.build_parser()
    with pytest.raises(SystemExit):
        parser.parse_args(["--help"])
    out = capsys.readouterr().out
    assert "Show" not in out  # argparse text is plain
    assert "python checker.py new" in out
    assert "--offline" in out
    assert "--no-browser" in out


def test_menu_actions_match_menu_entries():
    keys = {key for key, _label, _desc in ui.MENU}
    assert keys == {key for key in ui.ACTIONS if key != "q"}


def test_run_action_dispatches(home, monkeypatch):
    calls = []
    monkeypatch.setattr(cli.reporting, "show_all", lambda m, open_browser=True: calls.append("all"))
    monkeypatch.setattr(cli.personalize, "delete_manga", lambda m: calls.append("delete"))
    monkeypatch.setattr(cli.personalize, "reanchor", lambda m: calls.append("reanchor"))
    mangas = []
    cli.run_action("all", mangas)
    cli.run_action("reanchor", mangas)
    cli.run_action("delete", mangas)
    assert calls == ["all", "reanchor", "delete"]


def test_main_runs_single_command(home, monkeypatch):
    from mquicker import storage
    from mquicker.models import Manga

    storage.save_mangas([Manga("Demo", "https://e.com/d", "ReadMng", 0, "yts")])
    called = []
    monkeypatch.setattr(cli.reporting, "show_new", lambda m, open_browser=True: called.append(m))
    assert cli.main(["new"]) == 0
    assert len(called) == 1


def test_interactive_close(home, feed):
    feed("9")
    assert cli.interactive([]) == 0


def test_interactive_retries_bad_choice(home, feed, capsys):
    feed("x", "q")
    assert cli.interactive([]) == 0
    assert "Please choose a number" in capsys.readouterr().out
