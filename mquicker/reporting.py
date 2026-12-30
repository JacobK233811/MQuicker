"""Read-only actions: show all, show new, save results, view saved."""

import webbrowser
from collections import namedtuple
from datetime import datetime

from . import cloud, config, dynamic, sites, storage, ui
from .sites.base import ScrapeError
from .utils import format_chapter, parse_chapter

Result = namedtuple("Result", "manga latest link error group", defaults=("",))


def chapter_ahead(latest, previous):
    """True when latest is a real chapter number greater than previous."""
    return parse_chapter(latest) > parse_chapter(previous)


def check_one(manga):
    """Check one manga on its anchor site. One lookup per title.

    A failed check has error set and keeps the manga's own series link.
    """
    try:
        plugin = sites.get(manga.source)
        chapters = plugin.list_chapters(manga.link)
        if not chapters:
            raise ScrapeError("could not find a chapter list on the page")
        latest = chapters[0]
        return Result(manga, latest.number, latest.url, None, latest.group)
    except ScrapeError as exc:
        return Result(manga, None, manga.link, str(exc))


def _check_stream(mangas):
    """Yield one Result per manga as each check finishes.

    While a page loads, a live progress line sits on the terminal. The
    caller prints the result, then the next check replaces the line.
    """
    total = len(mangas)
    for number, manga in enumerate(mangas, 1):
        ui.progress(f"Checking {number}/{total}: {manga.name}...")
        try:
            result = check_one(manga)
        finally:
            ui.clear_progress()
        yield result


def check_all(mangas):
    """Check every manga on its anchor site. Returns one Result per manga."""
    return list(_check_stream(mangas))


def _latest_values(results):
    return [result.latest if result is not None and not result.error else None for result in results]


def _chapter_tag(result):
    return f" [{result.group}]" if result.group else ""


class _Tally:
    """Print each result as it arrives and count the outcomes."""

    def __init__(self, open_browser=True, opener=None, only_new=False):
        self.open_browser = open_browser
        self.opener = opener or webbrowser.open_new_tab
        self.only_new = only_new
        self.new = 0
        self.ok = 0
        self.failed = []

    def show(self, result):
        manga = result.manga
        previous = format_chapter(manga.chapter)
        if result.error:
            self.failed.append(result)
            print(ui.warn(f"  !  {manga.name}: check failed ({result.error})"), flush=True)
            return
        latest = result.latest
        if chapter_ahead(latest, manga.chapter):
            self.new += 1
            link = result.link or manga.link
            print(
                ui.warn(f"  NEW  {manga.name}: {previous} -> {latest}{_chapter_tag(result)}")
                + "  "
                + ui.info(link),
                flush=True,
            )
            if manga.status == config.UTD and self.open_browser:
                self.opener(link)
        else:
            self.ok += 1
            if not self.only_new:
                print(
                    ui.success(f"  OK   {manga.name}: {previous} -> {latest}{_chapter_tag(result)}"),
                    flush=True,
                )

    def summary(self):
        print(ui.dim(f"{self.new} new, {self.ok} up to date, {len(self.failed)} failed."), flush=True)


def _report(mangas, open_browser=True, opener=None, only_new=False):
    """Check every manga and print each result as it arrives.

    Returns the results in list order and the failed ones.
    """
    tally = _Tally(open_browser=open_browser, opener=opener, only_new=only_new)
    results = []
    for result in _check_stream(mangas):
        results.append(result)
        tally.show(result)
    tally.summary()
    return results, tally.failed


def _offer_reanchor(mangas, failed):
    if not failed:
        return 0
    from .personalize import offer_reanchor

    return offer_reanchor(mangas, [result.manga for result in failed])


def show_all(mangas, open_browser=True, opener=None):
    """Show every manga with its latest chapter."""
    if not mangas:
        print(ui.info("Your list is empty. Add manga first (menu option 6)."))
        return []
    storage.start_reading_session()
    print(ui.info(f"Checking {len(mangas)} manga..."), flush=True)
    results, failed = _report(mangas, open_browser=open_browser, opener=opener, only_new=False)
    dynamic.update_latest(mangas, _latest_values(results))
    _offer_reanchor(mangas, failed)
    cloud.log_action("all")
    return results


def show_new(mangas, open_browser=True, opener=None):
    """Show only manga that have a new chapter."""
    if not mangas:
        print(ui.info("Your list is empty. Add manga first (menu option 6)."))
        return []
    storage.start_reading_session()
    print(ui.info(f"Checking {len(mangas)} manga..."), flush=True)
    results, failed = _report(mangas, open_browser=open_browser, opener=opener, only_new=True)
    dynamic.update_latest(mangas, _latest_values(results))
    _offer_reanchor(mangas, failed)
    cloud.log_action("new")
    return results


def save_results(mangas):
    """Write the current check to saved/MMDDYY.txt."""
    if not mangas:
        print(ui.info("Your list is empty. Add manga first (menu option 6)."))
        return None
    print(ui.info(f"Checking {len(mangas)} manga..."), flush=True)
    lines = []
    results = []
    new_count = 0
    failed = []
    for result in _check_stream(mangas):
        results.append(result)
        manga = result.manga
        previous = format_chapter(manga.chapter)
        if result.error:
            failed.append(result)
            lines.append(f"FAILED {manga.name}: check failed ({result.error})\n\n")
            continue
        latest = result.latest
        if chapter_ahead(latest, manga.chapter):
            new_count += 1
            link = result.link or manga.link
            lines.append(
                f"NEW {manga.name}: {previous} -> {latest}{_chapter_tag(result)} + Link: {link}\n\n"
            )
        else:
            lines.append(f"{manga.name}: {previous} -> {latest}{_chapter_tag(result)}\n\n")
    storage.ensure_dirs()
    path = config.SAVED_DIR / f"{datetime.now().strftime('%m%d%y')}.txt"
    path.write_text("".join(lines), encoding="utf-8")
    dynamic.update_latest(mangas, _latest_values(results))
    _offer_reanchor(mangas, failed)
    print(ui.success(f"Saved {new_count} new chapter(s) to {path}"), flush=True)
    cloud.log_action("save")
    return path


def list_saved_files():
    """Saved result files, newest first."""
    storage.ensure_dirs()
    files = [
        path for path in config.SAVED_DIR.glob("*.txt")
        if path.name not in ("list.txt", "latest.txt")
    ]
    return sorted(files, key=lambda path: path.stat().st_mtime, reverse=True)


def view_saved():
    """List saved result files and show the one the user chooses."""
    files = list_saved_files()
    if not files:
        print(ui.info("No saved results yet. Choose Save Results (3) first."))
        return None
    print("Saved results:")
    for number, path in enumerate(files, 1):
        print(f"  {number}. {path.name}")
    raw = input("Choose a file number (Enter to cancel): ").strip()
    if not raw or not raw.isdigit() or not 1 <= int(raw) <= len(files):
        print("Cancelled.")
        return None
    path = files[int(raw) - 1]
    print()
    print(ui.bold(path.name))
    print(path.read_text(encoding="utf-8"))
    return path
