# MQuicker

![License: GPL v3](https://img.shields.io/badge/license-GPLv3-blue.svg)
![Python](https://img.shields.io/badge/python-3.9%2B-blue.svg)

**Stop clicking through endless links to check for a new chapter.**

MQuicker is a small Python command-line tool that keeps one list of your
manga and webcomics. It checks each source website, shows you the latest
chapter, and tells you what is new. It stays faithful to one job: helping
you read manga without the busywork.

## Features

- **One reading list** for many manga and webcomic sites.
- **One anchor site per manga**: each manga is checked on the site you
  pick at add time, with one lookup per check.
- **Site plug-ins**: one file per site with the same search, chapter
  list, and chapter page jobs.
- **Source credit**: chapter results show the scanlation group name and
  link to the original chapter page.
- **Manual re-anchor**: when a site breaks, move a manga to another site
  and keep your chapter number and status.
- **Show All** and **Show New** check modes, with clear colored output.
- **Save Results** writes a dated report to `saved/MMDDYY.txt`.
- **View Saved** opens any past report from the menu.
- **Automatic status** codes: no need to type `yts`, `wip`, or `utd`.
- **Guided first-run setup** chooses your manga and current chapters.
- **Add, update, and delete** manga from your list.
- **Reading time** is logged between a chapter check and your progress update.
- **Works offline** for your local list. Cloud logging is optional.
- **Clean command-line options** with `--help` and `--version`.

## Quick start

MQuicker needs **Python 3.9 or newer**.

### Windows

Open PowerShell in the downloaded folder and run:

```powershell
powershell -ExecutionPolicy Bypass -File WindowsSetUp\setup.ps1
```

This uses your existing Python. It downloads MQuicker to `C:\MQuicker`,
makes a local environment, and starts the program. Later, start it with:

```powershell
powershell -ExecutionPolicy Bypass -File C:\MQuicker\WindowsSetUp\launch.ps1
```

### macOS

Open Terminal in the downloaded folder and run:

```bash
bash MacSetUp/setup.sh
```

This installs MQuicker in `~/MQuicker`, adds `~/launch.sh`, and copies
`MQuicker.command` to your Desktop. Double-click `MQuicker.command` to
start MQuicker. Drag it to the Dock for one-click access. Later, you can
also run `bash ~/launch.sh`.

### Linux

Open a terminal in the downloaded folder and run:

```bash
bash LinuxSetUp/setup.sh
```

This installs MQuicker in `~/MQuicker` and adds `~/launch.sh`. Later,
start it with `bash ~/launch.sh`.

### Manual install (any OS)

```bash
git clone https://github.com/JacobK233811/MQuicker.git
cd MQuicker
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pip install -r requirements-optional.txt   # needed for JavaScript sites
python checker.py
```

## Usage

On first run, MQuicker starts a short setup wizard. It asks your name,
then asks which manga from the starter list to keep and which chapter you
are on.

The interactive menu greets you with the MQuicker dragon: a small ASCII
mascot that breathes, blinks, and flicks its tail for a moment, then
holds still while the menu waits for input. It is drawn in the app colours
and needs no extra packages. Set `MQUICKER_NO_ANIMATION=1` to show only
the still frame.

Then use the numbered menu, or run one command directly:

| Command | Menu | What it does |
| --- | --- | --- |
| `python checker.py` | - | Open the interactive menu |
| `python checker.py all` | 1 Show All | Show every manga with its latest chapter |
| `python checker.py new` | 2 Show New | Show only manga with a new chapter |
| `python checker.py save` | 3 Save Results | Write results to `saved/MMDDYY.txt` |
| `python checker.py saved` | 4 View Saved | Show a saved results file |
| `python checker.py current` | 5 Change Current | Update chapters you have read |
| `python checker.py add` | 6 Add Manga | Add a manga: pick a site, then a search match |
| `python checker.py reanchor` | - | Move a manga to another site, keeping progress |
| `python checker.py delete` | 7 Delete Manga | Remove manga from your list |
| `python checker.py rate` | 8 Rate Manga | Rate your manga |
| `python checker.py primer` | - | Run the setup wizard again |

Useful options:

```text
python checker.py --help          show every command and option
python checker.py --version       show the MQuicker version
python checker.py new --offline   do not send usage data to Google Sheets
python checker.py new --no-browser  do not open new utd chapters in a browser
```

### Status codes

MQuicker now works out the status from your chapter:

| Code | Meaning | When it is set |
| --- | --- | --- |
| `yts` | yet to start | chapter is 0 |
| `wip` | work in progress | chapter is between 0 and the latest |
| `utd` | up to date | chapter is the latest, or you confirm you are current |

You can still confirm "Are you up to date?" when you are on a middle chapter.
When a manga is `utd`, MQuicker advances its chapter to the newest release
after each check.

### Anchor sites and re-anchor

Each manga has one anchor site. When you add a manga, pick the site from
the source menu. MQuicker searches that site for the title and stores the
site's own title and series page URL with your manga. A check uses that
site only.

If a site breaks, a failed check offers to re-anchor the manga. You can
also run `python checker.py reanchor` at any time. Re-anchor keeps your
chapter number and status. MQuicker does not switch sites automatically.

### Supported sources

Each source is one plug-in file in `mquicker/sites/`. Source names are
case-sensitive in the data files. In the menus, pick a source by number or
by code.

| Code | Websites |
| --- | --- |
| `Mangelo` | manganato.com |
| `ReadMng` | readmng.com |
| `WP` | manhuaplus.com, pmscans.com, isekaiscanmanga.com, ... (JavaScript) |
| `MR` | mangaread.org, mangaeffect.com, ... (JavaScript) |
| `Kakalot` | mangakakalot.tv, mangakakalot.com |
| `lh` | lhtranslation.net |
| `asura` | asurascans.com (JavaScript) |
| `Zero` | zscans.com, leviatanscans.com, zeroscans.com (JavaScript) |
| `ManhuaScan` | manhuascan.com |
| `MangaDex` | mangadex.org (public API) |
| `InManga` | inmanga.com (JavaScript) |

Status on 2026-12-27 ([docs/SOURCE-HEALTH.md](docs/SOURCE-HEALTH.md)):
**WP, MR, asura, MangaDex and InManga work** in the code. **Mangelo,
ReadMng, Kakalot, ManhuaScan and Zero do not work today.** See
[docs/ADDRESS-CHECKS.md](docs/ADDRESS-CHECKS.md) for the Kakalot, Zero
and asura address checks.

JavaScript sites need the optional packages from `requirements-optional.txt`
(PyQt5 and PyQtWebEngine). Without them, MQuicker reports those entries as
failed and still checks the other sites.

### Your data files

MQuicker keeps your data in plain text files in the project folder:

| File | Purpose |
| --- | --- |
| `saved/list.txt` | Manga list: `Name|Link|Source|SiteTitle|` per line |
| `saved/latest.txt` | Progress: `chapter status` per line |
| `saved/MMDDYY.txt` | Saved check results from Save Results |
| `saved/reading_time.csv` | Reading time in seconds, logged per session |
| `user.txt` | Your display name and user number |

### Optional usage logging

MQuicker can log anonymous usage counts to a Google Sheet. This is
best-effort and never blocks the program. Use `--offline` or set the
`MQUICKER_OFFLINE=1` environment variable to turn it off.

## Development

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
pytest
```

The test suite covers the data model, storage, site plug-ins, prompts,
personalization actions, reporting, and the command line. It does not need
the internet. Each site plug-in is tested with saved page copies in
`tests/fixtures/sites/`.

Every push and every pull request runs the tests on Linux and Windows
through GitHub Actions (`.github/workflows/tests.yml`). The tests do not
use the network or Qt. A red run means something broke on that platform.
Open the run log, find the failing test, and run `pytest` on that platform.

## Documentation

- [Usage guide](docs/USAGE.md): every menu option and data file in detail.
- [Architecture](docs/ARCHITECTURE.md): how the code is organized.
- [Maintainer guide](docs/MAINTAINER.md): run, test, release, and issue status.
- [Changelog](CHANGELOG.md): what changed in this revamp.
- [Troubleshooting](docs/TROUBLESHOOTING.md): common errors and what to do.
- [Data and backup](docs/DATA-AND-BACKUP.md): your files and how to back them up.
- [Add a source](docs/ADD-A-SOURCE.md): how to add a site plug-in.
- [Source health](docs/SOURCE-HEALTH.md): site checks from 2026-12-27.
- [Address checks](docs/ADDRESS-CHECKS.md): Kakalot, Zero and asura re-check.
- [Release steps](docs/RELEASE-HOW-TO.md): checks for a release.
- [Release checklist](docs/RELEASE-CHECKLIST.md): hand test for a Windows installer build.
- [Windows smoke test](docs/WINDOWS-SMOKE-TEST.md): live check for asura, MangaDex and InManga.
- [Old app guide](docs/MAINTAINING.md): the app before the revamp.

## License

MQuicker is free software under the [GNU General Public License v3.0](LICENSE).
The license is unchanged.
