# Maintainer guide

This guide is for Jacob and future maintainers of MQuicker.

## Run locally

```bash
git clone https://github.com/JacobK233811/MQuicker.git
cd MQuicker
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt
python checker.py --help
```

`requirements-dev.txt` includes the core packages and pytest. Optional
packages for JavaScript sites and cloud logging are in
`requirements-optional.txt`.

## Install for a user

| OS | Script | Result |
| --- | --- | --- |
| Windows | `WindowsSetUp\setup.ps1` | `C:\MQuicker\.venv`, starts MQuicker |
| Windows (Python ready) | `WindowsSetUp\setup_for_python_users.ps1` | Calls `setup.ps1` |
| macOS | `MacSetUp/setup.sh` | `~/MQuicker/.venv`, `~/launch.sh`, Desktop `MQuicker.command` |
| Linux | `LinuxSetUp/setup.sh` | `~/MQuicker/.venv`, `~/launch.sh` |

All installers use Python's built-in `venv`. Miniconda is no longer used.
Update scripts (`update.sh`, `update.ps1`) replace only code files:
`checker.py`, `mquicker/`, and `requirements*.txt`. They never touch
`saved/`.

Set `MQUICKER_DIR` to install in a different folder.

## Test

```bash
source .venv/bin/activate
pytest
```

The suite has 111 tests and runs offline in under a second. It covers:

- `test_utils.py`: number parsing, chapter parsing, status inference.
- `test_models.py`: `Manga` parsing and line writing, site title.
- `test_storage.py`: file round trips, progress updates, reading time.
- `test_sites.py`: all 11 site plug-ins against saved page copies,
  link resolution, errors, teaser step-back, search/list/chapter pages.
- `test_prompts.py`: source menu, match picker, chapter/status prompts,
  confirms.
- `test_personalize.py`: setup, add with site search, re-anchor,
  delete, change current, rate.
- `test_reporting.py`: Show All/New, anchor-only checks, group credit,
  Save Results, View Saved, re-anchor offer on failure.
- `test_cli.py`: parser, help, menu map, action dispatch.

Tests use a temporary folder through `config.set_root()`, so they never
touch real saved data. `tests/fixtures/sites/` holds one saved copy of a
search page, chapter list page, and chapter page for each plug-in.

## Where things live

- Code: `checker.py` is the entry point. Logic is in `mquicker/`.
- Site plug-ins: one file per site in `mquicker/sites/`. The shared
  interface and selector base class are in `mquicker/sites/base.py`.
- Site page copies for tests: `tests/fixtures/sites/`.
- Data paths and status codes: `mquicker/config.py`.
- Dynamic page loading: `mquicker/dynamic.py`.
- Tests: `tests/`.
- User docs: `README.md` and `docs/USAGE.md`.
- Code overview and plug-in interface: `docs/ARCHITECTURE.md`.
- Change history: `CHANGELOG.md`.

## Add a site plug-in

1. Save a copy of the site's search page, chapter list page, and one
   chapter page in `tests/fixtures/sites/`:
   `<name>_search.html`, `<name>_chapters.html`,
   `<name>_chapter.html`.
2. Add `mquicker/sites/<name>.py`:

```python
"""Site plug-in for example.com."""

from .base import SitePlugin


class ExamplePlugin(SitePlugin):
    code = "Example"
    site = "example.com"
    order = 12
    credit = "Example Scans"
    dynamic = False
    search_url = "https://example.com/search?q={query}"
    search_selector = "div.result h3 a"
    chapter_selector = "li.chapter"
    group_selector = "span.group"
    page_selector = "div.reader img"


PLUGIN = ExamplePlugin()
```

3. Run `pytest`. The registry finds the new file on its own. No change
   is needed in the app.
4. Check the real site if you can. Saved copies prove the parsing logic.
   They do not prove that the search URL and selectors still match the
   live site.

Set `dynamic = True` when the chapter list loads with JavaScript. The
plug-in then uses the optional PyQt5 page loader. Override `search`,
`list_chapters`, `chapter_pages`, or `adjust_latest` when selectors are
not enough.

