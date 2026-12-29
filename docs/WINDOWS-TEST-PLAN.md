# Windows test plan

This plan runs the open Windows checks from `docs/MAIN-VS-PR48.md:195-211` on
one Windows PC in one sitting. It is a guide for Jacob. It changes no code,
branch, tag, domain, or plug-in.

Sources: a path with no prefix is on `main`. `PR #48:` is the branch
`merge/revamp-into-main` at `40542d6`. `fix branch:` is
`fix/update-script-checks` at `f159adc`. `Check` marks a command or fact that
is not in the repo, and names the file that should hold it.

Every step runs after PR #48 and the fix branch are both on `main`
(`fix branch: docs/UPDATE-SCRIPT-CHECKS.md:5`, `docs/MERGE-ORDER.md:57-58`).
None of these steps has run on Windows for this plan
(`docs/MAIN-VS-PR48.md:10-12`, `fix branch: docs/UPDATE-SCRIPT-CHECKS.md:7`).
All result rows start empty.

## Before you start

- Use one Windows PC with PowerShell, Git, Python, Chrome, and internet.
- All Windows scripts use the folder `C:\MQuicker`
  (`PR #48: WindowsSetUp/setup.ps1:3`, `PR #48: WindowsSetUp/launch.ps1:2`,
  `PR #48: WindowsSetUp/update.ps1:3`). This plan swaps folders at
  `C:\MQuicker`, so no second PC is needed.
- Update `tests/test_readme_sources.py` first, as the merge task says
  (`docs/DECISIONS.md:85-87`). If you do not, `pytest` fails on that test for
  a known reason, not a Windows fault (`docs/MAIN-VS-PR48.md:193`).
- Keep your real `saved` files out of the tests
  (`fix branch: docs/UPDATE-SCRIPT-CHECKS.md:9`). Step 1 makes the backup.
- **Stop rule:** if a step fails, stop at that step. That is the one place to
  stop and report. Do not run the next step. Copy the line, take the
  screenshot, and send the report. Do not reinstall twice before reporting.
- How to fill a row: write the command or click you ran, `Pass` or `Fail`
  from the "Good looks like" line, and the exact line you copied. If it
  passes, write `none` in the line column.

## Steps

### Step 1. Save your real data

- **Do:** Close MQuicker. Copy `C:\MQuicker\user.txt`,
  `C:\MQuicker\saved\list.txt`, and `C:\MQuicker\saved\latest.txt` to a
  folder outside `C:\MQuicker`, for example `D:\Backups\MQuicker-test`
  (`docs/DATA-AND-BACKUP.md:151`, `docs/DATA-AND-BACKUP.md:204-245`).
- **Run:** Click: open File Explorer, select the three files, press Ctrl+C,
  open the backup folder, press Ctrl+V. Keep the `saved` folder layout. Do
  not copy `access\credentials.json` or `.venv`
  (`docs/DATA-AND-BACKUP.md:220-225`).
- **Good looks like:** the backup folder has `user.txt`, `saved\list.txt`,
  and `saved\latest.txt`, and none is empty.
- **If it goes wrong, copy:** the file name that failed, the File Explorer
  message, and the two counts after `cd C:\MQuicker`:
  `(Get-Content saved\list.txt).Count` and
  `(Get-Content saved\latest.txt).Count`
  (`PR #48: docs/WINDOWS-SMOKE-TEST.md:130-131`).
- Check: no repo file has copy commands for this backup. `docs/DATA-AND-BACKUP.md`
  should hold them.

### Step 2. Keep a copy of your old install and clear `C:\MQuicker`

- **Do:** If your real `C:\MQuicker` is an old install (it has a
  `WindowsSetUp\mq` folder and the old `launch.ps1`, which opens
  `.\mq\Scripts\activate`; `main: WindowsSetUp/launch.ps1:1-5`), copy the
  whole folder with File Explorer to `C:\MQuicker-old`. Close MQuicker. Then
  rename your real `C:\MQuicker` to `C:\MQuicker-real`.
