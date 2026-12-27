# Maintaining MQuicker

This guide is for Jacob, who maintains MQuicker alone. It describes the project on the `main` branch today. The next release is on `revamp/open-issues` and is not merged yet.

## 1. How the project fits together

- **The checker.** `checker.py` is the whole app on `main`. At the bottom is a menu: 1 Show All (`a()`), 2 Show New (`n()`), 3 Save Results (`s()`), 4 Change Current (`change_current()`), 5 Add Manga (`add()`), 6 Primer (`primer()`), 7 Rate (`rate()`), 8 Close. It reads `saved/list.txt` at start. It needs internet at start and after each action, because it adds a row to a Google Sheet.
- **Source sites.** On `main` a site is not a separate file. Each source code is an entry in dictionaries near the top of `checker.py`:
  - `source_elements`: the HTML tag to read. The default is `a`. WP and MR use `li`; Kakalot, asura and Zero use `div`; ManhuaScan and MangaDex use `span`.
  - `source_methods`: the class name of the element that holds the newest chapter. For example `'asura': 'eph-num'`. The code can also take a number (use the nth tag), but no current source uses that.
  - `dynamic_sources`: sources whose chapter list loads with JavaScript: WP, asura, Zero, MangaDex, InManga. They load in a Qt browser window (PyQt5 WebEngine, class `WebPage`), which reads the page HTML after it loads. The other sources (Mangelo, ReadMng, Kakalot, MR, lh, ManhuaScan) are plain HTML and are read with `requests` and BeautifulSoup.
  - On `revamp/open-issues`, each site is one file in `mquicker/sites/` (`<name>.py` with a `PLUGIN` object; shared code is in `base.py`). That branch is not merged yet.
- **The saved list.** `saved/list.txt` has one line per manga: `Name|Link|Source|`. The last `|` is part of the format. `saved/latest.txt` has one line per manga, in the same order: `<chapter> <status>`, where status is `yts` (yet to start), `wip` (work in progress) or `utd` (up to date). Save Results writes `saved/MMDDYY.txt` (month, day, two-digit year: `122726.txt` is 27 Dec 2026). `user.txt` holds the name and user number. `access/credentials.json` is not in git; the app makes it on first run from `access/lock.json` and `access/key.key`.
- **The branches.** `main` holds the app and `README.md`. `gh-pages` holds the web page that GitHub Pages serves at https://jacobk233811.github.io/MQuicker/. Its files are `index.html`, `styles.css`, `main.js`, `assets/`, `favicon.ico` and `.nojekyll`. Other branches: `MQuicker-minimal` is the zip that the two-step install scripts download (it differs from `main` only in `README.md` and the two update scripts — Check if that is still wanted); `revamp/open-issues` holds the next release in review; `launch/kit` holds launch notes.

## 2. How to add a new source site

On `main`, a new site is a small change inside `checker.py`, not a new file:

1. Open the series page of the site in a browser. Find the element that holds the newest chapter. Note its tag and class, the chapter number text, and the link.
2. Add the code to `source_methods` in `checker.py` with that class name. The code is case-sensitive. It is the string users type in `add()` and the string in the third field of `saved/list.txt`.
3. If the tag is not `a`, add the code to `source_elements` too.
4. If the chapter list appears only after JavaScript runs, add the code to `dynamic_sources`. `WebPage.process_current_page` must then recognize the page. Today it checks the page title for "Asura" or "InManga", and uses the WordPress rule (`WP`) for all other pages. Check this step for a site with a different layout.
5. Add the code and its domains to the README source list (`main:README.md`) and to the sites table on the site (`gh-pages:index.html`). Do both on the same day (section 3).
6. Test before release:
   - Run `python checker.py`. Use 5 Add Manga to add one test manga with the new source code. Use 1 Show All and check the chapter number and the link.
   - For a JavaScript site, check that the Qt window opens and prints "Loaded [chars] Dynamically".
   - Remove the test line from `saved/list.txt` and `saved/latest.txt` after the test. Both files are tracked in the repo.
   - `main` has no automated tests. On `revamp/open-issues`, the plug-in goes in `mquicker/sites/<name>.py`. That branch's `docs/MAINTAINER.md` lists what it must contain (`code`, `site`, `order`, `credit`, `dynamic`, the selectors, and `PLUGIN = <Class>()`). Save one search page, one chapter list page and one chapter page per site in `tests/fixtures/sites/`, and run `pytest`.

