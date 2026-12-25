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

The suite has 65 tests and runs offline in under a second. It covers:

- `test_utils.py`: number parsing, chapter parsing, status inference.
- `test_models.py`: `Manga` parsing and line writing.
- `test_storage.py`: file round trips, progress updates, reading time.
- `test_scraper.py`: HTML finding, link resolution, error paths, teasers.
- `test_prompts.py`: source menu, chapter/status prompts, confirms.
- `test_personalize.py`: setup, add, delete, change current, rate.
- `test_reporting.py`: Show All/New, Save Results, View Saved.
- `test_cli.py`: parser, help, menu map, action dispatch.

Tests use a temporary folder through `config.set_root()`, so they never
touch real saved data.

## Where things live

- Code: `checker.py` is the entry point. Logic is in `mquicker/`.
- Data paths and source tables: `mquicker/config.py`.
- Source parsing: `mquicker/scraper.py` and `mquicker/dynamic.py`.
- Tests: `tests/`.
- User docs: `README.md` and `docs/USAGE.md`.
- Code overview: `docs/ARCHITECTURE.md`.
- Change history: `CHANGELOG.md`.

## Release checklist

1. Run `pytest` and make sure it passes.
2. Check `python checker.py --help`.
3. Bump `VERSION` in `mquicker/config.py`.
4. Update `CHANGELOG.md`.
5. Merge the branch into `main`.
6. Tag the release if you want one. Do not move the `pre-ai` or `v2.0` tags.
7. Optional: update the site on the `gh-pages` branch with the new install
   steps. The install scripts no longer use the `MQuicker-minimal` branch,
   so that branch can be retired if nothing else needs it.

## Issue status after this revamp

Branch: `revamp/open-issues`.

Fixed or addressed on the branch:

| Issue | Title | What changed |
| --- | --- | --- |
| #15 | Split Up checker.py | Code split into the `mquicker` package. |
| #46 | Dividing Application Logic into Folder Structure | `config.py`, `utils.py`, `dynamic.py` and more under `mquicker/`. |
| #27 | Introducing Custom Classes | `Manga` dataclass in `mquicker/models.py`. |
| #18 | Auto Recognize Status Code | Status inferred from chapter; no code typing. |
| #29 | Moving Primer into First Run | Auto setup on first run; name required; menu entry removed; `primer` command kept. |
| #31 | Dropdown Selection of Source | Numbered source menu by number or code. |
| #32 | Delete Manga Option | Menu option 7 and `delete` command with confirmations. |
| #17 | Show Saved Searches | Menu option 4 and `saved` command. |
| #19 | Set WIP Link to Go Straight to Chapter Pages | New-chapter links use the chapter page. |
| #16 | Track Reading Time | Time between Show All/New and Change Current goes to `saved/reading_time.csv`. |
| #37 | Automated Testing Suite | 65 pytest tests in `tests/`. |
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
| #20 | Switch Link & Source After Threshold | Needs per-title pickup chapter thresholds and extra source data. Jacob must decide the data format. |
| #21 | MQuicker Info <-> MyAnimeList Info | Needs MyAnimeList API credentials and a matching plan for links and completed series. |
| #30 | Filling the Banners on Installation Page | The page lives on the `gh-pages` branch and needs ProductHunt and Discord link choices. |
| #33 | Click to Install GUI | Needs a GUI installer or a website button that opens the terminal. Needs a decision. |
| #35 | Remake Project with C++ | Large rewrite outside this branch. Modern one-step `venv` installers remove the main reason for it. |

## Decisions for Jacob

- Review and merge `revamp/open-issues` into `main`. Close the fixed
  issues with a link to the branch.
- Decide the open issues above.
- Update the `gh-pages` installation page to match the new scripts.
- Decide whether to keep Google Sheets usage logging on by default.
  `--offline` is available either way.
- Keep the GPL-3.0 license. It was not changed.
