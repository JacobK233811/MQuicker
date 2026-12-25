"""Input helpers with clear questions and safe defaults."""

from . import config
from .utils import infer_status, parse_chapter


def confirm(question, default=False):
    """Ask a yes/no question. Enter picks the default."""
    hint = "[Y/n]" if default else "[y/N]"
    answer = input(f"{question} {hint} ").strip().lower()
    if not answer:
        return default
    return answer in ("y", "yes")


def ask_name(required=True, default=""):
    """Ask for the user's name. When required, an empty answer is refused."""
    while True:
        name = input("Enter your first name or username: ").strip()
        if name:
            return name
        if not required:
            return default
        print("Please enter a name.")


def ask_link():
    """Ask for a manga page link that starts with https://."""
    while True:
        link = input("Link to the manga page (starts with https://): ").strip()
        if link.startswith("https://") and "." in link:
            return link
        print("Please enter a full link that starts with https://")


def choose_source(default=None):
    """Show a numbered list of sources and return the chosen source code."""
    codes = list(config.SOURCE_METHODS)
    print("Supported sources:")
    for number, code in enumerate(codes, 1):
        site = config.SOURCE_SITES.get(code, "")
        print(f"  {number:>2}. {code:<11} {site}")
    fallback = default or codes[0]
    while True:
        raw = input(f"Source (number or code) [{fallback}]: ").strip()
        if not raw:
            return fallback
        if raw in config.SOURCE_METHODS:
            return raw
        if raw.isdigit() and 1 <= int(raw) <= len(codes):
            return codes[int(raw) - 1]
        print("Please choose a source from the list.")


def ask_chapter(title, latest=None, ask_utd=True):
    """Ask which chapter the user is on and infer the status code.

    Returns (chapter, status). Chapter 0 is yts, the latest chapter is
    utd, and anything in between is wip.
    """
    while True:
        raw = input(f"Which chapter of {title} are you on? (Enter for 0): ").strip()
        if not raw:
            chapter = 0
            break
        check = raw.replace(".", "", 1)
        if check.isdigit() and raw.count(".") <= 1:
            chapter = parse_chapter(raw)
            break
        print("Please enter a chapter number, for example 12 or 12.5.")

    status = infer_status(chapter, latest)
    if status == config.WIP and ask_utd and confirm("Are you up to date with the latest release?", default=False):
        status = config.UTD
    label = config.STATUS_LABELS[status]
    print(f"Status: {status} ({label})")
    return chapter, status


def ask_number(question, low=1, high=10):
    """Ask for a number within a range."""
    while True:
        raw = input(question).strip()
        try:
            value = float(raw)
        except ValueError:
            print(f"Please enter a number from {low} to {high}.")
            continue
        if low <= value <= high:
            return value
        print(f"Please enter a number from {low} to {high}.")
