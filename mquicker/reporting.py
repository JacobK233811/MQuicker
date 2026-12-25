"""Read-only actions: show all, show new, save results, view saved."""

import webbrowser
from collections import namedtuple
from datetime import datetime

from . import cloud, config, dynamic, storage, ui
from .scraper import ScrapeError, chapter_ahead, manga_strip
from .utils import format_chapter

Result = namedtuple("Result", "manga latest link error")


def check_all(mangas):
    """Check every manga and return one Result per manga."""
    results = [None] * len(mangas)
    dynamic_indexes = [i for i, manga in enumerate(mangas) if manga.uses_dynamic_source]
    dynamic_set = set(dynamic_indexes)
    for i, manga in enumerate(mangas):
        if i in dynamic_set:
            continue
        try:
            latest, link = manga_strip(manga)
            results[i] = Result(manga, latest, link, None)
        except ScrapeError as exc:
            results[i] = Result(manga, None, manga.link, str(exc))

    if dynamic_indexes:
        print(ui.dim("Loading JavaScript websites..."))
        dynamic_mangas = [mangas[i] for i in dynamic_indexes]
        fetched = dynamic.fetch_dynamic(dynamic_mangas)
        for i, (chapter, link) in zip(dynamic_indexes, fetched):
            manga = mangas[i]
            if chapter is None:
                results[i] = Result(manga, None, manga.link, "page did not load (needs PyQt5?)")
            else:
                results[i] = Result(manga, chapter, link or manga.link, None)
    return results


def _latest_values(results):
    return [result.latest if result is not None and not result.error else None for result in results]


def _report(results, open_browser=True, opener=None, only_new=False):
    opener = opener or webbrowser.open_new_tab
    new_count = 0
    ok_count = 0
    failed = 0
    for result in results:
        manga = result.manga
        previous = format_chapter(manga.chapter)
        if result.error:
            failed += 1
            print(ui.warn(f"  !  {manga.name}: check failed ({result.error})"))
            continue
        latest = result.latest
        if chapter_ahead(latest, manga.chapter):
            new_count += 1
            link = result.link or manga.link
            print(ui.warn(f"  NEW  {manga.name}: {previous} -> {latest}") + "  " + ui.info(link))
            if manga.status == config.UTD and open_browser:
                opener(link)
        else:
            ok_count += 1
            if not only_new:
                print(ui.success(f"  OK   {manga.name}: {previous} -> {latest}"))
    print(ui.dim(f"{new_count} new, {ok_count} up to date, {failed} failed."))
    return new_count


def show_all(mangas, open_browser=True, opener=None):
    """Show every manga with its latest chapter."""
    if not mangas:
        print(ui.info("Your list is empty. Add manga first (menu option 6)."))
        return []
    storage.start_reading_session()
    print(ui.info(f"Checking {len(mangas)} manga..."))
    results = check_all(mangas)
    _report(results, open_browser=open_browser, opener=opener, only_new=False)
    dynamic.update_latest(mangas, _latest_values(results))
    cloud.log_action("all")
    return results


def show_new(mangas, open_browser=True, opener=None):
    """Show only manga that have a new chapter."""
    if not mangas:
        print(ui.info("Your list is empty. Add manga first (menu option 6)."))
        return []
    storage.start_reading_session()
    print(ui.info(f"Checking {len(mangas)} manga..."))
    results = check_all(mangas)
    _report(results, open_browser=open_browser, opener=opener, only_new=True)
    dynamic.update_latest(mangas, _latest_values(results))
    cloud.log_action("new")
    return results


def save_results(mangas):
    """Write the current check to saved/MMDDYY.txt."""
    if not mangas:
        print(ui.info("Your list is empty. Add manga first (menu option 6)."))
        return None
    print(ui.info(f"Checking {len(mangas)} manga..."))
    results = check_all(mangas)
    storage.ensure_dirs()
    path = config.SAVED_DIR / f"{datetime.now().strftime('%m%d%y')}.txt"
    lines = []
    new_count = 0
    for result in results:
        manga = result.manga
        previous = format_chapter(manga.chapter)
        if result.error:
            lines.append(f"FAILED {manga.name}: check failed ({result.error})\n\n")
            continue
        latest = result.latest
        if chapter_ahead(latest, manga.chapter):
            new_count += 1
            link = result.link or manga.link
            lines.append(f"NEW {manga.name}: {previous} -> {latest} + Link: {link}\n\n")
        else:
            lines.append(f"{manga.name}: {previous} -> {latest}\n\n")
    path.write_text("".join(lines), encoding="utf-8")
    dynamic.update_latest(mangas, _latest_values(results))
    print(ui.success(f"Saved {new_count} new chapter(s) to {path}"))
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
