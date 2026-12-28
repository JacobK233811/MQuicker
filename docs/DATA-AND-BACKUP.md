# Data and backup

This page says where MQuicker keeps your data on Windows, what to copy for a
backup, and how to restore it. It uses the code in the repo on 2026-12-28.
It is a guide only. It does not change any data or code.

## How to read the line references

- A path with no prefix is on `main` (commit `bdcab42`).
- `PR #48:` is the branch `merge/revamp-into-main` (head `40542d6`). Those
  files are not on `main` yet.
- CHECK marks a fact that is not in the code, or a step that was not run on
  Windows. This VM is Linux. See the full list at the end.

## 1. Where MQuicker keeps data on Windows

### Data folder

- **After PR #48 (new one-step installer):** MQuicker installs to
  `C:\MQuicker` (`PR #48: WindowsSetUp/setup.ps1:3`). The data root is the
  folder that holds the `mquicker` folder, or `MQUICKER_HOME` if you set it
  (`PR #48: mquicker/config.py:36-51`). All data files sit under this root
  (`PR #48: mquicker/config.py:40-48`).
- **Today on main (clone or old scripts):** the old scripts also use
  `C:\MQuicker` (`WindowsSetUp/setup.ps1:15-17`,
  `WindowsSetUp/launch.ps1:2-5`). `checker.py` opens its files by a relative
  path (`checker.py:20`, `59`, `87`, `248`). The files land in the folder where
  you start the app. `WindowsSetUp/launch.ps1` starts in `C:\MQuicker`
  (`WindowsSetUp/launch.ps1:4-5`). The clone steps run `python checker.py` in
  the folder named `MQuicker` (`README.md:5-9`). If you start it from another
  folder, the data goes there (CHECK 1).
- No code on either branch sets a MQuicker data folder under `%APPDATA%` or
  `%LOCALAPPDATA%`.
- A fresh copy of the repo already has example files at `saved\list.txt`,
  `saved\latest.txt`, `user.txt`, `access\key.key`, and `access\lock.json`.
  See section 5.

### Settings

There is no settings file in the code on either branch. The only saved
identity is `C:\MQuicker\user.txt`:

- Line 1 is your name. Line 2 is your user number.
- After PR #48: `PR #48: mquicker/config.py:44`,
  `PR #48: mquicker/storage.py:51-63`, `PR #48: docs/USAGE.md:157-159`.
- On main: `checker.py:87` writes it and `checker.py:572` reads it.

`--offline` and `--no-browser` apply to one run only. They do not write a
setting (`PR #48: mquicker/cli.py:26-27`, `88-92`). `MQUICKER_OFFLINE`,
`MQUICKER_HOME`, and `NO_COLOR` are environment variables, not saved files
(`PR #48: mquicker/cloud.py:12-18`, `PR #48: docs/USAGE.md:175-181`).
On main there is no offline switch. The Google Sheets code runs at start and
the app exits when it gets a network error (`checker.py:554-585`).

### Saved lists

| What | File on Windows | Set in the code |
| --- | --- | --- |
| Manga list | `C:\MQuicker\saved\list.txt` | `PR #48: mquicker/config.py:41-42`; main `checker.py:20`, `30`, `95-96`, `118-119`, `613` |
| Reading progress | `C:\MQuicker\saved\latest.txt` | `PR #48: mquicker/config.py:41`, `43`; main `checker.py:59`, `95-96`, `118-119`, `144-146`, `509`, `615` |

- `list.txt` has one manga per line. After PR #48 the fields are
  `Name|Link|Source|SiteTitle|` (`PR #48: docs/USAGE.md:120-130`,
  `PR #48: mquicker/models.py:60-61`). On main it has three fields: name,
  link, and source (`checker.py:19-21`, `132`). Old three-field lines still
  load after PR #48 (`PR #48: docs/USAGE.md:129-130`).
- `latest.txt` has one line per manga, in the same order as `list.txt`. A line
  is `chapter status` (`PR #48: docs/USAGE.md:132-139`). After PR #48, a
  normal save writes both files (`PR #48: mquicker/storage.py:38-48`). On main,
  a check updates `latest.txt` (`checker.py:509`) and a list change writes both
  (`checker.py:95-96`, `118-119`).
- After PR #48, the `saved` folder is made when needed
  (`PR #48: mquicker/storage.py:10-11`). On main the code makes it with
  `os.mkdir("saved")` (`checker.py:28-32`), but only after it reads
  `saved/list.txt` at line 20.
- After PR #48, a missing or empty list returns `[]`
  (`PR #48: mquicker/storage.py:19-23`) and opens the setup wizard
  (`PR #48: mquicker/cli.py:94-100`). On main, both files must be there when
  the app starts (`checker.py:20`, `59`).

