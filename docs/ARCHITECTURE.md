# Architecture

MQuicker is a small Python package with one thin entry script and one
folder of site plug-ins.

```text
checker.py            entry point; starts mquicker.cli.main()
mquicker/
  config.py           paths, status codes, sheet IDs, starter list
  models.py           Manga dataclass, list/progress line parsing
  utils.py            stateless helpers: number parsing, status inference
  storage.py          read/write saved files, user name, reading time
  dynamic.py          optional PyQt5 page loader, latest updates
  cloud.py            optional Google Sheets logging, never fatal
  prompts.py          input helpers: source menu, match picker, confirms
  personalize.py      setup, add, re-anchor, change_current, delete, rate
  reporting.py        check_one, check_all, show_all, show_new, save_results, view_saved
  ui.py               colors, banner, menu text, action map
  cli.py              argparse, single commands, interactive loop
  sites/
    __init__.py       plug-in registry: plugins(), codes(), get(code)
    base.py           Series, Chapter, ScrapeError, SitePlugin, fetch_html
    readmng.py        one file per site
    mangelo.py
    wp.py
    mr.py
    kakalot.py
    lh.py
    asura.py
    zero.py
    manhuascan.py
    mangadex.py
    inmanga.py
```

## Data flow

1. `cli.main()` loads `saved/list.txt` and `saved/latest.txt` through
   `storage.load_mangas()`. Each entry becomes a `Manga` object with
   `name`, `link`, `source`, `site_title`, `chapter`, and `status`.
2. `reporting.check_one()` checks each manga on its anchor site only:
   - `sites.get(manga.source)` returns the site plug-in.
   - The plug-in's `list_chapters(manga.link)` makes one page lookup and
     returns chapters, newest first, each with a number, chapter link,
     and scanlation group name.
   - The first chapter is the latest. A result is
     `Result(manga, latest, link, error, group)`.
3. `reporting` shows a progress line while each page loads and prints
   each result as soon as its check finishes, or writes
   `saved/MMDDYY.txt`. The group name and chapter link are shown for
   source credit. `check_all()` returns the full result list.
4. `dynamic.update_latest()` advances `utd` manga to their latest chapter
   and saves `saved/latest.txt`. `yts` and `wip` entries keep what the user
   entered.
5. If a check failed, `reporting` offers to re-anchor those manga with
   `personalize.offer_reanchor()`. Re-anchor changes only `source`,
   `link`, and `site_title`. Chapter and status stay the same.
6. `personalize` actions change the `Manga` objects and save both files.

A check makes one site lookup per manga. There is no cross-site title
matching during a check. Title matching happens only in `personalize.add()`
and `personalize.reanchor_one()`.

## Site plug-in interface

Every site is one file in `mquicker/sites/`. The file sets `PLUGIN` to an
instance of a `SitePlugin` subclass. `sites/__init__.py` discovers files
on import, so adding a file adds a site.

The three jobs:

| Job | Call | Returns |
| --- | --- | --- |
| Search for a title | `plugin.search(title)` | list of `Series(title, url, source)` |
| List chapters | `plugin.list_chapters(url)` | list of `Chapter(number, url, group)`, newest first |
| Chapter page links | `plugin.chapter_pages(url)` | list of reader page URLs |

Each job takes an optional `get=None` argument for tests. Tests pass a
fake reader that returns a saved page copy. Without `get`, the plug-in
uses `requests` (or the optional PyQt5 page loader when `dynamic = True`).

A plug-in raises `ScrapeError` with a short message when a page cannot
be loaded or understood. It does not print or ask questions.

`SitePlugin` in `base.py` does the shared HTML work with CSS selectors:

- `code`: source code stored in `saved/list.txt`.
- `site`: short site name for the source menu.
- `order`: place in the source menu.
- `credit`: group name fallback when a site does not list a group.
- `dynamic`: `True` when the chapter list needs JavaScript.
- `search_url`: search URL template with `{query}`.
- `search_selector`: CSS selector for search result links.
- `chapter_selector`: CSS selector for chapter entries. The entry can be
  the link or a container with a link and a group element.
- `group_selector`: optional CSS selector for the scanlation group name
  inside a chapter entry.
- `page_selector`: CSS selector for page images on a chapter page.

Override `adjust_latest(chapter)` when a site posts an empty teaser
chapter before the real one. Override a job method when selectors are not
enough.

## Adding a site

1. Save a copy of the site's search page, chapter list page, and one
   chapter page under `tests/fixtures/sites/` as
   `<filename>_search.html`, `<filename>_chapters.html`, and
   `<filename>_chapter.html`.
2. Create `mquicker/sites/<filename>.py` with a `SitePlugin` subclass and
   `PLUGIN = YourPlugin()`. Set the selectors and `code`, `site`, `order`,
   `credit`, and `dynamic`.
3. Run `pytest`. `tests/test_sites.py` runs every plug-in against its
   saved page copies.

No change is needed in `reporting.py`, `personalize.py`, or the registry.

## Dynamic sources

A plug-in with `dynamic = True` loads its page through `dynamic.load_html()`.
MQuicker opens the page in a hidden Qt WebEngine view, waits for the load
to finish, and returns the HTML to the plug-in. PyQt5 is imported only
when a dynamic plug-in runs a lookup.

If PyQt5 is missing, that plug-in raises `ScrapeError` with a clear
message. The check fails and offers to re-anchor that manga. Static sites
still work.

## Re-anchor design

- Each manga has one anchor site. There is no automatic multi-site
  fallback.
- When an anchor site fails, the user sees the error and can re-anchor the
  manga to a site they choose.
- Re-anchor searches the new site with the stored `site_title` (or the
  user's name when the site title is empty). The user picks a match or
  pastes a link.
- Chapter number and status are kept. Only the anchor site, site title,
  and link change.
- Issue #20 (switch link or source after a pickup threshold) is covered
  for now by manual re-anchor. Automatic switching is not built.

## Why the split

- `config.py` holds shared values. Nothing in it depends on other modules,
  so every other module can import it safely.
- `utils.py` has only stateless functions. They are easy to test.
- `models.py` keeps the user's name, anchor site, site title, link,
  chapter, and status together.
- `sites/` keeps site knowledge out of the app. The app only calls
  `search`, `list_chapters`, and `chapter_pages`.
- `dynamic.py` owns everything about JavaScript pages, including the
  `latest.txt` update that follows a check.
- `cloud.py` is optional. Every function catches its own errors, so missing
  packages, missing credentials, or no internet never stop the program.
- `cli.py` is the only module that reads `sys.argv` or starts the loop.

## Optional cloud logging

`access/key.key` and `access/lock.json` decrypt to Google service account
credentials in `access/credentials.json` on first use. `MQUICKER_OFFLINE=1`
or `--offline` disables all cloud calls. Tests never use the cloud because
the temporary data folder has no access files.
