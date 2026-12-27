# Steps to make 3.1.0 live

State on 2026-12-27:

- `main` is at `5739a5f` (the old one-file app).
- `revamp/open-issues` has the 3.1.0 revamp.
- `launch/kit` has the launch notes and the demo GIF.

The test merge of `revamp/open-issues` into `main` is in the branch
`merge/revamp-into-main` and in a pull request to `main`. Its tests pass.
The test merge of `launch/kit` on top of it is in the local branch
`merge/launch-kit-on-merge`. Its tests pass too.

Nothing in this merge is live yet. The pull request is not merged.
No branch is deleted. The Pages site is not changed. No release is tagged.
No community message is posted.

## 1. Merge the pull requests

1. Open the pull request from `merge/revamp-into-main` into `main`.
   Read the conflict list in the pull request text once more.
2. Merge that pull request into `main`. Do not squash the merge if you
   want the two branch histories kept. A normal merge commit is fine.
3. Merge `launch/kit` into the new `main`. Expect one conflict in
   `README.md`: take the new `main` text and add the two demo GIF lines
   from `launch/kit` under the intro. `docs/demo.gif` and
   `launch/notes.md` come in with no conflict.
4. Do not delete `revamp/open-issues`, `launch/kit`, or
   `merge/revamp-into-main` until you check the live result.

The asura choice is still open. The merged tree has two plug-ins:
`asura` for asurascanz.com and `asurascans` for asurascans.com. Both pass
the offline tests. Pick one address when you are ready, then remove the
other plug-in, its test files, and its README row in one change. Check the
live site first (see step 3).

## 2. Run on Windows after the merge

On a PC that already has MQuicker in `C:\MQuicker`:

```powershell
powershell -ExecutionPolicy Bypass -File C:\MQuicker\WindowsSetUp\update.ps1
powershell -ExecutionPolicy Bypass -File C:\MQuicker\WindowsSetUp\launch.ps1
```

On a new PC, run `WindowsSetUp\setup.ps1` from the downloaded folder
instead. The installer uses Python's built-in `venv` and needs Python 3.9
or newer.

Then check:

1. `python checker.py --help` shows all commands, and
   `python checker.py --version` shows `3.1.0`.
2. `saved/list.txt` still loads. Each line has the new
   `Name|Link|Source|SiteTitle|` shape, or the old three-field shape.
3. One check with `python checker.py all --offline` shows a chapter and a
   link for a working source (WP, MR, asura, MangaDex or InManga).
4. Test the live asura pages for both addresses, one manga each:
   `https://asurascans.com/...` with code `asurascans`, and
   `https://asurascanz.com/...` with code `asura`. Remove both test lines
   from `saved/list.txt` and `saved/latest.txt` after the test.
5. Test MangaDex and InManga with JavaScript on. They need the optional
   packages from `requirements-optional.txt` (`PyQt5` and
   `PyQtWebEngine`). Run `pip install -r requirements-optional.txt` in
   `C:\MQuicker\.venv` if the check says they are missing.
6. Follow `docs/WINDOWS-SMOKE-TEST.md` for the saved-list steps. Some menu
   numbers in that guide are from the old app; the commands above replace
   them.

## 3. Check the Pages site

GitHub Pages serves the `gh-pages` branch, not `main`. Merging to `main`
does not change the live site. Check
https://jacobk233811.github.io/MQuicker/ after you edit `gh-pages`:

- The page still says "3.1.0 revamp · in review" and links to
  `revamp/open-issues`. Change it to say 3.1.0 is released on `main`.
- The source table lists 11 sources with `asura` on asurascans.com. Add
  the `asurascans` row (or remove the plug-in you did not pick), and say
  which address is live.
- The install section still shows the old two-step `MQuicker-minimal`
  steps and the old update note. Replace them with the one-step
  `WindowsSetUp\setup.ps1`, `MacSetUp/setup.sh`, and
  `LinuxSetUp/setup.sh` steps from the merged README.
- The update section says update scripts replace `checker.py` and
  `source_finder.py`. After the merge they replace `checker.py`,
  `mquicker/`, and `requirements*.txt`, and keep `saved/`.
- Links to `docs/USAGE.md`, `docs/ARCHITECTURE.md`, and
  `docs/MAINTAINER.md` point to `revamp/open-issues`. Change them to
  `main`.
- Add the `docs/demo.gif` demo and remove "in review" labels.
- After you push `gh-pages`, compare the live page with the branch:

```bash
git fetch origin
curl -s -H 'Cache-Control: no-cache' https://jacobk233811.github.io/MQuicker/ -o /tmp/live.html
git show origin/gh-pages:index.html | cmp - /tmp/live.html && echo "live page matches the branch"
```

The Pages build takes about 1 to 2 minutes. `styles.css` can be cached for
up to 10 minutes. Do the README and Pages edits on the same day, as
`docs/MAINTAINER.md` says.

Check that the two-step `MQuicker-minimal` branch is no longer used by the
site. Do not delete that branch until the site no longer links to it.

## 4. Release and posting stay yours

- Tag a release (for example `v3.1.0`) only after the merge and the Windows
  check pass. Do not move the `pre-ai` or `v2.0` tags. Check
  `mquicker/config.py` shows `VERSION = "3.1.0"`.
- `launch/notes.md` has community post drafts and release notes. Read each
  community's rules first. Post only from your own account, and only when
  you decide the merge is live. Posting is your call, not part of this
  merge.
- The launch draft says "11 plug-ins" and "Asura now uses asurascanz.com".
  Change those words to match the address you pick before you post.
