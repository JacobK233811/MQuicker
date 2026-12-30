# MQuicker usage guide

## First run

When `saved/list.txt` is missing or empty, MQuicker starts the setup wizard.

1. It asks for your name. A name is required.
2. It walks through the starter list and asks `Keep <manga>?`. Press Enter
   to keep the manga, or type `n` to skip it.
3. For each manga you keep, it asks which chapter you are on. Press Enter
   for chapter 0 (a new manga you have not started).
4. It asks whether you are up to date. Type `y` to mark the manga as `utd`.

The wizard saves `user.txt`, `saved/list.txt`, and `saved/latest.txt`.
Run `python checker.py primer` at any time to run it again on your current
list.

## Anchor sites

Each manga is anchored to one site. The anchor site is the only site
MQuicker checks for that manga.

- Choose the site when you add the manga.
- MQuicker searches that site for the title you type. Pick the match from
  the list, or paste the series page link if there is no match.
- MQuicker stores the anchor site code, the site's own title, and the
  series page URL. The site's own title is used if you re-anchor later.
- Title matching happens only at add time or re-anchor time. A check does
  not compare titles across sites.

## Adding a manga

**Add Manga** asks in this order:

1. `Name`: your name for the manga.
2. `Source`: pick a site from the numbered list by number or code.
3. MQuicker shows matches from that site. Type a match number, paste a
   link, or press Enter to cancel. If there are no matches, paste the
   series page link.
4. `Which chapter ... are you on?` and the up-to-date question.

## Re-anchoring a manga

If an anchor site breaks, moves, or stops updating, move the manga to
another site. Re-anchoring keeps your chapter number and status.

Two ways to re-anchor:

- **When a check fails**: MQuicker shows `! Name: check failed (...)` and
  asks `Re-anchor <name> to another site?`. Answer `y`, pick a site, then
  pick a match or paste a link.
- **Any time**: run `python checker.py reanchor`. MQuicker asks about each
  manga on your list. Press Enter or `n` to skip a manga.

MQuicker does not switch sites automatically. It checks the anchor site
only.

## Menu options

| Number | Option | Details |
| --- | --- | --- |
| 1 | Show All | Checks every manga on its anchor site. New chapters show `NEW`, up-to-date entries show `OK`. |
| 2 | Show New | Checks every manga but only prints entries with a new chapter. |
| 3 | Save Results | Checks every manga and writes the report to `saved/MMDDYY.txt`. |
| 4 | View Saved | Lists saved `MMDDYY.txt` files (newest first) and shows the one you pick. |
| 5 | Change Current | Asks for your new chapter on each manga that is not `utd`. Also logs reading time. |
| 6 | Add Manga | Asks name, site, search match (or link), then chapter. |
| 7 | Delete Manga | Walks through your list. Keeping is the default. Each delete needs two confirmations. |
| 8 | Rate Manga | Rates plot, action, art, and other traits. Used for a future recommendation feature. |
| 9 | Close | Exits MQuicker. `q` also closes. |

## Show All and Show New

- MQuicker checks one manga at a time. A result line prints as soon as
  that manga's check finishes. While a page loads, a progress line shows
  `Checking 3/12: Name...`.
- A **NEW** line shows `Name: old -> new`, the scanlation group name in
  square brackets, and a link to the original chapter page.
- A **utd** manga with a new chapter opens the chapter link in your
  browser. Turn this off with `--no-browser` or run a command directly if
  you do not want tabs.
- A **wip** manga with a new chapter shows the chapter link. It does not
  open a browser.
- A failed check shows `! Name: check failed (...)` and does not change
  your saved chapter. MQuicker offers to re-anchor the manga.
- After the check, every `utd` manga moves to its latest chapter.

## Source credit

Each chapter result comes from the anchor site's chapter list. MQuicker
shows the scanlation group name next to the chapter number when the site
lists one, or the site's credit name when it does not.

Example:

```text
  NEW  Solo Leveling: 150 -> 151 [Asura Scans]  https://asurascans.com/comics/.../chapter-151
```

The link opens the original chapter page on the anchor site.

## Reading time

- Starting **Show All** or **Show New** records a start time.
- Finishing **Change Current** logs the elapsed seconds to
  `saved/reading_time.csv` and prints the duration.
- Each line in the CSV is `YYYY-MM-DD,seconds`.

## Status codes

| Code | Meaning |
| --- | --- |
| `yts` | yet to start (chapter 0) |
| `wip` | work in progress |
| `utd` | up to date with the latest release |

MQuicker infers the code from the chapter you enter. You never have to
type a status code. If the chapter is in the middle, MQuicker asks one
yes/no question: "Are you up to date with the latest release?"

## Data files

### `saved/list.txt`

One manga per line, with a trailing pipe:

```text
Solo Leveling (1)|https://www.asurascans.com/comics/4569947261-solo-leveling/|asura|Solo Leveling|
```

Fields: your name, series page URL, anchor site code, and the site's own
title. The title field is new in 3.1.0. Old three-field lines still load;
the site title is empty until you re-anchor that manga.

### `saved/latest.txt`

One progress line per manga, in the same order as `list.txt`:

```text
150 wip
67 utd
```

### `saved/MMDDYY.txt`

Written by Save Results. The format is kept close to older versions:

```text
NEW Solo Leveling: 150 -> 151 [Asura Scans] + Link: https://www.asurascans.com/comics/.../chapter-151

Kingdom: 663 -> 663
```

### `saved/reading_time.csv`

```text
2026-12-25,312
```

### `user.txt`

Line 1 is your name. Line 2 is your user number.

## Command line

```text
python checker.py [command] [--offline] [--no-browser] [--version]
```

Commands: `all`, `new`, `save`, `saved`, `current`, `add`, `reanchor`,
`delete`, `rate`, `primer`.

With no command, MQuicker opens the numbered menu.

`python checker.py reanchor` is not on the menu. It asks about each manga
on your list and moves the ones you pick to another site.

## Environment variables

| Variable | Effect |
| --- | --- |
| `MQUICKER_OFFLINE=1` | Same as `--offline`. Do not log usage to Google Sheets. |
| `MQUICKER_HOME=/path` | Use a different data and code folder. |
| `NO_COLOR=1` | Turn off terminal colors. |

## Troubleshooting

- **"dynamic sources need PyQt5"**: install the optional packages with
  `pip install -r requirements-optional.txt` using the project environment.
- **"check failed (ConnectionError)"**: the site did not answer. Check your
  internet connection, or run again later.
- **"check failed (could not find a chapter list on the page)"**: the
  anchor site's layout changed or the page moved. Answer `y` to the
  re-anchor offer and pick another site, or run `python checker.py reanchor`.
  Maintainers can update the site plug-in file. See the maintainer guide.
- **"unknown source"**: the site code in `saved/list.txt` has no plug-in.
  Re-anchor the manga, or fix the source code in `saved/list.txt`.
- **A source site moved**: re-anchor the manga from the failure offer or
  with `python checker.py reanchor`.
