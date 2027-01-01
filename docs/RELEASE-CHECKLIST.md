# Release checklist: Windows installer test

This is a hand test for the Windows installer on `main`. It covers the
build, a clean install, the main app checks, the saved report, the update
script, and rollback. It fits in one sitting. It changes no code, source,
or data.

Facts come from the code and docs on `main` (commit `9065e5d`). `CHECK`
marks a fact that is not in the repo, or a step that has not been run on
Windows. The full list is at the end.

The last GitHub release is `v2.0` (17 Jan 2021). The last tag is `pre-ai`
(20 Nov 2023). No release covers the 3.1.0 code. The repo has no `v3.1.0`
tag yet: `git tag` lists only `pre-ai` and `v2.0`.

## What you need

- A Windows PC with PowerShell and internet.
- Python 3.9 or newer (`README.md`). Check with `py --version` or
  `python --version`. Setup checks only that `py` or `python` exists. It
  does not check the version (`WindowsSetUp/setup.ps1:6-11`).
- Git, if you build the zip on this PC.
- A folder for backups, outside `C:\MQuicker`.

Use a test copy of your data. Do not test on your only copy of your list.

## 1. Get or build the installer

The repo has no `.exe` or `.msi` installer. The Windows installer is the
script `WindowsSetUp\setup.ps1` inside the Windows zip. The same script
downloads `main.zip` to `C:\MQuicker` when it runs.

When a GitHub release exists, get the zip `MQuicker-v3.1.0-Windows.zip` from
the release page. No such release or asset exists yet (CHECK 10). For the
test now, build the zip from `main` or run setup from a clone.

### Option A: build the test zip from `main`

Run these commands in PowerShell (or Git Bash) in a folder outside
`C:\MQuicker`:

```powershell
git clone https://github.com/JacobK233811/MQuicker.git
cd MQuicker
git switch main
git log --oneline -1
git archive --format=zip --prefix=MQuicker/ -o MQuicker-main-Windows.zip main
python scripts/check-release-files.py --zip MQuicker-main-Windows.zip
```

- Write down the output of `git log --oneline -1`. That is your test
  commit.
- The last command prints the zip contents and ends with
  `OK: zip has every required file and nothing excluded.` If `python` is
  not found, use `py scripts\check-release-files.py --zip MQuicker-main-Windows.zip`.
- `MQuicker-main-Windows.zip` is a test name. The release command in
  `docs/RELEASE-HOW-TO.md` step 6 uses a tag:
  `git archive --format=zip --prefix=MQuicker/ -o MQuicker-v3.1.0-Windows.zip v3.1.0`.
  That needs tag `v3.1.0`, which does not exist yet.
- The zip has one top folder, `MQuicker/` (`docs/RELEASE-HOW-TO.md` step 6).
- Copy the zip to the Windows PC if you built it on another PC. Unzip it.
  Note the full path of the unzipped `MQuicker` folder.

### Option B: run setup from a clone, no zip

For a quick test of `main`, clone the repo and run `setup.ps1` from the
clone (`README.md` Quick start):

```powershell
git clone https://github.com/JacobK233811/MQuicker.git
cd MQuicker
powershell -ExecutionPolicy Bypass -File WindowsSetUp\setup.ps1
```

The script still downloads `main.zip` to `C:\MQuicker`. For the release
check, use the zip in Option A.

### Before you run setup

1. Close MQuicker.
2. Back up your data to a folder outside `C:\MQuicker`, for example
   `D:\Backups\MQuicker-test`. Copy:
   - `C:\MQuicker\user.txt`
   - `C:\MQuicker\saved\list.txt`
   - `C:\MQuicker\saved\latest.txt`
   - `C:\MQuicker\saved\reading_time.csv`, if it exists
   - old `C:\MQuicker\saved\MMDDYY*.txt` reports, if you want them
   Do not copy `access\credentials.json` (a secret) or `.venv`
   (`docs/DATA-AND-BACKUP.md`).
