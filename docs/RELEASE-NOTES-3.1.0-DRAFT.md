# Release notes 3.1.0 draft

This is a draft for Jacob to read and edit. It is not a release note yet: PR #48
is not merged and no tag is made (`docs/DECISIONS.md:20`,
`docs/DECISIONS.md:22`). It is for a user who updates MQuicker.

Sources: a path with no prefix is on `main`. `PR #48:` is the branch
`merge/revamp-into-main` at `40542d6`. `fix branch:` is
`fix/update-script-checks` at `f159adc`. `after merge` means the line is true
only after PR #48 is on `main`; a `fix branch:` line also needs the fix branch
(`docs/MERGE-ORDER.md:57-58`). `Check` means a fact from the code or docs that
was not run. No Windows command was run for this page
(`docs/MAIN-VS-PR48.md:10-12`).

## What is new

- **One site per manga.** When you add a manga, pick the site, MQuicker
  searches that site for the title, and you pick a match. A check looks only
  at that site, one lookup per manga (`PR #48: README.md:140-149`,
  `PR #48: docs/USAGE.md:18-30`; after merge).
- **A file for each site.** MQuicker has 12 site plug-ins. The list has two
  Asura codes: `asura` for asurascanz.com and `asurascans` for asurascans.com
  (`PR #48: README.md:151-173`; after merge).
- **Source credit.** A new chapter line shows the scanlation group name in
  square brackets and the link to the chapter page. Saved reports include the
  group name too (`PR #48: docs/USAGE.md:85-99`, `PR #48: CHANGELOG.md:26-28`;
  after merge).
- **Manual re-anchor.** If a check fails, MQuicker offers to move that manga
  to a site you pick. You can also run `python checker.py reanchor` at any
  time. Re-anchor keeps your chapter number and status
  (`PR #48: README.md:147-149`, `PR #48: docs/USAGE.md:40-58`; after merge).
- **New menu lines.** The menu now has 9 lines: View Saved is 4, Delete Manga
  is 7, and 9 or `q` closes. The old menu had 8 lines and Close was 8
  (`PR #48: docs/USAGE.md:60-70`, `main: checker.py:636-640`; after merge).
- **New commands and options.** `saved`, `delete`, `reanchor`, and `primer`
  are commands. `--help`, `--version`, `--offline`, and `--no-browser` are
  options (`PR #48: README.md:103-124`; after merge). The app on `main` has no
  version line (`docs/RELEASE-HOW-TO.md:61-64`).
- **Dragon greeting.** The menu opens with a small ASCII dragon that moves
  for a moment, then holds still while it waits for input. Set
  `MQUICKER_NO_ANIMATION=1` for the still frame (`PR #48: README.md:93-99`,
  `PR #48: CHANGELOG.md:9-14`; after merge).
- **Guided first run.** If `saved/list.txt` is missing or empty, a setup
  wizard asks your name, walks through the starter list, and asks your
  chapter. `python checker.py primer` runs it again
  (`PR #48: docs/USAGE.md:3-16`; after merge). The old app had Primer as menu
  6 (`main: checker.py:636-640`).
- **Status from your chapter.** MQuicker works out `yts`, `wip`, or `utd` from
  the chapter. For a middle chapter it asks one yes/no question: are you up to
  date? Add and update no longer ask for a status code
  (`PR #48: README.md:126-138`, `PR #48: docs/USAGE.md:106-118`; after merge).
- **Reading time.** The time from Show All or Show New to the next Change
  Current is written to `saved/reading_time.csv`
  (`PR #48: docs/USAGE.md:100-104`; after merge).
- **Usage logging can be turned off.** `--offline` or `MQUICKER_OFFLINE=1`
  stops the Google Sheets log, and logging never blocks the program
  (`PR #48: README.md:193-197`; after merge). On `main`, the Google Sheets code
  runs at start and the app exits on a network error
  (`main: checker.py:554-585`, `docs/DATA-AND-BACKUP.md:52-53`).
