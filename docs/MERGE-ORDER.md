# Merge order for the open work

This file lists the open work on 2026-12-28 and the order to land it on `main`.
It uses facts from this repo and the GitHub pull request list.
Items marked CHECK are not confirmed in the repo.

## 1. What the open work holds

### Pull request #48: "Merge revamp/open-issues into main for 3.1.0"

- State: open. Base: `main`. Head: `merge/revamp-into-main` at `40542d6f74642b5ec1ca51331696e3434ff36e53`.
- Size on the PR page: 8 commits, 100 changed files, 4,554 additions and 983 deletions.
- In plain words, PR #48 holds the 3.1.0 revamp and the setup, launch and update scripts:
  - The app moves from the old one-file `checker.py` into the `mquicker/` package. The site code moves to plug-in files in `mquicker/sites/` (12 plug-ins, with two Asura plug-ins: `asura` for asurascanz.com and `asurascans` for asurascans.com).
  - New scripts for Windows, Mac and Linux: `WindowsSetUp/setup.ps1`, `WindowsSetUp/launch.ps1`, `WindowsSetUp/update.ps1`, and the `MacSetUp/` and `LinuxSetUp/` folders.
  - The update scripts replace `checker.py`, `mquicker/` and `requirements*.txt` from the main archive and keep `saved/`.
  - New docs: `docs/USAGE.md`, `docs/ARCHITECTURE.md`, `docs/MAINTAINER.md`, `docs/MERGE-TO-LIVE.md`. Also new tests and fixtures, `CHANGELOG.md`, and the dragon mascot.
- Commits in PR #48, oldest first:
  - `682903f` Merge revamp/open-issues into main (test merge for 3.1.0)
  - `eac28e8` Add site base, maintainer and architecture docs
  - `a7a4893` Add usage guide, reporting module and reporting tests
  - `bf7af99` Add merge guide, site tests, changelog and dragon mascot
  - `7445ae7` Add core modules, MangaDex plug-in and their tests
  - `d27c0c4` Add remaining modules, installers, data list and tests
  - `d72a6bb` Add entry point, site plug-ins, installers and requirements
  - `40542d6` Add saved page fixtures for site plug-in tests
- The PR body says the tests pass on the merged tree: `pytest` 132 passed, 4 subtests passed, and the update-script test has 4 tests OK.

Note on the launch kit: PR #48 holds the setup, launch and update scripts.
The branch `launch/kit` at `2ea516a` holds `launch/notes.md` and `docs/demo.gif`.
It is not part of PR #48. `docs/MERGE-TO-LIVE.md` step 1 says to merge
`launch/kit` after PR #48, with one conflict in `README.md` (take the new
`main` text and add the two demo GIF lines). A merge test on a copy of the
post-PR-#48 tree gave one conflict in `README.md`; `docs/demo.gif` and
`launch/notes.md` added cleanly. `docs/MERGE-TO-LIVE.md` also names a local
branch `merge/launch-kit-on-merge` for the test merge. That branch is not on
`origin` (CHECK).

### Branch `fix/update-script-checks`

- Remote head: `f159adc97380940e99dda23feef68db31e1e4cff`. No pull request is open for this branch (CHECK: open one if you want a PR).
- Commits on top of `main` at `8f222df`:
  - `b0120ddf6c57181ea74df52862769496bda39517` Fix Windows update script checks and add Windows checks doc
  - `f159adc97380940e99dda23feef68db31e1e4cff` Fix install path quoting in Windows update script
- Files changed: `WindowsSetUp/update.ps1` and new `docs/UPDATE-SCRIPT-CHECKS.md`.
- In plain words, this branch holds the post-merge `update.ps1` from PR #48 with five fixes:
  - Check the result of `git pull --ff-only` and stop with a clear message on failure.
  - Read the current branch and stop on a wrong branch, with its name in the message.
  - Replace `WindowsSetUp\launch.ps1` on the zip path.
  - Fetch `mquicker/` on the zip path and keep the other files.
  - Check `.venv` and run `pip install` for both requirement files.
- The script prints one success line at the end: `Updated. Run WindowsSetUp\launch.ps1 to start MQuicker.`
- This branch starts at `main` before PR #48. Its script is the PR #48 script plus the fixes. The script was not run on Windows; `docs/UPDATE-SCRIPT-CHECKS.md` says so.