3. If `C:\MQuicker` exists, rename it to `C:\MQuicker-old`. This clears the
   install path and gives you a rollback copy. Setup skips the download if
   `C:\MQuicker` already exists (`setup.ps1:13`). (CHECK 1: I do not know
   what is on your PC.)
4. Check that the path is clear:

```powershell
Test-Path C:\MQuicker
```

Pass: `False`.

### Run setup

In PowerShell, go to the unzipped `MQuicker` folder. Then run:

```powershell
powershell -ExecutionPolicy Bypass -File WindowsSetUp\setup.ps1
```

What setup does (`WindowsSetUp/setup.ps1`):

- Needs `py` or `python`. Without both, it prints
  `Python 3 is required. Install it from https://www.python.org/downloads/ and run this script again.`
  and exits.
- Downloads `https://github.com/JacobK233811/MQuicker/archive/refs/heads/main.zip`
  to `%TEMP%\MQuicker.zip`, unpacks it to `%TEMP%\MQuicker-extract`, and
  moves `MQuicker-main` to `C:\MQuicker`.
- Makes `C:\MQuicker\.venv`, upgrades pip, installs `requirements.txt`, and
  tries `requirements-optional.txt`.
- Prints
  `MQuicker is ready. Start it with: powershell -ExecutionPolicy Bypass -File C:\MQuicker\WindowsSetUp\launch.ps1`
  and starts the app.

Pass:
- The app shows the dragon, the `MQuicker 3.1.0` banner, and
  `Tracking 14 manga. Tip: run 'python checker.py --help' for commands.`
  The count is the line count of `saved\list.txt` (14 on this build).
- The menu has 9 lines, from `1 Show All` to `9 Close`, and the prompt
  `Choose an option: `.
- If the wizard starts instead, `saved\list.txt` was empty or missing.
  Stop and write that down.

(CHECK 2: this clean setup and first start have not been run on Windows.
The steps come from `setup.ps1`, `mquicker/cli.py`, and `mquicker/ui.py`.)

## 2. What to check after install

Run these commands in PowerShell from `C:\MQuicker`. Close the app with
option `9` before you run a command.

### 2.1 App opens and shows its version

```powershell
cd C:\MQuicker
.\.venv\Scripts\python.exe checker.py --version
powershell -ExecutionPolicy Bypass -File C:\MQuicker\WindowsSetUp\launch.ps1
```

Pass:
- `--version` prints `MQuicker 3.1.0` (`mquicker/config.py:7`,
  `mquicker/cli.py:28`).
- `launch.ps1` sets `C:\MQuicker` as the folder and runs
  `.\.venv\Scripts\python.exe checker.py` (`WindowsSetUp/launch.ps1`).
- The app shows the banner, `Tracking 14 manga...`, the 9 menu lines, and
  `Choose an option: `.
- Type `9` and press Enter. The app prints `Goodbye!`.

The app runs no update check at start. The code has no check for a new
version.

### 2.2 Source list loads

Run this from `C:\MQuicker`:

```powershell
.\.venv\Scripts\python.exe -c "from mquicker import sites; print(len(sites.plugins())); print(sites.codes())"
```

Pass: `11` and this list, in this order:

```text
['Mangelo', 'ReadMng', 'WP', 'MR', 'Kakalot', 'lh', 'asura', 'Zero', 'ManhuaScan', 'MangaDex', 'InManga']
```

The registry loads each plug-in in `mquicker/sites/` and sorts by the
`order` value in each file (`mquicker/sites/__init__.py`). The Add Manga
source menu prints the same 11 sources as `Supported sources:`
(`mquicker/prompts.py`).

Source health on 2026-12-27 (`README.md`): WP, MR, asura, MangaDex, and
InManga work in the code. Mangelo, ReadMng, Kakalot, ManhuaScan, and Zero
do not work today. Do not add or remove sources. (CHECK 3: the live sites
may differ on the day you run this.)

### 2.3 Check one chapter

Run:

```powershell
cd C:\MQuicker
.\.venv\Scripts\python.exe checker.py all --offline --no-browser
```