- **Run:** Click: in File Explorer, right-click `C:\MQuicker`, click Copy,
  go to `C:\`, click Paste, rename the copy `MQuicker-old`. Right-click the
  real `C:\MQuicker`, click Rename, and type `MQuicker-real`.
- **Good looks like:** `C:\MQuicker` does not exist; `C:\MQuicker-real` is
  your real install; `C:\MQuicker-old\WindowsSetUp\mq` exists if you had an
  old install. If you have no old install, use the zip from step 11 for
  steps 12 to 16, and mark step 17 Check.
- **If it goes wrong, copy:** the folder path and the File Explorer message.
- Check: no repo file has commands to copy or move `C:\MQuicker` aside, or
  to build an old `WindowsSetUp\mq` install. `docs/WINDOWS-UPDATE-CHECK.md`
  should hold them.

### Step 3. Make the git test clone and its `.venv`

- **Do:** Open PowerShell at `C:\`. Clone `main` into `C:\MQuicker`, clear
  the `main` checkout, and make the folder that holds Python and packages.
- **Run:**
  ```powershell
  git clone https://github.com/JacobK233811/MQuicker.git
  cd C:\MQuicker
  git switch main
  py -3 -m venv .venv
  Test-Path .venv\Scripts\python.exe
  ```
  The clone command is in `main: README.md:6`. The venv command and the
  `Test-Path` command are in `docs/WINDOWS-UPDATE-CHECK.md:71` and
  `docs/WINDOWS-UPDATE-CHECK.md:63`. If `py` is not found, use
  `python -m venv .venv` (`docs/WINDOWS-UPDATE-CHECK.md:74`).
- **Good looks like:** the last line is `True`.
- **If it goes wrong, copy:** the red PowerShell text and the last five
  lines, including the `True` or `False` line.

### Step 4. Windows check 1: git pull result

- **Do:** Run the update script on the git clone. Then do the fail check
  with the internet off and turn the internet back on.
- **Run:**
  ```powershell
  git switch main
  powershell -ExecutionPolicy Bypass -File C:\MQuicker\WindowsSetUp\update.ps1
  ```
  Then turn off the internet and run the second command again. Turn the
  internet back on after it stops (`fix branch: docs/UPDATE-SCRIPT-CHECKS.md:15-24`).
- **Good looks like:** the normal run pulls, installs the packages, and the
  last line is `Updated. Run WindowsSetUp\launch.ps1 to start MQuicker.`
  The offline run shows the git error, then
  `Git pull failed. Update stopped.`, has no `Updated...` line, and exits
  with code 1 (`fix branch: docs/UPDATE-SCRIPT-CHECKS.md:22-24`). Do not
  trust the exit code alone on the git path
  (`docs/WINDOWS-UPDATE-CHECK.md:51`).
- **If it goes wrong, copy:** the git lines, the last ten lines of both
  runs, and the exit code. Do not force the pull
  (`docs/WINDOWS-UPDATE-CHECK.md:153`).

### Step 5. Windows check 2: wrong branch stop

- **Do:** Switch the test clone to a test branch, run the update script,
  then switch back to `main`.
- **Run:**
  ```powershell
  git switch -c test-branch
  powershell -ExecutionPolicy Bypass -File C:\MQuicker\WindowsSetUp\update.ps1
  git switch main
  ```
  These commands are in `fix branch: docs/UPDATE-SCRIPT-CHECKS.md:30-38`.
- **Good looks like:** `Wrong branch: found 'test-branch'. Expected 'main'.`
  and `Switch to main and run update.ps1 again.` The pull does not run, and
  the exit code is 1 (`fix branch: docs/UPDATE-SCRIPT-CHECKS.md:38`).
- **If it goes wrong, copy:** the whole PowerShell text, the output of
  `git branch --show-current` (`docs/WINDOWS-UPDATE-CHECK.md:15`), and the
  exit code.

### Step 6. Run `update.ps1` twice

- **Do:** Count the list lines, run the update script two times in a row,
  and count the list lines again.
- **Run:**
  ```powershell
  (Get-Content saved\list.txt).Count
  powershell -ExecutionPolicy Bypass -File C:\MQuicker\WindowsSetUp\update.ps1
  powershell -ExecutionPolicy Bypass -File C:\MQuicker\WindowsSetUp\update.ps1
  (Get-Content saved\list.txt).Count
  ```
  The count command is in `PR #48: docs/WINDOWS-SMOKE-TEST.md:130`. The
  twice rule is in `fix branch: docs/UPDATE-SCRIPT-CHECKS.md:88-90`.
