# Main vs PR #48

29 Dec 2026. Docs only. This page does not merge, revert, or change any
branch, PR, domain, or plug-in.

Refs: bare = `main` at `6f6aca7`. `PR #48:` = PR #48 head `40542d6`
(branch `merge/revamp-into-main`). `fix branch:` = `fix/update-script-checks`
head `f159adc`.

Local check on 29 Dec: a merge of `40542d6` into `main` at `6f6aca7` in a
scratch worktree stops on two conflicts: `README.md` (content) and
`requirements-dev.txt` (add/add). No Windows command was run.

## 1. Files in PR #48

PR #48 changes 100 files versus `main`: 85 added, 13 changed, 2 deleted,
4554 insertions, 983 deletions.

| Group | Files | Note |
| --- | --- | --- |
| `mquicker/` package | 27 added | New package. 12 plug-ins in `mquicker/sites/`, with two for Asura. |
| Tests and fixtures | 47 (46 added, 1 changed) | 9 new pytest files and `conftest.py`, 36 saved-page fixtures; `tests/test_update_scripts.py` changed. `test_chapter_shapes.py` stays. |
| Docs | 5 added | `USAGE.md`, `ARCHITECTURE.md`, `MAINTAINER.md`, `MERGE-TO-LIVE.md`, `CHANGELOG.md`. Seven docs only on `main` stay. |
| Installers | 12 (5 added, 7 changed) | New `LinuxSetUp/` (3 files), `MacSetUp/launch.command`, `WindowsSetUp/setup_for_python_users.ps1`. Launch, setup and update scripts change for `.venv` and no Miniconda. |
| Old installers | 2 deleted | `WindowsSetUp/setup2.ps1`, `MacSetUp/setup2.sh`. |
| Root files | 5 changed | `checker.py` becomes a thin entry point. `README.md` is rewritten. `requirements.txt`, `saved/list.txt`, `.gitignore` change. |
| Requirement files | 2 added | `requirements-dev.txt`, `requirements-optional.txt`. |

The seven docs only on `main` are `ADD-A-SOURCE.md`, `DATA-AND-BACKUP.md`,
`DECISIONS.md`, `MERGE-ORDER.md`, `RELEASE-HOW-TO.md`, `TROUBLESHOOTING.md`
and `WINDOWS-UPDATE-CHECK.md`.

## 2. What the merge changes for a user

### The window

- The menu greets the user with an animated ASCII dragon, then holds still.
  `MQUICKER_NO_ANIMATION=1` shows only the still frame
  (`PR #48: README.md:95-99`).
- The menu has 9 lines: 1 Show All, 2 Show New, 3 Save Results, 4 View Saved,
  5 Change Current, 6 Add Manga, 7 Delete Manga, 8 Rate Manga, 9 Close
  (`PR #48: mquicker/ui.py:60-70`). `reanchor` and `primer` are direct
  commands, not menu lines (`PR #48: README.md:103-115`).
- New options: `--help`, `--version`, `--offline`, `--no-browser`
  (`PR #48: README.md:117-124`).
- On first run, when `saved/list.txt` is missing or empty, a setup wizard asks
  for the name and walks through the starter list. `primer` runs it again
  (`PR #48: docs/USAGE.md:5-16`).
- Status is worked out from the chapter (`yts`, `wip`, `utd`) instead of being
  typed (`PR #48: README.md:126-136`).
- The app needs Python 3.9 or newer (`PR #48: README.md:36`).
- On Windows, one command runs `setup.ps1`: it downloads `main` to
  `C:\MQuicker`, makes `.venv`, installs `requirements.txt` and then
  `requirements-optional.txt`, and starts the app
  (`PR #48: README.md:38-51`, `PR #48: WindowsSetUp/setup.ps1:13-35`).
  `launch.ps1` now runs `.venv\Scripts\python.exe checker.py`
  (`PR #48: WindowsSetUp/launch.ps1:2-3`). The old launcher used
  `WindowsSetUp\mq` (`WindowsSetUp/launch.ps1:1-5`).

