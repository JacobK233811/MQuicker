# Changelog

## 3.1.0 - revamp/open-issues

Site plug-ins and one anchor site per series. Built on the 3.0.0 revamp.

### Added

- The dragon mascot from v2.0 is back. A small animated ASCII dragon
  now sits above the menu banner (`mquicker/dragon.py`). Its wing
  breathes, the eye blinks, and the tail tip flicks on a short idle loop
  in the app colours. The loop holds the rest frame while a prompt waits
  for input and never reads typed keys. Set `MQUICKER_NO_ANIMATION=1` to
  show only the rest frame.
- Site plug-in package `mquicker/sites/`. Each site is one plug-in file
  with the same three jobs: search for a title, list chapters, and get
  the page links for a chapter. The registry finds new files on its own.
- Each series is anchored to one site at add time. MQuicker asks for the
  name, the site, then searches that site for the title. The user picks
  a match. The series stores the anchor site code, the site's own title,
  and the URL. Old lists still load.
- Check All, Show New, Save Results, and Save stay fast: one lookup per
  series on its anchor site only, with no cross-site title matching.
- Source credit: each chapter result shows the scanlation group name in
  square brackets and prints the link to the original chapter page.
  Saved reports include the group name too.
- Manual re-anchor. When a check fails, MQuicker shows the error and
  offers to re-anchor that series to a site the user picks. Re-anchor
  keeps the chapter number and status. New command:
  `python checker.py reanchor`.
- Issue #20 note: manual re-anchor is now the way to switch a series to
  another site or source. Automatic switching after a pickup threshold
  is not built.

### Changed

- Show All, Show New, and Save Results show a progress line while a page
  loads and print each result as soon as its check finishes, like the
  old app. Page script warnings from the hidden Qt browser are hidden
  again.
- Replaced `mquicker/scraper.py` with the plug-in package. Plug-in pages
  are parsed with CSS selectors in each site file.
- Live site fixes: WordPress search uses `div.post-title h3 a`. Asura now
  uses `asurascans.com`, `div.bsx a` for search, and `div#readerarea img`
  for chapter pages. It reads chapter links of the form
  `/comics/<slug>/chapter/<n>` and keeps the old `div.inepcx` rule for
  `asurascanz.com`. MangaDex uses its public API for search, chapters,
  and pages instead of page selectors.
- `mquicker/dynamic.py` now loads one JavaScript page for a plug-in
  instead of batching all dynamic pages. It sets the Qt platform plugin
  path from the installed PyQt5, which fixes the Windows "Could not find
  the Qt platform plugin" error.
- Optional PyQt5 packages are pinned in `requirements-optional.txt` to
  versions that work on Windows.
- `saved/list.txt` now uses four fields:
  `Name|Link|Source|SiteTitle|`. The old three-field format still loads.
- Search matches are title matches only at add or re-anchor time.
- Docs updated: `README.md`, `docs/USAGE.md`, `docs/ARCHITECTURE.md`,
  and `docs/MAINTAINER.md`.

### Tests

- 121 offline pytest tests, including the dragon animation frames,
  colouring, timing, and the hold-while-waiting behaviour.
  `tests/test_sites.py` checks all 11 site plug-ins with saved copies of
  pages in `tests/fixtures/sites/`.
- Added tests for add-time search, anchor storage, re-anchor, group
  credit, and the check-failure re-anchor offer.

## 3.0.0 - revamp/open-issues

A look-and-feel revamp that also fixes the open issues that could be done
on a branch.

### Changed

- Split the single `checker.py` into the `mquicker` package (#15, #46).
- Added a `Manga` dataclass to own name, link, source, chapter, and
  status (#27).
- New clear banner, colored output, menu, and `--help` text.
- New command line: `all`, `new`, `save`, `saved`, `current`, `add`,
  `delete`, `rate`, `primer`, plus `--offline`, `--no-browser`, and
  `--version`.
- First run starts the setup wizard. The menu no longer lists Primer; run
  `python checker.py primer` to repeat it (#29).
- Source choice is a numbered menu; type a number or a source code (#31).
- Status codes are inferred from the chapter (#18).
- Add and update no longer ask for a status code.
- New View Saved option and `saved` command (#17).
- New Delete Manga option and `delete` command (#32).
- New-chapter links point to the chapter page, including WIP entries (#19).
- Reading time between Show All/New and Change Current is logged to
  `saved/reading_time.csv` (#16).
- Scraper has request timeouts and friendly per-manga errors.
- Cloud logging is optional and never stops MQuicker; it also no longer
  needs the internet at startup.
- JavaScript sites load PyQt5 only when needed (#15).

### Install and docs

- All installers use Python's built-in `venv`. Miniconda is gone (#28).
- One-step installers for Windows, macOS, and Linux (#24, #23, #26).
- Double-clickable macOS launcher copied to the Desktop (#34).
- Update scripts replace code files without touching `saved/`.
- New README, `docs/USAGE.md`, `docs/ARCHITECTURE.md`, and
  `docs/MAINTAINER.md` (#22).
- Split requirements into core, optional, and dev files.

### Tests

- Added 65 offline pytest tests in `tests/` (#37).

### Still open

- #14 GUI option
- #20 Switch link and source after pickup threshold (manual re-anchor
  covers switching; automatic switching is not built)
- #21 MyAnimeList import/export
- #30 Installation page banners on `gh-pages`
- #33 Click-to-install GUI
- #35 C++ remake