### History

- **Saved check reports:** `C:\MQuicker\saved\MMDDYY.txt`. One file for each
  Save Results, with month, day, and two-digit year (`122726.txt` is 27 Dec
  2026; `README.md:33`). After PR #48: `PR #48: mquicker/reporting.py:116-149`
  (path at line 124), and View Saved lists these files
  (`PR #48: mquicker/reporting.py:152-159`). On main: `checker.py:248`, `409`.
- **Reading time (after PR #48 only):** `C:\MQuicker\saved\reading_time.csv`
  (`PR #48: mquicker/config.py:46`). Each line is a date and seconds, written
  at the end of Change Current (`PR #48: mquicker/storage.py:75-89`,
  `PR #48: mquicker/personalize.py:193-196`). The start time of the open
  session is in `C:\MQuicker\saved\.session`
  (`PR #48: mquicker/config.py:47`,
  `PR #48: mquicker/storage.py:66-70`). That file is deleted at the end of the
  session (`PR #48: mquicker/storage.py:78-83`). Main has no reading-time
  files.
- **Usage log (both branches):** when MQuicker can reach the internet, it
  sends action counts, manga names, and ratings to Google Sheets. After
  PR #48: `PR #48: mquicker/config.py:30-33`,
  `PR #48: mquicker/cloud.py:89-128`. On main: `checker.py:554-575`,
  `588-607`. After PR #48 you can turn this off with `--offline` or
  `MQUICKER_OFFLINE=1` (`PR #48: mquicker/cloud.py:12-18`). This is a usage
  log, not a backup. It does not hold `list.txt` or `latest.txt`.

### Downloaded files

- MQuicker does not download manga pages, chapters, or images to disk. It
  reads the site HTML and opens chapter links in your default browser
  (`checker.py:204`, `238`; `PR #48: mquicker/reporting.py:48`, `68-69`).
  After PR #48, `--no-browser` stops the browser from opening
  (`PR #48: mquicker/cli.py:27`).
- The MQuicker zip and update files go to the Windows temp folder, not to the
  data folder. After PR #48: `%TEMP%\MQuicker.zip` and
  `%TEMP%\MQuicker-extract` (`PR #48: WindowsSetUp/setup.ps1:15-20`), and
  `%TEMP%\MQuicker-update.zip` and `%TEMP%\MQuicker-update`
  (`PR #48: WindowsSetUp/update.ps1:14-15`). The update script deletes its
  files at line 25. The setup script has no delete line for its files (CHECK 3).
- On main, the old `WindowsSetUp\setup.ps1` downloads `C:\Zips\MQ.zip` and
  deletes `C:\Zips` (`WindowsSetUp/setup.ps1:3-4`, `16`), then downloads
  `Miniconda_Install.exe` into the app folder and deletes it
  (`WindowsSetUp/setup.ps1:38`, `42`, `45`).
- `.gitignore` lists a `manga` folder on both branches (`.gitignore:2`), but no
  code in either branch writes it.

### Logs

- The app writes no log file. The terminal window is the only record
  (`docs/WINDOWS-SMOKE-TEST.md:92` on both branches). `*.log` is ignored by
  `.gitignore:8` on both branches, but no code makes one.
- WebEngine logging is turned off with `QTWEBENGINE_CHROMIUM_FLAGS`
  (`checker.py:392`; `PR #48: mquicker/dynamic.py:61`).
- The Google Sheets usage log is remote (see History). It is not a file on
  your PC.

### Cache

- Python writes `__pycache__` folders next to the code it loads, for example
  `C:\MQuicker\__pycache__` and `C:\MQuicker\mquicker\__pycache__`. No
  MQuicker code sets or reads these. They are ignored by `.gitignore:10` on
  both branches and are safe to delete.
- After PR #48, the hidden browser profile is off the record, so it has no
  shared disk cache (`PR #48: mquicker/dynamic.py:66-69`).
- On main, the dynamic page loader uses the default Qt WebEngine profile and
  the code sets no cache path (`checker.py:394-397`, `418-424`). CHECK 2.
- `.pytest_cache` exists only if you run the tests (after PR #48,
  `PR #48: .gitignore:16`). No MQuicker cache folder is set under
  `%LOCALAPPDATA%` or `%APPDATA%`.

## 2. What you lose if folders or files are deleted

Close MQuicker before you copy or delete its files. Do not delete a file while
the app is open.

**Keep these. Restore from backup if they are gone:**

- **`saved\list.txt`:** you lose your whole list: names, links, and source
  codes (and site titles after PR #48). After PR #48, the next start sees no
  list and opens the setup wizard (`PR #48: mquicker/storage.py:22-23`,
  `PR #48: mquicker/cli.py:97-100`). On main, `checker.py:20` opens this file
  with no check, so the app stops at start. Restore the file from backup.
- **`saved\latest.txt`:** you lose every chapter number and status. After
  PR #48, each manga loads as chapter 0 and yet to start when the file is
  missing (`PR #48: mquicker/models.py:50`,
  `PR #48: mquicker/storage.py:26-27`). On main, `checker.py:59` opens this
  file with no check, so the app stops at start. The list file alone does not
  bring progress back.
- **`user.txt`:** you lose your display name and user number. After PR #48,
  the setup wizard or `primer` asks for your name again
  (`PR #48: mquicker/personalize.py:22-40`,
  `PR #48: mquicker/cli.py:97-112`). Until then, usage logging uses your
  Windows folder name and user number `0` (`PR #48: mquicker/cloud.py:59-73`).
  On main, `checker.py:572` reads this file at start and only a network error
  is caught (`checker.py:582-585`), so a missing file stops the app.
- (CHECK 8 for the "app stops at start" results on main.)

**Safe to delete, with the loss noted:**

- **`saved\MMDDYY.txt` reports:** you lose only those old reports. The list and
  progress stay. Save Results can make a new report.
- **`saved\reading_time.csv` (after PR #48):** you lose the reading-time log.
  Checks and progress do not use it. The app still prints the time for a
  session when you finish Change Current
  (`PR #48: mquicker/personalize.py:193-196`).
- **`saved\.session` (after PR #48):** you lose the start time of the open
  session. The most you lose is that one session's reading time
  (`PR #48: mquicker/storage.py:66-89`).
- **`access\credentials.json`:** no user data is lost. After PR #48 it is
  made again from `lock.json` and `key.key` when usage logging next runs
  online (`PR #48: mquicker/cloud.py:30-38`). On main it is made again at the
  next start (`checker.py:557-566`). Do not copy it to a backup or commit it.
- **`__pycache__` folders, `.pytest_cache`, and temp installer files:** safe to
  delete. Python and the installer make them again if needed.
- **`.venv` (after PR #48) or `WindowsSetUp\mq` and `PythonFiles` (old
  scripts):** no user data is lost, but the app will not start until you run
  the setup or install steps again.

**Do not delete `access\lock.json` or `access\key.key`:** usage logging cannot
make `credentials.json` without them. After PR #48, logging then turns off
without an error (`PR #48: mquicker/cloud.py:34-35`). On main, if
`credentials.json` is also missing, the app stops at start
(`checker.py:560-566`). The list, progress, and chapter checks do not need
these files.

## 3. Back up in three steps

### Step 1: What to copy

Close MQuicker first. Start in `C:\MQuicker`, or in your `MQUICKER_HOME`
folder after PR #48. Copy:

- `user.txt`
- `saved\list.txt`
- `saved\latest.txt`

Copy these only if you want to keep them:

- `saved\reading_time.csv` (after PR #48; it cannot be rebuilt)
- `saved\MMDDYY*.txt` saved reports

Do not copy these to the backup:

- `access\credentials.json` (a secret; it is rebuilt)
- `access\lock.json` and `access\key.key` (already in the MQuicker repo)
- `saved\.session`, `__pycache__`, `.venv`, `WindowsSetUp\mq`,
  `PythonFiles`, temp installer files

### Step 2: Where to put it

Put the files in a folder outside `C:\MQuicker`, for example on a USB drive or
a synced folder such as OneDrive:

```text
D:\Backups\MQuicker-2026-12-28\
    user.txt
    saved\
        list.txt
        latest.txt
        reading_time.csv    (optional, after PR #48)
        MMDDYY.txt          (optional old reports)
```

Keep the same folder layout as above. That makes the restore a simple copy.
Do not put the backup inside `C:\MQuicker`. Do not save `user.txt` or
`saved\list.txt` inside a public repo or a public cloud link. They hold your
name and manga list.

### Step 3: How to restore on a fresh install

1. Install MQuicker on the new or empty PC using the steps in section 4.
   After PR #48, the setup script opens MQuicker at the end. Close the
   MQuicker window before you copy anything.
2. Copy `user.txt` from the backup to `C:\MQuicker\user.txt`. Copy the backup
   `saved\list.txt` and `saved\latest.txt` into `C:\MQuicker\saved\`. Copy
   `saved\reading_time.csv` and any reports into the same `saved\` folder if
   you kept them. When Windows asks, replace the example files.
3. Start MQuicker again: run
   `powershell -ExecutionPolicy Bypass -File C:\MQuicker\WindowsSetUp\launch.ps1`
   (`PR #48: WindowsSetUp/launch.ps1:1-3`). On main, run `python checker.py`
   from `C:\MQuicker` (`README.md:6`, `21`). Check that your manga and
   progress show. Keep the backup until this check passes.

If you use another install folder, use that folder in place of `C:\MQuicker`.
After PR #48, if you set `MQUICKER_HOME`, use that folder instead
(`PR #48: mquicker/config.py:51`). To copy your files before the app starts
even once after PR #48, see section 4 (CHECK 5).

## 4. Move to a new PC, in order

These steps come from the scripts and README. They were not run on Windows
(CHECK 4).

1. **On the old PC, close MQuicker** and its terminal window. Make the backup
   with section 3, steps 1 and 2. Do not copy the whole MQuicker folder. Do not
   copy `.venv`, `PythonFiles`, `WindowsSetUp\mq`, `access\credentials.json`,
   or `__pycache__`.
2. **On the new PC, install Python 3** if it is not there. After PR #48,
   setup needs `py` or `python` (`PR #48: WindowsSetUp/setup.ps1:6-11`) and
   the README asks for Python 3.9 or newer (`PR #48: README.md:36`). Main
   `README.md:9` also needs Python 3.
3. **Install MQuicker on the new PC.**
   - **After PR #48:** download the repo folder from GitHub. Open PowerShell
     in the downloaded folder and run
     `powershell -ExecutionPolicy Bypass -File WindowsSetUp\setup.ps1`
     (`PR #48: README.md:38-46`). It downloads the code to `C:\MQuicker`, makes
     `.venv`, installs the requirements, and starts the app with the example
     files (`PR #48: WindowsSetUp/setup.ps1:13-35`).
   - **Today on main:** clone or download the repo into `C:\MQuicker`. In that
     folder, make and activate `.venv`, then run
     `pip install -r requirements.txt` (`README.md:5-9`). That file includes
     the PyQt5 and Google Sheets libraries. After PR #48,
     `requirements-optional.txt` holds those libraries separately
     (`PR #48: README.md:77-86`, `177-179`;
     `PR #48: requirements-optional.txt:1-12`).
4. **Close the app window that the installer opened.** Do not add, remove, or
   change manga in it. That window uses the example list.
5. **Copy the backup into place after the install and before you use the
   app.** Copy `user.txt` to `C:\MQuicker\user.txt`. Copy `saved\list.txt`,
   `saved\latest.txt`, and any optional files to `C:\MQuicker\saved\`. Replace
   the example files. If the install folder is different, use that folder. If
   you set `MQUICKER_HOME` after PR #48, copy to that folder
   (`PR #48: mquicker/config.py:51`). To have your data there before the very
   first start after PR #48, unpack the repo zip into `C:\MQuicker`, copy the
   backup into it, then run `setup.ps1` from the downloaded folder. The script
   sees that `C:\MQuicker` exists and skips the download (CHECK 5).
6. **Start MQuicker** with
   `powershell -ExecutionPolicy Bypass -File C:\MQuicker\WindowsSetUp\launch.ps1`
   (`PR #48: README.md:49-50`), or on main with `python checker.py` from
   `C:\MQuicker` (`README.md:6`, `21`). Check that the list and progress show.
   Run Show All or a check to confirm the move. Delete the old copy only after
   this passes.

## 5. What must never be committed to git

Never commit your copies of these files:

- Anything under `saved\`: `list.txt`, `latest.txt`, `MMDDYY*.txt`,
  `reading_time.csv`, `.session`
- `user.txt`
- `access\credentials.json`
- Changed copies of `access\lock.json` or `access\key.key`

`access\credentials.json` holds a Google service account key. It is ignored by
`.gitignore:13` on both branches and is not tracked today. Treat it as a
secret. If it was committed, treat it as leaked and make a new key (CHECK 7).

**Tracked example files:** on 2026-12-28, both `main` and PR #48 already track
these five paths in git:

```text
access/key.key
access/lock.json
saved/latest.txt
saved/list.txt
user.txt
```

Run `git ls-files saved user.txt access` to see the same list in your clone.
`.gitignore` ignores `saved` (line 1), `user.txt` (lines 7 and 12), and
`access/credentials.json` (line 13), but ignore rules do not apply to files
that are already tracked. `git check-ignore -v saved/list.txt user.txt
access/lock.json` prints nothing for them. If you replace the example list or
name with your own, git shows those files as changed. Do not commit those
changes. No doc says whether the repo should keep these example and access
files (CHECK 6).

**How to check for a mistake before you commit or push:**

1. Close MQuicker, then run `git status --short`. It shows edits to tracked data
   files.
2. Run `git diff --cached --name-only`. It should show no path under `saved/`,
   no `user.txt`, and nothing under `access/`.
3. Run `git status --short --ignored saved access user.txt` to see the ignored
   local data files. Lines that start with `!!` are ignored. Do not force-add
   them.
4. After a commit and before a push, run `git show --stat --oneline HEAD` and
   check the file list again.

Do not use `git commit -a` in this folder. It stages edits to tracked data
files such as `saved\latest.txt` and `user.txt` without a warning.

## 6. Short table

Paths are for `C:\MQuicker` with the new installer. After PR #48, if you set
`MQUICKER_HOME`, put that folder in place of `C:\MQuicker`.

| Item | Path on Windows | Backup | Why |
| --- | --- | --- | --- |
| Manga list | `C:\MQuicker\saved\list.txt` | Yes | All manga, links, source codes, and (after PR #48) site titles. Without it, the list is lost. |
| Reading progress | `C:\MQuicker\saved\latest.txt` | Yes | Chapter and status for each manga. Without it, progress is lost. |
| Name and user number | `C:\MQuicker\user.txt` | Yes | Your display name and user number for the optional usage log. |
| Reading-time log (after PR #48) | `C:\MQuicker\saved\reading_time.csv` | Yes | Seconds per session. It cannot be rebuilt. Copy it only if you want the history. |
| Open reading session (after PR #48) | `C:\MQuicker\saved\.session` | No | One start time. It is deleted when the session ends. |
| Saved check reports | `C:\MQuicker\saved\MMDDYY.txt` | No | Can be made again with Save Results. Copy only to keep old reports. |
| Google usage credentials | `C:\MQuicker\access\credentials.json` | No | A secret, made again from `lock.json` and `key.key` (`PR #48: mquicker/cloud.py:30-38`). Never commit or share it. |
| Credential lock and key | `C:\MQuicker\access\lock.json`, `C:\MQuicker\access\key.key` | No | Already in the repo; they rebuild `credentials.json`. Do not share or commit changes. |
| Settings | None | No | No settings file in the code. `--offline` is per run; the other options are environment variables. |
| Downloaded chapters or images | None | No | MQuicker does not download chapters; it opens links in your browser. |
| Local logs | None | No | No log file is written. The terminal is the only record. Usage rows go to Google Sheets. |
| Cache | `C:\MQuicker\__pycache__`, `C:\MQuicker\mquicker\__pycache__` | No | Python makes them again. Safe to delete. Main WebEngine cache location is CHECK 2. |
| Installer temp files | `%TEMP%\MQuicker.zip`, `%TEMP%\MQuicker-extract`, `%TEMP%\MQuicker-update.zip`, `%TEMP%\MQuicker-update` | No | Left by install or update. Safe to delete (CHECK 3). |
| App environment | `C:\MQuicker\.venv` (after PR #48); `C:\MQuicker\WindowsSetUp\mq` and `C:\MQuicker\PythonFiles` (main old scripts) | No | The setup or install steps make it again. Do not move it to a new PC. |

## CHECK lines

1. **CHECK 1:** Starting `checker.py` from another folder on main puts the
   data in that folder. I read this from the relative paths in `checker.py`;
   I did not run it on Windows.
2. **CHECK 2:** Where the default Qt WebEngine profile stores a disk cache on
   Windows for main is not set in the code. I did not find or test a folder.
3. **CHECK 3:** After PR #48, `setup.ps1` has no delete line for
   `%TEMP%\MQuicker.zip` or `%TEMP%\MQuicker-extract`. I did not confirm on
   Windows that the files stay there.
4. **CHECK 4:** I did not run the Windows move, install, restore, or launch
   steps on Windows. They come from reading the scripts and docs.
5. **CHECK 5:** Restoring before the first start by unpacking the repo zip
   into `C:\MQuicker` and then running `setup.ps1` comes from the folder check
   at `PR #48: WindowsSetUp/setup.ps1:13`. I did not test it on Windows.
6. **CHECK 6:** No doc says whether the repo copies of `access/key.key`,
   `access/lock.json`, `saved/list.txt`, `saved/latest.txt`, and `user.txt`
   should stay in the public repo. Ask Jacob.
7. **CHECK 7:** The repo has no steps to rotate or replace the Google service
   account key. I did not check what a leaked `credentials.json` needs.
8. **CHECK 8:** The "app stops at start" results on main come from reading
   `checker.py:20`, `59`, `572`, and `582-585`. I did not run those cases on
   Windows.