- **One-step installers.** Windows uses `WindowsSetUp\setup.ps1`, macOS uses
  `MacSetUp/setup.sh`, and Linux uses `LinuxSetUp/setup.sh`. They use Python's
  built-in `venv`; Miniconda is gone. macOS setup copies `MQuicker.command` to
  the Desktop; double-click it or drag it to the Dock
  (`PR #48: README.md:36-73`, `PR #48: CHANGELOG.md:95-103`; after merge).

## What changed

- **Code layout.** The one-file `checker.py` is now a small entry point; the
  app lives in the `mquicker/` package, and each site has its own file under
  `mquicker/sites/` (`PR #48: checker.py:1-21`, `PR #48: CHANGELOG.md:39-40`,
  `PR #48: CHANGELOG.md:71-73`; after merge).
- **List format.** Each line in `saved/list.txt` now has four fields:
  `Name|Link|Source|SiteTitle|`. Old three-field lines still load; the site
  title stays empty until you re-anchor that manga
  (`PR #48: docs/USAGE.md:120-130`, `PR #48: CHANGELOG.md:51-52`; after merge).
  The old line has three fields (`main: checker.py:19-21`,
  `docs/TROUBLESHOOTING.md:49`).
- **Starter list.** Compare `main: saved/list.txt:1-14` with
  `PR #48: saved/list.txt:1-14`: two Asura links use `asurascanz.com`, four
  `ReadMng` links become `mangaread.org` with code `MR`, and one `MR` link gets
  a new path (after merge). An update does not replace your own list
  (`PR #48: docs/MAINTAINER.md:29-33`; after merge).
- **Sources.** The README list adds the second Asura row. Kakalot adds
  `mangakakalot.com`, Zero adds `zeroscans.com`, and MangaDex uses its public
  API (`PR #48: README.md:157-173`; after merge). JavaScript sources (WP, MR,
  asura, Zero, InManga) need the optional packages
  (`PR #48: README.md:177-180`; after merge).
- **Requirements split.** The pinned list in `requirements.txt` becomes three
  core packages: `beautifulsoup4`, `colorama`, and `requests` (minimums in
  `PR #48: requirements.txt:1-3`). Qt, Google Sheets, and cryptography move to
  `requirements-optional.txt` (`main: requirements.txt:1-24`,
  `PR #48: requirements-optional.txt:1-12`; after merge). The optional PyQt packages are pinned to versions that work on
  Windows, because newer ones crash on Windows
  (`PR #48: requirements-optional.txt:3-7`, `PR #48: CHANGELOG.md:49-50`;
  after merge).
- **Update scripts.** The old Windows and Mac update scripts download only
  `checker.py` and `source_finder.py` from `main`
  (`main: WindowsSetUp/update.ps1:1-12`, `main: MacSetUp/update.sh:1-13`). The
  new update scripts replace `checker.py`, `mquicker/`, and `requirements*.txt`,
  and keep `saved/` (`PR #48: docs/MAINTAINER.md:29-33`,
  `PR #48: WindowsSetUp/update.ps1:19-24`, `PR #48: MacSetUp/update.sh:15-24`,
  `PR #48: LinuxSetUp/update.sh:15-24`; after merge). On a git clone, the new
  Windows script only runs `git pull --ff-only` and exits
  (`PR #48: WindowsSetUp/update.ps1:7-11`; after merge). The fix branch script
  adds branch, pull, launcher, `.venv`, and package checks
  (`fix branch: WindowsSetUp/update.ps1:8-68`; after merge).
