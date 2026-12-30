# How to cut a release

This page lists the steps to cut a release on `main`. It is a guide for Jacob.

## How to read this page

- A path with no prefix is on `main` (commit `8f92c8e`).
- `PR #48:` is the branch `merge/revamp-into-main` (head `40542d6`).
  Those files are not on `main` yet.
- `gh-pages:` is the branch `gh-pages` (head `d83d5ab`). It holds the web page.
- The release steps assume PR #48 is merged. The app has no version line on
  `main` today; that line is in PR #48.
- CHECK marks a fact that is not in the repo, or a step that was not run.
  The full list is at the end.

## Before you start

Two choices are yours. Clear them before you use a version number.

1. **Your asura pick: `asurascans.com` or `asurascanz.com`**
   (`docs/DECISIONS.md:21`). `main` and `saved/list.txt` name
   `asurascans.com` (`docs/UNRELEASED.md:30`). PR #48 has two Asura plug-ins:
   `asura` for `asurascanz.com` and `asurascans` for `asurascans.com`.
   The pick changes the README source row, the `gh-pages` source table, the
   plug-in list, and the release note wording. Remove the other plug-in and
   its tests in the same change.
2. **Whether PR #48 merges** (`docs/DECISIONS.md:20`). If it merges, the
   release has the 3.1.0 revamp: `mquicker/`, the version line, and the
   one-step installers. If it does not merge, `main` has no version line and
   no revamp features. Merge PR #48 first, then `fix/update-script-checks`
   (`docs/DECISIONS.md:20`).

**Stop rule:** Do not cut a release while the Linux job or the Windows job in
`.github/workflows/tests.yml` is red (`README.md:21`). Do not cut a release
while PR #48 is open. Fix the cause first.

## 1. Check that `main` is green

Open https://github.com/JacobK233811/MQuicker/actions/workflows/tests.yml and
click the newest run on `main`. Check that **Tests on Linux** and **Tests on
Windows** both show a green check (`success`). The workflow runs on every push
and pull request (`.github/workflows/tests.yml:4-6`). If either job is red,
stop and read the stop rule above.

## 2. Read `docs/UNRELEASED.md` and pick the version number

Open `docs/UNRELEASED.md`. Read the Fixes, Docs, and Waiting on Jacob sections.
The last tag is `pre-ai` (20 Nov 2023) and the last GitHub release is `v2.0`
(17 Jan 2021) (`docs/UNRELEASED.md:3`). Pick the number with these rules:

- **Major (X.0.0):** the release breaks an old list, an old command, or saved
  data.
- **Minor (X.Y.0):** the release adds features or new source support, and old
  lists still load.
- **Patch (X.Y.Z):** fixes, docs, or tests only, with no new feature.

If PR #48 merges, the revamp adds features and old lists still load, so the
open choice is a minor bump: `v3.1.0` (`docs/DECISIONS.md:22`). Do not move the
`pre-ai` or `v2.0` tags (`PR #48: docs/MERGE-TO-LIVE.md:109-110`).

## 3. Update the version line

The app carries the version in `mquicker/config.py` line 7:
`VERSION = "3.1.0"` (`PR #48: mquicker/config.py:7`). Change that line to the
number you picked. `python checker.py --version` prints
`MQuicker <VERSION>` (`PR #48: mquicker/cli.py:28`). Today on `main`,
`checker.py` has no version line. Check the line number again after PR #48
merges.

Command from the repo folder on `main`:

```bash
git switch main
git pull --ff-only
# edit mquicker/config.py line 7
git add mquicker/config.py
git commit -m "Set version to 3.1.0"
git push origin main
```

Wait for the new Tests run on `main` for this commit to pass before step 5.

## 4. Write the release note

Open the section `## Draft release note (three lines to paste)` in
`docs/UNRELEASED.md` (`docs/UNRELEASED.md:38-43`). Use the three lines as the
release note. Replace `Version: v___` (line 40) with your tag, for example
`Version: v3.1.0`. Check the facts against the merged tree before you paste:
the test count, the plug-in count, and the docs list. The draft says 7 tests;
`main` now has 12, and PR #48 says 118 (`docs/UNRELEASED.md:27`).

## 5. Tag the release

From the repo folder on `main`, at the version commit that passed the tests
(step 1):

```bash
git tag -a v3.1.0 -m "MQuicker 3.1.0"
```

Use your version in place of `v3.1.0`. This makes a local tag. Do not push it
yet. If step 7 fails, delete the tag with `git tag -d v3.1.0`, fix the cause,
and start again.

## 6. Build the Windows download

Build the zip from the tag. Do not use a branch archive URL: a branch archive
changes when the branch changes.

```bash
git archive --format=zip --prefix=MQuicker/ -o MQuicker-v3.1.0-Windows.zip v3.1.0
```

The zip has one top-level folder, `MQuicker/`. It must contain these files to
run on Windows after PR #48:

