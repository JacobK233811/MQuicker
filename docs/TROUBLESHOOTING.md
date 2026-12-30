# Troubleshooting

This page lists common problems and what to do. It is a guide only.

It uses the code and notes in this repo on `main` on 2026-12-29.

## How to read this page

- A path with no prefix is on `main` (commit `695fdea`).
- `fix branch:` is the branch `fix/update-script-checks` (commit `f159adc`).
- CHECK marks a fact that comes from the code or the notes, not from a test on Windows. This VM is Linux. The full list is at the end.

## 1. A site returns 403 or 503

**Symptom:** A check line shows `0` or `-1` for the chapter. The console can print `The following comic did not load.` (`checker.py:350`). A browser tab for the same link shows 403, 503, or 522.

**Likely cause:** The site blocked the app, or the site server is down. Main sends no browser headers or cookies for most sources (`checker.py:286-287`). Only ReadMng sets its own `User-Agent` (`checker.py:288-291`). The default requests user agent is not a browser user agent. Main does not check the HTTP status code; it parses the returned page (`checker.py:294`, `316-351`). A 403 can be Cloudflare bot protection, not a dead site (`docs/SOURCE-HEALTH.md:7`). A 503 or 522 points to the site server. The notes show 522 on Mangelo and Zero (`docs/SOURCE-HEALTH.md:18`, `33`).

**Fix or check:** Open the same link in a normal browser (`docs/MAINTAINING.md:126`). If it loads there, the site is alive and the app was blocked (CHECK 1). Re-test later. Do not change a domain or a selector from one 403 (`docs/MAINTAINING.md:127`). If it also fails in the browser, the site is down, not a MQuicker bug. See `docs/SOURCE-HEALTH.md` for the 2026-12-27 results. Any code change needs Jacob's yes.

## 2. A chapter link no longer matches

**Symptom:** A check line shows `-1` or `0`, or a wrong chapter number. The console prints `The following comic did not load.` (`checker.py:350`) or `Dynamic Website ... Unable to Load Completely Because ...` (`checker.py:496`).

**Likely cause:** The page no longer has the tag and class in `source_elements` (`checker.py:40-43`) or `source_methods` (`checker.py:48-53`). The link or URL pattern can also change. The 2026-12-27 notes show asura using `/comics/<slug>/chapter/<n>`, MangaDex using `a.chapter-grid`, InManga using `select#ChapList`, and lh with no `a.chapter` (`docs/SOURCE-HEALTH.md:30-36`, `40-42`).

**Fix or check:** Open the series link in a browser and check the page again. On `main`, asura falls back to `source_finder.asura_chapter_links` (`checker.py:295-298`). The Qt step has MangaDex and InManga branches (`checker.py:457-472`; `source_finder.py:36-97`). Do not edit a selector; a change needs Jacob's yes (`docs/MAINTAINING.md:127`). Report it with the time, site, link, and console line (CHECK 2).

## 3. A request times out or the app seems frozen

**Symptom:** The app stops printing after a check line. It can sit on `Handling Dynamic Websites...` (`checker.py:390`). The menu does not come back.

**Likely cause:** The code sets no timeout on its web requests (`checker.py:287`, `291`, `360`) and no timer on the Qt page load (`checker.py:438`). A slow or dead site can hold the app open. The start usage-log step also contacts Google Sheets (`checker.py:554-575`). The menu catches only `requests.exceptions.ConnectionError` (`checker.py:650`), so a hung request keeps waiting for the site.

**Fix or check:** Note the site and link, then wait a short time. If the app does not return, close the terminal window. The `8: Close` option works only when the menu is back (`checker.py:640-642`). Check the site in a browser. zscans.com did not answer in 45 s in a browser check (`docs/SOURCE-HEALTH.md:32`). Re-test later or from another network. Start the app again after a full stop. A check writes `saved/latest.txt` at the end (`checker.py:509`), so a stopped check is not saved (CHECK 3).

## 4. The update script fails on Windows

**Symptom:** `update.ps1` stops, or the app still has old code or does not start. The old script replaces only `checker.py` and `source_finder.py`.

**Likely cause:** Today on `main`, `WindowsSetUp/update.ps1` is the old 12-line file (`WindowsSetUp/update.ps1:1-12`). It downloads only `checker.py` and `source_finder.py`. It has no folder, branch, `.venv`, or package checks. The fixed script is on `fix branch: WindowsSetUp/update.ps1:1-68`. It expects the folder `C:\MQuicker`, the branch `main`, the `mquicker` folder, and `requirements-optional.txt` (`fix branch: WindowsSetUp/update.ps1:3-5`, `38-43`). That layout comes with PR #48. The fix branch goes in after PR #48 (`fix branch: docs/UPDATE-SCRIPT-CHECKS.md:5`).