- **Good looks like:** both runs end with
  `Updated. Run WindowsSetUp\launch.ps1 to start MQuicker.` and both counts
  are the same number.
- **If it goes wrong, copy:** both PowerShell outputs and both count lines.

### Step 7. Python version check

- **Do:** Record the Python that runs the app, then read the Python check
  in `setup.ps1`.
- **Run:**
  ```powershell
  .\.venv\Scripts\Activate.ps1
  python --version
  ```
  Then open `C:\MQuicker\WindowsSetUp\setup.ps1` in Notepad and read lines
  6 to 11. The activate and version commands are in
  `PR #48: docs/WINDOWS-SMOKE-TEST.md:32` and
  `PR #48: docs/WINDOWS-SMOKE-TEST.md:146`.
- **Good looks like:** `python --version` is 3.9 or newer
  (`PR #48: README.md:36`), and lines 6 to 11 check only that `py` or
  `python` exists (`PR #48: WindowsSetUp/setup.ps1:6-11`). This confirms the
  missing version check; record it as a finding.
- **If it goes wrong, copy:** the `python --version` line and lines 6 to 11
  of `setup.ps1`. Stop and report if Python is older than 3.9.
- Check: no repo command checks `setup.ps1` for a version test.
  `docs/WINDOWS-UPDATE-CHECK.md` should hold one.

### Step 8. pytest on Windows

- **Do:** Install the test packages and run the full test suite. This
  includes the saved-data and model tests.
- **Run:**
  ```powershell
  .\.venv\Scripts\Activate.ps1
  pip install -r requirements-dev.txt
  pytest
  ```
  These commands are in `PR #48: README.md:204-205` and
  `PR #48: docs/WINDOWS-SMOKE-TEST.md:32`.
- **Good looks like:** the suite ends with `passed` and has no `failed` or
  `error`. It includes `tests/test_models.py` and `tests/test_storage.py`
  (`PR #48: docs/MAINTAINER.md:46-47`; `docs/MAIN-VS-PR48.md:192`).
- **If it goes wrong, copy:** the last 60 lines of the pytest text,
  including the test names. If the app or an import error appears, also
  copy `python --version` and `pip list`
  (`PR #48: docs/WINDOWS-SMOKE-TEST.md:167`).
- Check: no repo command runs only the model and storage tests.
  `PR #48: docs/MAINTAINER.md` should hold one.

### Step 9. Install the optional Qt packages

- **Do:** Install the optional packages that the JavaScript sites need.
- **Run:**
  ```powershell
  .\.venv\Scripts\python.exe -m pip install -r requirements-optional.txt
  ```
  This command is in `docs/WINDOWS-UPDATE-CHECK.md:80`. The packages are
  PyQt5 and PyQtWebEngine, pinned in `PR #48: requirements-optional.txt:1-7`.
- **Good looks like:** the last pip line ends with
  `Successfully installed` or `Requirement already satisfied`
  (`docs/WINDOWS-UPDATE-CHECK.md:83`).
- **If it goes wrong, copy:** the whole pip text and the output of
  `pip list` (`PR #48: docs/WINDOWS-SMOKE-TEST.md:173`).

