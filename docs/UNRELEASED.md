# Unreleased changes on main

> **Note:** These notes are for the next release and have not shipped yet. They describe what is on `main` since the last tag, `pre-ai` (20 Nov 2023). The last GitHub release is still `v2.0` (17 Jan 2021).

## Fixes

- **asura:** the app now finds chapters on both the old page shape (`div.eph-num`) and the new page links (`/comics/<slug>/chapter/<n>`). Covered by 3 offline tests with saved page samples.
- **MangaDex:** the app now reads the chapter rows (`a.chapter-grid`) and the chapter text (`span.chapter-link`). Covered by 2 offline tests with a saved page sample.
- **InManga:** the app now reads the chapter list in the page dropdown (`select#ChapList`); the old element is kept as a fallback. Covered by 2 offline tests with a saved page sample.
- **Update scripts:** `WindowsSetUp/update.ps1` and `MacSetUp/update.sh` now download `checker.py` from `raw.githubusercontent.com/JacobK233811/MQuicker/main/checker.py` instead of the old site. No automated test; the scripts were not run on Windows or macOS.
- **Tests:** `tests/test_chapter_shapes.py` (new) has 7 tests that read saved HTML pages in `tests/fixtures/` and do not use the network. Run them from the repo folder with `python -m unittest discover -s tests -v`.

The three source fixes were tested only with saved pages. The app was not run against the live sites for them.

## Docs

- **`docs/MAINTAINING.md` (new):** a short guide to the project, how to add a source site, how to keep the README and the site page in step, and common fixes. Linked from the README.
- **`docs/SOURCE-HEALTH.md` (new):** a check of all 11 sources on 2026-12-27, with plain fetch results, browser results, what to fix for each site, and which sources now match the code. Linked from the README source line.
- **README screenshot text:** the one image has a short plain description of what it shows.
- **README saved report name:** now says `saved/MMDDYY.txt`, with an example: `saved/122726.txt` is 27 Dec 2026.
- **README Windows steps:** now say to activate from the folder that holds `.venv` (normally `MQuicker`), and give the Command Prompt and PowerShell lines.
- **README source list:** now names the 11 real sources and the WP row says "other WordPress sites". Dead or stale domains are fixed: `mangakakalot.tv` (was `mangkakalot.com`), `zscans.com` (was `zeroscans.com`), and `mangarock.com` was removed.
- **README install steps:** the one-line install and launch steps are corrected, and the README links the maintainer guide.

## Waiting on Jacob

- **`revamp/open-issues` (next release, 3.1.0, in review):** site plug-ins, re-anchor, new installers, the dragon mascot, and 118 offline tests. Not merged; none of it is on `main`.
- **`launch/kit`:** launch notes and post drafts for MQuicker 3.1.0. The notes say not to post them until the revamp is merged into `main`.
- **`MQuicker-minimal`:** the zip that the two-step install downloads. `WindowsSetUp/setup.ps1` on `main` renames a folder name that does not match the zip (`MangaNewChapter-MQuicker-minimal` vs `MQuicker-MQuicker-minimal`). Jacob must test this on Windows and decide if this branch stays the zip source.
- **asura address in the README list and `saved/list.txt`:** they still name `asurascans.com`. `asurascanz.com` works with the old page shape. A move needs Jacob's yes.
- **WP domain list:** `mangaeffect.com` now redirects to `www.mangaread.org`, and `muheroacademia.com` is a "domain for sale" page. Removing or changing them needs Jacob's yes.
- **lh:** left alone today. The site has one 2021 post. If it comes back, the selector must change from `a.chapter` to `li.wp-manga-chapter`.
- **Dead sources (Mangelo, ReadMng, Kakalot, Zero, ManhuaScan):** no code fix. A new address or a removal needs Jacob's yes.
- **Six WP domains not opened in a browser:** pmscans.com, manhuaplus.com, isekaiscanmanga.com, muheroacademia.com, mangalogy.com, manhwaworld.com. Their plain fetch results stand; marked Check.
- **Qt on Linux:** `requirements.txt` lists pip packages only; extra system packages for PyQt5 on a clean Linux machine are not tested.
- **Source health results:** all from 2026-12-27 only. Check again before changing a domain or selector.

## Draft release note (three lines to paste)

Version: v___

- **Source fixes:** asura finds chapters on both the old and new page shapes, MangaDex reads its chapter grid, InManga reads its chapter dropdown list, and the update scripts fetch `checker.py` from the repo.
- **Docs and tests:** new `docs/MAINTAINING.md` and `docs/SOURCE-HEALTH.md`, README facts corrected (saved report name, Windows steps, source list, screenshot text, dead domains), and 7 new offline tests based on saved pages.
