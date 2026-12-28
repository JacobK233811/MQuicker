# Address checks for Kakalot, Zero and asura

Checked on 2026-12-27. This closes the three domain questions left open in
[docs/SOURCE-HEALTH.md](SOURCE-HEALTH.md).

Read only: no code, selector, list or page text was changed.

## Method

- **Plain request:** `curl -s -L -m 25` with a Chrome user agent, from the cloud VM.
  A 000 means no answer from this machine. A 522 or 525 is a Cloudflare error page
  (the server behind Cloudflare did not answer or its SSL handshake failed).
- **Real browser:** cloud Chrome with JavaScript on, no sign-in. Each page was given
  time to load. The check recorded the final URL, the title, the page text, and
  counts of the selectors used by the source code.
- **Finder test:** page HTML saved from the browser was put through
  `source_finder.asura_chapter_links` and through the first-match `div.eph-num`
  rule in `checker.py` on `main`.

## Results

| Source | Address (where it is listed) | Plain request | Real browser | Chapter list | Advice |
| --- | --- | --- | --- | --- | --- |
| Kakalot | mangakakalot.tv (main `README.md` line 53, page) | 000, no answer. DNS gives 162.4.84.215. | 200, but lands on `headlinelogic.com` ("HeadlineLogic News Portal"). `div.chapter-list` 0, chapter links 0. | No. Not a manga page. | No fix. The address goes to a news site. |
| Kakalot | www.mangakakalot.tv | 000, no answer. | Not opened on its own. Same DNS address as above. | No. | No fix. |
| Kakalot | ww5.mangakakalot.tv (host that `checker.py` lines 299-300 use to build links) | 000, no answer. | 200, lands on `headlinelogic.com`. `div.chapter-list` 0. | No. | No fix. Same redirect as `mangakakalot.tv`. |
| Kakalot | mangakakalot.com, www.mangakakalot.com (revamp plug-in `mquicker/sites/kakalot.py` line 8; revamp `README.md` line 163) | 522 on both. | 522 "Connection timed out" (Cloudflare). | No page. | No working Kakalot address today. Do not switch to it. |
| Zero | zscans.com (main `README.md` line 58, page) | 000, timeout. `www.zscans.com` also 000. | 525 "SSL handshake failed" (Cloudflare; origin host error). | No page. | No working address here today. |
| Zero | leviatanscans.com (main `README.md` line 58, page) | 522. | 522 "Connection timed out" (Cloudflare). | No page. | No working address here today. |
| Zero | zeroscans.com (revamp plug-in `mquicker/sites/zero.py` line 8; revamp `README.md` line 166) | 200, 1,456 bytes. | 200, title "Zero Scans". Only a move notice: "We've moved to a new domain (zscans.com)". The HTML has a meta refresh to `zscans.com` after 15 s. `div.col-md-6.col-12` 0. | No. There is no manga page and no chapter list, only a link to `zscans.com`. | Not a working source. It points to `zscans.com`, which fails (525). |
| asura | asurascans.com (main `README.md` line 57, page) | Home 200 (1,080,115 bytes). Series `/comics/solo-leveling-6e0e08db` 403 Cloudflare. Old series URL `/manga/4569947261-solo-leveling/` 403 after a redirect. Chapter page `/comics/solo-leveling-6e0e08db/chapter/1` 403. | Old series URL loads 200 and lands on `https://asurascans.com/comics/solo-leveling-6e0e08db`, title "Solo Leveling \| Asura Scans". 203 links to `/comics/<slug>/chapter/<n>`. `div.eph-num` 0. Chapter page 1 loads 200, title "Solo Leveling Chapter 1 - Read Online \| Asura Scans", 23 `img`, `div#readerarea` 0. | Yes: 203 chapter links. `source_finder.asura_chapter_links` returns chapter 200 and `https://asurascans.com/comics/solo-leveling-6e0e08db/chapter/200`. | Works with main's new finder. The old `/manga/...` URL in `saved/list.txt` still redirects to the right page in a browser. |
| asura | asurascanz.com (revamp plug-in `mquicker/sites/asura.py` line 13; revamp `README.md` line 165) | Home 200 (115,658 bytes). Series `/manga/a-modern-man-who-got-transmigrated-to-murim/` 200. Chapter page `...-chapter-206/` 200. | Series loads 200, title "A Modern Man Who Got Transmigrated To Murim – Asura Scans". `div.eph-num` 207: 206 real chapter links (`...-chapter-<n>/`) and 1 hidden template (`#/chapter-{{number}}`) that comes first in the page. `div.inepcx` 2: "First Chapter Chapter ?" (`#/`) and "New Chapter Chapter 206" (real chapter URL). `span.epcur.epcurlast` 1 ("Chapter 206"). Chapter page 206 loads 200, title "... Chapter 206 - Asura Scans", `div#readerarea` 1 with 25 `img`. | The 206 `div.eph-num` items are real chapter links, but the first match is the hidden template. Main's finder gets the template text (`Chapter {{number}} {{date}}`, href `#/chapter-{{number}}`) from the plain HTML, and a JS link (`#/chapter-206`) from the loaded page. `source_finder.asura_chapter_links` returns None (no `/comics/...` links). The revamp rule (`div.inepcx` + `span.epcur.epcurlast`) matches: 1 chapter, 206. | Works for the revamp plug-in shape. Main's two asura shapes do not read it. |