### Step 10. Qt sources with MangaDex and InManga

- **Do:** Make a two-line test list from the smoke test, look at the two
  Chrome pages, run one check, and put your saved files back.
- **Run:** In `C:\MQuicker` with `.venv` active, copy the block in
  `docs/WINDOWS-SMOKE-TEST.md:59-69`, but keep only the `MangaDex test` and
  `InManga test` lines and two `'9999 utd'` values. Drop the `asura test`
  line (`docs/MERGE-ORDER.md:120-134` says the asura test address is still
  open). Open the MangaDex and InManga URLs in Chrome from
  `docs/WINDOWS-SMOKE-TEST.md:47-48` and write down the highest chapter. Then
  run:
  ```powershell
  .\.venv\Scripts\python.exe checker.py all --offline
  ```
  The command is in `docs/WINDOWS-UPDATE-CHECK.md:106`; the check is in
  `PR #48: docs/MERGE-TO-LIVE.md:56-65`. Restore the saved files with the
  commands in `docs/WINDOWS-SMOKE-TEST.md:127-133`.
- **Good looks like:** one `Loaded [.... chars] Dynamically` line and one
  result line `<name>: 9999 -> <chapter> <link>` for each of MangaDex and
  InManga; the chapter matches the highest chapter in Chrome
  (`docs/WINDOWS-SMOKE-TEST.md:87-89`, `docs/WINDOWS-SMOKE-TEST.md:102-106`).
  No Qt crash appears. For MangaDex, one second try is allowed
  (`docs/WINDOWS-SMOKE-TEST.md:116-121`).
- **If it goes wrong, copy:** the whole window text, the Chrome highest
  chapter for each source, and the exact red line
  (`docs/WINDOWS-SMOKE-TEST.md:160-169`). Do not close the window before
  you copy it (`docs/WINDOWS-SMOKE-TEST.md:92`).

### Step 11. Build and check the release zip

- **Do:** Build the Windows zip from the local release tag, then run the
  release file check on the zip.
- **Run:** In the repo folder that has the local tag, run in Git Bash or
  another bash shell:
  ```bash
  git archive --format=zip --prefix=MQuicker/ -o MQuicker-v3.1.0-Windows.zip v3.1.0
  python scripts/check-release-files.py --zip MQuicker-v3.1.0-Windows.zip
  ```
  Use your tag name in place of `v3.1.0` (`docs/RELEASE-HOW-TO.md:92-111`).
  Put the zip on your Desktop or another folder outside `C:\MQuicker`.
- **Good looks like:** the zip exists and the script prints
  `OK: zip has every required file and nothing excluded.`
  (`scripts/check-release-files.py:194`).
- **If it goes wrong, copy:** the script output and the tag name you used.
  If you have no local release tag yet, mark this step and steps 19 to 21
  Check, and report; no repo command builds a test zip from `main` without a
  tag, and `docs/RELEASE-HOW-TO.md` should hold that command.

### Step 12. Put the old install (or a zip install) at `C:\MQuicker`

- **Do:** Close MQuicker. Move the git test clone aside. Bring the old
  install copy to `C:\MQuicker`. If you have no old install, unzip the zip
  from step 11 and use its `MQuicker` folder as `C:\MQuicker`.
- **Run:** Click: in File Explorer, rename `C:\MQuicker` to
  `C:\MQuicker-clone`; rename `C:\MQuicker-old` to `C:\MQuicker`. For the
  no-old-install case: unzip the zip, then move its `MQuicker` folder to
  `C:\MQuicker`.
- **Good looks like:** `C:\MQuicker` has no `.git` folder. With an old
  install it has `WindowsSetUp\mq` and the old `launch.ps1`
  (`main: WindowsSetUp/launch.ps1:1-5`). Without an old install, mark step
  17 Check.