## Release checklist

1. Run `pytest` and make sure it passes.
2. Check `python checker.py --help`.
3. Bump `VERSION` in `mquicker/config.py`.
4. Update `CHANGELOG.md`.
5. Merge the branch into `main`.
6. Tag the release if you want one. Do not move the `pre-ai` or `v2.0`
   tags.
7. Optional: update the site on the `gh-pages` branch with the new install
   steps. The install scripts no longer use the `MQuicker-minimal` branch,
   so that branch can be retired if nothing else needs it.

## Issue status after this revamp

Branch: `revamp/open-issues`.

Fixed or addressed on the branch:

| Issue | Title | What changed |
| --- | --- | --- |
| #15 | Split Up checker.py | Code split into the `mquicker` package. |
| #46 | Dividing Application Logic into Folder Structure | `config.py`, `utils.py`, `dynamic.py`, `sites/` and more under `mquicker/`. |
| #27 | Introducing Custom Classes | `Manga`, `Series`, and `Chapter` dataclasses. |
| #18 | Auto Recognize Status Code | Status inferred from chapter; no code typing. |
| #29 | Moving Primer into First Run | Auto setup on first run; name required; menu entry removed; `primer` command kept. |
| #31 | Dropdown Selection of Source | Numbered source menu by number or code. |
| #32 | Delete Manga Option | Menu option 7 and `delete` command with confirmations. |
| #17 | Show Saved Searches | Menu option 4 and `saved` command. |
| #19 | Set WIP Link to Go Straight to Chapter Pages | New-chapter links use the chapter page. |
| #16 | Track Reading Time | Time between Show All/New and Change Current goes to `saved/reading_time.csv`. |
| #37 | Automated Testing Suite | 111 pytest tests in `tests/`. |
| #22 | Improve the Documentation | New README, `docs/USAGE.md`, `docs/ARCHITECTURE.md`, `docs/MAINTAINER.md`. |
| #28 | Install Vanilla Python Instead of Miniconda | Installers use `venv`. |
| #24 | Consolidate Two-Step Installs into One Step | Each OS has one setup script. |
| #23 | Add Linux Support | `LinuxSetUp/` setup, launch, update scripts. |
| #26 | Windows Install Option for Python Users | `setup_for_python_users.ps1`; `setup.ps1` uses existing Python. |
| #34 | Mac Shortcut to Open or Configure Terminal | `MacSetUp/launch.command` copied to Desktop; drag to Dock. |

Left open, with reasons:

| Issue | Title | Why it is open |
| --- | --- | --- |
| #14 | Create a Simple GUI Option | A full GUI is a separate project. The new CLI and help reduce friction first. Needs a decision on toolkit (Qt is already optional). |
| #20 | Switch Link & Source After Threshold | Manual re-anchor now covers switching a series to another site and keeps progress. Automatic switching after a pickup threshold is not built. Jacob must decide if automatic switching is still wanted, and if so, the per-title threshold data format. |
| #21 | MQuicker Info <-> MyAnimeList Info | Needs MyAnimeList API credentials and a matching plan for links and completed series. |
| #30 | Filling the Banners on Installation Page | The page lives on the `gh-pages` branch and needs ProductHunt and Discord link choices. |
| #33 | Click to Install GUI | Needs a GUI installer or a website button that opens the terminal. Needs a decision. |
| #35 | Remake Project with C++ | Large rewrite outside this branch. Modern one-step `venv` installers remove the main reason for it. |

## Decisions for Jacob

- Review and merge `revamp/open-issues` into `main`. Close the fixed
  issues with a link to the branch.
- Verify the live site plug-ins. Search URLs and CSS selectors were built
  from the old source classes and saved page copies. They were not tested
  against the live sites.
- Decide the open issues above. Issue #20 now has manual re-anchor as the
  escape hatch.
- Update the `gh-pages` installation page to match the new scripts.
- Decide whether to keep Google Sheets usage logging on by default.
  `--offline` is available either way.
- Keep the GPL-3.0 license. It was not changed.
