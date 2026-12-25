# Architecture

MQuicker is a small Python package with one thin entry script.

```text
checker.py            entry point; starts mquicker.cli.main()
mquicker/
  config.py           paths, source tables, status codes, sheet IDs
  models.py           Manga dataclass, list/progress line parsing
  utils.py            stateless helpers: number parsing, status inference
  storage.py          read/write saved files, user name, reading time
  scraper.py          HTTP requests, HTML finding, teaser handling
  dynamic.py          JavaScript sources (optional PyQt5), latest updates
  cloud.py            optional Google Sheets logging, never fatal
  prompts.py          input helpers: source menu, chapter/status, confirms
  personalize.py      setup wizard, add, change_current, delete, rate
  reporting.py        check_all, show_all, show_new, save_results, view_saved
  ui.py               colors, banner, menu text, action map
  cli.py              argparse, single commands, interactive loop
```

## Data flow

1. `cli.main()` loads `saved/list.txt` and `saved/latest.txt` through
   `storage.load_mangas()`. Each entry becomes a `Manga` object.
2. `reporting.check_all()` checks each manga:
   - Static sources call `scraper.manga_strip()`.
   - Dynamic sources are checked in one batch by `dynamic.fetch_dynamic()`.
   - A result is a `Result(manga, latest, link, error)`.
3. `reporting` prints results or writes `saved/MMDDYY.txt`.
4. `dynamic.update_latest()` advances `utd` manga to their latest chapter
   and saves `saved/latest.txt`. `yts` and `wip` entries keep what the user
   entered.
5. `personalize` actions change the `Manga` objects and save both files.

## Why the split

- `config.py` holds shared values. Nothing in it depends on other modules,
  so every other module can import it safely.
- `utils.py` has only stateless functions. They are easy to test.
- `models.py` keeps name, link, source, chapter, and status together.
  Status is inferred with `utils.infer_status()`.
- `scraper.py` does the network and HTML work. It raises `ScrapeError` so
  callers can show one friendly line per failed manga.
- `dynamic.py` owns everything about JavaScript sites, including the
  `latest.txt` update that follows a check.
- `cloud.py` is optional. Every function catches its own errors, so missing
  packages, missing credentials, or no internet never stop the program.
- `cli.py` is the only module that reads `sys.argv` or starts the loop.

## Dynamic sources

Sources listed in `config.DYNAMIC_SOURCES` load their chapter list with
JavaScript. MQuicker opens each page in a hidden Qt WebEngine view, waits
for the load to finish, and reads the same HTML element and class that the
static scraper uses. PyQt5 is imported only when a dynamic check runs.

If PyQt5 is missing, every dynamic entry gets a friendly failure message
and the static sources still work.

## Source tables

To add a static source, add three entries in `mquicker/config.py`:

1. `SOURCE_METHODS[code]`: the class name or index of the chapter link.
2. `SOURCE_ELEMENTS[code]`: the HTML tag that holds it (default `a`).
3. `SOURCE_SITES[code]`: a short description for the source menu.

If the site needs JavaScript, also add the code to `DYNAMIC_SOURCES`.
Add a test in `tests/test_scraper.py` with a small HTML sample.

## Optional cloud logging

`access/key.key` and `access/lock.json` decrypt to Google service account
credentials in `access/credentials.json` on first use. `MQUICKER_OFFLINE=1`
or `--offline` disables all cloud calls. Tests never use the cloud because
the temporary data folder has no access files.
