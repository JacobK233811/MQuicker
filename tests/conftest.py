import pytest

from mquicker import config


@pytest.fixture
def home(tmp_path):
    """Point all MQuicker data paths at a temporary folder."""
    old_root = config.ROOT
    config.set_root(tmp_path)
    yield tmp_path
    config.set_root(old_root)


@pytest.fixture
def feed(monkeypatch):
    """Feed a list of answers to input() calls, in order."""
    answers = iter([])

    def set_answers(*values):
        nonlocal answers
        answers = iter(str(v) for v in values)
        monkeypatch.setattr("builtins.input", lambda prompt="": next(answers))

    return set_answers