`--offline` turns off Google Sheets usage logging for this run.
`--no-browser` stops the app from opening chapter links in your browser
(`README.md`, `mquicker/cli.py:26-27`).

Pass:
- The app prints `Checking 14 manga...` and one line per manga.
- Each line is `OK   <name>: <old> -> <new>` (with ` [<group>]` if the
  site gives one), or `NEW  <name>: <old> -> <new> [<group>]  <link>`, or
  `!  <name>: check failed (<reason>)` (`mquicker/reporting.py`).
- The last line is `X new, Y up to date, Z failed.`
- A failed line is a site error, not an install error. On the example list
  (asura, WP, MR), a failure means the site or your network did not answer.
- If a check fails, the app asks `Re-anchor <name> to another site? [y/N]`
  for each failed manga. Press Enter for no. Do not re-anchor anything in
  this test.
- The run writes `C:\MQuicker\saved\latest.txt`. Check its time in File
  Explorer to confirm the folder (`mquicker/dynamic.py`,
  `mquicker/storage.py:45-48`).

Chapter download: the code does not download manga pages, chapters, or
images. It reads the site page and prints the chapter link. It opens the
link in your browser only when `--no-browser` is off
(`docs/DATA-AND-BACKUP.md`, "Downloaded files";
`mquicker/reporting.py`). There is no folder for a downloaded chapter. Do
not mark a chapter download as passed. (CHECK 4: if you expect a chapter
file, tell me where it should go. That feature is not in this code.)

The data folder is the folder that holds `checker.py`, here `C:\MQuicker`.
The `saved` folder is `C:\MQuicker\saved` (`mquicker/config.py`).

### 2.4 Saved report name and folder

Run:

```powershell
cd C:\MQuicker
.\.venv\Scripts\python.exe checker.py save --offline
```

Save Results checks every manga and writes one file:
`C:\MQuicker\saved\MMDDYY.txt`. `MMDDYY` is the month, day, and two-digit
year from the PC clock (`mquicker/reporting.py:157-190`).
For 1 Jan 2027 the name is `010127.txt`. For 27 Dec 2026 it is `122726.txt`.

Pass:
- The last line is
  `Saved X new chapter(s) to C:\MQuicker\saved\<MMDDYY>.txt`.
- `C:\MQuicker\saved\<MMDDYY>.txt` exists and is not empty.
- The report has one block per manga:
  `NEW <name>: <old> -> <new> [<group>] + Link: <link>`,
  `<name>: <old> -> <new>`, or
  `FAILED <name>: check failed (<reason>)`.
- A second Save Results on the same day replaces the same file
  (`reporting.py:185`). Copy the file if you want to keep it.
- View Saved (option 4) lists only the date files, not `list.txt` or
  `latest.txt` (`reporting.py:193-200`).

(CHECK 5: the file name uses your PC clock on the day you run it. I cannot
confirm the date on your PC.)

### 2.5 Update check

The code has no in-app update check. "Update check" here means run
`WindowsSetUp\update.ps1` and check its output
(`WindowsSetUp/update.ps1`). (CHECK 6: tell me if you meant a different
update check.)

Record the counts first. Close MQuicker. Then run:

```powershell
cd C:\MQuicker
(Get-Content saved\list.txt).Count
(Get-Content saved\latest.txt).Count
powershell -ExecutionPolicy Bypass -File C:\MQuicker\WindowsSetUp\update.ps1
C:\MQuicker\.venv\Scripts\python.exe -m pip install -r C:\MQuicker\requirements.txt
C:\MQuicker\.venv\Scripts\python.exe -m pip install -r C:\MQuicker\requirements-optional.txt
(Get-Content saved\list.txt).Count
(Get-Content saved\latest.txt).Count
C:\MQuicker\.venv\Scripts\python.exe C:\MQuicker\checker.py --version
```

