"""Tests for scripts/check-release-files.py.

Run from the repo root: python -m unittest discover -s tests -v
"""

import importlib.util
import shutil
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts" / "check-release-files.py"

spec = importlib.util.spec_from_file_location("check_release_files", SCRIPT)
check = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check)


def make_tree(tmp):
    """Create all required files in tmp and stage them in a new git repo."""
    for entry in check.REQUIRED:
        path = tmp / entry.rstrip("/")
        if entry.endswith("/"):
            path.mkdir(parents=True, exist_ok=True)
            (path / "placeholder.py").write_text("# test file\n", encoding="utf-8")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("test\n", encoding="utf-8")
    scripts = tmp / "scripts"
    scripts.mkdir()
    shutil.copyfile(SCRIPT, scripts / SCRIPT.name)
    subprocess.run(["git", "-C", str(tmp), "init", "-q"], check=True)
    subprocess.run(["git", "-C", str(tmp), "add", "-A"], check=True)


def run_tree_script(tmp):
    """Run the copy of the script that sits inside the test repo."""
    return subprocess.run(
        [sys.executable, str(tmp / "scripts" / SCRIPT.name)],
        capture_output=True, text=True)


def run_zip_script(zip_path):
    return subprocess.run(
        [sys.executable, str(SCRIPT), "--zip", str(zip_path)],
        capture_output=True, text=True)


class ReleaseFileTreeTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.tmp = Path(self._tmp.name)
        make_tree(self.tmp)

    def test_clean_tree_passes(self):
        result = run_tree_script(self.tmp)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("OK: working tree", result.stdout)

    def test_missing_required_file_fails(self):
        (self.tmp / "checker.py").unlink()
        result = run_tree_script(self.tmp)
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("missing required file: checker.py", result.stdout)

    def test_excluded_file_present_fails(self):
        excluded = self.tmp / "access" / "credentials.json"
        excluded.write_text("secret\n", encoding="utf-8")
        result = run_tree_script(self.tmp)
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn(
            "excluded path is present and not ignored: access/credentials.json",
            result.stdout)


class ReleaseZipTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.tmp = Path(self._tmp.name)

    def make_zip(self, missing=None, extra=None):
        path = self.tmp / "release.zip"
        with zipfile.ZipFile(path, "w") as zf:
            for entry in check.REQUIRED:
                if entry == missing:
                    continue
                if entry.endswith("/"):
                    zf.writestr("MQuicker/" + entry + "placeholder.py", "# test\n")
                else:
                    zf.writestr("MQuicker/" + entry, "test\n")
            if extra:
                zf.writestr("MQuicker/" + extra, "secret\n")
        return path

    def test_clean_zip_passes(self):
        path = self.make_zip()
        result = run_zip_script(path)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("MQuicker/checker.py", result.stdout)

    def test_zip_missing_required_file_fails(self):
        path = self.make_zip(missing="source_finder.py")
        result = run_zip_script(path)
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("missing from zip: source_finder.py", result.stdout)

    def test_zip_with_excluded_file_fails(self):
        path = self.make_zip(extra="access/credentials.json")
        result = run_zip_script(path)
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("excluded path is in zip: access/credentials.json", result.stdout)


if __name__ == "__main__":
    unittest.main()
