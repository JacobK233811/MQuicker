# Windows update check

Run this check after pull request #48 is merged into `main`. The merge puts the new app in `mquicker/` and the new `WindowsSetUp/update.ps1` on `main`. Do not run it before the merge.

Time: about 10 minutes.

## 1. Pull the latest `main`

The branch is `main`. Open PowerShell and run these commands in `C:\MQuicker`:

```powershell
cd C:\MQuicker
git switch main
git pull --ff-only
git branch --show-current
```

**See:** `main` on the last line. The pull shows `Already up to date.` or a list of new files.

If `git switch main` says `not a git repository`, this copy came from a zip file. Download the new update script first:

```powershell
Invoke-WebRequest -Uri https://raw.githubusercontent.com/JacobK233811/MQuicker/main/WindowsSetUp/update.ps1 -OutFile C:\MQuicker\WindowsSetUp\update.ps1
Select-String -Path C:\MQuicker\WindowsSetUp\update.ps1 -Pattern ArchiveUrl
```

**See:** a line with `$ArchiveUrl =` and `main.zip`. The old script has no `ArchiveUrl` line. The new script downloads `main` for you in section 2.

If `git pull --ff-only` shows `fatal:` or `error:`, stop. Copy the text and send it. Do not force the pull.

## 2. Run `update.ps1`

Close MQuicker first. In PowerShell run:

```powershell
powershell -ExecutionPolicy Bypass -File C:\MQuicker\WindowsSetUp\update.ps1
```

The script has two paths. It uses the git path if `C:\MQuicker\.git` exists. It uses the zip path if `.git` is absent.

1. **Start.** The script runs `Set-Location C:\MQuicker`. Normal: no text. Failure: red `Set-Location : Cannot find path 'C:\MQuicker' because it does not exist.` Stop.
2. **Git check.** The script checks for `.git`. Normal: no text. Failure: none here. The next line shows the path.
3. **Git path, start.** If `.git` exists, you see `Updating with git...`. Normal: this line. Failure: `git : The term 'git' is not recognized` when Git is not installed. Stop.
4. **Git path, pull.** The script runs `git pull --ff-only`. Normal: `Already up to date.` or `Fast-forward` and a list of files. Failure: `fatal: Not possible to fast-forward, aborting.` or `error: Your local changes to the following files would be overwritten by merge`. Stop and copy the text.
5. **Git path, end.** The script runs `exit 0`. Normal: the prompt returns. There is no `Updated. Run...` line on this path. Failure: the prompt also returns after a failed pull. Read the git lines in step 4.
6. **Zip path, start.** If `.git` is absent, you see `Downloading the latest code...`. Normal: this line. Failure: red `Invoke-WebRequest : Unable to connect to the remote server` or `The remote name could not be resolved`. Stop.
7. **Zip path, download and unpack.** Normal: no text for a short pause. Failure: a red `Invoke-WebRequest` or `Expand-Archive` error. Stop.
8. **Zip path, copy.** The script replaces `checker.py`, `mquicker`, `requirements.txt`, and `requirements-optional.txt`. It does not touch `saved`. Normal: no text. Failure: a red `Copy-Item` or `Remove-Item` error. Stop.
9. **Zip path, end.** You see `Updated. Run WindowsSetUp\launch.ps1 to start MQuicker.` Normal: this line, then the prompt. Failure: no such line. Stop.

Do not trust the exit code on the git path. A failed `git pull --ff-only` can still end with exit code 0. Read the lines on screen.

On the zip path, the script does not replace `WindowsSetUp\launch.ps1`. On an old zip install, that launcher can still point to `WindowsSetUp\mq`. Start the app with the `.venv` command in section 3.

## 3. Smoke test

A smoke test is a short check that the app starts and does its main jobs. The app is a text menu. Type the number and press Enter.

First check the Python folder. `.venv` is the folder that holds MQuicker's Python and packages. Run from `C:\MQuicker`:

```powershell
cd C:\MQuicker
Test-Path .venv\Scripts\python.exe
```

**See:** `True`.

