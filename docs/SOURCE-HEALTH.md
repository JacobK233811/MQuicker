# Source site health

Checked on 2026-12-27 for the 11 sources in `source_methods` in `checker.py` on `main`.

Two checks were run on the same day:

- **Plain fetch:** one `curl -s -L` fetch per home page and one per series page, with a 2 second pause between requests. No browser and no JavaScript. A 403 from Cloudflare ("Just a moment...") is bot protection, not proof that a site is closed. A 000 means no answer from the machine used for the fetch. This result is kept in the table below.
- **Browser:** a real Chrome page load with JavaScript on (cloud browser, no sign-in), for the nine sources the plain fetch could not confirm. Each page was given time to load and, for MangaDex, was scrolled. This check tells a dead site apart from a blocked one.

Read only: no site code was changed today. Any change to a domain or a selector needs Jacob's yes first.

## Results

| Site (source code) | Address used | Date checked | Plain fetch result | Browser result (real page load) | What to fix if it fails |
| --- | --- | --- | --- | --- | --- |
| Mangelo | manganato.com (home) | 2026-12-27 | Down: home returned 522 (Cloudflare cannot reach the server). No series page tested. | 522 "Connection timed out" page in the browser too. No manga page loads. | Check again later; the site is down at its server. Find a new domain if it stays down. |
| ReadMng | readmng.com (home), /the-scholars-reincarnation (series) | 2026-12-27 | Home 200. The series URL redirected to /secret-class/, an unrelated game page. /kingdom and /tales-of-demons-and-gods gave an autoindex page ("Index of /..."). The selector `a.chnumber` is not on any page reached. | Home loads with a notice: the owners cannot afford to run the site and are putting it up for sale; it may shut down. Manga links redirect to /secret-class/. `a.chnumber` not found (0). | Treat as unavailable. A new owner must be found first. Do not change the selector for a redirect page. |
| Kakalot | mangakakalot.tv, ww5.mangakakalot.tv (home) | 2026-12-27 | No answer (000) from here on both. DNS resolves. Selector `div.chapter-list` not tested. | mangakakalot.tv redirects to headlinelogic.com, a news portal. No manga page. | The domain no longer serves the manga site. Find the current Mangakakalot address first. Do not change code yet. |
| WP | pmscans.com (home) | 2026-12-27 | No answer (000) from here. | Not opened in the browser today. Check. | Check in a browser and from another network. |
| WP | manhuaplus.com (home, series /manga/tales-of-demons-and-gods/) | 2026-12-27 | 403 Cloudflare check on both. Selector `li.wp-manga-chapter` not tested. Check in a browser. | Not opened in the browser today. Check. | Open in a browser. If it loads for a person, the site is alive; retest another day. |
| WP | isekaiscanmanga.com (home) | 2026-12-27 | No answer (000) from here. | Not opened in the browser today. Check. | Check in a browser and from another network. |
| WP | mangaeffect.com (home, series /manga/spirit-farmer/) | 2026-12-27 | 200, but it redirects to www.mangaread.org. The old series link also lands on mangaread.org and has `li.wp-manga-chapter` (195 times). | Not opened in the browser today. Check. The redirect target (mangaread.org) was opened and works under MR. | Clearly moved to www.mangaread.org (already listed under MR). Suggested new address: www.mangaread.org. Needs Jacob's yes before the README or code changes. |
| WP | muheroacademia.com (home) | 2026-12-27 | 200, but it is a "domain may be for sale" page. No manga. | Not opened in the browser today. Check. | Remove it from the README list, or replace it with a working WordPress site. Needs Jacob's yes. |
| WP | mangalogy.com (home) | 2026-12-27 | 403 Cloudflare ("Attention Required!"). Selector not tested. Check in a browser. | Not opened in the browser today. Check. | Open in a browser and retest another day. |
| WP | manhwaworld.com (home) | 2026-12-27 | 200, but only a JavaScript redirect page ("Loading..."). No content in a plain fetch. Check in a browser. | Not opened in the browser today. Check. | Open in a browser. If it loads, test the selector `li.wp-manga-chapter` there. |
| MR | mangaread.org (home, series /manga/the-great-mage-returns-after-4000-years/) | 2026-12-27 | Home 200. Series page 200 with `li.wp-manga-chapter` (288 times). | Home 200 and series page 200 in the browser. Title "Read The Great Mage Returns After 4000 Years - manga Online in English". `li.wp-manga-chapter` present (288 times). | Works today. No fix. |
| MR | mangaeffect.com (home, series /manga/spirit-farmer/) | 2026-12-27 | 200, redirects to www.mangaread.org; series page has `li.wp-manga-chapter` (195 times). | Not opened in the browser today. Check. | Works through the redirect. Suggested new address: www.mangaread.org. Needs Jacob's yes. |
| lh | lhtranslation.net (home, series /manga/the-new-lh-website-and-you/) | 2026-12-27 | 403 Cloudflare check on both. Selector `a.chapter` not tested. Check in a browser. | Loads 200 in the browser (Cloudflare passes). Title "The new LH website and you! – LHTranslation". Chapter list present as `li.wp-manga-chapter` (3) and chapter links (3). `a.chapter` is absent (0). The manga list has 1 result only, a post from 2021. | The site is live but has no real series. The layout is now WordPress manga (`li.wp-manga-chapter`). Update the selector if the site resumes; no code change today. |
| asura | asurascans.com (home, series /manga/4569947261-solo-leveling/) | 2026-12-27 | 403 Cloudflare check on both. Selector `div.eph-num` not tested. Check in a browser. | Loads 200 and redirects to /comics/solo-leveling-6e0e08db. Title "Solo Leveling \| Asura Scans". Chapter list present: 203 links to /comics/<slug>/chapter/<n>. `div.eph-num` absent (0). | The site works; the layout changed. Update the selector to the /chapter/ links (code change for later). asurascanz.com still has the old layout. |
| Zero | zscans.com (home) | 2026-12-27 | No answer (000, timeout) from here. Selector `div.col-md-6 col-12` not tested. | Browser timed out (no page after 45 s). | The site does not answer. Check later or find a new domain. |
| Zero | leviatanscans.com (home) | 2026-12-27 | Down: 522 (Cloudflare cannot reach the server). | 522 "Connection timed out" page in the browser too. | The site is down at its server. Check later or find a new domain. |
| ManhuaScan | manhuascan.com (home) | 2026-12-27 | No answer (000) from here. Selector `span.title` not tested. | Browser redirects to headlinelogic.com, a news portal. No manga page. | The domain no longer serves the manga site. Find the current address first. |
| MangaDex | mangadex.org (home, /title/a2c1d849-af05-4bbc-b2a7-866ebb10331f/) | 2026-12-27 | 200 for both, but the pages are JavaScript app shells; `span.chapter-link` is not in the plain HTML (0 times). The public API answered 200 with a chapter list. Check in the app or a browser. | Title page loads after JavaScript: "One Piece (Official Colored) - MangaDex". Chapter list appears: 96 links `a.chapter-grid` to /chapter/<uuid>; the chapter text is in `span.chapter-link` inside each. The first load hit a proof-of-work check (/edge/challenge, "POWBlock: Invalid or expired challenge. Retry"); a retry loaded the page. | The site works with JavaScript. Use a MangaDex branch in `process_current_page` that reads `a.chapter-grid` links and `span.chapter-link` text. Code change for later. |
| InManga | inmanga.com (home, series /ver/manga/One-Piece/1202/<uuid>) | 2026-12-27 | Home 200; series URL and reader URL 403 Cloudflare check. Selector `a.list-group-item custom-list-group-item ` not tested. Check in a browser. | Home loads: "Manga Online - InManga". /ver/manga/One-Piece gives a 404. Reader page /ver/manga/One-Piece/1202/<uuid> loads 200: "Manga One Piece 1,202 Online - InManga". Chapter list appears after JavaScript in `<select id="ChapList" class="form-control ChapterListClass">` with 1204 `<option>` entries. The expected class `list-group-item custom-list-group-item` is absent (0); the only list-group item is one series link `a.list-group-item`. | The site works with JavaScript. Read chapter numbers from `select#ChapList`. The series URL /ver/manga/<Name> is a 404 today, so use a chapter URL. Code change for later. |

