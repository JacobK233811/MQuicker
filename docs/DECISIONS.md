# Open decisions

This page puts the open choices on one page. It is for Jacob, so he can clear
them in one sitting. It uses facts in the repo on 2026-12-28.

## How to read the line references

- A path with no branch prefix is on `main`.
- `PR #48:` means the branch `merge/revamp-into-main` (head `40542d6`).
  Those files are not on `main` yet.
- `launch/kit:` and `gh-pages:` are the files on those branches.
- Line numbers are from 2026-12-28. CHECK them again after PR #48 is merged,
  because some lines will move.
- CHECK marks a fact that is not in the repo, or a check that was not run.

## Choices

| # | Choice | Options | Recommendation | Blocks | Decides | Where the wording lives |
| --- | --- | --- | --- | --- | --- | --- |
| D1 | Merge order for PR #48 and `fix/update-script-checks` | (a) Merge PR #48 first, then the fix branch. (b) Merge the fix branch first. | (a). Expect one conflict in `WindowsSetUp/update.ps1` and keep the fix branch file. Merge `launch/kit` after PR #48 (see D8). | All other merge work, Windows checks, the release tag, and the README and Pages update. | Jacob | `docs/MERGE-ORDER.md:55-59`, `docs/MERGE-ORDER.md:70-72`, `PR #48: docs/MERGE-TO-LIVE.md:18-35` |
| D2 | Asura address: `asurascans.com` or `asurascanz.com` | (a) Keep `asura` (`asurascanz.com`). (b) Keep `asurascans` (`asurascans.com`). (c) Keep both until the Windows live check. | Pick one before the release. If you pick now, `asurascanz.com` has the newer check and works with plain HTTP on all pages (CHECK: the two check docs disagree). Remove the other plug-in, its tests, and its README row in one change. | Removing one plug-in, README and Pages source rows, launch note wording, and the final post. | Jacob | `docs/MERGE-ORDER.md:120-134`, `docs/ADDRESS-CHECKS.md:51-56`, `docs/UNRELEASED.md:30`, `PR #48: docs/ADDRESS-CHECKS.md:51-56`, `PR #48: docs/MERGE-TO-LIVE.md:31-35`, `launch/kit: launch/notes.md:61-64` |
| D3 | Next release tag and name | (a) Tag `v3.1.0`, name "MQuicker 3.1.0 (revamp)". (b) Another tag or name. (c) No tag. | (a) after the merge, the Windows check, and the address pick. Do not move `pre-ai` or `v2.0`. | GitHub release, the `Version: v___` line, and launch posts. | Jacob | `docs/UNRELEASED.md:3`, `docs/UNRELEASED.md:40`, `PR #48: docs/MERGE-TO-LIVE.md:109-111`, `PR #48: docs/MAINTAINER.md:116-124`, `launch/kit: launch/notes.md:1`, `launch/kit: launch/notes.md:21` |
| D4 | Dead source sites: Mangelo, ReadMng, Kakalot, Zero, ManhuaScan | (a) Keep the codes until a live address is found. (b) Remove them now. (c) Replace each one when an address works. | (a). Change no selector until a live address is found. If you remove a dead source, add a `CHANGELOG.md` line in the same change (see Do not below). | README and `SOURCE-HEALTH` cleanup, the "5 of 11" count, and closing the dead-site question. | Jacob | `docs/UNRELEASED.md:33`, `docs/SOURCE-HEALTH.md:73-87`, `docs/ADDRESS-CHECKS.md:53-54`, `PR #48: docs/SOURCE-HEALTH.md:73-85` |
| D5 | `mangaeffect.com` redirect | (a) Remove it from the WP row and keep `mangaread.org` under MR. (b) Replace it with `mangaread.org` in the WP row. (c) Keep it as is. | (a). It now redirects to `www.mangaread.org`, which the MR row already lists. Needs your yes. | The WP row edit on `main` and `gh-pages`, and the WP health line. | Jacob | `docs/UNRELEASED.md:31`, `docs/SOURCE-HEALTH.md:80`, `README.md:54-55`, `PR #48: docs/SOURCE-HEALTH.md:80` |
| D6 | `muheroacademia.com` is a "domain for sale" page | (a) Remove it from the WP row. (b) Replace it with a working WP site. (c) Keep it. | (a), in the same README and Pages edit as D5. Needs your yes. | The WP row edit and the WP health line. | Jacob | `docs/UNRELEASED.md:31`, `docs/SOURCE-HEALTH.md:80`, `README.md:54`, `PR #48: docs/SOURCE-HEALTH.md:80` |
| D7 | README and site table update after the merge | (a) Update `README.md` on `main` and `gh-pages:index.html` in one change after PR #48 and the address pick. (b) Update later. (c) Leave the old page. | (a). Fix the source table, the one-step install steps, the update section, the docs links, the demo GIF, and the "in review" labels, and drop the two-step `MQuicker-minimal` text. | A correct live Pages page, and the retirement of the old two-step path (D10). | Jacob | `PR #48: docs/MERGE-TO-LIVE.md:70-105`, `docs/MAINTAINING.md:31-51`, `docs/ADD-A-SOURCE.md:152-166`, `gh-pages: index.html:50`, `gh-pages: index.html:221`, `gh-pages: index.html:229-230`, `gh-pages: index.html:334`, `gh-pages: index.html:388` |
| D8 | Is `launch/kit` merged at all? | (a) Merge it after PR #48. (b) Leave it unmerged. (c) Do not use it. | (a) if you want `docs/demo.gif` and the launch notes on `main`. Expect one conflict in `README.md`. Do not post from it until the revamp is on `main` (D22). | Launch notes and demo GIF on `main`, the Pages demo, and launch posts. | Jacob | `docs/MERGE-ORDER.md:29-37`, `docs/MERGE-ORDER.md:59`, `PR #48: docs/MERGE-TO-LIVE.md:11-12`, `PR #48: docs/MERGE-TO-LIVE.md:24-29`, `docs/UNRELEASED.md:28`, `launch/kit: launch/notes.md:9-11` |
| D9 | `lh` source (one 2021 post) | (a) Leave it alone today. (b) Change `a.chapter` to `li.wp-manga-chapter` if the site gets new posts. | (a) now; (b) only if the site returns. | The `lh` health line and the count of working sources. | Jacob | `docs/SOURCE-HEALTH.md:82`, `docs/UNRELEASED.md:32`, `PR #48: docs/SOURCE-HEALTH.md:82` |
| D10 | `MQuicker-minimal` branch and the two-step zip | (a) Keep it and fix the folder name. (b) Retire it after the one-step installers and Pages update. (c) Keep as is. | (b). Do not delete it until `gh-pages` no longer links to it. If you keep it, test the folder name on Windows: `setup.ps1` says `MangaNewChapter-MQuicker-minimal`, the zip is `MQuicker-MQuicker-minimal` (CHECK). | The old two-step install path, the Pages install section, and branch cleanup. | Jacob | `docs/UNRELEASED.md:29`, `docs/MAINTAINING.md:14`, `docs/MAINTAINING.md:137`, `docs/MAINTAINING.md:143`, `docs/MAINTAINING.md:145`, `PR #48: docs/MERGE-TO-LIVE.md:81-84`, `PR #48: docs/MERGE-TO-LIVE.md:104-105`, `PR #48: docs/MAINTAINER.md:125-127` |
| D11 | Live checks of the new plug-ins and the Windows update checks | (a) Run the live checks after the merges. (b) Trust the saved-page tests only. | (a). Run the Windows check in `docs/UPDATE-SCRIPT-CHECKS.md` (on the fix branch), the steps in `MERGE-TO-LIVE.md` section 2, and one live page per working plug-in. CHECK: none of these have run yet. | The release tag and any claim that 3.1.0 works live. | Jacob | `PR #48: docs/MAINTAINER.md:170-172`, `PR #48: docs/MERGE-TO-LIVE.md:37-68`, `PR #48: docs/SOURCE-HEALTH.md:98`, `docs/MERGE-ORDER.md:75-118` |
| D12 | WP domains not opened in a browser | (a) Open the six WP domains in a browser and record the result. (b) Leave the "Check" mark. | (a) before changing WP selectors. `UNRELEASED.md` lists six domains; `SOURCE-HEALTH.md` lists the same six plus `mangaeffect.com` (CHECK which count you use). | The WP health line and the confidence in the 2026-12-27 results. | Jacob | `docs/UNRELEASED.md:34`, `docs/SOURCE-HEALTH.md:94`, `PR #48: docs/SOURCE-HEALTH.md:94` |
| D13 | PyQt5 on a clean Linux machine | (a) Test on clean Linux and record the system packages. (b) Leave it as Check. | (a) before you promise the one-step Linux install. CHECK: the extra packages are not in the repo. | The Linux install claim and the Qt check item. | Jacob | `docs/UNRELEASED.md:35`, `docs/MAINTAINING.md:144` |
| D14 | Google Sheets usage logging on by default | (a) Keep on by default, with `--offline` and `MQUICKER_OFFLINE=1` to turn it off. (b) Make it off by default. | (a). The docs say it is optional and never blocks the program. | The default behavior of the next release. | Jacob | `PR #48: docs/MAINTAINER.md:176-177`, `launch/kit: launch/notes.md:59-60` |
| D15 | Issue #20: automatic re-anchor after a threshold | (a) Keep manual re-anchor only. (b) Build automatic switching and define the per-title threshold data format. | (a) for 3.1.0. Manual re-anchor is built and keeps progress. | Closing issue #20. | Jacob | `PR #48: docs/MAINTAINER.md:160`, `PR #48: docs/MAINTAINER.md:173-174` |
| D16 | Issue #14: a simple GUI option | (a) Keep the command line for now. (b) Build a GUI and pick a toolkit (Qt is already optional). | (a) now; a full GUI is a separate project. | Closing issue #14. | Jacob | `PR #48: docs/MAINTAINER.md:159`, `PR #48: docs/MAINTAINER.md:173` |
| D17 | Issue #21: MyAnimeList info | (a) Skip it for 3.1.0. (b) Build it with MyAnimeList API credentials and a link and completed-series plan. | (a). The credentials and plan are not in the repo. | Closing issue #21. | Jacob | `PR #48: docs/MAINTAINER.md:161` |
| D18 | Issue #30: banners on the installation page | (a) Fill the banners with ProductHunt and Discord links. (b) Leave the banners empty. | (a) when you update `gh-pages` (D7). CHECK: the link choices are not in the repo. | Closing issue #30 and the install page banners. | Jacob | `PR #48: docs/MAINTAINER.md:162` |
| D19 | Issue #33: click-to-install GUI | (a) Build a GUI installer or a site button that opens the terminal. (b) Keep the terminal steps. | (b) for 3.1.0. The one-step `venv` installers reduce the need. | Closing issue #33. | Jacob | `PR #48: docs/MAINTAINER.md:163` |
| D20 | Issue #35: remake the project in C++ | (a) Stay on Python. (b) Start a C++ rewrite. | (a). The rewrite is outside this branch and the one-step installers remove the main reason. | Closing issue #35. | Jacob | `PR #48: docs/MAINTAINER.md:164` |
| D21 | Keep the GPL-3.0 license | (a) Keep GPL-3.0. (b) Change the license. | (a). It was not changed. | The release license text and the launch note line. A change would also need new legal text (CHECK). | Jacob | `PR #48: docs/MAINTAINER.md:178`, `launch/kit: launch/notes.md:66` |
| D22 | Post the launch notes and community posts | (a) Post from your own account after the merge, the Windows check, the tag, and the address pick. (b) Do not post. | (a) only when you decide the release is live. First change "11 plug-ins" and "Asura now uses asurascanz.com" in the draft to match D2. | Community posting only. It does not block the code or the release. | Jacob | `PR #48: docs/MERGE-TO-LIVE.md:112-117`, `launch/kit: launch/notes.md:3-11`, `launch/kit: launch/notes.md:61-64` |
| D23 | How to undo a merge if it goes wrong | (a) Revert the merge commit on shared `main`. (b) Reset a local clone to the commit before the merge. | (a) on shared `main`; (b) only on a local clone. Do not force push unless you mean to rewrite `main` (CHECK which you prefer). | Recovery if a merge breaks `main`. | Jacob | `docs/MERGE-ORDER.md:136-140` |