- `checker.py`
- `source_finder.py` (`README.md:11`; `PR #48` keeps this file)
- `mquicker/` (the app package, after PR #48)
- `requirements.txt` and `requirements-optional.txt` (the optional file holds
  PyQt5 and PyQtWebEngine for JavaScript sites; `PR #48: WindowsSetUp/setup.ps1:27-29`)
- `WindowsSetUp/setup.ps1` and `WindowsSetUp/launch.ps1`
  (`PR #48: README.md:38-50`)
- `MQuicker_Mascot.txt` (`PR #48: mquicker/config.py:48`)
- `saved/list.txt`, `saved/latest.txt`, `user.txt`
- `access/lock.json`, `access/key.key`

Do not include `access/credentials.json` (a secret, rebuilt from the lock and
key), `.venv`, `saved/MMDDYY.txt`, or `__pycache__`. The archive of the tag
holds only tracked files, so those files stay out unless they were committed.
Run this check on the built zip: `python scripts/check-release-files.py --zip MQuicker-v3.1.0-Windows.zip`.

## 7. Test the zip on a clean Windows folder

On a Windows PC with no old `C:\MQuicker` folder:

1. Unzip `MQuicker-v3.1.0-Windows.zip`. Open PowerShell in the new `MQuicker`
   folder. Run
   `powershell -ExecutionPolicy Bypass -File WindowsSetUp\setup.ps1`
   (`PR #48: README.md:38-46`). This needs Python 3.9 or newer
   (`PR #48: README.md:36`). It installs to `C:\MQuicker`, makes `.venv`,
   installs the packages, and starts the app
   (`PR #48: WindowsSetUp/setup.ps1:23-35`). Check that the app starts.
2. Run one chapter check:
   `C:\MQuicker\.venv\Scripts\python.exe checker.py all --offline`. Check that
   one working source shows a chapter and a link. WP, MR, asura, MangaDex, and
   InManga work in the code; the other five sources do not work today
   (`README.md:23`).
3. Run Save Results:
   `C:\MQuicker\.venv\Scripts\python.exe checker.py save --offline`. Check
   that it writes `C:\MQuicker\saved\MMDDYY.txt`
   (`PR #48: docs/USAGE.md:64`).

Use a test list, not your real `saved` files. The steps above were not run on
Windows for this page (CHECK 1).

## 8. Publish the release and update the Pages link

1. Push the tag: `git push origin v3.1.0`.
2. On GitHub, open **Releases**, then **Draft a new release**. Pick the tag,
   for example `v3.1.0`. Set the title to `MQuicker 3.1.0`. Paste the note
   from step 4. Attach `MQuicker-v3.1.0-Windows.zip`. Click **Publish
   release**.
3. On the `gh-pages` branch, edit `index.html` so the download link points to
   the release zip. With the name above, the link is
   `https://github.com/JacobK233811/MQuicker/releases/download/v3.1.0/MQuicker-v3.1.0-Windows.zip`
   (CHECK 3). Today the page has no release zip link; its Windows two-step
   script downloads `MQuicker-minimal.zip` from a branch URL
   (`gh-pages:index.html:396`). That branch has no `source_finder.py`
   (`README.md:9`). After PR #48, the one-step installer downloads `main.zip`
   itself (`PR #48: WindowsSetUp/setup.ps1:4`, `13-20`). Update the install
   section as in `PR #48: docs/MERGE-TO-LIVE.md:70-102`.
4. Commit and push `gh-pages`. Wait for the Pages build. Check the live page
   with the command in `docs/MAINTAINING.md:94-106`:

```bash
git fetch origin
curl -s -H 'Cache-Control: no-cache' https://jacobk233811.github.io/MQuicker/ -o /tmp/live.html
git show origin/gh-pages:index.html | cmp - /tmp/live.html && echo "live page matches the branch"
```

## 9. Clear the released lines from `docs/UNRELEASED.md`

On `main`, after the release is live:

```bash
git switch main
git pull --ff-only
# edit docs/UNRELEASED.md
git add docs/UNRELEASED.md
git commit -m "docs: clear released lines from UNRELEASED"
git push origin main
```

Remove the Fixes and Docs lines that shipped in the release note. Remove the
Waiting on Jacob lines that are now resolved, for example the PR #48 line, the
`launch/kit` line, the asura address line after your pick, and the
`MQuicker-minimal` line if you retire it. Keep open items that did not ship.
Set the header note (line 3) to the new last tag and GitHub release date.
Remove the old draft note or leave a new `Version: v___` draft for the next
release.

## CHECK lines

1. **CHECK 1:** I did not run the Windows zip test in step 7 on Windows. The
   steps come from the README and the scripts on PR #48.
2. **CHECK 2:** `main` has no version line today. `mquicker/config.py:7` is
   from PR #48 (head `40542d6`). Check the line again after the merge.
3. **CHECK 3:** The release zip name and the `releases/download/...` link are
   a proposed pattern; the repo has no release asset yet. Use the real asset
   URL after you upload the zip.
4. **CHECK 4:** Whether `MQuicker-minimal` stays, is fixed, or is retired is
   still open (`docs/DECISIONS.md:29`).