### The version line

`main` has no version line in `checker.py`. PR #48 adds
`VERSION = "3.1.0"` at `PR #48: mquicker/config.py:7`, and
`python checker.py --version` prints `MQuicker 3.1.0`
(`PR #48: mquicker/cli.py:28`). Release step 3 changes this line after the
merge (`docs/RELEASE-HOW-TO.md:61-82`).

### The source list

- PR #48 lists 12 source codes; `main` lists 11 (`README.md:55-67`). The new
  row is the second Asura plug-in: `asura` uses `asurascanz.com` and
  `asurascans` uses `asurascans.com` (`PR #48: README.md:157-173`).
- Other rows change too: Kakalot adds `mangakakalot.com`, Zero adds
  `zeroscans.com`, and MangaDex uses the public API
  (`PR #48: README.md:163-169`). JavaScript sites need the optional packages
  (`PR #48: README.md:177-179`).
- The starter `saved/list.txt` changes 7 of 14 lines: two Asura links use
  `asurascanz.com`, four `ReadMng` links become `mangaread.org` with code `MR`,
  and one `MR` link gets a new `mangaread.org` path
  (`PR #48: saved/list.txt:1-14`). PR #48 already writes `asurascanz.com` in
  the starter list, while `main` writes `asurascans.com` (`README.md:63`).
  Both plug-ins stay until the address pick (`PR #48: README.md:172-173`).
- The list line has four fields, `Name|Link|Source|SiteTitle|`. Old three-field
  lines still load (`PR #48: docs/USAGE.md:128-130`).

### The `requirements-dev.txt` conflict

`main` has a comment plus `beautifulsoup4`. PR #48 has `-r requirements.txt`
plus `pytest>=8.0`. Both workflow jobs install `-r requirements-dev.txt`
(`.github/workflows/tests.yml:28,49`) and run
`python -m unittest discover -s tests -v` (`:31,53`).

- Keep `main`'s file: `pytest` is missing, and the PR #48 test modules fail at
  import (`PR #48: tests/conftest.py:1`, `tests/test_cli.py:1`,
  `tests/test_sites.py:3`).
- Keep PR #48's file: `pytest` is installed. In the scratch merge (with
  `README.md` and `requirements-dev.txt` taken from PR #48), pytest gave
  138 passed, 1 failed, 4 subtests passed; unittest collected 18 tests and
  gave 1 error. The failure is `tests/test_readme_sources.py` in both runs.
- Most new tests are pytest functions, not unittest classes, so the current
  workflow command does not run them. Only the 4 unittest files are collected.

### Other changes

- `README.md` conflicts because PR #48 rewrites it and `main` added its own
  sections and doc links. Keep both: PR #48's structure plus `main`'s tests,
  troubleshooting and doc links.
- `tests/test_readme_sources.py` fails until it is updated. With PR #48's
  README it raises `ValueError` on the missing `### Source` heading; with
  `main`'s README it fails on the removed `source_methods`. The task is to
  read `mquicker.sites.codes()` (`docs/DECISIONS.md:85-87`).
- `requirements.txt` drops from 22 pinned packages to three core packages
  (`beautifulsoup4>=4.12`, `colorama>=0.4.6`, `requests>=2.31`). Qt, Google
  Sheets and cryptography move to `requirements-optional.txt`
  (`PR #48: requirements.txt:1-3`, `PR #48: requirements-optional.txt:1-12`).
- `scripts/check-release-files.py` exits 1 on `main` today because `mquicker/`
  and `requirements-optional.txt` are missing. After the scratch merge it
  prints OK and exits 0.
- `docs/UNRELEASED.md` still says PR #48 is not merged and names
  `asurascans.com` (`docs/UNRELEASED.md:27,30`). Update it as part of the
  release work.

## 3. Order of work, and what blocks what

