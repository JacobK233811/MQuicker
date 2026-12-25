from mquicker.utils import (
    format_chapter,
    infer_status,
    num_puller,
    parse_chapter,
)


def test_num_puller_finds_int_and_float():
    assert num_puller("Chapter 150") == [150]
    assert num_puller("chapter: 305.1 extra 7") == [305.1, 7]


def test_num_puller_without_numbers():
    assert num_puller("no numbers here") == [-1]


def test_parse_chapter():
    assert parse_chapter("150") == 150
    assert parse_chapter("305.1") == 305.1
    assert parse_chapter("150 wip") == 150
    assert parse_chapter("bad") == 0
    assert parse_chapter(12) == 12


def test_format_chapter():
    assert format_chapter(150.0) == "150"
    assert format_chapter(305.5) == "305.5"


def test_infer_status():
    assert infer_status(0) == "yts"
    assert infer_status(12, 12) == "utd"
    assert infer_status(13, 12) == "utd"
    assert infer_status(12, 20) == "wip"
    assert infer_status(12) == "wip"
