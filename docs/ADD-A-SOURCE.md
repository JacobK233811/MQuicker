# Add a source site

This guide is for adding the next manga source to the site plug-in pattern in
`mquicker/sites/`. It uses the tree of pull request #48
(`merge/revamp-into-main`, head `40542d6`) because that pattern is not on
`main` yet.

On `main` today, `source_finder.py` holds three chapter finder functions
(`asura_chapter_links`, `mangadex_chapter_links`, `inmanga_chap_list`) and
`checker.py` calls them from branches. `source_finder.py` does not use the
plug-in pattern. CHECK: if you meant a different branch or a newer plan,
confirm it before you follow this guide.

On `main` today, the old steps are in `docs/MAINTAINING.md` section 2: add the
code to `source_methods` and `source_elements` in `checker.py`, add it to
`dynamic_sources` if the page needs JavaScript, and add a branch in
`WebPage.process_current_page` for a new page shape.

## 1. The shape of a site plug-in today

Worked example: `mquicker/sites/readmng.py` on PR #48.

```python
"""Site plug-in for readmng.com."""

from .base import SitePlugin


class ReadMngPlugin(SitePlugin):
    code = "ReadMng"
    site = "readmng.com"
    order = 2
    credit = "ReadMng"
    search_url = "https://www.readmng.com/search?q={query}"
    search_selector = "div.list-category h2 a"
    chapter_selector = "a.chnumber"
    page_selector = "div#vungdoc img"


PLUGIN = ReadMngPlugin()
```

How it fits:

- Path: one module per site in `mquicker/sites/`. The registry in
  `mquicker/sites/__init__.py` loads every module except `base` and reads its
  module-level `PLUGIN` (lines 15 to 22). The plug-in is stored under
  `PLUGIN.code`. A module with no `PLUGIN` or an empty `code` is ignored.
- Base class: `SitePlugin` in `mquicker/sites/base.py` line 80. It does the
  shared HTML work with CSS selectors, so a selector-only file like
  `readmng.py` needs no methods of its own.
- The three jobs (methods) each plug-in must have. The base class provides all
  three, so a selector-only file inherits them:
  - `search(self, title, get=None)` at `base.py` line 120. Returns a list of
    `Series(title, url, source)`.
  - `list_chapters(self, url, get=None)` at `base.py` line 161. Returns a list
    of `Chapter(number, url, group)`, newest first. Raises `ScrapeError` if
    the page has no chapter list.
  - `chapter_pages(self, url, get=None)` at `base.py` line 200. Returns a list
    of reader page image URLs.
  - Each job takes `get=None` so a test can pass a fake reader that returns a
    saved page (`docs/ARCHITECTURE.md` lines 76 to 78). Without `get`, the
    plug-in uses `requests`, or the optional PyQt5 page loader when
    `dynamic = True` (`base.py` lines 101 to 110).
- Required attributes on the class (`base.py` lines 87 to 96):
  - `code`: the case-sensitive source code stored in `saved/list.txt` and the
    data files. It must be non-empty and unique. `sites.get(code)` looks it up
    (`__init__.py` lines 39 to 44).
  - `site`: short site name (shown in the source menu per
    `docs/ARCHITECTURE.md` line 86).
  - `order`: place in the source menu. The menu sorts by `(order, code)`
    (`__init__.py` line 26).
  - `credit`: fallback group name when the chapter entry has no group
    (`base.py` line 148).
  - `dynamic`: `True` loads the page through the optional PyQt5 browser.
    Default is `False`.
  - `search_url`: search URL template with `{query}`.
  - `search_selector`: CSS selector for search result links.
  - `chapter_selector`: CSS selector for chapter entries.
  - `group_selector`: optional CSS selector for the scanlation group inside a
    chapter entry.
  - `page_selector`: CSS selector for the page images on a chapter page.
- Module level: `PLUGIN = <Class>()`. The registry imports the module and
  takes this object (`__init__.py` lines 19 to 22).
- Optional overrides: override `search`, `list_chapters`, `chapter_pages`, or
  `adjust_latest(chapter, get=None)` (base line 157) when selectors are not
  enough (`docs/MAINTAINER.md` lines 111 to 114). Example:
  `mquicker/sites/asura.py` overrides `list_chapters` (lines 24 to 59) to read
  the number from `span.epcur.epcurlast` and the link from `div.inepcx a`.
  `mquicker/sites/mangelo.py` overrides `adjust_latest` to step back one
  chapter for an "academia" teaser link. `mquicker/sites/mangadex.py`
  overrides all three jobs to use the MangaDex API.
- Error rule: raise `ScrapeError` with a short message when a page cannot be
  loaded or understood. Do not print or ask questions (`base.py` lines 1 to
  14, `docs/ARCHITECTURE.md` lines 80 to 81). `fetch_html` raises
  `ScrapeError` for network errors and for HTTP status 400 or higher
  (`base.py` lines 51 to 78).

