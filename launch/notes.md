# MQuicker 3.1.0 launch kit

These are drafts for Jacob. Post them from your own account.

Many manga and self-hosting communities have strict rules about
self-promotion. Check each community's rules first. Do not post the same text
in many places on the same day. Answer questions as yourself, not as a brand.

This file lives on the `launch/kit` branch. The 3.1.0 revamp is on
`revamp/open-issues` and is not merged into `main` yet. Do not post this
launch text until the revamp is merged and the release is on `main`.

![MQuicker 3.1.0 demo: the ASCII dragon animates above the new menu, then Show All checks four manga and returns to the menu](docs/demo.gif)

The GIF above is a 10-second recording of the real 3.1.0 revamp app in a
terminal: the dragon idle loop, the new menu, one live MangaDex check with
Show All, and back to the menu. It loops.

---

## Release notes — MQuicker 3.1.0 (revamp)

### What MQuicker is

MQuicker is a small Python command-line tool that keeps one reading list for
manga and webcomics. It checks each site, shows the latest chapter, and tells
you what is new. No account, no ads, no browser tabs. Your list is plain text
on your own computer.

### What changed

- **One list, one lookup per manga.** Each manga is anchored to the site you
  pick when you add it. A check makes one lookup per manga on that site only.
- **Site plug-ins.** Each site is one file in `mquicker/sites/`. There are 11
  plug-ins: Mangelo, ReadMng, Kakalot, WP, MR, lh, asura, Zero, ManhuaScan,
  MangaDex, and InManga.
- **Source credit.** New chapter lines show the scanlation group name and a
  link to the original chapter page.
- **Manual re-anchor.** If a site breaks or stops updating, move a manga to
  another site and keep your chapter number and status. Run
  `python checker.py reanchor`, or accept the offer when a check fails.
- **Automatic status.** MQuicker works out `yts`, `wip`, and `utd` from your
  chapter number. You no longer type status codes.
- **New menu and commands.** View Saved, Delete Manga, a first-run setup
  wizard, and direct commands: `all`, `new`, `save`, `saved`, `current`,
  `add`, `reanchor`, `delete`, `rate`, `primer`. Options: `--help`,
  `--version`, `--offline`, `--no-browser`.
- **Saves and reading time.** Save Results writes `saved/MMDDYY.txt`. Reading
  time between a check and your progress update goes to
  `saved/reading_time.csv`.
- **New installers.** Windows, macOS, and Linux each have a one-step installer
  that uses Python's built-in `venv`. Miniconda is gone. macOS gets a
  double-click `MQuicker.command` launcher on the Desktop. Update scripts
  replace code only and leave `saved/` alone.
- **New look.** New banner, colors, and clearer error messages. A failed
  check does not change your saved chapter.
- **Plain-text data.** `saved/list.txt` now has four fields:
  `Name|Link|Source|SiteTitle|`. Old three-field lines still load.
- **Optional usage logging.** Google Sheets logging is optional and never
  blocks the program. Turn it off with `--offline` or `MQUICKER_OFFLINE=1`.
- **Tests and site fixes.** 112 offline tests cover the data model, storage,
  plug-ins, prompts, reporting, and command line. Asura now uses
  `asurascanz.com`, WordPress search uses current markup, and MangaDex uses
  its public API.

The license is unchanged: GNU GPL v3.0.

### Install (after the merge)

MQuicker needs Python 3.9 or newer. Install Python first; the installers do
not install Python for you.

Windows (PowerShell, in the MQuicker folder):

```powershell
powershell -ExecutionPolicy Bypass -File WindowsSetUp\setup.ps1
```

macOS (Terminal):

```bash
git clone https://github.com/JacobK233811/MQuicker.git && cd MQuicker && bash MacSetUp/setup.sh
```

Linux (Terminal):

```bash
git clone https://github.com/JacobK233811/MQuicker.git && cd MQuicker && bash LinuxSetUp/setup.sh
```

Manual install (any OS):

```bash
git clone https://github.com/JacobK233811/MQuicker.git
cd MQuicker
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pip install -r requirements-optional.txt   # needed for JavaScript sites
python checker.py
```

Site and full guide: https://jacobk233811.github.io/MQuicker/

### Still rough