- **Windows launcher and setup.** The new `launch.ps1` runs
  `C:\MQuicker\.venv\Scripts\python.exe checker.py`; the old launcher used
  `WindowsSetUp\mq` (`PR #48: WindowsSetUp/launch.ps1:1-3`,
  `main: WindowsSetUp/launch.ps1:1-5`; after merge). `setup.ps1` now uses
  existing Python, downloads `main` to `C:\MQuicker`, makes `.venv`, installs
  both requirement files, and starts the app
  (`PR #48: WindowsSetUp/setup.ps1:13-35`; after merge). If the optional
  package install fails, it only warns (`PR #48: WindowsSetUp/setup.ps1:28-32`;
  after merge). The old setup downloaded `MQuicker-minimal` and Miniconda
  (`main: WindowsSetUp/setup.ps1:1-45`). The old `setup2.ps1` and `setup2.sh`
  are deleted (`docs/MAIN-VS-PR48.md:25`).
- **Minimum Python.** The new README asks for a newer minimum Python
  (`PR #48: README.md:36`; after merge) than the old README, which gave no
  newer minimum (`main: README.md:9`).
- **Docs.** New docs are `docs/USAGE.md`, `docs/ARCHITECTURE.md`,
  `docs/MAINTAINER.md`, `docs/MERGE-TO-LIVE.md`, and `CHANGELOG.md`; the seven
  docs only on `main` stay (`PR #48: CHANGELOG.md:54-55`,
  `docs/MAIN-VS-PR48.md:23-31`; after merge).

## What you must do before updating

Do these steps before you update. Keep the backup until the new app starts and
your list shows (`docs/DATA-AND-BACKUP.md:204-260`).

- **Close MQuicker.** Close the app and its terminal window. Do not run an
  update script while MQuicker is open (`docs/DATA-AND-BACKUP.md:151`,
  `docs/WINDOWS-UPDATE-CHECK.md:162`).
- **Back up three files.** Start in `C:\MQuicker`, or your `MQUICKER_HOME`
  folder after the merge, and copy `user.txt`, `saved\list.txt`, and
  `saved\latest.txt` (`docs/DATA-AND-BACKUP.md:204-218`). Copy
  `saved\reading_time.csv` too if you want that history; after the merge the
  new app makes it and it cannot be rebuilt. Copy your old `saved\MMDDYY*.txt`
  reports if you want them (`docs/DATA-AND-BACKUP.md:215-218`; after merge).
- **Put the backup outside `C:\MQuicker`.** Use a USB drive or a synced folder
  such as OneDrive, and keep the same folder layout. Do not put the backup
  inside `C:\MQuicker` (`docs/DATA-AND-BACKUP.md:227-245`). Do not copy
  `access\credentials.json` (a secret, rebuilt from the lock and key) or
  `.venv` (`docs/DATA-AND-BACKUP.md:220-225`).
- **Check your Python version.** The new app needs the minimum in
  `PR #48: README.md:36` (after merge); the old README gave no newer minimum
  (`main: README.md:9`). `setup.ps1` checks only that `py` or `python` exists,
  not the version (`PR #48: WindowsSetUp/setup.ps1:6-11`; after merge).
  Check: no script checks the version.
- **If you use the old two-step install:** the `MQuicker-minimal` zip does not
  have `source_finder.py` and lacks the finders for asura, MangaDex, and
  InManga (`main: README.md:9`, `docs/UNRELEASED.md:29`). The new installers
  download `main` (`PR #48: WindowsSetUp/setup.ps1:3-4`,
  `PR #48: README.md:38-51`; after merge).
- **Windows: prepare for `.venv`.** The new launcher runs the app from
  `C:\MQuicker\.venv` (`PR #48: WindowsSetUp/launch.ps1:1-3`; after merge). An
  old install with `WindowsSetUp\mq` has no `.venv`. After the merge and the
  fix branch, if `update.ps1` prints `Missing .venv: C:\MQuicker\.venv`, run
  `py -3 -m venv C:\MQuicker\.venv` and run the update again
  (`fix branch: WindowsSetUp/update.ps1:50-56`,
  `fix branch: docs/UPDATE-SCRIPT-CHECKS.md:64-76`; after merge). Or run
  `WindowsSetUp\setup.ps1` from the downloaded folder: if `C:\MQuicker` exists
  it skips the download, makes `.venv`, installs both requirement files, and
  starts the app (`PR #48: WindowsSetUp/setup.ps1:13-35`; after merge).
