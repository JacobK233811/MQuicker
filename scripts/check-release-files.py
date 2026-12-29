#!/usr/bin/env python3
"""Check that the release files are ready for the Windows zip.

The required and excluded lists come from docs/RELEASE-HOW-TO.md, step 6
("Build the Windows download").

Run from the repo root:
    python scripts/check-release-files.py
Check a built zip:
    python scripts/check-release-files.py --zip MQuicker-v3.1.0-Windows.zip
"""

import argparse
import os
import re
import subprocess
import sys
import zipfile
from pathlib import Path

# Source: docs/RELEASE-HOW-TO.md, step 6 ("Build the Windows download").
# A trailing slash means a folder. The folder must hold tracked files.
REQUIRED = [
    "checker.py",
    "source_finder.py",
    "mquicker/",
    "requirements.txt",
    "requirements-optional.txt",
    "WindowsSetUp/setup.ps1",
    "WindowsSetUp/launch.ps1",
    "MQuicker_Mascot.txt",
    "saved/list.txt",
    "saved/latest.txt",
    "user.txt",
    "access/lock.json",
    "access/key.key",
]

# These must be absent, or ignored by git. They must not be in the zip.
# saved/MMDDYY.txt means any six-digit date report in saved/.
# __pycache__ means a folder with that name at any depth.
EXCLUDED = [
    "access/credentials.json",
    ".venv",
    "saved/MMDDYY.txt",
    "__pycache__",
]

ROOT = Path(__file__).resolve().parent.parent
DATE_REPORT = re.compile(r"saved/\d{6}\.txt")


def normalized(path):
    return path.replace("\\", "/").strip("/")


def is_excluded(path):
    """Return True when path matches an entry in EXCLUDED."""
    rel = normalized(path)
    parts = rel.split("/")
    for entry in EXCLUDED:
        if entry == "saved/MMDDYY.txt":
            if rel == entry or DATE_REPORT.fullmatch(rel):
                return True
        elif entry == "__pycache__":
            if "__pycache__" in parts:
                return True
        elif rel == entry or rel.startswith(entry + "/"):
            return True
    return False


def is_ignored(root, rel):
    """Return True when git ignores rel in the repo at root."""
    result = subprocess.run(
        ["git", "-C", str(root), "check-ignore", "-q", "--", rel],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if result.returncode == 128:
        raise RuntimeError("git check-ignore failed")
    return result.returncode == 0


def tracked_files(root):
    """Return the set of files that git tracks in the repo at root."""
    result = subprocess.run(
        ["git", "-C", str(root), "ls-files", "-z"],
        capture_output=True)
    if result.returncode != 0:
        sys.stderr.write("git ls-files failed. Is this a git repo?\n")
        raise SystemExit(2)
    return {item.decode("utf-8", "replace") for item in result.stdout.split(b"\0") if item}


def check_tree(root):
    """Return one problem line for each missing, untracked, or excluded file."""
    problems = []
    tracked = tracked_files(root)

    for entry in REQUIRED:
        rel = normalized(entry)
        path = root / rel
        if entry.endswith("/"):
            if not path.is_dir():
                problems.append("missing required folder: " + entry)
            elif not any(name.startswith(rel + "/") for name in tracked):
                problems.append("required folder has no tracked files: " + entry)
        else:
            if not path.is_file():
                problems.append("missing required file: " + entry)
            elif rel not in tracked:
                problems.append("required file is not tracked by git: " + entry)

    for dirpath, dirnames, filenames in os.walk(root):
        if ".git" in dirnames:
            dirnames.remove(".git")
        dirnames.sort()
        base = Path(dirpath)
        for name in list(dirnames) + sorted(filenames):
            path = base / name
            rel = normalized(str(path.relative_to(root)))
            if not is_excluded(rel):
                continue
            if name in dirnames:
                # Report the folder once, not every file inside it.
                dirnames.remove(name)
            if not is_ignored(root, rel):
                problems.append("excluded path is present and not ignored: " + rel)

    return problems


def strip_top_folder(names):
    """Return zip member paths with a single shared top folder removed."""
    files = [name for name in names if name and not name.endswith("/")]
    if not files or not all("/" in name for name in files):
        return [normalized(name) for name in names]
    tops = {name.split("/", 1)[0] for name in files}
    if len(tops) != 1:
        return [normalized(name) for name in names]
    top = next(iter(tops))
    if top == "mquicker":
        return [normalized(name) for name in names]
    return [normalized(name[len(top) + 1:]) for name in names if name.startswith(top + "/")]


def check_zip(zip_path):
    """Print the zip contents and return one problem line for each problem."""
    print("zip contents:")
    try:
        with zipfile.ZipFile(zip_path) as zf:
            names = zf.namelist()
    except (OSError, zipfile.BadZipFile) as exc:
        return ["cannot read zip: %s (%s)" % (zip_path, exc)]
    for name in names:
        print("  " + name)

    rels = [name for name in strip_top_folder(names) if name]
    files = {name for name in rels if not name.endswith("/")}
    problems = []

    for entry in REQUIRED:
        rel = normalized(entry)
        if entry.endswith("/"):
            if not any(name.startswith(rel + "/") for name in files):
                problems.append("missing from zip: " + entry)
        elif rel not in files:
            problems.append("missing from zip: " + entry)

    for name in rels:
        if is_excluded(name):
            problems.append("excluded path is in zip: " + name)

    return problems


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "--zip", dest="zip_path", metavar="PATH",
        help="check a built release zip instead of the working tree")
    args = parser.parse_args(argv)

    if args.zip_path:
        problems = check_zip(args.zip_path)
        label = "zip"
    else:
        problems = check_tree(ROOT)
        label = "working tree"

    for line in problems:
        print(line)
    if problems:
        return 1
    print("OK: %s has every required file and nothing excluded." % label)
    return 0


if __name__ == "__main__":
    sys.exit(main())