## 2. Steps

1. **Create the plug-in file.** Add `mquicker/sites/<name>.py`. Copy the
   `readmng.py` shape. Set the attributes and add `PLUGIN = <Class>()`.
   Existing files use the lower-case code as the file name (`readmng.py` for
   `ReadMng`, `wp.py` for `WP`). The registry does not read the file name as
   the code; it reads `PLUGIN.code`. Keep `code` unique: a second plug-in with
   the same code replaces the first in `_REGISTRY` (`__init__.py` line 22).

2. **Add it to the finder map.** CHECK: no finder map exists in the plug-in
   pattern. The registry `_discover()` scans the folder with
   `pkgutil.iter_modules(__path__)` when `mquicker.sites` is imported
   (`mquicker/sites/__init__.py` lines 15 to 26). No second edit is needed.
   `docs/MAINTAINER.md` lines 105 to 106 says: "Run `pytest`. The registry
   finds the new file on its own. No change is needed in the app."
   `docs/ARCHITECTURE.md` line 114 says: "No change is needed in
   `reporting.py`, `personalize.py`, or the registry." If "finder map" means
   another table in another branch or plan, confirm that before you edit it.

3. **Add a checker branch.** CHECK: no per-site branch exists in the plug-in
   pattern. On PR #48, `checker.py` is a short entry point that calls
   `mquicker.cli.main`. A search for `source_finder` in `checker.py` and
   `mquicker/` returns no hits. A search for site codes in `mquicker/`
   outside `mquicker/sites/` also returns no hits. When a site needs special
   parsing, override a job method or `adjust_latest` in the plug-in file.
   The old flow on `main` does have checker branches: `checker.py` calls
   `source_finder.asura_chapter_links`, `source_finder.mangadex_chapter_links`
   and `source_finder.inmanga_chap_list` in `manga_strip` (lines 295 to 298)
   and in `WebPage.process_current_page` (lines 457 to 475). CHECK whether the
   next site needs any branch; the plug-in pattern shows none.

4. **Add a saved HTML test.** Put three saved pages in
   `tests/fixtures/sites/` and add the code to the order test. The rule is in
   section 3.

5. **Add it to the health doc.** Add one row to the "Results" table in
   `docs/SOURCE-HEALTH.md` (header at line 16). The columns are: Site (source
   code), Address used, Date checked, Plain fetch result, Browser result
   (real page load), What to fix if it fails, Matches the code now. Add the
   source to the prose too:
   - line 71, the counts line ("Matches the code now: 5 of 11");
   - line 73, the "Look dead" list;
   - lines 75 to 87, the one-line list under "What to fix, one line per
     site";
   - line 3, which says "the 11 sources in `source_methods` in `checker.py`
     on `main`".

   Lines 3 and 71 and the `source_methods` text describe the old `main` flow
   and will be stale after PR #48. CHECK the exact wording to use. If you
   checked a domain by hand, also add or update `docs/ADDRESS-CHECKS.md`
   (linked at `SOURCE-HEALTH.md` line 12). The health doc has no written add
   rule; the table and the counts are the visible pattern.

6. **Bump the README site list.** After PR #48, `README.md` has a
   `| Code | Websites |` table in source-menu order at lines 157 to 170. Add
   one row for the new code and its domains. Add ` (JavaScript)` at the end
   of the Websites cell when `dynamic = True`, as the WP, MR, asura,
   asurascans, Zero and InManga rows do. Update the status line at line 175
   that lists the working and non-working sources. On `main` today the list
   is the `<ul>` list at `README.md` lines 50 to 62, with the status line at
   line 64. `docs/MAINTAINING.md` section 3 says to update the README list
   and the `gh-pages` sites table on the same day. CHECK the `gh-pages` table
   and edit it only when Jacob asks; this guide does not change it. On `main`
   today, the README Source list must match the keys of `source_methods` in
   `checker.py`. Run `python -m unittest tests.test_readme_sources -v` after
   you edit either list; section 6 gives the rule. After PR #48, no test ties
   the README table to the `mquicker/sites/` registry; the README table is a
   hand edit there (CHECK).

## 3. Saved HTML test rule

