"""Paths, supported sources, and shared settings for MQuicker."""

import os
from collections import defaultdict
from pathlib import Path

APP_NAME = "MQuicker"
VERSION = "3.0.0"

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

# Source code -> class name (or index) used by the scraper.
SOURCE_METHODS = {
    "Mangelo": "chapter-name text-nowrap",
    "ReadMng": "chnumber",
    "WP": "wp-manga-chapter",
    "MR": "wp-manga-chapter",
    "Kakalot": "chapter-list",
    "lh": "chapter",
    "asura": "eph-num",
    "Zero": "col-md-6 col-12",
    "ManhuaScan": "title",
    "MangaDex": "chapter-link",
    "InManga": "list-group-item custom-list-group-item ",
}

# Human-readable site list for the source menu.
SOURCE_SITES = {
    "Mangelo": "manganato.com",
    "ReadMng": "readmng.com",
    "WP": "manhuaplus.com, pmscans.com, isekaiscanmanga.com, ...",
    "MR": "mangaread.org, mangaeffect.com, ...",
    "Kakalot": "mangkakalot.com",
    "lh": "lhtranslation.net",
    "asura": "asurascans.com",
    "Zero": "zeroscans.com",
    "ManhuaScan": "manhuascan.com",
    "MangaDex": "mangadex.org",
    "InManga": "inmanga.com",
}

# HTML tag that holds the chapter link for each source.
SOURCE_ELEMENTS = defaultdict(lambda: "a")
for _code in ("WP", "MR"):
    SOURCE_ELEMENTS[_code] = "li"
for _code in ("Kakalot", "asura", "Zero"):
    SOURCE_ELEMENTS[_code] = "div"
for _code in ("ManhuaScan", "MangaDex"):
    SOURCE_ELEMENTS[_code] = "span"

# Sources that load their chapter list with JavaScript.
DYNAMIC_SOURCES = ("WP", "asura", "Zero", "MangaDex", "InManga")

# Starter list for new users.
DEFAULT_LIST = [
    ("Chronicles of Heavenly Demon", "https://www.readmng.com/chronicles-of-heavenly-demon-3", "ReadMng"),
    ("Iruma-Kun", "https://www.readmng.com/mairimashita-iruma-kun", "ReadMng"),
    ("Kingdom", "https://www.readmng.com/kingdom", "ReadMng"),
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