**Fix or check:** Today on `main`, run `git pull`, or replace both `checker.py` and `source_finder.py` from `main` (`README.md:11`). After PR #48 and the fix are in `main`: close MQuicker, then run `powershell -ExecutionPolicy Bypass -File C:\MQuicker\WindowsSetUp\update.ps1` from `C:\MQuicker` (`docs/WINDOWS-UPDATE-CHECK.md:36`). If the script on disk is old, download it from the raw `main` URL and check for the `ArchiveUrl` line (`docs/WINDOWS-UPDATE-CHECK.md:23-27`). If you see `Missing .venv: C:\MQuicker\.venv`, run `py -3 -m venv C:\MQuicker\.venv`, then run `update.ps1` again (`fix branch: WindowsSetUp/update.ps1:50-56`). On a wrong branch or a failed pull, read the lines on screen; do not force the pull (`docs/WINDOWS-UPDATE-CHECK.md:51`; CHECK 4).

## 5. Saved list or latest chapter file looks wrong

**Symptom:** A manga is missing or extra. A chapter or status is wrong. The app stops at start with a file error on `saved/list.txt` or `saved/latest.txt` (`checker.py:20`, `59`).

**Likely cause:** `saved/list.txt` has one line per manga: `Name|Link|Source|` (`checker.py:132`). `saved/latest.txt` has one line for each list line, in the same order: `chapter status`, where status is `yts`, `wip`, or `utd` (`checker.py:619-629`; `README.md:46-48`). A blank line, a missing line, or a changed order breaks the pairing. A check can rewrite `latest.txt` (`checker.py:509-535`). A wrong start folder reads another `saved` folder (`docs/DATA-AND-BACKUP.md`, CHECK 1).

**Fix or check:** Close the app and keep a copy of both files. Restore the bad file from backup (`docs/DATA-AND-BACKUP.md`, section 3). If there is no backup, reset one file. For `saved/latest.txt`, write one `0 yts` line for each line in `saved/list.txt`, in the same order (`checker.py:626`). This marks every manga as not started. For `saved/list.txt`, restore from backup; do not rebuild it from a `saved/MMDDYY.txt` report. Use the files in `C:\MQuicker\saved` when you start from `C:\MQuicker` (CHECK 5).

## 6. Output folder has odd file names

**Symptom:** A file in `saved` has a name like `122726.txt`. A report can also have a `Dynamics` block at the end.

**Likely cause:** Save Results (`s()`) writes `saved/MMDDYY.txt` with month, day, and two-digit year from the PC clock (`checker.py:246-248`; `README.md:35`). For 27 Dec 2026 the name is `122726.txt`. When the list has dynamic sites, the end of a report gets a `Dynamics` block (`checker.py:407-411`). A second Save Results on the same day opens the same name with `wt` and replaces the file (`checker.py:248`).

**Fix or check:** This name is normal. Do not rename `saved/list.txt` or `saved/latest.txt`. Open the report in a text editor. To keep a report, copy it before the next Save Results. The file goes to `saved\` in the folder where you start the app (CHECK 6).

## Before you report a bug

- Write the date and time, including your time zone.
- Write the source code (for example `WP`, `asura`, or `MangaDex`) and the site URL.
- Copy the manga line from `saved/list.txt`: name, link, and source.
- Copy the exact console line and the lines around it. On `main` these can be `The following comic did not load.` (`checker.py:350`), `Dynamic Website ... Unable to Load Completely Because ...` (`checker.py:496`), or `Connection to Internet Failed... 8: Close` (`checker.py:651`).
- Say what you ran: Show All, Show New, Save Results, or another menu number (`checker.py:636-640`). Say the folder you started from.
- Open the link in a normal browser. Write what you see: loads, 403, 503, 522, a redirect, a "for sale" page, or no answer. Write if the chapter list is there.
- For update problems, copy the whole PowerShell text.
- A dead site is not a bug in MQuicker. On 2026-12-27, Mangelo, ReadMng, Kakalot, ManhuaScan, and Zero look dead or moved (`README.md:19`; `docs/SOURCE-HEALTH.md`). A 403 alone does not prove a site is dead (`docs/MAINTAINING.md:127`). Check the site again in a browser before you report it.
- Send the report in the Discord server linked in the README (`README.md:21`).

## CHECK lines

1. **CHECK 1:** The 403/503 section comes from `checker.py` and the 2026-12-27 notes. I did not run the app's Qt window against a blocked or failed site.
2. **CHECK 2:** The chapter link results come from saved HTML pages (`docs/SOURCE-HEALTH.md`). I did not run the app against the live sites for this page.
3. **CHECK 3:** I did not run or time a hung check on Windows. The "no timeout" result comes from `checker.py:287`, `291`, `360`, and `438`.
4. **CHECK 4:** I did not run the old or fixed `update.ps1` on Windows. The fixed script is on `fix/update-script-checks`, not on `main`.
5. **CHECK 5:** I did not edit or reset `saved\list.txt` or `saved\latest.txt` on Windows.
6. **CHECK 6:** The report name and the same-day replace come from `checker.py:246-248`. I did not run Save Results on Windows.