## 3. The site page and the README

The site is not built from the README. `gh-pages:index.html` is a hand-written page. It repeats facts from `main:README.md` in a different form (a table instead of a list; code cards instead of code blocks). It also has things the README does not: the revamp section, the two-step install scripts and the update steps.

Rule: when a fact changes, change it in both places, in the same day.

Facts that exist in both places:

- source codes and site domains: the README source list and the site sites table;
- the manual install steps and the Windows activate lines;
- the saved report name `saved/MMDDYY.txt`;
- menu items and function names;
- images and their alt text (the README uses `mcheck_ex.png`; the site has its own images with alt text).

Worked example: the asura domain.

- `main:README.md` lists `asurascans.com -> asura`.
- `saved/list.txt` links use `www.asurascans.com`.
- `revamp/open-issues` uses `asurascanz.com` in its README and in `mquicker/sites/asura.py`.
- So the site table lists `asurascans.com` for today's release, and the site note says that the revamp Asura plug-in targets `asurascanz.com`. Both domains exist. With a plain fetch on 2026-12-27, `asurascans.com` gave 403 (Cloudflare check) and `asurascanz.com` gave 200. Check which one the next release will use before it ships.
- To change this fact later, edit `README.md` on `main` and `index.html` on `gh-pages` in the same day.

## 4. Commands

Linux, manual install (same as the README):

```bash
git clone https://github.com/JacobK233811/MQuicker.git
cd MQuicker
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
python checker.py
```

Windows, manual install. In Command Prompt:

```
git clone https://github.com/JacobK233811/MQuicker.git
cd MQuicker
python3 -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python checker.py
```

In PowerShell use `.\.venv\Scripts\Activate.ps1` where Command Prompt uses `.venv\Scripts\activate`.

Windows two-step install (current release; the scripts are on the site page):

1. Run Step 1 in PowerShell. When it ends, close the window.
2. Open a new PowerShell window and run Step 2.
3. Start later with `powershell -ExecutionPolicy Bypass -File C:\MQuicker\WindowsSetUp\launch.ps1` or the "MQuicker - For Desktop" shortcut.

macOS (current release): after setup, `sh ~/launch.sh` starts the app.

Update today's release: `WindowsSetUp\update.ps1` on Windows, or `MacSetUp/update.sh`. Both replace `checker.py` with the copy from `raw.githubusercontent.com/JacobK233811/MQuicker/main/checker.py`.

Run the checker: from the MQuicker folder, with the environment active, run `python checker.py`.

Publish the page:

```bash
git checkout gh-pages
# edit index.html, then:
git add index.html
git commit -m "Update the site"
git push origin gh-pages
```

GitHub Pages builds from the `gh-pages` branch, folder `/`. A push starts a build that takes about 25 to 30 seconds. `styles.css` has cache-control max-age=600, so a browser can show the old CSS for up to 10 minutes. Check the live page with a plain fetch and compare it with the branch:

```bash
git fetch origin
curl -s -H 'Cache-Control: no-cache' https://jacobk233811.github.io/MQuicker/ -o /tmp/live.html
git show origin/gh-pages:index.html | cmp - /tmp/live.html && echo "live page matches the branch"
```

## 5. How to check a source domain by hand

Run a plain fetch and read the code:

```bash
curl -s -L -o /dev/null -m 20 -w '%{http_code} %{url_effective}\n' https://asurascans.com
```