## 2. Merge order

1. Merge PR #48 into `main` first. A normal merge commit keeps both branch histories, as `docs/MERGE-TO-LIVE.md` says.
2. Merge `fix/update-script-checks` into `main` second, by a PR or a local merge. Expect one conflict in `WindowsSetUp/update.ps1`. Keep the `fix/update-script-checks` version of that file. `docs/UPDATE-SCRIPT-CHECKS.md` adds cleanly and the other PR #48 files stay.
3. Optional, per `docs/MERGE-TO-LIVE.md`: merge `launch/kit` after PR #48. It does not touch `WindowsSetUp/update.ps1`, so it can go before or after step 2. Expect one conflict in `README.md` (CHECK which order you want with the `gh-pages` edits).

Merge test I ran on a copy of `main` at `8f222df`:

- PR #48 merged with no conflict.
- The fix branch then gave one content conflict in `WindowsSetUp/update.ps1`.
- With the fix branch file in place, `WindowsSetUp/update.ps1` and `docs/UPDATE-SCRIPT-CHECKS.md` matched `origin/fix/update-script-checks` exactly.
- On GitHub the PR button should show the same conflict (CHECK).

What breaks if the order is swapped:

- If `fix/update-script-checks` lands first, `main` still has the old one-file app. The fixed `update.ps1` expects `mquicker/` and `checker.py` from PR #48, and `docs/UPDATE-SCRIPT-CHECKS.md` points to behavior of the PR #48 script. Users who run `update.ps1` before PR #48 lands get the new update flow on the old app.
- PR #48 also changes `WindowsSetUp/update.ps1` from the same base `8f222df`. If the fix branch lands first, PR #48 then conflicts in `WindowsSetUp/update.ps1`. I tested this order: PR #48 stopped with a content conflict in that file. Someone has to settle it by hand, and a wrong pick can drop the five fixes.
- Run the tests after the merge (CHECK: no test run was done for this doc). PR #48's `tests/test_update_scripts.py` expects the post-merge update script.

### Commands after step 1 (PR #48 is on `main`)

On your Windows PC, in PowerShell:

```powershell
cd C:\MQuicker
git switch main
git pull --ff-only
powershell -ExecutionPolicy Bypass -File C:\MQuicker\WindowsSetUp\update.ps1
```

Then run the smoke test in `docs/WINDOWS-UPDATE-CHECK.md`. That doc was written for the PR #48 script. On the git path it expects `exit 0` and no `Updated...` line, because the fix branch is not on `main` yet.

### Commands after step 2 (`fix/update-script-checks` is on `main`)

If you merge locally, resolve the one conflict with the fix branch file:

```powershell
cd C:\MQuicker
git switch main
git pull --ff-only
git merge origin/fix/update-script-checks
git checkout origin/fix/update-script-checks -- WindowsSetUp/update.ps1
git add WindowsSetUp/update.ps1 docs/UPDATE-SCRIPT-CHECKS.md
git commit
git push origin main
```

Then pull and run the script again on the PC:

```powershell
cd C:\MQuicker
git switch main
git pull --ff-only
powershell -ExecutionPolicy Bypass -File C:\MQuicker\WindowsSetUp\update.ps1
```

Then run the six Windows checks from `docs/UPDATE-SCRIPT-CHECKS.md`:

1. **Git pull result.** On a git clone on `main`, run `update.ps1`. Pass: the pull runs, the packages install, and the last line is `Updated. Run WindowsSetUp\launch.ps1 to start MQuicker.` Fail check: turn off the internet and run again. See `Git pull failed. Update stopped.`, exit code 1, no `Updated...` line. Turn the internet back on.
2. **Branch stop.** In a test clone: `git switch -c test-branch`, run `update.ps1`. Pass: `Wrong branch: found 'test-branch'. Expected 'main'.` and `Switch to main and run update.ps1 again.`, no pull, exit code 1. Then `git switch main`.
3. **Zip path replaces `launch.ps1`.** On a zip install with no `.git` folder, run `update.ps1`, then `Select-String -Path C:\MQuicker\WindowsSetUp\launch.ps1 -SimpleMatch '.venv\Scripts\python.exe'`. Pass: one match.
4. **Zip path fetches `mquicker` and keeps files.** On the same zip install run `Test-Path` for `C:\MQuicker\mquicker\cli.py`, `C:\MQuicker\checker.py`, `C:\MQuicker\requirements.txt`, and `C:\MQuicker\requirements-optional.txt`. Pass: all four print `True`.
5. **`.venv` stop and pip install.** Rename `C:\MQuicker\.venv` to `.venv-test-old`, run `update.ps1`. Pass: `Missing .venv: C:\MQuicker\.venv`, `Make it with: py -3 -m venv C:\MQuicker\.venv`, `Then run update.ps1 again.`, exit code 1. Rename the folder back. Run again: `Installing packages...`, pip output for both files, final `Updated...` line. Check the packages with `& C:\MQuicker\.venv\Scripts\python.exe -c "import bs4, colorama, requests, PyQt5, gspread"` (no output, exit code 0).
6. **Run it twice.** Run `update.ps1` two times in a row. Pass: both runs end with `Updated. Run WindowsSetUp\launch.ps1 to start MQuicker.` and the count in `saved\list.txt` stays the same.

## 3. Open check: the asura address

CHECK: this needs your pick. PR #48 keeps both Asura plug-ins.

- `asurascanz.com` works with plain HTTP and with the `asura` plug-in (`mquicker/sites/asura.py` line 13). `docs/ADDRESS-CHECKS.md` on `docs/asura-compare` (`e79dca8`) found 200 on the home, series and chapter pages.
- `asurascans.com` returns 403 on the series and chapter pages for a plain request (Cloudflare bot protection). The same pages load in a real browser. The `asurascans` plug-in reads `asurascans.com` (`mquicker/sites/asurascans.py` line 13).
- `docs/ADDRESS-CHECKS.md` in PR #48 says both addresses load and, if you want one address only, recommends `asurascans.com`. The later `docs/asura-compare` work (`e79dca8`) recommends `asurascanz.com` as the better default today.

Where the chosen name has to go:

- The plug-in files: `mquicker/sites/asura.py` (asurascanz.com, line 13) and `mquicker/sites/asurascans.py` (asurascans.com, line 13). `docs/MERGE-TO-LIVE.md` step 1 says pick one address, then remove the other plug-in, its test files and its README row in one change.
- Tests: the plug-in list in `tests/test_sites.py` lines 50 and 51, the asura test at line 138, and the asura fixtures `tests/fixtures/sites/asura_*.html` and `tests/fixtures/sites/asurascans_*.html`. `tests/fixtures/asura_new.html` and `asura_old.html` belong to the old `source_finder.py` tests in `tests/test_chapter_shapes.py` (CHECK whether they stay).
- Docs on PR #48: `README.md` rows at lines 165 and 166 and the note at line 172; `CHANGELOG.md` lines 18 and 19, and line 42 which says asura uses `asurascanz.com`; `docs/ADDRESS-CHECKS.md` lines 31, 32 and 46 to 56; `docs/USAGE.md` lines 94, 125 and 146 (they use `asurascans.com`); `docs/WINDOWS-SMOKE-TEST.md` lines 46, 63 and 104 (they use the `asurascans.com` URL with code `asura`; CHECK which plug-in that test should use).
- `launch/notes.md` on `launch/kit` says "Asura now uses asurascanz.com". `docs/MERGE-TO-LIVE.md` step 4 says change those words to match your pick before you post.
- The `gh-pages` source table (not in `main`; CHECK the live page) must list the chosen address.

## 4. Rollback

- The commit to return to before the merge is the latest `main` commit before PR #48 lands. After this file is pushed, that commit is the one that adds `docs/MERGE-ORDER.md`. Get its hash with `git log -1 --format=%H -- docs/MERGE-ORDER.md`.
- The `main` commit before this doc is `8f222df27bf10764338244ddf0ea9f62eeec04a0` ("docs: add Windows update check steps").
- To undo a merge on a local clone, `git switch main` and `git reset --hard <commit>`. On the shared `main`, `git revert -m 1 <merge commit>` keeps the history (CHECK which you prefer). Do not force push unless you mean to rewrite `main`.
