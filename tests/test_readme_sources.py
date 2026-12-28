"""Check that the README Source list and checker.py source_methods agree.

Run from the repo root: python -m unittest tests.test_readme_sources -v
"""

import ast
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
CHECKER = ROOT / "checker.py"
LIST_ITEM = re.compile(r"<li>(.*?)</li>")


def readme_sources(path=README):
    """Return the source codes in the README Source list."""
    text = path.read_text(encoding="utf-8")
    start = text.index("### Source")
    end = text.index("</ul>", start)
    codes = set()
    for item in LIST_ITEM.findall(text[start:end]):
        if "->" in item:
            codes.add(item.split("->", 1)[1].strip())
    return codes


def checker_sources(path=CHECKER):
    """Return the keys of source_methods in checker.py without importing it."""
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    for node in tree.body:
        if not isinstance(node, ast.Assign):
            continue
        names = [target.id for target in node.targets if isinstance(target, ast.Name)]
        if "source_methods" in names and isinstance(node.value, ast.Dict):
            return {
                key.value
                for key in node.value.keys
                if isinstance(key, ast.Constant) and isinstance(key.value, str)
            }
    raise AssertionError("checker.py has no source_methods dictionary")


class ReadmeSourceTests(unittest.TestCase):
    def test_readme_source_list_matches_source_methods(self):
        """Every source code must be in README.md and in checker.py."""
        readme = readme_sources()
        code = checker_sources()
        missing_from_readme = sorted(code - readme)
        missing_from_checker = sorted(readme - code)
        problems = []
        if missing_from_readme:
            problems.append(
                "README.md Source list is missing: %s" % ", ".join(missing_from_readme)
            )
        if missing_from_checker:
            problems.append(
                "checker.py source_methods is missing: %s" % ", ".join(missing_from_checker)
            )
        if problems:
            self.fail("; ".join(problems))


if __name__ == "__main__":
    unittest.main()