- `200`: the site answers. Its HTML can still have changed, so the selectors can be wrong. Check the final URL too: on 2026-12-27, `zeroscans.com` returned 200 and its page says "We've moved to a new domain (zscans.com)".
- `301` or `302`: the site moved or redirects. With `-L`, read the final URL and the page.
- `403`: usually bot protection, not a dead site. On 2026-12-27, `asurascans.com`, `inmanga.com` and `lhtranslation.net` returned 403 with a Cloudflare "Just a moment..." page.
- `522`: Cloudflare cannot reach the site's server. On 2026-12-27, `leviatanscans.com` and `manganato.com` returned 522.
- `000`, or curl fails: no answer. On 2026-12-27, `pmscans.com`, `isekaiscanmanga.com`, `manhuascan.com`, `mangakakalot.tv` and `zscans.com` gave no answer from the machine used for the check. This can mean the site is down, or that the network blocks the request.

What to do for a 403 or no answer:

1. Open the page in a normal browser. If it loads for a person, the site is alive.
2. Run the plain fetch again later. Bot checks and origin errors often clear.
3. Do not change a domain or the source code because of a 403 or a timeout alone. A 403 does not prove the site is dead. A new domain can also have a new layout.
4. If the browser shows a new domain or a new layout, write down the date and what you saw. Update the README and the site table in the same day (section 3). Plan the code change for the new markup as a separate step.
5. Keep the date of every domain check in your notes. The notes above are from 2026-12-27. Check them again before you act on them.

## 6. Five common breakages

1. **A manga prints "The following comic did not load.", or shows `-1` / `0` as the newest chapter.** The site changed its HTML or blocks requests. Open the manga link in a browser. If the page loads, update the class in `source_methods` (and the tag in `source_elements`) in `checker.py`. Or add the manga again with another source (menu 5 Add Manga).
2. **The app ends at start with "No Internet Access", or asks "Connection to Internet Failed" after an action.** The app writes to a Google Sheet at start and after each action, so it needs internet. Reconnect and run it again. If `access/credentials.json` is missing, the app rebuilds it from `access/lock.json` and `access/key.key`. Check: the code catches a transport error only; a Google API rate limit or a revoked key may give a different error.
3. **The program stops with FileNotFoundError for `saved/list.txt` or `MQuicker_Mascot.txt`.** You are in the wrong folder. Run `cd MQuicker` first. Keep `saved/list.txt` and `saved/latest.txt` with the same number of lines, in the same order. Use 4 Change Current or 6 Primer to fix a mismatch.
4. **"Dynamic Websites Unable to Load."** WP, asura, Zero, MangaDex and InManga need PyQt5 and PyQtWebEngine. Run `pip install -r requirements.txt` in the active environment and start the checker again. Check: Linux may also need extra Qt system packages.
5. **Windows two-step Step 1 fails at the `Rename-Item` line.** The zip of branch `MQuicker-minimal` unpacks as `MQuicker-MQuicker-minimal`. The site copy of Step 1 uses that name, but `main`'s `WindowsSetUp/setup.ps1` still says `MangaNewChapter-MQuicker-minimal`. Rename the folder to `MQuicker` by hand and continue with Step 2. Check this on a real Windows machine; the manual install avoids Miniconda.

## Check items

These parts are not fully confirmed by the repo or by a test:

- Windows two-step Step 1 folder name: `main`'s `WindowsSetUp/setup.ps1` uses `MangaNewChapter-MQuicker-minimal`, but the zip branch is `MQuicker-minimal`. Test this on Windows.
- PyQt5 and PyQtWebEngine on a clean Linux machine: extra system packages may be needed (`requirements.txt` lists the pip packages only).
- The `MQuicker-minimal` branch as the source of the two-step zip: it differs from `main` only in `README.md` and the two update scripts. Decide if it is still the right source.
- The asura domain for the next release: `asurascans.com` in `main` and `saved/list.txt`; `asurascanz.com` in the revamp docs and plug-in.
- The domain fetch results in sections 3 and 5: checked with a plain fetch on 2026-12-27 only. Recheck them before you change anything.
