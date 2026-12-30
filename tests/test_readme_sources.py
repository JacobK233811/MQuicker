"""Check that the README Supported sources table and the site plug-ins agree.

Run from the repo root: python -m unittest tests.test_readme_sources -v
"""

import re
import unittest
from pathlib import Path

from mquicker import sites

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
TABLE_ROW = re.compile(r"^\| `([^`]+)` \|", re.M)


def readme_sources(path=README):
    """Return the source codes in the README Supported sources table."""
    text = path.read_text(encoding="utf-8")
    start = text.index("### Supported sources")
    end = text.index("Status on 2026-12-27", start)
    return set(TABLE_ROW.findall(text[start:end]))


class ReadmeSourceTests(unittest.TestCase):
    def test_supported_sources_match_the_site_plug_ins(self):
        """Every source code must be in README.md and in mquicker/sites/."""
        readme = readme_sources()
        code = set(sites.codes())
        missing_from_readme = sorted(code - readme)
        missing_from_code = sorted(readme - code)
        problems = []
        if missing_from_readme:
            problems.append(
                "README.md Supported sources is missing: %s" % ", ".join(missing_from_readme)
            )
        if missing_from_code:
            problems.append(
                "mquicker/sites/ is missing: %s" % ", ".join(missing_from_code)
            )
        if problems:
            self.fail("; ".join(problems))


if __name__ == "__main__":
    unittest.main()
