"""Check that the update scripts replace the code files that checker.py needs.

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
PS1_ITEMS = re.compile(r'foreach \(\$item in ([^)]+)\)')
SH_ITEMS = re.compile(r'for item in ([^;]+); do')


def top_level_imports(py_path):
    """Return the top-level module names that a Python file imports."""
    tree = ast.parse(py_path.read_text(encoding="utf-8"), filename=str(py_path))
    names = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                names.add(alias.name.split(".")[0])
        elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
            names.add(node.module.split(".")[0])
    return names


def needed_code_items():
    """Return the files and packages that checker.py needs beside itself."""
    needed = {"checker.py"}
    for name in top_level_imports(ROOT / "checker.py"):
        if (ROOT / (name + ".py")).is_file():
            needed.add(name + ".py")
        elif (ROOT / name).is_dir():
            needed.add(name)
    return needed


def script_items(script):
    text = script.read_text(encoding="utf-8")
    if script.suffix == ".ps1":
        match = PS1_ITEMS.search(text)
        return set(re.findall(r'"([^"]+)"', match.group(1))) if match else set()
    match = SH_ITEMS.search(text)
    return set(match.group(1).split()) if match else set()


class UpdateScriptTests(unittest.TestCase):
    def test_checker_uses_the_mquicker_package(self):
        # The other checks only prove something while this is true.
        self.assertIn("mquicker", top_level_imports(ROOT / "checker.py"))

    def test_each_update_script_replaces_every_needed_code_item(self):
        needed = needed_code_items()
        for script in UPDATE_SCRIPTS:
            with self.subTest(script=script.relative_to(ROOT)):
                items = script_items(script)
                missing = needed - items
                self.assertFalse(
                    missing,
                    "checker.py needs %s, but %s does not replace it"
                    % (sorted(missing), script.relative_to(ROOT)))

    def test_update_scripts_replace_the_same_items(self):
        lists = [script_items(script) for script in UPDATE_SCRIPTS]
        self.assertEqual(lists[0], lists[1])
        self.assertTrue({"checker.py", "mquicker"} <= lists[0])

    def test_update_scripts_do_not_touch_saved_data(self):
        for script in UPDATE_SCRIPTS:
            text = script.read_text(encoding="utf-8")
            with self.subTest(script=script.relative_to(ROOT)):
                self.assertNotIn("saved/", text)
                self.assertNotIn("saved\\", text)


if __name__ == "__main__":
    unittest.main()