## Order of work

Clear these two first. The rest wait on them.

1. **D1, the merge order.** Until PR #48 and `fix/update-script-checks` are on
   `main`, the README and Pages update, the Windows checks, and the release tag
   cannot start.
2. **D2, the Asura address.** The README source row, the `gh-pages` source
   table, the removal of one plug-in, and the launch note wording wait on this
   pick.

Then, in this order:

1. D7, update the README and `gh-pages` after the merge. This also clears D5,
   D6, and the source row part of D2.
2. D8, decide if `launch/kit` is merged. Do it after PR #48 and before the
   Pages update if you want the demo GIF on the page.
3. D11, run the Windows and live checks. D3 (tag), D10 (retire
   `MQuicker-minimal`), and D22 (post) wait on this.
4. Clear the remaining docs and issue choices (D4, D9, D12 to D21, D23) in any
   order.

## Do not

- Do not force push unless you mean to rewrite `main`
  (`docs/MERGE-ORDER.md:140`).
- Do not start a second branch or PR for the same fix. `fix/update-script-checks`
  already holds the `update.ps1` fixes; merge it once, as in D1.
- Do not delete a dead source without a `CHANGELOG.md` line in the same change
  (`PR #48: docs/MAINTAINER.md:121`; `docs/UNRELEASED.md:33`).
