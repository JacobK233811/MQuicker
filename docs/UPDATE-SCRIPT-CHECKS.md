# Update script checks

This is for `WindowsSetUp/update.ps1` on the branch `fix/update-script-checks`.

The branch starts at `main` before pull request #48. The script is the post-merge script from pull request #48 with the five fixes below. Merge pull request #48 first, then this branch. Run these checks after both are in `main`.

This script was not run on Windows in this change. These are the checks for Jacob to do on his PC.

Run the commands in PowerShell. Use a test clone for checks that switch branch. Keep your real `saved` files out of the test.

## 1. Check the git pull result

Lines 26 to 30 check `git pull --ff-only`. Line 68 is the final success line.

On a git clone in `C:\MQuicker` on `main`, run:

```powershell
git switch main
powershell -ExecutionPolicy Bypass -File C:\MQuicker\WindowsSetUp\update.ps1
```

**Pass:** the pull runs, the packages install, and the last line is `Updated. Run WindowsSetUp\launch.ps1 to start MQuicker.` The script does not stop right after the pull.

**Fail check:** turn off the internet and run the command again. **See:** the git error, then `Git pull failed. Update stopped.` There is no final `Updated...` line. The exit code is 1. Turn the internet back on.

## 2. Check the branch stop

Line 4 sets the expected branch to `main`. Lines 9 to 24 read the current branch and stop on a wrong branch.

In a test clone, run:

```powershell
git switch -c test-branch
powershell -ExecutionPolicy Bypass -File C:\MQuicker\WindowsSetUp\update.ps1
git switch main
```

**Pass:** you see `Wrong branch: found 'test-branch'. Expected 'main'.` and `Switch to main and run update.ps1 again.` The script does not run the pull. The exit code is 1.

## 3. Check the zip path replaces `launch.ps1`

Lines 44 to 46 copy `WindowsSetUp\launch.ps1` from the archive. Run this on a zip install with no `.git` folder.

```powershell
powershell -ExecutionPolicy Bypass -File C:\MQuicker\WindowsSetUp\update.ps1
Select-String -Path C:\MQuicker\WindowsSetUp\launch.ps1 -SimpleMatch '.venv\Scripts\python.exe'
```

**Pass:** the search finds a line with `.venv\Scripts\python.exe`. The old launcher has `mq\Scripts\activate` and no match.

## 4. Check the zip path fetches `mquicker`

Lines 38 to 43 keep `checker.py`, `mquicker`, `requirements.txt`, and `requirements-optional.txt` in the copy loop. Run this on the same zip install.

```powershell
Test-Path C:\MQuicker\mquicker\cli.py
Test-Path C:\MQuicker\checker.py
Test-Path C:\MQuicker\requirements.txt
Test-Path C:\MQuicker\requirements-optional.txt
```

**Pass:** all four commands print `True`.

## 5. Check the `.venv` stop and the pip install

Lines 50 to 56 stop when `.venv` is missing. Lines 57 to 67 run `pip install` for both requirement files.

First check the missing `.venv` message. This renames the folder, then puts it back. Do not delete it.

```powershell
Rename-Item C:\MQuicker\.venv .venv-test-old
powershell -ExecutionPolicy Bypass -File C:\MQuicker\WindowsSetUp\update.ps1
Rename-Item C:\MQuicker\.venv-test-old .venv
```

**Pass:** you see `Missing .venv: C:\MQuicker\.venv`, `Make it with: py -3 -m venv C:\MQuicker\.venv`, and `Then run update.ps1 again.` The exit code is 1.

Then run the script again with `.venv` back in place. **See:** `Installing packages...`, the pip output for both files, and the final `Updated...` line.

To check the packages, run:

```powershell
& C:\MQuicker\.venv\Scripts\python.exe -c "import bs4, colorama, requests, PyQt5, gspread"
```

**Pass:** no output and exit code 0.

## Run it twice

Run the script two times in a row on a good clone or zip install. **Pass:** both runs end with `Updated. Run WindowsSetUp\launch.ps1 to start MQuicker.` The count in `saved\list.txt` stays the same.
