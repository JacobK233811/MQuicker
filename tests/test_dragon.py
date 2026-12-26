from io import StringIO

from mquicker import cli, dragon, ui


class FakeTTY(StringIO):
    def isatty(self):
        return True


def test_frames_are_well_formed_and_move():
    frames = dragon.FRAMES
    assert len(frames) == 6
    assert len(set(frames)) == len(frames)
    height = len(frames[0])
    for frame in frames:
        assert len(frame) == height
        assert all(len(line) <= dragon.WIDTH for line in frame)
    # Eye: open on most frames, closed on the blink frames.
    assert any("( o )" in line for frame in frames for line in frame)
    assert any("( - )" in line for frame in frames for line in frame)
    # Motion: the wing peak row and the tail (last row) change.
    tops = {next(i for i, line in enumerate(frame) if line.strip()) for frame in frames}
    tails = {frame[-1].split("/")[-1] for frame in frames}
    assert tops == {0, 1}
    assert len(tails) > 1
    assert len({line for frame in frames for line in frame if "( " in line}) > 1
    # The rest frame has the eye open.
    assert any("( o )" in line for line in dragon.frame(dragon.REST_INDEX))


def test_render_frame_uses_app_colours(monkeypatch):
    plain = dragon.render_frame(0)
    assert "\x1b[" not in plain
    assert "/" in plain and "( o )" in plain

    monkeypatch.setattr(ui, "COLOR", True)
    colored = dragon.render_frame(0)
    assert "\x1b[" in colored
    assert "///" in colored
    # Strip colour codes: the text is unchanged.
    import re

    assert re.sub(r"\x1b\[[0-9;]*m", "", colored) == plain


def test_animate_prints_one_frame_on_plain_stream(monkeypatch):
    slept = []
    stream = StringIO()
    dragon.animate(stream=stream, sleep=slept.append)
    output = stream.getvalue()
    assert slept == []
    assert "\x1b[" not in output
    assert output == dragon.render_frame(dragon.REST_INDEX) + "\n"


def test_animate_plays_loop_on_tty_and_holds_rest(monkeypatch):
    monkeypatch.delenv(dragon.NO_ANIMATION_ENV, raising=False)
    slept = []
    stream = FakeTTY()
    dragon.animate(stream=stream, cycles=1, delay=0.01, sleep=slept.append)
    output = stream.getvalue()
    # One sleep per move plus the final settle to the rest frame.
    assert slept == [0.01] * len(dragon.FRAMES)
    assert output.count(dragon._HIDE_CURSOR) == 1
    assert output.count(dragon._SHOW_CURSOR) == 1
    assert output.count("\x1b[2K") == len(dragon.FRAMES) * len(dragon.FRAMES[0])
    rest_tail = dragon.render_frame(dragon.REST_INDEX).split("\n")[-1]
    assert (dragon._CLEAR_LINE + rest_tail + "\n" + dragon._SHOW_CURSOR) in output
    assert output.endswith("\n" + dragon._SHOW_CURSOR)


def test_animate_can_be_switched_off(monkeypatch):
    monkeypatch.setenv(dragon.NO_ANIMATION_ENV, "1")
    stream = FakeTTY()
    dragon.animate(stream=stream, sleep=lambda _d: None)
    assert "\x1b[" not in stream.getvalue()


def test_interactive_shows_dragon_then_keeps_menu_flow(home, feed, capsys):
    feed("9")
    assert cli.interactive([]) == 0
    out = capsys.readouterr().out
    # Static dragon on a non-terminal, above the banner, and the menu works.
    assert out.index("\\ ////") < out.index("MQuicker")
    assert "1 Show All" in out
    assert "Goodbye!" in out
    assert "\x1b[" not in out
