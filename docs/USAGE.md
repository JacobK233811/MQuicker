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

## Menu options

| Number | Option | Details |
| --- | --- | --- |
| 1 | Show All | Checks every manga. New chapters show `NEW`, up-to-date entries show `OK`. |
| 2 | Show New | Checks every manga but only prints entries with a new chapter. |
| 3 | Save Results | Checks every manga and writes the report to `saved/MMDDYY.txt`. |
| 4 | View Saved | Lists saved `MMDDYY.txt` files (newest first) and shows the one you pick. |
| 5 | Change Current | Asks for your new chapter on each manga that is not `utd`. Also logs reading time. |
| 6 | Add Manga | Asks name, link, source from a numbered menu, then chapter. |
| 7 | Delete Manga | Walks through your list. Keeping is the default. Each delete needs two confirmations. |
| 8 | Rate Manga | Rates plot, action, art, and other traits. Used for a future recommendation feature. |
| 9 | Close | Exits MQuicker. `q` also closes. |

## Show All and Show New

- A **NEW** line shows `Name: old -> new` and a link to the chapter page.
- A **utd** manga with a new chapter opens in your browser. Turn this off
  with `--no-browser` or run a command directly if you do not want tabs.
- A **wip** manga with a new chapter shows the chapter link. It does not
  open a browser.
- A failed check shows `! Name: check failed (...)` and does not change
  your saved chapter.
- After the check, every `utd` manga moves to its latest chapter.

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
Solo Leveling (1) [System Leveling]|https://www.asurascans.com/manga/4569947261-solo-leveling/|asura|
```

### `saved/latest.txt`

One progress line per manga, in the same order as `list.txt`:

```text
150 wip
67 utd
```

### `saved/MMDDYY.txt`

Written by Save Results. The format is kept close to older versions:

```text
NEW Solo Leveling: 150 -> 151 + Link: https://www.asurascans.com/chapter-151/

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

Commands: `all`, `new`, `save`, `saved`, `current`, `add`, `delete`,
`rate`, `primer`.

With no command, MQuicker opens the numbered menu.

## Environment variables

| Variable | Effect |
| --- | --- |
| `MQUICKER_OFFLINE=1` | Same as `--offline`. Do not log usage to Google Sheets. |
| `MQUICKER_HOME=/path` | Use a different data and code folder. |
| `NO_COLOR=1` | Turn off terminal colors. |

## Troubleshooting

- **"Dynamic sources need PyQt5"**: install the optional packages with
  `pip install -r requirements-optional.txt` using the project environment.
- **"check failed (ConnectionError)"**: the site did not answer. Check your
  internet connection, or run again later.
- **"check failed (could not find a chapter list)"**: the website layout
  changed. Update the source entry in `mquicker/config.py`. See the
  maintainer guide.
- **A source site moved**: update the link in `saved/list.txt` with a text
  editor, or delete and re-add the manga.