- **Install packages after the Windows update.** The update script from PR #48
  does not run `pip install` (`PR #48: WindowsSetUp/update.ps1:7-26`; after
  merge). After you update, run these in `C:\MQuicker`:
  `C:\MQuicker\.venv\Scripts\python.exe -m pip install -r requirements.txt`
  and
  `C:\MQuicker\.venv\Scripts\python.exe -m pip install -r requirements-optional.txt`
  (`docs/WINDOWS-UPDATE-CHECK.md:76-83`; after merge). The fix branch adds the package
  install to `update.ps1` (`fix branch: docs/UPDATE-SCRIPT-CHECKS.md:64-78`;
  after merge).
- **Install optional packages for JavaScript sites.** WP, MR, asura, Zero, and
  InManga need PyQt5 and PyQtWebEngine from `requirements-optional.txt`. Use
  `pip install -r requirements-optional.txt` in the project environment
  (`PR #48: README.md:177-180`, `PR #48: docs/USAGE.md:185-186`; after merge).
  Without them, those entries fail and the other sites still check
  (`PR #48: README.md:177-180`; after merge).
- **If you use a git clone on Windows:** do not force a pull or reset. If
  `git pull --ff-only` shows `fatal:` or `error:`, stop and copy the text. Do
  not run `git pull --force`, `git reset --hard`, or `git clean`
  (`docs/WINDOWS-UPDATE-CHECK.md:29`, `docs/WINDOWS-UPDATE-CHECK.md:157-162`).
- **Update and start.** Close the app. On Windows run
  `powershell -ExecutionPolicy Bypass -File C:\MQuicker\WindowsSetUp\update.ps1`,
  then start with
  `powershell -ExecutionPolicy Bypass -File C:\MQuicker\WindowsSetUp\launch.ps1`
  (`PR #48: docs/MERGE-TO-LIVE.md:37-44`, `docs/WINDOWS-UPDATE-CHECK.md:31-56`;
  after merge). On Mac and Linux use `update.sh` and `launch.sh`; the setup
  scripts copy `launch.sh` to your home folder
  (`PR #48: README.md:53-73`, `PR #48: docs/MAINTAINER.md:24-33`; after merge).
- **Set `MQUICKER_HOME`?** If you set it, your data folder is that folder, not
  `C:\MQuicker`. Use it for the backup and update
  (`PR #48: docs/USAGE.md:175-181`, `docs/DATA-AND-BACKUP.md:208-209`; after
  merge).

## Known problems

These are the open `Check` items in `docs/MAIN-VS-PR48.md:195-211`, plus
other open items a user can see. No Windows command has run for this page
(`docs/MAIN-VS-PR48.md:10-12`).

### The six Windows update script steps

The checks in `fix branch: docs/UPDATE-SCRIPT-CHECKS.md` have not run on
Windows (`docs/MAIN-VS-PR48.md:199-202`; after merge). Each row is one check
and what a user could see if it is wrong.