If you see `False`, make the folder:

```powershell
py -3 -m venv .venv
```

If `py` is not found, use `python -m venv .venv` instead.

Then install the packages from the new requirement files:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip install -r requirements-optional.txt
```

**See:** the last pip command ends with `Successfully installed` or `Requirement already satisfied`.

Now do these steps:

1. **Check the version.**

   ```powershell
   .\.venv\Scripts\python.exe checker.py --version
   ```

   **Pass:** `MQuicker 3.1.0`.

2. **Check the help.**

   ```powershell
   .\.venv\Scripts\python.exe checker.py --help
   ```

   **Pass:** the help lists `all`, `new`, `save`, `saved`, `current`, `add`, `reanchor`, `delete`, `rate`, and `primer`. It also lists `--offline`, `--no-browser`, and `--version`.

3. **Open the menu.**

   ```powershell
   .\.venv\Scripts\python.exe checker.py --offline --no-browser
   ```

   **Pass:** after a short dragon animation, you see `MQuicker 3.1.0`, `Tracking N manga. Tip: run 'python checker.py --help' for commands.`, and this menu:

   ```text
   1 Show All
   2 Show New
   3 Save Results
   4 View Saved
   5 Change Current
   6 Add Manga
   7 Delete Manga
   8 Rate Manga
   9 Close
   ```

   The last line is `Choose an option: `. If the setup wizard starts, `saved/list.txt` is empty or missing. Stop and check that file.

4. **Show All.** Type `1` and press Enter. Wait for the check. If the app asks `Re-anchor <name> to another site? [y/N]`, press Enter for no.

   **Pass:** the app prints `Checking N manga...`, then one line for each manga:

   - `OK   <name>: <old> -> <new>`, or
   - `NEW  <name>: <old> -> <new> [<group>]  <link>`, or
   - `!  <name>: check failed (<reason>)`.

   Then you see `X new, Y up to date, Z failed.` and the menu again. Pass when at least one line is `OK` or `NEW`, and the count line matches the lines above it. A `check failed` line is a site error. It is not an update error. If every line fails, copy the window text and send it.

5. **Save Results.** Type `3` and press Enter. If the app asks the re-anchor question, press Enter for no.

   **Pass:** you see `Saved X new chapter(s) to C:\MQuicker\saved\MMDDYY.txt`, then the menu again.

6. **View Saved.** Type `4` and press Enter. You see `Saved results:` and a numbered list. Type `1` and press Enter.

   **Pass:** the app prints the file name and the file text, then the menu again.

7. **Close.** Type `9` and press Enter.

   **Pass:** you see `Goodbye!`, then the PowerShell prompt returns.

You do not need to test `Show New`, `Change Current`, `Add Manga`, `Delete Manga`, or `Rate Manga` for this check. Those tests take more time or change your list.

## 4. If this goes wrong

| What you see | One action |
| --- | --- |
| `git pull --ff-only` shows `fatal: Not possible to fast-forward, aborting.` or `error: Your local changes to the following files would be overwritten by merge` | Stop. Copy the whole PowerShell text and send it. Do not force the pull. |
| PowerShell says it cannot find `.venv\Scripts\python.exe`, or the term is not recognized | Run the `.venv` commands in section 3. Start the smoke test again. |
| `Invoke-WebRequest : Unable to connect to the remote server` or `The remote name could not be resolved` | Check the internet link. Run `update.ps1` again. |

## 5. What not to do

- Do not delete the config files. Keep `C:\MQuicker\access\`, `C:\MQuicker\user.txt`, `C:\MQuicker\saved\list.txt`, and `C:\MQuicker\saved\latest.txt`. `update.ps1` keeps them in place.
- Do not run `checker.py` or the scripts from the wrong folder. Run `cd C:\MQuicker` first. Use the full path `C:\MQuicker\WindowsSetUp\update.ps1`.
- Do not force a pull or reset the clone. Do not run `git pull --force`, `git reset --hard`, or `git clean`.
- Do not run `update.ps1` while MQuicker is open.
