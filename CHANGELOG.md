# Changelog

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
- #20 Switch link and source after pickup threshold
- #21 MyAnimeList import/export
- #30 Installation page banners on `gh-pages`
- #33 Click-to-install GUI
- #35 C++ remake