Pass:
- On a zip install (no `C:\MQuicker\.git` folder), `update.ps1` prints
  `Downloading the latest code...`, then
  `Updated. Run WindowsSetUp\launch.ps1 to start MQuicker.`
- On a git clone (has `C:\MQuicker\.git`), it prints `Updating with git...`
  and the `git pull --ff-only` lines.
- Both counts are the same before and after (14 and 14 on the example
  list).
- `checker.py --version` prints `MQuicker 3.1.0`.
- The app still opens with
  `powershell -ExecutionPolicy Bypass -File C:\MQuicker\WindowsSetUp\launch.ps1`.
- `update.ps1` replaces only `checker.py`, `mquicker`, `requirements.txt`,
  and `requirements-optional.txt` (`WindowsSetUp/update.ps1:19-24`). It
  does not touch `saved`. It does not run `pip`, so the two `pip install`
  lines above are part of the check.
- On a zip install, the script downloads the current `main` from GitHub.
  It is not tied to your test zip. If `main` changed after your build, the
  update can bring new code.
- Do not trust the exit code on the git path. Read the lines on screen
  (`docs/WINDOWS-UPDATE-CHECK.md`). Do not force a pull, reset, or clean.

(CHECK 7: `update.ps1` and the two `pip install` lines have not been run
on Windows for this build. The script on `main` has no branch check, no
`.venv` check, and no `pip` step. A fixed script is on branch
`fix/update-script-checks`, not on `main`.)

## 3. What to write down

Fill this header once. Copy exact lines from PowerShell. Do not paraphrase
error text.

```text
Date and time (with time zone):
Windows version:
Python version (py --version or python --version):
Build: MQuicker-main-Windows.zip
Commit: (output of: git log --oneline -1)
C:\MQuicker existed before setup: yes / no
If yes, old install came from: (v2.0, pre-ai, other, do not know)
C:\MQuicker has .git after setup: yes / no
saved\list.txt lines after setup:
saved\latest.txt lines after setup:
```

Fill one row per check. Leave the last two columns blank until you run the
check.

| Step | Pass or Fail | Exact line I copied, or `none` | Screenshot file |
| --- | --- | --- | --- |
| Build zip and release file check | | | |
| Clean setup and first start | | | |
| App opens and `--version` | | | |
| Source list loads (11 codes) | | | |
| One chapter check | | | |
| Chapter download (not in code, CHECK 4) | | | |
| Saved report name and folder | | | |
| Update check | | | |
| Rollback (only if you need it) | | | |

For each `Fail` and each `CHECK`, add one bug block:

```text
Bug:
Step:
Command or click:
What I expected:
What I saw (exact line):
When (date, time, time zone):
Folder state: C:\MQuicker\.git yes/no, .venv yes/no, saved\list.txt line count:
Screenshot or window copy:
```

- Keep the PowerShell window open until you copy its text. The app writes
  no log file (`docs/DATA-AND-BACKUP.md`).
- If the app does not start, add `py --version`, the output of
  `.venv\Scripts\python.exe -m pip list`, and the last 20 lines of the
  window.
- Do not run setup or update a second time after a failure. Keep the folder
  as it is for the report.
- Keep `access\credentials.json` and your real `saved\list.txt` out of any
  report you share publicly.

## 4. Roll back to the previous version

You renamed your old install to `C:\MQuicker-old` before setup. Use it if
the new build is worse.

