# Support replies (drafts)

These replies are drafts. Jacob sends them and may change the words.

Use the reply under each problem. `Check` in a reply means the repo has no
tested step for that part yet, and the reply names what to ask. The replies
use the file names, folders, and commands in the repo on 29 Dec 2026.

## 1. It will not start after the update

**Ask first:** What exact red error line appears when you start MQuicker from
an open PowerShell window?

**Reply (draft):**

> Close MQuicker. Open PowerShell and run `cd C:\MQuicker`, then
> `Test-Path .venv\Scripts\python.exe`. If it prints `False`, run
> `py -3 -m venv C:\MQuicker\.venv` (or `python -m venv .venv` if `py` is
> not found), then run
> `powershell -ExecutionPolicy Bypass -File C:\MQuicker\WindowsSetUp\update.ps1`.
> Start again with
> `powershell -ExecutionPolicy Bypass -File C:\MQuicker\WindowsSetUp\launch.ps1`.
> Do not delete `saved\list.txt` or `saved\latest.txt`. Check: old-install
> migration is not tested on Windows; send the window text and say whether
> the old `WindowsSetUp\mq` folder exists.

## 2. The window opens and closes at once

**Ask first:** What exact line appears in the PowerShell window when you run
the launch command?

**Reply (draft):**

> Run MQuicker from an open PowerShell window so the text stays on screen:
> `powershell -ExecutionPolicy Bypass -File C:\MQuicker\WindowsSetUp\launch.ps1`.
> Copy the whole window text. If it says `Missing .venv: C:\MQuicker\.venv`,
> run `py -3 -m venv C:\MQuicker\.venv`, then
> `powershell -ExecutionPolicy Bypass -File C:\MQuicker\WindowsSetUp\update.ps1`.
> Do not delete saved data. Check: startup on Windows is not tested yet; send
> the exact line and say if `C:\MQuicker\WindowsSetUp\mq` exists.

## 3. My saved list is empty after updating

**Ask first:** What does `(Get-Content saved\list.txt).Count` print in
`C:\MQuicker`, or is the file missing?

**Reply (draft):**

