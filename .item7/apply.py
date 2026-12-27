import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPLS = [
    ("            elif \"InManga\" in title_of:\n                tag = elem_clas(\"InManga\")\n",
     "            elif \"MangaDex\" in title_of:\n"
     "                found = source_finder.mangadex_chapter_links(html, page_url)\n"
     "                if found is None:\n"
     "                    raise AttributeError(\"MangaDex chapter list not found\")\n"
     "            elif \"InManga\" in title_of:\n"
     "                tag = elem_clas(\"InManga\")\n"),
]
MESSAGE = "MangaDex: read chapters from a.chapter-grid and span.chapter-link"

checker = ROOT / "checker.py"
text = checker.read_text(encoding="utf-8")
for old, new in REPLS:
    if text.count(old) != 1:
        raise SystemExit("expected one match for: " + old[:60])
    text = text.replace(old, new)
checker.write_text(text, encoding="utf-8")

src = ROOT / ".item7" / "files"
for path in sorted(src.rglob("*")):
    if path.is_file():
        dest = ROOT / path.relative_to(src)
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(path.read_bytes())

subprocess.run([sys.executable, "-m", "py_compile", "checker.py", "source_finder.py"],
               cwd=ROOT, check=True)
subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"],
               cwd=ROOT, check=True)

shutil.rmtree(ROOT / ".item7")
workflow = ROOT / ".github" / "workflows" / "item7.yml"
if workflow.exists():
    workflow.unlink()

subprocess.run(["git", "add", "-A"], cwd=ROOT, check=True)
subprocess.run(["git", "-c", "user.name=Jacob",
                "-c", "user.email=66180976+JacobK233811@users.noreply.github.com",
                "commit", "-m", MESSAGE], cwd=ROOT, check=True)
subprocess.run(["git", "push", "origin", "HEAD:main"], cwd=ROOT, check=True)
