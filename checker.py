#!/usr/bin/env python3
"""MQuicker entry point.

Start MQuicker from the project folder:
    python checker.py            interactive menu
    python checker.py --help     all commands and options
"""

import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
os.environ.setdefault("MQUICKER_HOME", str(ROOT))
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from mquicker.cli import main  # noqa: E402

if __name__ == "__main__":
    sys.exit(main())