> Close MQuicker. Keep `C:\MQuicker\saved\list.txt`,
> `C:\MQuicker\saved\latest.txt`, and your backup. Do not run setup or
> `python checker.py primer` yet. The update replaces code files and keeps
> `saved\`. If the list is missing or empty, the new app opens the setup
> wizard. Copy `user.txt` to `C:\MQuicker\` and `saved\list.txt` and
> `saved\latest.txt` to `C:\MQuicker\saved\` from backup, then start with
> `launch.ps1`. Check: old-install update is not tested on Windows; send the
> count and say if `MQUICKER_HOME` is set.

## 4. A source shows nothing or gives an error

**Ask first:** Paste the exact `! Name: check failed (...)` line, or say that
no line appears for that source.

**Reply (draft):**

> Open the same series link in Chrome. If it fails there too, the site is
> down, not your install. On 2026-12-27, Mangelo, ReadMng, Kakalot,
> ManhuaScan, and Zero did not work. JavaScript sources WP, MR, asura,
> asurascans, Zero, and InManga need optional packages: from `C:\MQuicker`, run
> `.\\.venv\\Scripts\\python.exe -m pip install -r requirements-optional.txt`.
> If Chrome loads the page and MQuicker fails, send the exact
> `! Name: check failed (...)` line. Do not edit code; run
> `.\\.venv\\Scripts\\python.exe checker.py reanchor` to move that manga.
> Check: send the failing line and what Chrome shows.

## 5. The asura site changed and my list stopped working

**Ask first:** What is the whole asura line in `saved\list.txt` (name, URL,
and source code)?

**Reply (draft):**

> Keep your files and do not edit the domain. The update has two Asura codes:
> `asura` for `asurascanz.com` and `asurascans` for `asurascans.com`. Jacob
> has not chosen one address yet. Send your Asura line from `saved\list.txt`
> (URL and code) and the exact output. To read now, run
> `.\\.venv\\Scripts\\python.exe checker.py reanchor` from `C:\MQuicker` to
> move that manga to another working source; progress stays. Check: live
> Asura checks on Windows are not done; send the URL, code, and what Chrome
> shows.

## 6. Pictures do not show, only text

**Ask first:** Where do you see only text: the MQuicker PowerShell window or a
chapter page in Chrome?

**Reply (draft):**

> MQuicker is a command-line text tool. It shows your list, chapter numbers,
> and links. It does not show manga pages or pictures. To read, open the
> chapter link in Chrome. A `utd` manga with a new chapter opens in your
> browser; `--no-browser` stops that. If Chrome loads text but pictures are
> missing, the site or browser is the cause, not MQuicker. Send the page
> address and a screenshot.

## 7. The update script fails part way through

**Ask first:** What is the exact stop message or red error line from the
update script?

**Reply (draft):**

> Copy the whole PowerShell window before closing it. Do not force the pull,
> reset the folder, or reinstall twice. If it says
> `Missing .venv: C:\MQuicker\.venv`, run
> `py -3 -m venv C:\MQuicker\.venv`, then run
> `powershell -ExecutionPolicy Bypass -File C:\MQuicker\WindowsSetUp\update.ps1`
> again. If it says `Git pull failed. Update stopped.`, or a
> `Package install failed` line, stop and send the text. Check: the update
> script checks on Windows are not done; send the exact stop line and the last
> ten lines.

## 8. Windows says the script is blocked, or PowerShell refuses to run it

**Ask first:** Paste the exact Windows or PowerShell message, including the
file name it names.

**Reply (draft):**

> Keep your files and do not change security settings. Use the documented
> PowerShell command. From the downloaded folder, run
> `powershell -ExecutionPolicy Bypass -File WindowsSetUp\setup.ps1` for a new
> install. For an existing `C:\MQuicker`, run
> `powershell -ExecutionPolicy Bypass -File C:\MQuicker\WindowsSetUp\update.ps1`
> or
> `powershell -ExecutionPolicy Bypass -File C:\MQuicker\WindowsSetUp\launch.ps1`.
> If Windows still blocks it, send a screenshot of the exact message and the
> file name. Check: the repo has no steps to unblock a file or allow a
> script; Jacob needs the exact message first.

## 9. My antivirus flagged the download

**Ask first:** Paste the full antivirus message, including the file name.

**Reply (draft):**

> Keep the zip and do not turn off antivirus. Get the zip from the GitHub
> release; the repo builds it with `git archive` and checks its files with
> `scripts/check-release-files.py`, but it records no antivirus scan or code
> signing. Check: no repo steps cover an antivirus flag. Send a screenshot of
> the antivirus window with the exact file name and message. Jacob will check
> it before you run the zip. Do not reinstall twice.

## 10. How do I go back to the old version

**Ask first:** Does `C:\MQuicker\.git` exist (a git clone) or not (a zip
install)?

**Reply (draft):**

> Before you change anything, keep `C:\MQuicker\user.txt`,
> `C:\MQuicker\saved\list.txt`, and `C:\MQuicker\saved\latest.txt`, and copy
> them to a backup folder. Do not delete `saved\` or reset the Windows clone.
> Check: the old code has no zip, and there is no tested way back for a zip
> install; Jacob must confirm the rollback for your install type. Tell me if
> `C:\MQuicker\.git` exists (a git clone) or not (a zip install).

## When to stop and ask for the log

MQuicker writes no log file. The only local log is the text in the PowerShell
window where you started the app or a script. Ask for the whole window text or
a screenshot before the user closes it. If the window closes at once, ask for
the text from the launch command run in an open PowerShell window.

`saved\MMDDYY.txt` is a saved check report at `C:\MQuicker\saved\MMDDYY.txt`,
not a log. The optional usage log is in Google Sheets, not on the PC, and does
not hold error text. Never ask for `access\credentials.json`. Ask for only the
failing line from `saved\list.txt`, not the whole file in a public message.

Stop and ask for the window text when:

- the update script stops or fails, before any retry or reinstall;
- the app does not start, or the window opens and closes at once;
- every source line fails, or the same source error repeats;
- saved files look empty or wrong, before running setup or `primer`, or before
  a restore;
- Windows, PowerShell, or antivirus shows a block or warning.