Plug-in pattern (PR #48):

- Where the fixtures live: `tests/fixtures/sites/` (`tests/test_sites.py`
  line 9).
- Names: `<plugin.code.lower()>_search.<ext>`,
  `<plugin.code.lower()>_chapters.<ext>`, and
  `<plugin.code.lower()>_chapter.<ext>`. The `fixture()` helper checks
  `.html` first, then `.json` (`tests/test_sites.py` lines 34 to 39). Existing
  files use `.html`; MangaDex uses `.json`.
- `tests/test_sites.py` runs three parametrized tests for every registered
  plug-in automatically, with test id equal to `plugin.code` (lines 64 to
  92):
  - `test_search_uses_saved_page`: `plugin.search("Demo Story", get=...)`
    returns at least one match. The first title is `Demo Story`, the first
    URL starts with `http`, and its source equals `plugin.code`.
  - `test_list_chapters_uses_saved_page`: chapter numbers are `["31", "30"]`,
    every URL starts with `http`, and every group is non-empty. The series
    URL is `https://example.com/series` unless the code is in `SERIES_URLS`
    (lines 10 to 12).
  - `test_chapter_pages_uses_saved_page`: exactly 2 page URLs. Each starts
    with `http` and ends with `.jpg`, `.jpeg`, `.png`, or `.webp`. The
    chapter URL is `https://example.com/chapter-31` unless the code is in
    `CHAPTER_URLS` (lines 13 to 15).
- The three saved pages are copies of pages from the real site, saved as
  text. The tests pass a fake reader (`page_get`, lines 25 to 31) and do not
  use the network.
- Add the new code to the hard-coded list in
  `test_registry_lists_sites_in_menu_order` (`tests/test_sites.py` lines 42
  to 56), in menu order (`order`, then `code`). This test fails until the
  code is added.
- Run only the new tests from the repo folder:

  ```bash
  pytest tests/test_sites.py -k "<Code>" -v
  ```

  The test ids are `plugin.code`, so `-k` selects the three parametrized
  tests for the code (CHECK the exact ids in your pytest output). `pytest` is
  in `requirements-dev.txt` (`pytest>=8.0`). Install it with
  `pip install -r requirements-dev.txt` (`README.md` lines 199 to 206). Run
  the full suite with `pytest`.
- If the site needs a different series or chapter URL than the example ones,
  add the code and URL to `SERIES_URLS` or `CHAPTER_URLS` (lines 10 to 15),
  as MangaDex does.

Old flow on `main` today:

- Fixtures live in `tests/fixtures/` with free names such as
  `asura_new.html`, `asura_old.html`, `mangadex_chapters.html` and
  `inmanga_chap_list.html`.
- Tests are in `tests/test_chapter_shapes.py` (classes `AsuraShapeTests`,
  `MangaDexShapeTests` and `InMangaShapeTests`).
- Run only the new test from the repo folder:

  ```bash
  python -m unittest tests.test_chapter_shapes.<Class>.<test_name> -v
  ```

  Run all the shape tests with `python -m unittest discover -s tests -v`
  (`docs/SOURCE-HEALTH.md` line 44). CHECK the exact `unittest` path against
  your Python setup.
- CHECK: the old flow has no written fixture naming rule; the names above are
  only the ones in the repo.

## 4. Two real failures to avoid

### A site that redirects to another domain

Kakalot: `mangakakalot.tv` and `ww5.mangakakalot.tv` redirect to
`headlinelogic.com`, a news portal. In the browser the page returns 200 but
has no manga page and `div.chapter-list` is absent (`docs/SOURCE-HEALTH.md`
line 20; `docs/ADDRESS-CHECKS.md`). ManhuaScan also redirects to
headlinelogic.com (`SOURCE-HEALTH.md` line 34). The ReadMng series URL
redirected to `/secret-class/`, an unrelated game page (`SOURCE-HEALTH.md`
line 19).

What to avoid:

- Do not trust a 200 status alone. Check the final URL and the page content.
  A 200 page on another domain is not the source.
- Plain `fetch_html` follows redirects and returns the final response URL
  (`base.py` lines 51 to 78). The selectors then run on the new page and find
  nothing. The dynamic path returns the input `url`, not the final URL
  (`base.py` line 107).
- Do not write selectors for a redirect page. `docs/SOURCE-HEALTH.md` line 19
  says: "Do not change the selector for a redirect page." Find the current
  address first (`SOURCE-HEALTH.md` lines 78 to 79).

### A site that answers 403 to one address but 200 to another

Asura, checks on 2026-12-27. A plain fetch to `asurascans.com` gave 200 on the
home page, then 403 on the series page `/comics/solo-leveling-6e0e08db` and
the chapter page `/comics/solo-leveling-6e0e08db/chapter/1` (Cloudflare
"Just a moment..."). The same pages load with 200 in a real browser: 203
chapter links and 22 chapter images (`docs/ADDRESS-CHECKS.md` line 31).
`asurascanz.com` gave 200 on the home, series and chapter pages with plain
HTTP. The series page has 206 real chapter links and a hidden template that
comes first (`docs/ADDRESS-CHECKS.md` line 32). The later `docs/asura-compare`
check (`e79dca8`) found the same split and calls `asurascanz.com` the better
default today.

The two check docs differ on the one-address pick: `docs/ADDRESS-CHECKS.md` in
PR #48 recommends `asurascans.com` if only one address is kept, and
`docs/asura-compare` recommends `asurascanz.com`. The choice is Jacob's and is
still open (`docs/MERGE-ORDER.md` section 3). Do not change it as part of
adding a source.

What to avoid:

- Do not call a site dead from one 403. A 403 from Cloudflare on a plain
  request can be bot protection (`docs/SOURCE-HEALTH.md` line 7;
  `docs/MAINTAINING.md` lines 119 and 127).
- `fetch_html` raises `ScrapeError("site returned HTTP 403")` for status 400
  or higher (`base.py` lines 51 to 78). Check the page in a real browser with
  JavaScript on.
- For a site that needs JavaScript, set `dynamic = True` so the plug-in loads
  the page through PyQt5 (`base.py` lines 101 to 110).
- Do not change a domain or a selector because of one 403 or timeout
  (`docs/MAINTAINING.md` line 127).

## 5. Checklist before the plug-in goes near main

Tick all six lines before the plug-in goes near `main`:

- [ ] `mquicker/sites/<name>.py` has a `SitePlugin` subclass, a module-level `PLUGIN`, a unique case-sensitive `code`, and the selectors or overrides it needs.
- [ ] `search`, `list_chapters` (newest first) and `chapter_pages` pass on saved pages, and `list_chapters` raises `ScrapeError` when no chapter list is found.
- [ ] Three fixtures in `tests/fixtures/sites/` (`<code.lower()>_search`, `<code.lower()>_chapters`, `<code.lower()>_chapter`; `.html` or `.json`) are added, the code is in `test_registry_lists_sites_in_menu_order`, and `pytest tests/test_sites.py -k "<Code>"` passes.
- [ ] A live check in a real browser with JavaScript on shows the final URL is the same site (no redirect to another domain) and the chapter list and chapter page load (CHECK: run the live check).
- [ ] `README.md` "Supported sources" has the new row in menu order (with `(JavaScript)` if `dynamic = True`) and the status line; `docs/SOURCE-HEALTH.md` has the new row and counts; `docs/ADDRESS-CHECKS.md` has the address check if one was done; Jacob approved the domain choice (CHECK).
- [ ] Full `pytest` passes and `git status` lists only this source's files; no domain or site table change is mixed in without Jacob's yes (CHECK before merge).

## 6. The README source test on main

`tests/test_readme_sources.py` on `main` closes the gap between the README
Source list and the source list in the code. It reads two things:

- `README.md`: the `<ul>` list under the `### Source` heading (lines 49 to
  62). Each line has the form `<domains> -> <code>`. The test takes the code
  after `->`.
- `checker.py`: the keys of the `source_methods` dictionary (lines 48 to 54).
  The test reads the file with `ast` and does not import `checker.py`.

It fails when a code is in one list and not the other. The failure message is
one line and names the code and the side:

- `README.md Source list is missing: <Code>`
- `checker.py source_methods is missing: <Code>`

If both sides lack a code, the message puts both parts on the same line,
separated by `; `. The test checks code names only. It does not check domains,
order, or links.

Run only this test from the repo folder:

```bash
python -m unittest tests.test_readme_sources -v
```

Run the whole suite with `python -m unittest discover -s tests -v`. The suite
needs the packages in `requirements.txt` (at least `beautifulsoup4` for
`tests/test_chapter_shapes.py`; CHECK your local setup).

The step this adds to this guide: in step 6, when you bump the README Source
list on `main`, add the same code to `source_methods` in `checker.py` (or the
other way around), then run this test. A code in `saved/list.txt` or the menu
with no README line now fails the suite.

This test follows `main`'s current `source_methods` structure. PR #48 replaces
`source_methods` with the `mquicker/sites/` registry. After PR #48 is merged,
the test will find no `source_methods` dictionary and fail. Update it to read
the registry codes (`mquicker.sites.codes()`) in the same change (CHECK).

## CHECK items in this guide

- The plug-in pattern is on PR #48 only. `source_finder.py` does not use it. Confirm the target branch.
- Step 2: no finder map exists in the code. The registry auto-discovers the file. Confirm if "finder map" meant another table.
- Step 3: no checker branch exists in the plug-in pattern. The old `main` flow has checker branches. Confirm if the next site needs one.
- Step 5: the health doc has no written add rule. Lines 3 and 71 refer to the old `main` flow and need new wording.
- Step 6: on `main`, `tests/test_readme_sources.py` ties the README Source list to `checker.py` `source_methods`. After PR #48, no test ties the README table to the `mquicker/sites/` registry; update the test then. The `gh-pages` site table edit is not checked here.
- Section 3: the old flow has no written fixture naming rule. Confirm the exact `pytest -k` ids and the `unittest` path in your setup.
- Section 4: the asura one-address pick is open. This guide does not change any domain.
