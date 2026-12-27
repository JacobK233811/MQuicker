import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
path = ROOT / "docs" / "SOURCE-HEALTH.md"
doc = path.read_text(encoding="utf-8")
lines = doc.split("\n")

MATCH = {
    "| Mangelo |": "No (site down, 522)",
    "| ReadMng |": "No (site for sale; no chapter list)",
    "| Kakalot |": "No (domain redirects to a news portal)",
    "| WP | pmscans.com": "Check (not opened in a browser)",
    "| WP | manhuaplus.com": "Check (not opened in a browser)",
    "| WP | isekaiscanmanga.com": "Check (not opened in a browser)",
    "| WP | mangaeffect.com": "Yes (redirects to mangaread.org; `li.wp-manga-chapter` still matches)",
    "| WP | muheroacademia.com": "No (domain for sale)",
    "| WP | mangalogy.com": "Check (not opened in a browser)",
    "| WP | manhwaworld.com": "Check (not opened in a browser)",
    "| MR | mangaread.org": "Yes (`li.wp-manga-chapter`, 288)",
    "| MR | mangaeffect.com": "Yes (redirects to mangaread.org; `li.wp-manga-chapter`, 195)",
    "| lh |": "No (left alone; old `a.chapter` selector, site has one 2021 post)",
    "| asura |": "Yes (old `div.eph-num` and new /comics/<slug>/chapter/<n> links)",
    "| Zero | zscans.com": "No (no answer)",
    "| Zero | leviatanscans.com": "No (site down, 522)",
    "| ManhuaScan |": "No (domain redirects to a news portal)",
    "| MangaDex |": "Yes (`a.chapter-grid` links with `span.chapter-link` text)",
    "| InManga |": "Yes (`select#ChapList` options)",
}

out = []
rows_changed = 0
for line in lines:
    if line.startswith("| Site (source code)"):
        out.append(line + " Matches the code now (2026-12-27) |")
    elif line.startswith("| --- | --- | --- | --- | --- | --- |"):
        out.append(line + " --- |")
    elif line.startswith("| "):
        cell = None
        for prefix, value in MATCH.items():
            if line.startswith(prefix):
                cell = value
                break
        if cell is None:
            raise SystemExit("no match cell for: " + line[:60])
        if not line.endswith(" |"):
            raise SystemExit("row does not end with a pipe: " + line[:60])
        out.append(line[:-2] + " | " + cell + " |")
        rows_changed += 1
    else:
        out.append(line)
if rows_changed != 19:
    raise SystemExit("expected 19 rows, got %d" % rows_changed)
doc = "\n".join(out)

OLD = """## MangaDex and InManga: chapter list after JavaScript"""
NEW = """## Code changes on 2026-12-27

- `source_finder.py` is new. It holds three finders for the new page shapes: `asura_chapter_links` (picks the highest chapter from `/comics/<slug>/chapter/<n>` links), `mangadex_chapter_links` (picks the highest chapter from `a.chapter-grid` rows, label in `span.chapter-link`) and `inmanga_chap_list` (takes the last `option` of `select#ChapList`).
- `checker.py` on the asura path tries the old `div.eph-num` shape first, then the new link pattern. This is in the Qt page step and in `manga_strip`.
- `checker.py` has a new `MangaDex` branch in the Qt page step. The `InManga` branch reads `select#ChapList` and keeps the old `a.list-group-item custom-list-group-item` shape as a fallback.
- `lh` was not changed (one 2021 post only).
- `tests/test_chapter_shapes.py` has 7 tests that use saved HTML samples in `tests/fixtures/`. They do not use the network. Run them from the repo folder with `python -m unittest discover -s tests -v`.
- How a chapter page is fetched was not changed.

## MangaDex and InManga: chapter list after JavaScript"""
if doc.count(OLD) != 1:
    raise SystemExit("section anchor not found once")
doc = doc.replace(OLD, NEW)

OLD = "Only WP and MR match the selector the code uses today. Four more (lh, asura, MangaDex, InManga) load in a browser but need a selector update."
NEW = ("Matches the code now: **5 of 11** — WP, MR, asura, MangaDex and InManga. "
       "asura, MangaDex and InManga got new finders in `source_finder.py` on 2026-12-27. "
       "lh loads in a browser but is left alone for now: it has only one 2021 post, and the old `a.chapter` selector is still in the code.")
if doc.count(OLD) != 1:
    raise SystemExit("count anchor not found once")
doc = doc.replace(OLD, NEW)

OLD = "- lh: change the selector from `a.chapter` to `li.wp-manga-chapter` when the site has real series again.\n- asura: change the selector to the /chapter/ links on asurascans.com, or use asurascanz.com with the current `div.eph-num` selector; Jacob's yes first.\n- Zero: no code fix; both domains are down. Check later or find a new domain.\n- ManhuaScan: no code fix; find the current address.\n- MangaDex: add a MangaDex branch in `process_current_page` that reads `a.chapter-grid` links and `span.chapter-link` text.\n- InManga: read the chapter list from `select#ChapList` options instead of `a.list-group-item custom-list-group-item`."
NEW = "- lh: no change today; the site has one 2021 post. If it resumes, change `a.chapter` to `li.wp-manga-chapter`; Jacob decides.\n- asura: fixed on 2026-12-27; both shapes work (`div.eph-num` first, then /comics/<slug>/chapter/<n> links). The README list still names asurascans.com; a move to asurascanz.com is Jacob's decision.\n- Zero: no code fix; both domains are down. Check later or find a new domain.\n- ManhuaScan: no code fix; find the current address.\n- MangaDex: fixed on 2026-12-27; the MangaDex branch reads `a.chapter-grid` links and `span.chapter-link` text.\n- InManga: fixed on 2026-12-27; reads the `select#ChapList` options and keeps the old selector as a fallback."
if doc.count(OLD) != 1:
    raise SystemExit("fix list anchor not found once")
doc = doc.replace(OLD, NEW)

OLD = "- All results are from 2026-12-27 only. Check them again before you change any domain or selector."
NEW = ("- The new finders were tested with saved HTML samples only. The app's Qt window was not run "
       "against the live sites today.\n"
       "- lh is untouched on purpose; it still needs Jacob's decision if the site returns.\n"
       "- All results are from 2026-12-27 only. Check them again before you change any domain or selector.")
if doc.count(OLD) != 1:
    raise SystemExit("check item anchor not found once")
doc = doc.replace(OLD, NEW)

path.write_text(doc, encoding="utf-8")

shutil.rmtree(ROOT / ".item7doc")
workflow = ROOT / ".github" / "workflows" / "item7doc.yml"
if workflow.exists():
    workflow.unlink()

subprocess.run(["git", "add", "-A"], cwd=ROOT, check=True)
subprocess.run(["git", "-c", "user.name=Jacob",
                "-c", "user.email=66180976+JacobK233811@users.noreply.github.com",
                "commit", "-m", "docs: record which sources now match the code"], cwd=ROOT, check=True)
subprocess.run(["git", "push", "origin", "HEAD:main"], cwd=ROOT, check=True)
