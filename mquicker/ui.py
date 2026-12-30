"""Terminal colours, banner, menu, and help text."""

import os
import shutil
import sys

from colorama import Fore, Style, init as colorama_init

from . import config

colorama_init()
COLOR = sys.stdout.isatty() and not os.environ.get("NO_COLOR")


def paint(text, color=""):
    if COLOR and color:
        return f"{color}{text}{Style.RESET_ALL}"
    return str(text)


def success(text):
    return paint(text, Fore.GREEN)


def info(text):
    return paint(text, Fore.LIGHTBLUE_EX)


def warn(text):
    return paint(text, Fore.LIGHTYELLOW_EX)


def error(text):
    return paint(text, Fore.LIGHTRED_EX)


def accent(text):
    return paint(text, Fore.LIGHTMAGENTA_EX)


def dim(text):
    return paint(text, Fore.LIGHTBLACK_EX)


def bold(text):
    return paint(text, Style.BRIGHT)


def is_live():
    """True when stdout is a terminal that can show a live status line."""
    try:
        return sys.stdout.isatty()
    except (AttributeError, ValueError):
        return False


def progress(text):
    """Show a status line that the next result replaces. No-op when piped."""
    if not is_live():
        return
    width = shutil.get_terminal_size((80, 24)).columns
    line = str(text)
    if len(line) > width - 4:
        line = line[: max(0, width - 7)].rstrip() + "..."
    sys.stdout.write("\r  " + dim(line) + "\x1b[K")
    sys.stdout.flush()


def clear_progress():
    """Erase the line from progress(). No-op when piped."""
    if not is_live():
        return
    sys.stdout.write("\r\x1b[K")
    sys.stdout.flush()


def banner():
    title = f"{config.APP_NAME} {config.VERSION}"
    subtitle = "Never click through links to check for a new chapter."
    width = max(len(title), len(subtitle)) + 4
    lines = [
        "+" + "-" * (width - 2) + "+",
        "| " + title.center(width - 4) + " |",
        "| " + subtitle.center(width - 4) + " |",
        "+" + "-" * (width - 2) + "+",
    ]
    return "\n".join(success(line) for line in lines)


MENU = [
    ("1", "Show All", "List every manga with its latest chapter"),
    ("2", "Show New", "Show only manga with a new chapter"),
    ("3", "Save Results", "Write the current check to saved/MMDDYY.txt"),
    ("4", "View Saved", "Open a saved results file"),
    ("5", "Change Current", "Update the chapter you have read"),
    ("6", "Add Manga", "Track a new manga"),
    ("7", "Delete Manga", "Remove manga from your list"),
    ("8", "Rate Manga", "Rate manga for future recommendations"),
    ("9", "Close", "Exit MQuicker"),
]

ACTIONS = {
    "1": "all",
    "2": "new",
    "3": "save",
    "4": "saved",
    "5": "current",
    "6": "add",
    "7": "delete",
    "8": "rate",
    "9": "close",
    "q": "close",
}


def menu_text():
    rows = []
    for key, label, _description in MENU:
        rows.append(f"{accent(key)} {label}")
    return "\n  ".join(rows)


def help_examples():
    return (
        "Commands:\n"
        "  python checker.py            start the interactive menu\n"
        "  python checker.py all        show every manga and its latest chapter\n"
        "  python checker.py new        show only manga with a new chapter\n"
        "  python checker.py save       write results to saved/MMDDYY.txt\n"
        "  python checker.py saved      open a saved results file\n"
        "  python checker.py current    update the chapters you have read\n"
        "  python checker.py add        add a manga\n"
        "  python checker.py reanchor   move a manga to another site\n"
        "  python checker.py delete     remove manga from your list\n"
        "  python checker.py rate       rate your manga\n"
        "  python checker.py primer     run the setup wizard again\n"
    )
