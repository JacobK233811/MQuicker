"""Paths, supported sources, and shared settings for MQuicker."""

import os
from pathlib import Path

APP_NAME = "MQuicker"
VERSION = "3.1.0"

# Status codes
YTS = "yts"
WIP = "wip"
UTD = "utd"
STATUSES = (YTS, WIP, UTD)
STATUS_LABELS = {
    YTS: "yet to start",
    WIP: "work in progress",
    UTD: "up to date",
}

# Site plug-ins live in mquicker/sites/. See sites/base.py for the
# interface. The source menu is built from the plug-in registry.

# Starter list for new users.
DEFAULT_LIST = [
    ("Chronicles of Heavenly Demon", "https://www.mangaread.org/manga/chronicles-of-heavenly-demon-manhwa/", "MR"),
    ("Iruma-Kun", "https://www.mangaread.org/manga/mairimashita-iruma-kun/", "MR"),
    ("Kingdom", "https://www.mangaread.org/manga/kingdom/", "MR"),
]

# Google Sheets IDs used for optional usage logging.
SHEET_LOG = "1TXi-nkh6G585FzE8-jAo8mnakVCGelDSL9oKo2Pb9tM"
SHEET_LISTS = "1o2HEEjF4mh8s_eQfTVyMqhd5POOPJMxdLkuA7iORQ64"
SHEET_RATINGS = "1eG1rgmkOGj6xAMNgLB24uvA4ocjxnDYUKr7svitpLVE"


def set_root(root):
    """Point all data paths at a new folder. Used by tests."""
    global ROOT, SAVED_DIR, LIST_FILE, LATEST_FILE, USER_FILE
    global ACCESS_DIR, READING_LOG, SESSION_FILE, MASCOT_FILE
    ROOT = Path(root)
    SAVED_DIR = ROOT / "saved"
    LIST_FILE = SAVED_DIR / "list.txt"
    LATEST_FILE = SAVED_DIR / "latest.txt"
    USER_FILE = ROOT / "user.txt"
    ACCESS_DIR = ROOT / "access"
    READING_LOG = SAVED_DIR / "reading_time.csv"
    SESSION_FILE = SAVED_DIR / ".session"
    MASCOT_FILE = ROOT / "MQuicker_Mascot.txt"


set_root(os.environ.get("MQUICKER_HOME") or Path(__file__).resolve().parent.parent)