- **Terminal only.** There is no GUI (#14).
- **Manual re-anchor only.** Automatic site switching (#20) is not built.
- **No list import or export.** MyAnimeList import/export (#21) is not built.
- **No click-to-install GUI (#33) and no C++ remake (#35).**
- **JavaScript sites need extra packages.** WP, MR, asura, Zero, and InManga
  load pages with PyQt5 from `requirements-optional.txt`. Without those
  packages, those entries fail and the other sites still work.
- **Sites change.** A source can break when a site changes its layout. Fix the
  plug-in or re-anchor the manga. Sites may also block or rate-limit requests.
- **Not on PyPI.** Install from the repo.
- **Usage logging is on by default.** It is optional and best-effort. Use
  `--offline` or `MQUICKER_OFFLINE=1` to turn it off.
- **Issue #30 is open.** The Product Hunt and Discord banners are not on the
  site yet.

---

## Launch post — Reddit (r/manga and r/selfhosted style)

**Title:** MQuicker 3.1.0 — a terminal reading list that checks manga sites
for new chapters (GPL-3.0, plain-text data)

**Body:**

I built MQuicker to stop clicking through the same set of manga sites to see
if a new chapter was out. It is a small Python command-line tool. You keep one
reading list, pick the site for each manga, and run one command. It prints the
latest chapter, marks what is new, and shows the scanlation group and a link
to the chapter page.

3.1.0 is a full revamp of the app:

- Each site is a plug-in file under `mquicker/sites/`. There are 11 sources,
  including MangaDex through its public API.
- Each manga is tied to one site, so a check is one lookup per manga instead
  of scanning every site.
- New chapter lines credit the scanlation group and link to the original
  chapter page.
- If a site breaks, you can re-anchor that manga to another site and keep
  your chapter number and status. There is no automatic switching.
- Status is worked out from your chapter number. No more typing status codes.
- New menu and commands, a first-run setup wizard, saved reports, reading
  time, and delete.
- One-step installers for Windows, macOS, and Linux use Python's built-in
  `venv`. Miniconda is gone.
- Your list is plain text in `saved/`. No account. Usage logging to Google
  Sheets is optional and can be turned off with `--offline`.

Install after the merge (needs Python 3.9+):

- Windows (PowerShell, in the MQuicker folder):
  `powershell -ExecutionPolicy Bypass -File WindowsSetUp\setup.ps1`
- macOS: `git clone https://github.com/JacobK233811/MQuicker.git && cd MQuicker && bash MacSetUp/setup.sh`
- Linux: `git clone https://github.com/JacobK233811/MQuicker.git && cd MQuicker && bash LinuxSetUp/setup.sh`

Or manual: clone the repo, make a venv, `pip install -r requirements.txt`,
then `python checker.py`. Steps are on the site:
https://jacobk233811.github.io/MQuicker/

What is still rough:

- Terminal only. No GUI yet.
- Some sources (WP, MR, asura, Zero, InManga) need the optional PyQt5
  packages. Without them those entries fail.
- Sites change their layout, so a plug-in can break. Re-anchor the manga or
  wait for a plug-in fix.
- No automatic site switching and no MyAnimeList import/export yet.
- Not on PyPI.

Code, issues, and license: https://github.com/JacobK233811/MQuicker
License: GPL-3.0. It is free software.

I would like feedback from people who read a lot of series: which sites are
missing, what breaks, and what the install feels like on your OS.

---

## Short version — Discord or X

Discord:

> MQuicker 3.1.0 is out: a terminal reading list that checks 11 manga sites
> for new chapters. One lookup per manga, scanlation group credit, manual
> re-anchor, saved reports, and plain-text data on your own machine. No
> account, GPL-3.0. One-step installers for Windows, macOS, and Linux.
> Needs Python 3.9+. Still rough: terminal only, JS sites need PyQt5, sites
> can break. Install and notes: https://jacobk233811.github.io/MQuicker/

X (under 280 characters):

> MQuicker 3.1.0: a terminal reading list that checks 11 manga sites for new
> chapters. One lookup per manga, group credit, manual re-anchor, plain-text
> data, GPL-3.0. One-step installers for Windows, macOS, Linux.
> https://jacobk233811.github.io/MQuicker/