1. Decide whether PR #48 merges (`docs/DECISIONS.md:20`). If yes, go on.
2. Merge PR #48 first (`docs/MERGE-ORDER.md:57`). Resolve `README.md` and
   `requirements-dev.txt`. This blocks every later step.
3. Update `tests/test_readme_sources.py` (`docs/DECISIONS.md:85-87`). This
   blocks release step 1 and the stop rule (`docs/RELEASE-HOW-TO.md:33-35`).
4. Merge `fix/update-script-checks` second (`docs/MERGE-ORDER.md:58`). Expect
   one conflict in `WindowsSetUp/update.ps1`; keep the fix branch file
   (`docs/MERGE-ORDER.md:58`). This blocks the Windows update checks and a
   release that carries the fixed update script. The reversed order breaks
   the update path (`docs/MERGE-ORDER.md:68-72`).
5. Pick the Asura address (`docs/DECISIONS.md:21`). This blocks removing the
   other plug-in and its tests, the README and Pages rows, the release note
   wording, and the tag (`docs/DECISIONS.md:22`).
6. Run the Windows and live checks (`docs/DECISIONS.md:30`): the checks in
   `fix branch: docs/UPDATE-SCRIPT-CHECKS.md`, the steps in
   `PR #48: docs/MERGE-TO-LIVE.md` section 2, one live page per working
   plug-in, and the Windows zip test. These block the tag and any claim that
   3.1.0 works live.
7. Release steps in `docs/RELEASE-HOW-TO.md`:
   - Step 1 green `main` (`:37`) blocks step 5 and steps 6 to 9.
   - Step 2 pick the version (`:45`) blocks step 3.
   - Step 3 version line (`:61`) blocks step 5. The tag goes on the version
     commit that passed the tests (`:94-95`).
   - Step 4 release note (`:83`) blocks step 8 text.
   - Step 5 local tag (`:92`) blocks step 6 (zip from the tag) and step 8.
   - Step 6 zip and check script (`:105`) blocks step 7.
   - Step 7 clean Windows zip test (`:133`) blocks step 8.
   - Step 8 publish and Pages link (`:157`) blocks step 9.
   - Step 9 clear `docs/UNRELEASED.md` (`:182`) comes after publish.
8. Optional: merge `launch/kit` after PR #48 with one `README.md` conflict
   (`docs/MERGE-ORDER.md:59`). It blocks nothing in the release steps.

## 4. Decisions

- **Does PR #48 merge?** Open (`docs/DECISIONS.md:20`). If yes, follow section
  3. If no, the 3.1.0 revamp stays off `main`; release steps 3 and 6 have no
  version line or package to use.
- **Asura address:** `asurascans.com` or `asurascanz.com`
  (`docs/DECISIONS.md:21`). Open, and the evidence is split: PR #48's
  `docs/ADDRESS-CHECKS.md` recommends `asurascans.com` if only one; the later
  `docs/asura-compare` work (`e79dca8`) recommends `asurascanz.com`
  (`docs/MERGE-ORDER.md:124-126`). Both plug-ins exist today
  (`PR #48: mquicker/sites/asura.py:13`, `PR #48: mquicker/sites/asurascans.py:13`),
  the README lists both (`PR #48: README.md:165-166`), and the starter list
  uses `asurascanz.com`. Pick one before the tag (`docs/DECISIONS.md:22`).
- **Tag name:** `v3.1.0`, name "MQuicker 3.1.0 (revamp)"
  (`docs/DECISIONS.md:22`). Proposed. The last tag is `pre-ai` and the last
  GitHub release is `v2.0` (`docs/UNRELEASED.md:3`). PR #48 sets the version
  to 3.1.0 (`PR #48: mquicker/config.py:7`). Blocks release steps 2 to 5 and
  the release text in step 8.
- **`requirements-dev.txt` after the merge:** take PR #48's file,
  `-r requirements.txt` plus `pytest>=8.0` (`PR #48: requirements-dev.txt:1-2`).
  `requirements.txt` already has `beautifulsoup4>=4.12`
  (`PR #48: requirements.txt:1`). `main`'s two-line file has no `pytest`, and
  the merged test tree imports it (`PR #48: tests/conftest.py:1`,
  `tests/test_cli.py:1`, `tests/test_sites.py:3`). This conflict is new since
  `docs/DECISIONS.md` was written. It blocks green release step 1.