- **If it goes wrong, copy:** the folder path and the File Explorer message.
- Check: no repo file has commands for this folder swap.
  `docs/WINDOWS-UPDATE-CHECK.md` should hold them.

### Step 13. Old install: make the `.venv` folder

- **Do:** Make the folder that holds Python and packages, as the fixed
  update script tells you to do when it is missing.
- **Run:**
  ```powershell
  py -3 -m venv C:\MQuicker\.venv
  cd C:\MQuicker
  Test-Path .venv\Scripts\python.exe
  ```
  The message and command are in
  `fix branch: WindowsSetUp/update.ps1:50-56` and
  `docs/WINDOWS-UPDATE-CHECK.md:61-71`.
- **Good looks like:** the `Test-Path` line prints `True`.
- **If it goes wrong, copy:** the red PowerShell text and the last five
  lines.

### Step 14. Windows check 3: zip path replaces `launch.ps1`

- **Do:** Run the update script on the zip install, then search the
  launcher for the `.venv` Python path.
- **Run:**
  ```powershell
  powershell -ExecutionPolicy Bypass -File C:\MQuicker\WindowsSetUp\update.ps1
  Select-String -Path C:\MQuicker\WindowsSetUp\launch.ps1 -SimpleMatch '.venv\Scripts\python.exe'
  ```
  These commands are in `fix branch: docs/UPDATE-SCRIPT-CHECKS.md:40-49`.
- **Good looks like:** the search finds one line with
  `.venv\Scripts\python.exe`. The old launcher has `mq\Scripts\activate`
  and no match (`fix branch: docs/UPDATE-SCRIPT-CHECKS.md:49`).
- **If it goes wrong, copy:** the whole PowerShell text and the content of
  `C:\MQuicker\WindowsSetUp\launch.ps1` from Notepad.

### Step 15. Windows check 4: zip path files are present

- **Do:** Check that the update put the four code and requirement paths in
  `C:\MQuicker`.
- **Run:**
  ```powershell
  Test-Path C:\MQuicker\mquicker\cli.py
  Test-Path C:\MQuicker\checker.py
  Test-Path C:\MQuicker\requirements.txt
  Test-Path C:\MQuicker\requirements-optional.txt
  ```
  These commands are in `fix branch: docs/UPDATE-SCRIPT-CHECKS.md:51-62`.
- **Good looks like:** all four commands print `True`
  (`fix branch: docs/UPDATE-SCRIPT-CHECKS.md:62`).
- **If it goes wrong, copy:** the four output lines and the whole
  PowerShell text.

### Step 16. Windows check 5: `.venv` stop and package install

- **Do:** Rename `.venv`, run the update script to see the stop message,
  put `.venv` back, run the update again, and check the packages.
- **Run:**
  ```powershell
  Rename-Item C:\MQuicker\.venv .venv-test-old
  powershell -ExecutionPolicy Bypass -File C:\MQuicker\WindowsSetUp\update.ps1
  Rename-Item C:\MQuicker\.venv-test-old .venv
  powershell -ExecutionPolicy Bypass -File C:\MQuicker\WindowsSetUp\update.ps1
  & C:\MQuicker\.venv\Scripts\python.exe -c "import bs4, colorama, requests, PyQt5, gspread"
  ```
  These commands are in `fix branch: docs/UPDATE-SCRIPT-CHECKS.md:64-86`.
- **Good looks like:** the first update shows `Missing .venv: C:\MQuicker\.venv`,
  `Make it with: py -3 -m venv C:\MQuicker\.venv`, and
  `Then run update.ps1 again.`, with exit code 1. The second update shows
  `Installing packages...`, pip output for both requirement files, and the
  `Updated...` line. The import command prints nothing and exits with code 0
  (`fix branch: docs/UPDATE-SCRIPT-CHECKS.md:76-86`).
- **If it goes wrong, copy:** the whole PowerShell text and the exit code.
  If `Rename-Item` fails, rename `.venv-test-old` back to `.venv` before
  you report.

