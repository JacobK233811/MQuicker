"""Actions that change the user's list: setup, add, re-anchor, update, delete, rate."""

from . import cloud, config, sites, storage, ui
from .models import Manga
from .prompts import ask_chapter, ask_name, ask_number, choose_match, choose_source, confirm
from .sites.base import ScrapeError
from .utils import format_chapter


def format_duration(seconds):
    """Show seconds as '5m 12s' or '1h 02m'."""
    seconds = int(seconds)
    hours, rest = divmod(seconds, 3600)
    minutes, secs = divmod(rest, 60)
    if hours:
        return f"{hours}h {minutes:02d}m"
    if minutes:
        return f"{minutes}m {secs:02d}s"
    return f"{secs}s"


def setup(mangas=None):
    """First-run wizard: save the user name, then choose manga and chapters."""
    print("Welcome to MQuicker! Let's set up your reading list.")
    name, uid = storage.read_user()
    if not name or name == "Fill":
        name = ask_name(required=True)
        uid = cloud.next_user_id() or "0"
        storage.write_user(name, uid)
        print(f"Thanks, {name}.")
    elif not uid:
        uid = "0"
        storage.write_user(name, uid)

    starter = mangas if mangas else storage.default_mangas()
    kept = primer(starter)
    if kept:
        print(f"Setup complete. You are tracking {len(kept)} manga.")
        print("Tip: choose 1 to check for new chapters, or 5 to update your progress.")
    return kept


def primer(mangas):
    """Keep only the chosen manga and ask for the current chapter of each."""
    print("For each manga, choose whether to keep it and which chapter you are on.")
    print("Enter a chapter number, or press Enter for a new manga you have not started.")
    kept = []
    for manga in mangas:
        if not confirm(f"Keep {manga.name}?", default=True):
            continue
        chapter, status = ask_chapter(manga.name)
        manga.chapter = chapter
        manga.status = status
        kept.append(manga)
    storage.save_mangas(kept)
    cloud.log_action("primer", len(kept))
    cloud.log_mangas("primer", [m.name for m in kept])
    return kept


def _search(plugin, title):
    """Search one site and return matches, or [] with a clear message."""
    try:
        return plugin.search(title)
    except ScrapeError as exc:
        print(ui.warn(f"Search failed ({exc})."))
        return []


def add(mangas):
    """Add one or more manga to the list.

    The site is chosen first. The title is matched on that site only, and
    the site's own title and URL are stored with the manga.
    """
    added = []
    while True:
        print("\nAdd a manga")
        name = input("Name: ").strip()
        if not name:
            print("Name cannot be empty.")
            continue
        source = choose_source()
        plugin = sites.get(source)
        matches = _search(plugin, name)
        chosen = choose_match(matches, default_title=name)
        if chosen is None:
            print("Add cancelled.")
            if not confirm("Add another manga?", default=False):
                break
            continue
        site_title, link = chosen
        chapter, status = ask_chapter(name)
        manga = Manga(
            name=name,
            link=link,
            source=source,
            chapter=chapter,
            status=status,
            site_title=site_title,
        )
        mangas.append(manga)
        added.append(manga)
        storage.save_mangas(mangas)
        print(f"Added {name} (site: {site_title}).")
        if not confirm("Add another manga?", default=False):
            break
    cloud.log_action("add manga", len(added))
    cloud.log_mangas("add manga", [m.name for m in added])
    return added


def reanchor_one(manga):
    """Move one manga to a new anchor site. Progress is kept.

    Returns True when the manga moved, False when the user cancelled.
    """
    print(f"Re-anchor {manga.name} (currently {manga.source}).")
    source = choose_source(default=manga.source)
    plugin = sites.get(source)
    query = manga.site_title or manga.name
    matches = _search(plugin, query)
    chosen = choose_match(matches, default_title=query)
    if chosen is None:
        print("Re-anchor cancelled.")
        return False
    site_title, link = chosen
    old_source = manga.source
    manga.source = source
    manga.link = link
    manga.site_title = site_title or query
    print(
        f"Re-anchored {manga.name} to {source} (was {old_source}). "
        f"Chapter stays at {format_chapter(manga.chapter)} ({manga.status})."
    )
    return True


def offer_reanchor(mangas, failed):
    """Offer to re-anchor manga whose check failed. mangas is the full list."""
    changed = 0
    for manga in failed:
        if not confirm(f"Re-anchor {manga.name} to another site?", default=False):
            continue
        if reanchor_one(manga):
            changed += 1
    if changed:
        storage.save_mangas(mangas)
        print(f"Re-anchored {changed} manga.")
    return changed


def reanchor(mangas):
    """Ask which manga to re-anchor and move them to a site the user picks."""
    if not mangas:
        print("Your list is empty. Add manga first.")
        return 0
    print("Re-anchor keeps your chapter number and status.")
    changed = 0
    for manga in list(mangas):
        if not confirm(f"Re-anchor {manga.name} (currently {manga.source})?", default=False):
            continue
        if reanchor_one(manga):
            changed += 1
    if changed:
        storage.save_mangas(mangas)
        print(f"Re-anchored {changed} manga.")
    else:
        print("No manga re-anchored.")
    return changed


def change_current(mangas):
    """Ask for a new chapter for each manga that is not up to date."""
    if not mangas:
        print("Your list is empty. Add manga first.")
        return 0
    changed = 0
    for manga in mangas:
        if manga.status == config.UTD:
            continue
        question = (
            f"Update {manga.name}? You are on chapter "
            f"{format_chapter(manga.chapter)} ({manga.status})."
        )
        if not confirm(question, default=False):
            continue
        chapter, status = ask_chapter(manga.name)
        if chapter != manga.chapter or status != manga.status:
            manga.chapter = chapter
            manga.status = status
            changed += 1
    storage.save_progress(mangas)
    seconds = storage.finish_reading_session()
    if seconds:
        print(f"Logged {format_duration(seconds)} of reading time.")
    cloud.log_action("change current", changed)
    print(f"Updated {changed} manga.")
    return changed


def delete_manga(mangas):
    """Remove chosen manga from the list. Keeping is the default."""
    if not mangas:
        print("Your list is empty.")
        return 0
    removed = 0
    for manga in list(mangas):
        if not confirm(f"Delete {manga.name} from your list?", default=False):
            continue
        if not confirm(f"Are you sure you want to delete {manga.name}?", default=False):
            continue
        mangas.remove(manga)
        removed += 1
        print(f"Deleted {manga.name}.")
    if removed:
        storage.save_mangas(mangas)
        cloud.log_action("delete", removed)
    print(f"Removed {removed} manga.")
    return removed


def rate(mangas):
    """Collect ratings for a future recommendation feature."""
    if not mangas:
        print("Your list is empty. Add manga first.")
        return []
    rated = []
    scales = ("Overall", "Plot", "Action", "Romance", "Comedy", "Art")
    for manga in mangas:
        if not confirm(f"Rate {manga.name}?", default=False):
            continue
        values = [manga.name]
        for scale in scales:
            values.append(ask_number(f"How would you rate {manga.name}'s {scale} from 1 to 10? ", 1, 10))
        for trait in ("Family Friendly", "Happy"):
            values.append(1.0 if confirm(f"Is {manga.name} {trait}?", default=False) else 0.0)
        rated.append(values)
    if rated:
        cloud.log_ratings(rated)
        print(f"Saved {len(rated)} rating(s). Thank you!")
    return rated