## Risk on Windows after the merge

| Risk | Test or check that covers it |
| --- | --- |
| `update.ps1`: PR #48 exits 0 after a failed `git pull --ff-only` and does not check the branch or `.venv` (`PR #48: WindowsSetUp/update.ps1:7-11`). The fix branch closes these (fix branch: `WindowsSetUp/update.ps1:9-67`), but it was not run on Windows. | `tests/test_update_scripts.py:53-79` checks script contents only. Windows checks 1, 2 and 5 in `fix branch: docs/UPDATE-SCRIPT-CHECKS.md`. Not run: Check. |
| An old install uses `WindowsSetUp\mq` and the old `launch.ps1`. The new launcher uses `C:\MQuicker\.venv` (`PR #48: WindowsSetUp/launch.ps1:2-3`), and the old folder has no `.venv`. | The fix branch `update.ps1` prints `Missing .venv` and the `py -3 -m venv` command (`fix branch: WindowsSetUp/update.ps1:50-56`). Windows checks 3 and 4 cover the zip path and `launch.ps1` (`fix branch: docs/UPDATE-SCRIPT-CHECKS.md:40-63`). Not run: Check. |
| A clean install with the one-step `setup.ps1`: download to `C:\MQuicker`, make `.venv`, install both requirement files (`PR #48: WindowsSetUp/setup.ps1:13-35`). If the optional install fails, it only warns (`:28-32`), so JavaScript sources can be missing. | Release step 7 (clean Windows zip test, `docs/RELEASE-HOW-TO.md:133`) is not run: Check. |
| Python older than 3.9. The app needs 3.9 or newer (`PR #48: README.md:36`). `setup.ps1` checks only that `py` or `python` exists (`PR #48: WindowsSetUp/setup.ps1:6-11`). | No test or script checks the version: Check. |
| PyQt5 and PyQtWebEngine on Windows. They are pinned to 5.15.9 and 5.15.6 because newer versions crash on Windows (`PR #48: requirements-optional.txt:3-7`). JavaScript sources WP, MR, asura, Zero and InManga need them (`:1-2`). | Saved-page tests do not open Qt or run on Windows. No Windows Qt run: Check. |
| Existing saved data and old three-field `list.txt` lines (`PR #48: docs/USAGE.md:128-130`). The starter links also change to `asurascanz.com` and `mangaread.org`. | `PR #48: tests/test_models.py:4-20` and `PR #48: tests/test_storage.py:9-25` (offline, Linux). The current workflow runs unittest, not pytest, so these tests do not run there: Check that pytest passes on Windows. |
| README and test truth after the merge. `tests/test_readme_sources.py` fails until it is updated (`docs/DECISIONS.md:85-87`). | Scratch merge on Linux: pytest 138 passed, 1 failed, 4 subtests; unittest 18 tests, 1 error. Not Windows-specific. Update before release step 1. |

## Check list

Every Check in this page, in one place:

- Check: Windows checks 1 to 5 and "Run it twice" in
  `fix branch: docs/UPDATE-SCRIPT-CHECKS.md` (update.ps1: pull result, branch
  stop, zip path `launch.ps1`, zip path `mquicker`, `.venv` stop and pip
  install) have not run on Windows.
- Check: old install migration (`mq` folder, old `launch.ps1`) has not run on
  Windows.
- Check: the clean Windows one-step install and release step 7 zip test have
  not run.
- Check: no script checks the Python version; `setup.ps1` only checks that
  `py` or `python` exists.
- Check: Qt sources (PyQt5 and PyQtWebEngine) have not been run on Windows.
- Check: pytest on Windows, including the saved-data and model tests, has not
  run. The current workflow command uses unittest only.
