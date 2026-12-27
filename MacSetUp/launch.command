#!/bin/bash
# Double-click this file in Finder to start MQuicker on macOS.
# Drag it to the Dock or Desktop for one-click access.
MQUICKER_DIR="${MQUICKER_DIR:-$HOME/MQuicker}"
cd "$MQUICKER_DIR" || { echo "MQuicker was not found at $MQUICKER_DIR. Run MacSetUp/setup.sh first."; read -r -p "Press Enter to close."; exit 1; }
"$MQUICKER_DIR/.venv/bin/python" checker.py "$@"
echo
read -r -p "Press Enter to close this window."
