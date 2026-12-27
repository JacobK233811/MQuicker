# Source site health

Checked on 2026-12-27 for the 11 sources in `source_methods` in `checker.py` on `main`.

How this was checked: one plain `curl -s -L` fetch per home page and one per series page, with a 2 second pause between requests. No browser and no JavaScript were used. A 403 from Cloudflare ("Just a moment...") is bot protection, not proof that a site is closed. A 000 means no answer from the machine used for the check.

Read only: no site code was changed today. Any change to a domain or a selector needs Jacob's yes first.

## Results

| Site (source code) | Address used | Date checked | Result | What to fix if it fails |
| --- | --- | --- | --- | --- |
| Mangelo | manganato.com (home) | 2026-12-27 | Down: home returned 522 (Cloudflare cannot reach the server). No series page tested. | Check in a browser. If it is still down, look for a new domain. Do not change code from a 522 alone. |
| ReadMng | readmng.com (home), /the-scholars-reincarnation (series) | 2026-12-27 | Home 200. The series URL redirected to /secret-class/, an unrelated game page. /kingdom and /tales-of-demons-and-gods gave an autoindex page ("Index of /..."). The selector `a.chnumber` is not on any page reached. Check in a browser. | Series URLs or server routing may have changed. Open one manga in a browser, then update the link format or the selector. |
| Kakalot | mangakakalot.tv, ww5.mangakakalot.tv (home) | 2026-12-27 | No answer (000) from here on both. DNS resolves. Selector `div.chapter-list` not tested. Check from another network. | Check in a browser and from another network. If the domain moved, find the new address first. |
| WP | pmscans.com (home) | 2026-12-27 | No answer (000) from here. | Check in a browser and from another network. |
| WP | manhuaplus.com (home, series /manga/tales-of-demons-and-gods/) | 2026-12-27 | 403 Cloudflare check on both. Selector `li.wp-manga-chapter` not tested. Check in a browser. | Open in a browser. If it loads for a person, the site is alive; retest another day. |
| WP | isekaiscanmanga.com (home) | 2026-12-27 | No answer (000) from here. | Check in a browser and from another network. |
| WP | mangaeffect.com (home, series /manga/spirit-farmer/) | 2026-12-27 | 200, but it redirects to www.mangaread.org. The old series link also lands on mangaread.org and has `li.wp-manga-chapter` (195 times). | Clearly moved to www.mangaread.org (already listed under MR). Suggested new address: www.mangaread.org. Needs Jacob's yes before the README or code changes. |
| WP | muheroacademia.com (home) | 2026-12-27 | 200, but it is a "domain may be for sale" page. No manga. | Remove it from the README list, or replace it with a working WordPress site. Needs Jacob's yes. |
| WP | mangalogy.com (home) | 2026-12-27 | 403 Cloudflare ("Attention Required!"). Selector not tested. Check in a browser. | Open in a browser and retest another day. |
| WP | manhwaworld.com (home) | 2026-12-27 | 200, but only a JavaScript redirect page ("Loading..."). No content in a plain fetch. Check in a browser. | Open in a browser. If it loads, test the selector `li.wp-manga-chapter` there. |
| MR | mangaread.org (home, series /manga/the-great-mage-returns-after-4000-years/) | 2026-12-27 | Home 200. Series page 200 with `li.wp-manga-chapter` (288 times). | Works today. No fix. |
| MR | mangaeffect.com (home, series /manga/spirit-farmer/) | 2026-12-27 | 200, redirects to www.mangaread.org; series page has `li.wp-manga-chapter` (195 times). | Works through the redirect. Suggested new address: www.mangaread.org. Needs Jacob's yes. |
| lh | lhtranslation.net (home, series /manga/1/) | 2026-12-27 | 403 Cloudflare check on both. Selector `a.chapter` not tested. Check in a browser. | Open in a browser and retest another day. |
| asura | asurascans.com (home, series /manga/4569947261-solo-leveling/) | 2026-12-27 | 403 Cloudflare check on both. Selector `div.eph-num` not tested. Check in a browser. | Open in a browser. A working address was found: asurascanz.com. Suggested new address: asurascanz.com (see below). Needs Jacob's yes. |
| Zero | zscans.com (home) | 2026-12-27 | No answer (000, timeout) from here. Selector `div.col-md-6 col-12` not tested. | Check in a browser and from another network. |
| Zero | leviatanscans.com (home) | 2026-12-27 | Down: 522 (Cloudflare cannot reach the server). | Check in a browser. Do not change code from a 522 alone. |
| ManhuaScan | manhuascan.com (home) | 2026-12-27 | No answer (000) from here. Selector `span.title` not tested. | Check in a browser and from another network. |
| MangaDex | mangadex.org (home, /title/a2c1d849-af05-4bbc-b2a7-866ebb10331f/) | 2026-12-27 | 200 for both, but the pages are JavaScript app shells; `span.chapter-link` is not in the plain HTML (0 times). The public API answered 200 with a chapter list. Check in the app or a browser. | Test in the app's Qt window or a browser. The main app loads MangaDex with JavaScript. |
| InManga | inmanga.com (home, series URL) | 2026-12-27 | 403 Cloudflare check on both. Selector `a.list-group-item custom-list-group-item ` not tested. Check in a browser. | Open in a browser and retest another day. |

## Suggested new addresses (need Jacob's yes)

- **mangaeffect.com -> www.mangaread.org.** The old domain now redirects to mangaread.org, and the chapter list on the new page uses the class the app expects (`wp-manga-chapter`). mangaread.org is already listed under MR.
- **asurascans.com -> asurascanz.com.** asurascans.com gave 403 Cloudflare today. asurascanz.com gave 200 on the home page and on /manga/eleceed/; the page title contains "Asura Scans" and the page has `div.eph-num` (433 times), the class `source_methods["asura"]` uses. This matches the revamp branch, which already targets asurascanz.com. Both domains exist, so this is not a confirmed move. Do not change the README, `saved/list.txt` links or code until Jacob says yes.

## Count on 2026-12-27

Confirmed working today: 2 of 11 sources.

- **MR:** mangaread.org works (home and series page, selector present).
- **WP:** the selector works on mangaread.org, which is where mangaeffect.com now redirects. The other WP domains in the README are blocked (403), gave no answer, or are parked.

Need attention or a browser check (9): Mangelo, ReadMng, Kakalot, lh, asura, Zero, ManhuaScan, MangaDex, InManga.

## Check items

These parts were not confirmed from this machine:

- All 403 results (manhuaplus.com, mangalogy.com, lhtranslation.net, asurascans.com, inmanga.com) and the 000 results (mangakakalot.tv, ww5.mangakakalot.tv, pmscans.com, isekaiscanmanga.com, zscans.com, manhuascan.com): a browser and another network are needed to tell a dead site from one that blocks this machine.
- ReadMng series pages: they loaded but gave the wrong page here. The real behaviour in a browser is not confirmed.
- MangaDex and InManga selector: both need a browser or the app's Qt window, because the chapter list is drawn by JavaScript. manhwaworld.com is the same.
- asurascanz.com: the home page and one series page were checked with a plain fetch only. The app's Qt path was not run.
- The 522 pages (manganato.com, leviatanscans.com): Cloudflare showed its origin error page. A browser would show the same code.
- All results are from 2026-12-27 only. Check them again before you change any domain or selector.