## MangaDex and InManga: chapter list after JavaScript

- **MangaDex: yes.** After the page loads, the chapter rows are `a.chapter-grid` links to `/chapter/<uuid>`. The chapter number and title are in a `span.chapter-link` inside each row. The page can first show a proof-of-work check ("POWBlock"); a retry loaded it.
- **InManga: yes.** The chapter list is a `<select id="ChapList" class="form-control ChapterListClass">` with one `<option>` per chapter (1204 on One Piece). No `a.list-group-item custom-list-group-item` was found.

## Suggested new addresses (need Jacob's yes)

- **mangaeffect.com -> www.mangaread.org.** The old domain redirects to mangaread.org, and the chapter list on the new page uses the class the app expects (`wp-manga-chapter`). mangaread.org is already listed under MR.
- **asurascans.com -> asurascanz.com (option only).** The plain fetch suggested asurascanz.com because asurascans.com gave 403. The browser check shows asurascans.com loads fine from a browser; the 403 was Cloudflare bot protection. asurascans.com now uses a new layout (links to /comics/<slug>/chapter/<n>, no `div.eph-num`). asurascanz.com still has the old layout with `div.eph-num` (433 times). Use asurascanz.com if Jacob does not want to change the selector. Needs his yes before any README, `saved/list.txt` or code change.
- **Kakalot and ManhuaScan:** no new address found. Both domains redirect to headlinelogic.com, an unrelated news portal. Check in a browser from another network.