### Step 17. Old install migration: start from the new launcher

- **Do:** Start the app with the new `WindowsSetUp\launch.ps1` and close
  it from the menu. Do not run a chapter check in this step.
- **Run:**
  ```powershell
  powershell -ExecutionPolicy Bypass -File C:\MQuicker\WindowsSetUp\launch.ps1
  ```
  This command is in `PR #48: docs/MERGE-TO-LIVE.md:42-44`. Type `9` and
  press Enter to close (`docs/WINDOWS-UPDATE-CHECK.md:143`).
- **Good looks like:** the app starts from `C:\MQuicker\.venv`, shows
  `MQuicker 3.1.0` and the 9-line menu
  (`docs/WINDOWS-UPDATE-CHECK.md:109-121`), then shows `Goodbye!`
  (`docs/WINDOWS-UPDATE-CHECK.md:145`). No old `mq` launcher error appears.
  Without an old install, mark this step Check.
- **If it goes wrong, copy:** the whole window text, the content of
  `C:\MQuicker\WindowsSetUp\launch.ps1`, and say if
  `C:\MQuicker\WindowsSetUp\mq` exists.
- Check: no repo command confirms which Python folder the app started from.
  `docs/WINDOWS-UPDATE-CHECK.md` should hold one.

### Step 18. Clear `C:\MQuicker` for the clean install

- **Do:** Close MQuicker. Move the old or zip test install out of
  `C:\MQuicker`. Leave no `C:\MQuicker` folder.
- **Run:** Click: in File Explorer, rename `C:\MQuicker` to
  `C:\MQuicker-oldtest`. Delete nothing yet.
- **Good looks like:** `C:\MQuicker` does not exist.
- **If it goes wrong, copy:** the folder path and the File Explorer message.
- Check: no repo file has commands for this folder swap.
  `docs/WINDOWS-UPDATE-CHECK.md` should hold them.

### Step 19. Clean one-step install (release step 7, first check)

- **Do:** Unzip the release zip. Open PowerShell in the new `MQuicker`
  folder and run the one-step setup. The setup downloads `main` to
  `C:\MQuicker`, makes `.venv`, installs the packages, and starts the app.
  It uses the example saved list, not your real saved files
  (`docs/RELEASE-HOW-TO.md:133-155`).
- **Run:** Click: unzip `MQuicker-v3.1.0-Windows.zip`, open PowerShell in
  the new `MQuicker` folder, then run:
  ```powershell
  powershell -ExecutionPolicy Bypass -File WindowsSetUp\setup.ps1
  ```
  The command is in `docs/RELEASE-HOW-TO.md:137-143`.
- **Good looks like:** the app starts and shows `MQuicker 3.1.0` and the
  9-line menu (`docs/WINDOWS-UPDATE-CHECK.md:109-121`). Type `9` and press
  Enter; you see `Goodbye!` (`docs/WINDOWS-UPDATE-CHECK.md:145`).
- **If it goes wrong, copy:** the whole PowerShell window, including any
  optional package warning (`PR #48: WindowsSetUp/setup.ps1:28-32`), and the
  unzipped folder path.

### Step 20. Release step 7: one chapter check

- **Do:** Run one chapter check with the new install's Python.
- **Run:**
  ```powershell
  C:\MQuicker\.venv\Scripts\python.exe checker.py all --offline
  ```
  This command is in `docs/RELEASE-HOW-TO.md:144-148`.
- **Good looks like:** at least one working source shows a chapter and a
  link. WP, MR, asura, MangaDex, and InManga work in the code
  (`docs/RELEASE-HOW-TO.md:146-148`). A `check failed` line for a dead
  source is a site error, not an update error
  (`docs/WINDOWS-UPDATE-CHECK.md:133`).
- **If it goes wrong, copy:** the whole PowerShell window. If every line
  fails, send the window text as it is.

### Step 21. Release step 7: Save Results

