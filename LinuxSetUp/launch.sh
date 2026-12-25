#!/usr/bin/env bash
# Start MQuicker from anywhere on Linux.
MQUICKER_DIR="${MQUICKER_DIR:-$HOME/MQuicker}"
cd "$MQUICKER_DIR" || { echo "MQuicker was not found at $MQUICKER_DIR. Run LinuxSetUp/setup.sh first."; exit 1; }
exec "$MQUICKER_DIR/.venv/bin/python" checker.py "$@"