1. Close MQuicker: type `9` at the menu, or close its PowerShell window.
2. Run this in PowerShell from `C:\`:

```powershell
cd C:\
Rename-Item -Path C:\MQuicker -NewName MQuicker-new
Rename-Item -Path C:\MQuicker-old -NewName MQuicker
```

3. The old install is back at `C:\MQuicker`. Its scripts expect that path.
4. If the test changed your data, restore it from `D:\Backups\MQuicker-test`:
   - copy `user.txt` to `C:\MQuicker\user.txt`
   - copy `saved\list.txt` and `saved\latest.txt` into `C:\MQuicker\saved\`
   (`docs/DATA-AND-BACKUP.md` section 3). Do not restore
   `access\credentials.json`.
5. Start the old version the same way you started it before this test (old
   desktop shortcut or old `WindowsSetUp\launch.ps1`).
6. Keep `C:\MQuicker-new` until you send the report.

If you had no old `C:\MQuicker`, there is nothing local to roll back to.
The repo has tag `v2.0`, but the repo has no tested steps to install v2.0
on a clean Windows PC. Mark that `CHECK` and keep the new folder for the
report. (CHECK 8: I did not run this restore on Windows. I do not know the
layout of your old install.)

## 5. Stop and tell me

Stop at that step. Do not reinstall, delete, or commit. Copy the exact line
and take a screenshot. Then send it.

- Your list or progress goes missing or changes. `update.ps1` must keep
  `saved`. A count that changes means stop.
- `git pull --ff-only` prints `fatal:` or `error:`, or says local changes
  would be overwritten. Do not force the pull. Do not run `git reset --hard`,
  `git clean`, or `git push`.
- A window asks for your GitHub, Google, or Microsoft password, a 2FA code,
  or payment details. No script in this repo asks for them.
- `access\credentials.json` appears in the zip, in `git status`, or in a
  folder you are about to share. Do not copy, post, or commit it.
- A script asks to delete `C:\MQuicker`, `saved`, `user.txt`, or files in
  `access\`. A command uses `Remove-Item -Recurse` outside `%TEMP%`.
- Windows SmartScreen, antivirus, or firewall shows a warning. A script
  asks to turn off protection or asks for administrator rights. Setup uses
  `-ExecutionPolicy Bypass` for one PowerShell run (`README.md`). It has no
  admin step in the repo. (CHECK 9: not run on Windows.)
- Setup downloads Miniconda or `MQuicker-minimal`, or mentions
  `WindowsSetUp\mq`. The new installer uses Python's built-in `venv` and
  `main.zip` (`setup.ps1`, `CHANGELOG.md`). Those names come from old
  scripts. Stop.
- Python is older than 3.9. `setup.ps1` does not check the version
  (`setup.ps1:6-11`). The app may fail at start (`README.md`).
- A download comes from a host other than GitHub, python.org, or PyPI.
  Setup uses `github.com/JacobK233811/MQuicker/archive/refs/heads/main.zip`.
  `pip` uses PyPI.
- `git status --short` shows changes to `saved\*`, `user.txt`, or
  `access\*` that you did not make. Do not commit or push them.
- A source shows a login page, a check page, or a crash. Do not edit a
  plug-in or change a source during this test. Write it down.

## CHECK list

1. **CHECK 1:** Your PC's current `C:\MQuicker` state and old install
   version are not in the repo. Check it before setup.
2. **CHECK 2:** The clean Windows setup and first start have not been run on
   Windows. The steps come from `WindowsSetUp/setup.ps1`, `mquicker/cli.py`,
   and `mquicker/ui.py`.
3. **CHECK 3:** Live site results on the test day are not in the repo. The
   working source list is from 2026-12-27 (`README.md`).
4. **CHECK 4:** The repo has no chapter download code or download folder.
   Confirm with Jacob if a chapter file is expected.
5. **CHECK 5:** The report file name uses the PC clock on the test day
   (`mquicker/reporting.py:184`). The example date is not fixed.
6. **CHECK 6:** "Update check" is treated as a run of
   `WindowsSetUp/update.ps1`. The code has no in-app update check.
7. **CHECK 7:** `WindowsSetUp/update.ps1` and the two `pip install` lines
   after it have not been run on Windows for this build.
8. **CHECK 8:** The rollback rename and data restore steps were not run on
   Windows. The layout of an old install is not in the repo.
9. **CHECK 9:** No repo doc says setup needs administrator rights. I did not
   run it on Windows to confirm.
10. **CHECK 10:** On 2027-01-01 the repo had only the tags `pre-ai` and
    `v2.0`. No `v3.1.0` tag or release asset exists yet. Check GitHub
    before you build a release zip from a tag.
