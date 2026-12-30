"""Read and write the local data files in the saved folder."""

from datetime import datetime
from itertools import zip_longest

from . import config
from .models import Manga


def ensure_dirs():
    config.SAVED_DIR.mkdir(parents=True, exist_ok=True)


def default_mangas():
    """The starter list shown to new users."""
    return [Manga(name=n, link=l, source=s) for n, l, s in config.DEFAULT_LIST]


def load_mangas():
    """Load saved/list.txt and saved/latest.txt. Returns [] on first run."""
    ensure_dirs()
    if not config.LIST_FILE.exists():
        return []
    list_lines = [line for line in config.LIST_FILE.read_text(encoding="utf-8").splitlines() if line.strip()]
    latest_lines = []
    if config.LATEST_FILE.exists():
        latest_lines = [line for line in config.LATEST_FILE.read_text(encoding="utf-8").splitlines() if line.strip()]
    mangas = []
    for list_line, latest_line in zip_longest(list_lines, latest_lines):
        if not list_line:
            continue
        manga = Manga.from_list_line(list_line, latest_line)
        if manga.name:
            mangas.append(manga)
    return mangas


def save_mangas(mangas):
    """Write both list.txt and latest.txt."""
    ensure_dirs()
    config.LIST_FILE.write_text("".join(m.to_list_line() for m in mangas), encoding="utf-8")
    save_progress(mangas)


def save_progress(mangas):
    """Write latest.txt only."""
    ensure_dirs()
    config.LATEST_FILE.write_text("".join(m.to_latest_line() for m in mangas), encoding="utf-8")


def read_user():
    """Return (name, id) from user.txt, or (None, None)."""
    try:
        lines = config.USER_FILE.read_text(encoding="utf-8").splitlines()
    except OSError:
        return None, None
    name = lines[0].strip() if lines else ""
    uid = lines[1].strip() if len(lines) > 1 else ""
    return name or None, uid or None


def write_user(name, uid):
    config.USER_FILE.write_text(f"{name}\n{uid}\n", encoding="utf-8")


def start_reading_session():
    """Remember when the user started reading. Used to track reading time."""
    try:
        ensure_dirs()
        config.SESSION_FILE.write_text(datetime.now().isoformat(timespec="seconds"), encoding="utf-8")
    except OSError:
        pass


def finish_reading_session():
    """Log seconds since the last check. Returns 0 when there is no session."""
    try:
        if not config.SESSION_FILE.exists():
            return 0
        started = datetime.fromisoformat(config.SESSION_FILE.read_text(encoding="utf-8").strip())
        config.SESSION_FILE.unlink()
    except (OSError, ValueError):
        return 0
    seconds = max(0, int((datetime.now() - started).total_seconds()))
    if seconds <= 0:
        return 0
    with open(config.READING_LOG, "a", encoding="utf-8") as log:
        log.write(f"{datetime.now().strftime('%Y-%m-%d')},{seconds}\n")
    return seconds


def total_reading_seconds():
    """Sum of all logged reading time."""
    try:
        lines = config.READING_LOG.read_text(encoding="utf-8").splitlines()
    except OSError:
        return 0
    total = 0
    for line in lines:
        parts = line.split(",")
        if len(parts) == 2 and parts[1].strip().isdigit():
            total += int(parts[1].strip())
    return total
