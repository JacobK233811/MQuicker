"""Check that the update scripts download each local module that checker.py imports.

Run from the repo root: python -m unittest discover -s tests -v
"""

import ast
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
UPDATE_SCRIPTS = (
    ROOT / "WindowsSetUp" / "update.ps1",
    ROOT / "MacSetUp" / "update.sh",
)
RAW_FILE = re.compile(
    r"https://raw\.githubusercontent\.com/JacobK233811/MQuicker/main/([\w.-]+)")


def local_imports(py_path):
    """Return the file names of local modules that a Python file imports."""
    tree = ast.parse(py_path.read_text(encoding="utf-8"), filename=str(py_path))
    names = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                names.add(alias.name.split(".")[0])
        elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
            names.add(node.module.split(".")[0])
    return {name + ".py" for name in names if (ROOT / (name + ".py")).is_file()}


def downloaded_files(script):
    """Return the file names that an update script downloads from main."""
    return set(RAW_FILE.findall(script.read_text(encoding="utf-8")))


class UpdateScriptTests(unittest.TestCase):
    def test_checker_imports_a_local_module(self):
        # The other checks only prove something while this is true.
        self.assertIn("source_finder.py", local_imports(ROOT / "checker.py"))

    def test_each_update_script_downloads_every_local_import(self):
        needed = local_imports(ROOT / "checker.py")
        for script in UPDATE_SCRIPTS:
            with self.subTest(script=script.relative_to(ROOT)):
                downloaded = downloaded_files(script)
                missing = needed - downloaded
                self.assertFalse(
                    missing,
                    "checker.py imports %s, but %s does not download it"
                    % (sorted(missing), script.relative_to(ROOT)))

    def test_update_scripts_download_the_same_files(self):
        lists = [downloaded_files(script) for script in UPDATE_SCRIPTS]
        self.assertEqual(lists[0], lists[1])
        self.assertEqual(lists[0], {"checker.py", "source_finder.py"})

    def test_update_scripts_keep_the_install_folder(self):
        ps1 = UPDATE_SCRIPTS[0].read_text(encoding="utf-8")
        sh = UPDATE_SCRIPTS[1].read_text(encoding="utf-8")
        self.assertIn(r"C:\MQuicker\checker.py", ps1)
        self.assertIn(r"C:\MQuicker\source_finder.py", ps1)
        self.assertIn("$HOME/MQuicker/checker.py", sh)
        self.assertIn("$HOME/MQuicker/source_finder.py", sh)


if __name__ == "__main__":
    unittest.main()