- **Do:** Run Save Results with the new install's Python.
- **Run:**
  ```powershell
  C:\MQuicker\.venv\Scripts\python.exe checker.py save --offline
  ```
  This command is in `docs/RELEASE-HOW-TO.md:149-152`.
- **Good looks like:** `C:\MQuicker\saved\MMDDYY.txt` is written. In a menu
  run the line is `Saved X new chapter(s) to C:\MQuicker\saved\MMDDYY.txt`
  (`docs/WINDOWS-UPDATE-CHECK.md:137`). In File Explorer, open
  `C:\MQuicker\saved` and check for a new `MMDDYY.txt` file.
- **If it goes wrong, copy:** the whole PowerShell window and the file list
  of `C:\MQuicker\saved` from File Explorer.

### Step 22. Put your real install back

- **Do:** Close all MQuicker windows. Remove or rename the test install at
  `C:\MQuicker`, then move your real install back from `C:\MQuicker-real`.
  Restore your backup only if you changed its files
  (`docs/DATA-AND-BACKUP.md:247-260`).
- **Run:** Click: in File Explorer, rename `C:\MQuicker` to
  `C:\MQuicker-test-done`; rename `C:\MQuicker-real` to `C:\MQuicker`. Keep
  the test folders until you send the report. Then check the two counts:
  ```powershell
  cd C:\MQuicker
  (Get-Content saved\list.txt).Count
  (Get-Content saved\latest.txt).Count
  ```
  The count commands are in `PR #48: docs/WINDOWS-SMOKE-TEST.md:130-131`.
- **Good looks like:** your real folder is back at `C:\MQuicker`, and its
  two counts match the counts in your step 1 backup.
- **If it goes wrong, copy:** the folder path, the File Explorer message,
  and both counts. Keep all folders as they are.
- Check: no repo file has commands for this restore.
  `docs/WINDOWS-UPDATE-CHECK.md` should hold them.

## Result table

Fill one row per step. Leave `Pass or fail` and `Line you copied` empty
until you run the step.

| Step | What you ran | Pass or fail | Line you copied |
| --- | --- | --- | --- |
| 1 | | | |
| 2 | | | |
| 3 | | | |
| 4 | | | |
| 5 | | | |
| 6 | | | |
| 7 | | | |
| 8 | | | |
| 9 | | | |
| 10 | | | |
| 11 | | | |
| 12 | | | |
| 13 | | | |
| 14 | | | |
| 15 | | | |
| 16 | | | |
| 17 | | | |
| 18 | | | |
| 19 | | | |
| 20 | | | |
| 21 | | | |
| 22 | | | |

## If it fails

- **Stop at the first failed step.** Do not run the next step. Send the
  report from that step.
- **Screenshot:** the whole PowerShell window, from the first line to the
  prompt. Include the red error lines and the line above them. Include any
  File Explorer error or warning window. Do not close the MQuicker window
  before you copy it; the window is the only record
  (`PR #48: docs/WINDOWS-SMOKE-TEST.md:92`, `PR #48: docs/WINDOWS-SMOKE-TEST.md:160-169`).
- **Attach:** the filled result table, the exact line you copied, the
  screenshot, the step number, the command or click you ran, and the state
  of `C:\MQuicker` (does `.git` exist, does `.venv` exist). If the app did
  not start, also attach `python --version` and the output of `pip list`
  (`PR #48: docs/WINDOWS-SMOKE-TEST.md:167`, `PR #48: docs/WINDOWS-SMOKE-TEST.md:173`).
- **Do not reinstall twice before reporting.** If a step fails, do not run
  `setup.ps1` or `update.ps1` again, and do not delete `C:\MQuicker` or
  `.venv` to try again. Keep the folder as it is for the report. Only the
  second runs named in the steps are allowed: the internet-off run in step
  4, the test branch in step 5, the rename back in step 16, the twice run
  in step 6, and the MangaDex second try in step 10.