Note: the 403 answers on `asurascans.com` for a plain request are Cloudflare bot
protection. The same pages load in a real browser.

## Revamp list against main list

- **Kakalot:** revamp `mangakakalot.com` fails (522) and main `mangakakalot.tv` goes
  to a news site. Neither loads.
- **Zero:** revamp `zeroscans.com` (`revamp/mquicker/sites/zero.py` line 8) returns
  200 while main `zscans.com` (`README.md` line 58 on main) fails with 525 in the
  browser. This is the only case where the revamp address answers and main's does not.
  But the page is only a move notice that points back to `zscans.com`. It has no
  manga and no chapter list. Do not use it. No later fix until Zero has a live address.
- **asura:** revamp `asurascanz.com` (`revamp/mquicker/sites/asura.py` line 13) loads,
  and main `asurascans.com` (`README.md` line 57 on main) loads too. Both load.
  Main's finder reads `asurascans.com`; the revamp plug-in reads `asurascanz.com`.
  No change is needed.

## What Jacob should pick

- **Kakalot:** no address works today. Pick none now.
- **Zero:** no address works today. Pick none now. Do not pick `zeroscans.com`.
- **asura:** keep `asurascans.com` for main and `asurascanz.com` for the revamp
  plug-in. If you want one address only, pick `asurascans.com`.

## Plain HTTP compare: asurascans.com and asurascanz.com

Checked on 2026-12-28 from the cloud VM with `curl -s -L -m 30` and a Chrome user
agent. No browser render. Both addresses were asked for the same series: Solo
Leveling.

| Address | Page | Status | Result | Final URL | Time |
| --- | --- | --- | --- | --- | --- |
| asurascans.com | Home `/` | 200 | Real content: "Asura Scans - Read Manga, Manhwa & Manhua Online", 1,078,452 bytes. | `https://asurascans.com/` | 0.07 s |
| asurascans.com | Series `/comics/solo-leveling-6e0e08db` | 403 | Cloudflare block page: "Just a moment...", 5,268 bytes. No series page. | same | 0.05 s |
| asurascans.com | Chapter `/comics/solo-leveling-6e0e08db/chapter/1` | 403 | Cloudflare block page: "Just a moment...", 5,315 bytes. No chapter page. | same | 0.04 s |
| asurascanz.com | Home `/` | 200 | Real content: "Asura Scans – Read Comics Online Free", 115,828 bytes. | `https://asurascanz.com/` | 0.78 s |
| asurascanz.com | Series `/manga/solo-leveling/` | 200 | Real content: "Solo Leveling – Asura Scans", 76,860 bytes. 201 chapter links, 0 to 200, no gaps. | same | 0.53 s |
| asurascanz.com | Chapter `/solo-leveling-chapter-1/` | 200 | Real content: "Solo Leveling Chapter 1 - Asura Scans", 47,786 bytes. 22 chapter images. | same | 0.22 s |

Other plain request: asurascans.com `/manga/4569947261-solo-leveling/` gave 403
after one redirect to `https://asurascans.com/comics/solo-leveling`.

### Redirects

- No redirect points from one address to the other. Each page has a canonical
  link to its own domain.
- asurascans.com: `http://` goes to `https://`; `www.` goes to the bare domain.
- asurascanz.com: `http://` goes to `https://`; `www.` goes to the bare domain;
  `/manga/solo-leveling` goes to `/manga/solo-leveling/`.

### Content difference

- **Same series:** yes. Both have Solo Leveling.
- **Same chapter numbering:** yes. Both list chapters 0 to 200 (201 chapters, no
  gaps). On asurascans.com this was read in a real browser (the plain request is
  403): the series URL was `https://asurascans.com/comics/solo-leveling-c987e2a8`.
  Check with plain HTTP: blocked.
- **Same images:** yes. Chapter 1 has 22 images on both (`001.webp` to
  `022.webp`). asurascans.com serves them from
  `cdn.asurascans.com/asura-images/chapters/solo-leveling/1/`. asurascanz.com
  serves the same files through `asurascans.imagemanga.online`; the proxy link
  holds the same `cdn.asurascans.com` URL in encoded form. On asurascans.com the
  image list comes from the same real browser check; plain HTTP gave 403. Check
  with plain HTTP: blocked.
- **Biggest plain HTTP difference:** asurascans.com gives 403 on the series page
  and the chapter page. asurascanz.com gives 200 with the full page on all three
  pages. The home pages both give 200, but the HTML differs: asurascans.com home
  is 1,078,452 bytes with 97 `img`; asurascanz.com home is 115,828 bytes with 146
  `img`.

**Verdict:** `asurascanz.com` is the better default today. Plain HTTP gets 200 with
real content on the home, series and chapter pages; `asurascans.com` blocks plain
HTTP on the series and chapter pages with 403.
