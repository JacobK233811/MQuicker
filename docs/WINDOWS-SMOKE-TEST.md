# Windows smoke test: the three new finders

This test runs the real app once on a Windows PC against the live sites for the three sources that got new finders on 2026-12-27: **asura**, **MangaDex** and **InManga**. The 7 offline tests used saved pages only. This test shows if the app finds the newest chapter on the live page.

- Time: about 10 minutes.
- Code: `main` at `b257949` or later. The folder must hold `source_finder.py` next to `checker.py`.
- Do not use the two-step zip (`MQuicker-minimal`): it has no `source_finder.py` yet. `WindowsSetUp\update.ps1` downloads `checker.py` only, so it does not add `source_finder.py`.
- The app reads `saved\list.txt` and `saved\latest.txt`. You replace both files for the test and put them back at the end.
- The test uses current chapter `9999` and status `utd` for each line. With these, the app prints the full chapter link.

## 1. Get the code

Start PowerShell in your home folder and run:

```powershell
cd $HOME
git clone https://github.com/JacobK233811/MQuicker.git MQuicker-smoke
cd MQuicker-smoke
dir source_finder.py
```

**See:** a line for `source_finder.py`.

If you already have a copy of `main`, run `git pull` in it, then `dir source_finder.py`. If the file is not there, stop: the test cannot run.

## 2. Make the Python environment

In the same window:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

**See:** the prompt starts with `(.venv)`, and the last pip line starts with `Successfully installed`.

If `python` is not found, install Python 3 from python.org, open a new PowerShell window and start again at step 1. If pip shows red errors, stop and send the pip text and `python --version`.

## 3. Look at the three pages in Chrome

Open each URL in Chrome. Wait for the chapter list. Write down the highest chapter number you see. The table shows where to find it.

| Source | URL to open | Page title you should see | Where the highest chapter is | Highest chapter (write what you see) |
| --- | --- | --- | --- | --- |
| asura | https://www.asurascans.com/manga/4569947261-solo-leveling/ | Solo Leveling \| Asura Scans (the address changes to `asurascans.com/comics/solo-leveling-6e0e08db`) | First entry of the chapter list | (on 2026-12-27: Chapter 200) |
| MangaDex | https://mangadex.org/title/a2c1d849-af05-4bbc-b2a7-866ebb10331f/ | One Piece (Official Colored) - MangaDex | First row of the chapter list | (on 2026-12-27: Ch. 1004) |
| InManga | https://inmanga.com/ver/manga/One-Piece/1202/5ac0f206-5483-40b9-b581-ad5a4a04a2d7 | Manga One Piece 1,202 Online - InManga | Last entry of the "Capítulos" list at the top | (on 2026-12-27: 1,202) |

Notes:

- MangaDex can show `POWBlock: Invalid or expired challenge. Retry` on the first load. Reload the page until the title page shows.
- Do not use `https://inmanga.com/ver/manga/One-Piece` for InManga. It gives a 404 error today. The URL in the table is a chapter page of One Piece.

## 4. Make the test list

In the same PowerShell window (with `.venv` active), run:

```powershell
Copy-Item saved\list.txt saved\list.backup.txt
Copy-Item saved\latest.txt saved\latest.backup.txt
Set-Content saved\list.txt -Encoding Ascii -Value @(
  'asura test|https://www.asurascans.com/manga/4569947261-solo-leveling/|asura|',
  'MangaDex test|https://mangadex.org/title/a2c1d849-af05-4bbc-b2a7-866ebb10331f/|MangaDex|',
  'InManga test|https://inmanga.com/ver/manga/One-Piece/1202/5ac0f206-5483-40b9-b581-ad5a4a04a2d7|InManga|'
)
Set-Content saved\latest.txt -Encoding Ascii -Value @('9999 utd', '9999 utd', '9999 utd')
Get-Content saved\list.txt
```

**See:** three lines in the order asura, MangaDex, InManga. Each line has three `|` marks. Keep `-Encoding Ascii` as shown.

The source names are case-sensitive: `asura`, `MangaDex`, `InManga`.

## 5. Start the app and choose Show All

```powershell
python checker.py
```

**See:** `Welcome to MQuicker!`, the mascot picture, and the menu: `1: Show All, 2: Show New, 3: Save Results, 4: Change Current, 5: Add Manga, 6: Primer, 7: Rate, 8: Close`.

Type `1` and press Enter.

**See:** `Handling Dynamic Websites...`. A small blank window can open and close by itself, one time for each test line. Let it work. Then:

- one `Loaded [.... chars] Dynamically` line per test line (three in all),
- three result lines (see step 6),
- `Updating...` and `Done!`,
- the menu again.

Do not close the app window. The app writes no log file. This window is the only record, so keep it open until step 7.

## 6. Compare each result line with Chrome

Each test line gives one result line in yellow:

```
<name>: 9999 -> <chapter> <link>
```

| Source | Pass | Fail |
| --- | --- | --- |
| asura | `asura test: 9999 -> N https://asurascans.com/comics/solo-leveling-6e0e08db/chapter/N`, where N is the highest chapter you wrote down for asura in step 3 | No yellow line, or N is not the highest chapter in step 3 |
| MangaDex | `MangaDex test: 9999 -> N https://mangadex.org/chapter/<id>`, where N is the highest chapter you wrote down for MangaDex in step 3 | No yellow line, or N is not the highest chapter in step 3 |
| InManga | `InManga test: 9999 -> N https://inmanga.com/ver/manga/One-Piece/N/<id>`, where N is the last entry you wrote down for InManga in step 3 | No yellow line, or N is the last entry in step 3 |

For InManga, write the number without the comma: `1,202` on the page gives `1202` in the app.

A fail shows one of these instead of the yellow line:

- A red line: `Dynamic Website <page title> Unable to Load Completely Because <reason>.`
- `Dynamic Websites Unable to Load.` (the browser part did not start).
- A yellow line with a wrong number: not the highest chapter you wrote in step 3.

MangaDex only. The app loads each page one time, so a slow page or a check page can fail. Two red lines tell these apart:

- The red line names `POWBlock` (MangaDex showed its check page), or
- The red line says `MangaDex chapter list not found.` (the list had not loaded when the app read the page).

In both cases, run the test again: type `8` and Enter to close the app, then `python checker.py`, `1`, Enter. The test files are still in place. Write down the result of each try. A second try is part of the test for MangaDex.

## 7. Close the app and put the saved files back

Type `8` and press Enter. Then, in PowerShell:

```powershell
Copy-Item saved\list.backup.txt saved\list.txt -Force
Copy-Item saved\latest.backup.txt saved\latest.txt -Force
(Get-Content saved\list.txt).Count
(Get-Content saved\latest.txt).Count
Remove-Item saved\list.backup.txt, saved\latest.backup.txt
```

**See:** two numbers. They must equal the line counts before the test (14 and 14 on a fresh clone of `main`). Your own list has its own count.

## Results table to copy into a message

Copy the block below, fill it in, and send it:

```
MQuicker smoke test on Windows
Date:
Time:      (the time you ran Show All)
Windows:   (for example Windows 11)
Python:    (the output of: python --version)
Code:      (the output of: git log --oneline -1)

Source                 | Highest chapter in Chrome | Chapter the app showed | Exact error text | Pass or Fail | Time
asura                  |                           |                        |                  |              |
MangaDex               |                           |                        |                  |              |
InManga                |                           |                        |                  |              |
MangaDex, second try   | (only if you ran it again)
```

- **Chapter the app showed:** the number after `->` in the yellow line.
- **Exact error text:** the red line word for word, or `none`.
- **Pass or Fail:** use the rules in step 6.

## If it fails

Send one message with:

1. All the text of the PowerShell window, from `Welcome to MQuicker!` to the last line. Select the text with the mouse, then press Enter or click the right mouse button to copy it. A photo or screenshot of the window also works.
2. The filled results table.
3. For each failing source: the page title you saw in Chrome in step 3, and if Chrome showed `POWBlock` on the first try.
4. If the app did not start at all: the last red lines of the window, `python --version`, and the output of `pip list`.

The window text shows the page title, the reason text, and the chapter links the app found. With your table, one round is enough to tell a slow page from a check page and from a wrong finder, and to make the fix.

## If the app runs but finds no chapters

If the app starts and runs, but finds no chapters for any of the three sources, check the pinned package versions first. Run `pip list` in the same PowerShell window. It must show `beautifulsoup4 4.9.1`, `PyQt5 5.15.9` and `PyQtWebEngine 5.15.6`, as pinned in `requirements.txt`. Then check `python --version`: it must be the Python that made `.venv`. The pins are from 2020 to 2023, and a very new Python can fail to install them. Also check that `source_finder.py` is in the folder with `checker.py`. If this does not fix it, send the `pip list` text with your table.

Test **asura** first. On 2026-12-27 it loaded in one try with no check page.