- Do not change a domain or a selector because of one 403 or timeout
  (`docs/MAINTAINING.md:127`).
- Do not post launch text before the revamp is on `main`
  (`launch/kit: launch/notes.md:9-11`).
- Do not delete `revamp/open-issues`, `launch/kit`, or `merge/revamp-into-main`
  until you check the live result (`PR #48: docs/MERGE-TO-LIVE.md:28-29`).
- Do not run `git pull --force`, `git reset --hard`, or `git clean` on the
  Windows clone (`docs/WINDOWS-UPDATE-CHECK.md:161`).

## After PR #48 merges, these are tasks, not choices

- Update `tests/test_readme_sources.py` to read `mquicker.sites.codes()` instead
  of `checker.py` `source_methods`; the test will fail until then
  (`docs/ADD-A-SOURCE.md:337-340`).
- Update the `CHECK` lines in `docs/ADD-A-SOURCE.md` that talk about PR #48
  (`docs/ADD-A-SOURCE.md:342-350`).
- Use `docs/UPDATE-SCRIPT-CHECKS.md` (on the fix branch) for the Windows checks
  after the fix branch lands (`docs/MERGE-ORDER.md:75-118`).

## CHECK items on this page

- The two Asura check docs disagree: `PR #48: docs/ADDRESS-CHECKS.md:55-56`
  recommends `asurascans.com` if only one address is kept, and the later
  `docs/asura-compare` work (`e79dca8`) recommends `asurascanz.com`.
- `docs/MERGE-ORDER.md:66` says the PR conflict on GitHub was not checked; the
  local merge test shows one conflict in `WindowsSetUp/update.ps1`.
- `docs/MERGE-ORDER.md:35-37` says the test merge branch
  `merge/launch-kit-on-merge` is not on `origin`.
- The ProductHunt and Discord link choices for issue #30 are not in the repo.
- The Windows two-step folder name test (D10), the clean Linux Qt test (D13),
  and the live plug-in checks (D11) are not done.
- The count of WP domains not opened in a browser differs: six in
  `docs/UNRELEASED.md:34`, seven in `docs/SOURCE-HEALTH.md:94` (it adds
  `mangaeffect.com`).
- Line numbers for `PR #48:`, `launch/kit:`, and `gh-pages:` files are from
  those branches today, not from `main`.