## Count on 2026-12-27

Plain fetch only: 2 of 11 (WP, MR). That result is kept above.

After the browser check: **6 of 11 sources work in a browser**:

- **WP:** works; `li.wp-manga-chapter` is present on mangaread.org, where mangaeffect.com redirects.
- **MR:** works; the mangaread.org series page loads and has `li.wp-manga-chapter` (288).
- **lh:** loads in the browser; the chapter list is there as `li.wp-manga-chapter`, but the site has only one 2021 post and the app's `a.chapter` selector is gone.
- **asura:** asurascans.com loads and has a chapter list, but the layout changed (203 /chapter/ links, no `div.eph-num`). asurascanz.com still matches `div.eph-num`.
- **MangaDex:** loads after JavaScript; the chapter list is in `a.chapter-grid` / `span.chapter-link`. The first load can hit a proof-of-work check.
- **InManga:** loads after JavaScript; the chapter list is in `select#ChapList`. The series URL /ver/manga/<Name> is a 404.

Only WP and MR match the selector the code uses today. Four more (lh, asura, MangaDex, InManga) load in a browser but need a selector update.

**Look dead (5):** Mangelo (522 in the browser), ReadMng (notice: up for sale; series links redirect), Kakalot (redirects to headlinelogic.com), Zero (zscans.com times out, leviatanscans.com 522), ManhuaScan (redirects to headlinelogic.com).

## What to fix, one line per site

- Mangelo: no code fix today; the site is down (522). Check later or find a new domain.
- ReadMng: no code fix; the site is for sale. Wait for a new owner.
- Kakalot: no code fix yet; find the current Mangakakalot address.
- WP: keep the selector; remove or replace muheroacademia.com (for sale) and use mangaread.org for the mangaeffect.com links.
- MR: no fix; mangaread.org works.
- lh: change the selector from `a.chapter` to `li.wp-manga-chapter` when the site has real series again.
- asura: change the selector to the /chapter/ links on asurascans.com, or use asurascanz.com with the current `div.eph-num` selector; Jacob's yes first.
- Zero: no code fix; both domains are down. Check later or find a new domain.
- ManhuaScan: no code fix; find the current address.
- MangaDex: add a MangaDex branch in `process_current_page` that reads `a.chapter-grid` links and `span.chapter-link` text.
- InManga: read the chapter list from `select#ChapList` options instead of `a.list-group-item custom-list-group-item`.

## Check items

These parts were not confirmed:

- The browser check used the cloud browser (Chrome with JavaScript), not the app's Qt window.
- WP domains not reopened in the browser today: pmscans.com, manhuaplus.com, isekaiscanmanga.com, muheroacademia.com, mangalogy.com, manhwaworld.com, and mangaeffect.com. Their plain fetch result stands. Check them in a browser.
- MangaDex's proof-of-work check can appear or pass depending on the visit.
- 522 and timeout results (manganato.com, leviatanscans.com, zscans.com) can vary by time and network.
- No sign-in and no paywall were used or seen.
- All results are from 2026-12-27 only. Check them again before you change any domain or selector.