| Check | What a user could see if it is wrong | Source |
| --- | --- | --- |
| 1. `git pull` result | A failed pull can end with no error, and the app stays on the old code or does not start. The fixed script prints `Git pull failed. Update stopped.` and exits with code 1. | `fix branch: docs/UPDATE-SCRIPT-CHECKS.md:11-24`; `PR #48: WindowsSetUp/update.ps1:7-11`; `fix branch: WindowsSetUp/update.ps1:25-30` |
| 2. Wrong branch stop | The script can update from a branch other than `main`, or stop with no clear reason. The fixed script prints `Wrong branch: found '...'. Expected 'main'.` and exits with code 1. | `fix branch: docs/UPDATE-SCRIPT-CHECKS.md:26-38`; `fix branch: WindowsSetUp/update.ps1:8-24` |
| 3. Zip path replaces `launch.ps1` | An old zip install keeps a launcher that points to `WindowsSetUp\mq`; the launcher fails or starts the old app. | `fix branch: docs/UPDATE-SCRIPT-CHECKS.md:40-49`; `PR #48: WindowsSetUp/update.ps1:19-26`; `docs/WINDOWS-UPDATE-CHECK.md:53` |
| 4. Zip path fetches `mquicker` and keeps files | A file can be missing, so the app does not start or starts with old files; you can see a start error or old output. | `fix branch: docs/UPDATE-SCRIPT-CHECKS.md:51-62`; `fix branch: WindowsSetUp/update.ps1:38-43`; `PR #48: WindowsSetUp/update.ps1:19-24` |
| 5. `.venv` stop and pip install | You can see `Missing .venv: C:\MQuicker\.venv` with no how-to, or the new packages are not installed: the app fails to start or says `dynamic sources need PyQt5`. | `fix branch: docs/UPDATE-SCRIPT-CHECKS.md:64-86`; `fix branch: WindowsSetUp/update.ps1:50-67`; `PR #48: docs/USAGE.md:185-186` |
| 6. Run `update.ps1` twice | The second run can fail, or the count in `saved\list.txt` can change. | `fix branch: docs/UPDATE-SCRIPT-CHECKS.md:88-90` |

### Other open Check items

- **Old install migration.** The move from an old `WindowsSetUp\mq` install and
  old `launch.ps1` has not run on Windows (`docs/MAIN-VS-PR48.md:203-204`). A
  user with an old install could find the new launcher cannot start the app,
  because the old folder has no `.venv`
  (`PR #48: WindowsSetUp/launch.ps1:1-3`; after merge).
- **Clean install and zip test.** The clean Windows one-step install and
  release step 7 zip test have not run (`docs/MAIN-VS-PR48.md:205-206`,
  `docs/RELEASE-HOW-TO.md:133-155`). A user with a new install could see setup
  fail, the app not start, no chapter line from a working source, or no saved
  report. If the optional install fails, setup only warns
  (`PR #48: WindowsSetUp/setup.ps1:28-32`; after merge).
- **Python version.** No script checks the Python version; `setup.ps1` only
  checks that `py` or `python` exists (`docs/MAIN-VS-PR48.md:207-208`,
  `PR #48: WindowsSetUp/setup.ps1:6-11`; after merge). With an older Python,
  setup could finish and the app could fail at start
  (`PR #48: README.md:36`; after merge).
- **Qt on Windows.** The JavaScript sources with PyQt5 and PyQtWebEngine have
  not run on Windows (`docs/MAIN-VS-PR48.md:209`). A user who opens WP, MR,
  asura, Zero, or InManga could see a Qt crash or a failed entry. The pins are
  there because newer versions crash on Windows
  (`PR #48: requirements-optional.txt:1-7`; after merge).
- **pytest on Windows.** pytest, including the saved-data and model tests, has
  not run on Windows. The workflow runs unittest only
  (`docs/MAIN-VS-PR48.md:210-211`, `.github/workflows/tests.yml:31`,
  `.github/workflows/tests.yml:53`; after merge). A Windows-only fault in list
  data or the four-field list lines could reach users without a red test run.
- **Live site checks.** The live check of the site plug-ins on Windows and the
  steps in `PR #48: docs/MERGE-TO-LIVE.md:37-68` have not run
  (`docs/DECISIONS.md:30`; after merge). A user could see `check failed (...)`
  for a site that works in a browser (`PR #48: docs/USAGE.md:183-196`; after
  merge).

### Limits a user can see

- **Some sources do not work.** WP, MR, asura, MangaDex, and InManga work in
  the code. Mangelo, ReadMng, Kakalot, ManhuaScan, and Zero do not work
  (`PR #48: README.md:175`; after merge). A check for one of those shows a
  failed line (`PR #48: docs/USAGE.md:183-196`; after merge).
