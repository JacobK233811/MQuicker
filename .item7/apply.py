import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPLS = [
    ("from cryptography.fernet import Fernet\n",
     "from cryptography.fernet import Fernet\nimport source_finder\n"),
    ("    latest_chapter, link = finder(webpage_request, element, method)\n",
     "    latest_chapter, link = finder(webpage_request, element, method)\n"
     "    if latest_chapter == \"-1\" and manga[2] == \"asura\":\n"
     "        found = source_finder.asura_chapter_links(webpage_request.content, source_url)\n"
     "        if found is not None:\n"
     "            latest_chapter, link = found\n"),
    ("            if \"Asura\" in title_of:\n                tag = elem_clas(\"asura\")\n",
     "            page_url = self.url().toString()\n"
     "            found = None\n"
     "            if \"Asura\" in title_of:\n"
     "                block = soupy.find(source_elements[\"asura\"], class_=source_methods[\"asura\"])\n"
     "                tag = block.a if block is not None else None\n"
     "                if tag is None:\n"
     "                    found = source_finder.asura_chapter_links(html, page_url)\n"
     "                    if found is None:\n"
     "                        raise AttributeError(\"asura chapter list not found\")\n"),
    ("            chapter_num = num_puller(tag.text)[0]\n"
     "            dynamic_chapters.append(chapter_num)\n"
     "            chapter_link = tag.attrs[\"href\"]\n",
     "            if found is not None:\n"
     "                chapter_num, chapter_link = found\n"
     "            else:\n"
     "                chapter_num = num_puller(tag.text)[0]\n"
     "                chapter_link = tag.attrs[\"href\"]\n"
     "            dynamic_chapters.append(chapter_num)\n"),
]
MESSAGE = "asura: find chapter links in both the old and new page shapes"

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