- **Two Asura plug-ins.** `asura` uses asurascanz.com and `asurascans` uses
  asurascans.com. Both stay until Jacob picks one address; the starter list
  uses `asurascanz.com` (`PR #48: README.md:165-173`,
  `PR #48: saved/list.txt:1-14`, `docs/DECISIONS.md:21`; after merge). If you
  add an Asura series, pick the matching code
  (`PR #48: docs/USAGE.md:32-40`; after merge).
- **Usage logging is on by default.** MQuicker sends usage counts, manga
  names, and ratings to Google Sheets when it can reach the internet
  (`docs/DATA-AND-BACKUP.md:97-103`). Turn it off with `--offline` or
  `MQUICKER_OFFLINE=1` (`PR #48: README.md:193-197`; after merge).

## How to go back to the old version

These steps go back to `main` before the merge. None were run on Windows
(`docs/DATA-AND-BACKUP.md:383`, `docs/MAIN-VS-PR48.md:10-12`; Check).

- **Restore your files.** Close MQuicker, then copy `user.txt`,
  `saved\list.txt`, and `saved\latest.txt` from your backup into
  `C:\MQuicker\user.txt` and `C:\MQuicker\saved\`. Copy optional files the same
  way. Start MQuicker and check that your manga and progress show
  (`docs/DATA-AND-BACKUP.md:247-260`). Keep the backup until the check passes
  (`docs/DATA-AND-BACKUP.md:260`).
- **The old code has no zip.** The old version is the `main` commit before the
  merge (`docs/MERGE-ORDER.md:136-140`). The repo has no zip of that commit;
  the last GitHub release is older than the `main` app before this update
  (`docs/UNRELEASED.md:3`). Check.
- **Shared `main`: revert, do not reset.** Jacob's open choice is to revert
  the merge commit on shared `main` or to reset a local clone
  (`docs/DECISIONS.md:42`). Do not force push unless you mean to rewrite
  `main` (`docs/MERGE-ORDER.md:140`). This is for the maintainer, not for a
  user's PC.
- **A local clone you own:** `git switch main` and `git reset --hard <commit>`
  returns to the commit before the merge (`docs/MERGE-ORDER.md:136-140`). This
  is only for a local clone. Do not run `git reset --hard` on shared `main` or
  on the Windows clone (`docs/DECISIONS.md:42`, `docs/WINDOWS-UPDATE-CHECK.md:161`).
  Check which way Jacob picks (`docs/DECISIONS.md:42`).
- **Windows clone:** do not reset it (`docs/WINDOWS-UPDATE-CHECK.md:161`).
  After the merge is reverted on `main`, run `git pull --ff-only` to get the
  old `checker.py` and `source_finder.py` back
  (`docs/WINDOWS-UPDATE-CHECK.md:7-29`). Check: not run.
- **Zip install:** there is no update path back. The new update scripts only
  download `main.zip`, which holds the new code
  (`PR #48: WindowsSetUp/update.ps1:3-18`, `PR #48: MacSetUp/update.sh:5-18`;
  after merge). You need the old files from the commit before the merge.
- **Old app packages.** After the merge, `requirements.txt` has three core
  packages and Qt, Google Sheets, and cryptography are in
  `requirements-optional.txt` (`PR #48: requirements.txt:1-3`,
  `PR #48: requirements-optional.txt:1-12`; after merge). The old `checker.py`
  imports PyQt5, gspread, and cryptography at start (`main: checker.py:1-17`).
  Install the old `requirements.txt` from the commit before the merge in your
  project environment before you start the old app. Check: not run.
- **Old app and the four-field list.** The old app uses the first three fields
  of each list line (`main: checker.py:19-21`, `main: checker.py:132`). The new
  app writes a fourth site-title field (`PR #48: mquicker/models.py:60-61`;
  after merge). It is not tested whether the old app loads a four-field line.
  Check.
- **Before publish.** If the zip test fails before the release is published,
  the release guide says to delete the local tag with `git tag -d`
  (`docs/RELEASE-HOW-TO.md:92-103`).
