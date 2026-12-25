#!/usr/bin/env bash
# MQuicker one-step installer for Linux. Uses Python's built-in venv.
set -euo pipefail

INSTALL_DIR="${MQUICKER_DIR:-$HOME/MQuicker}"
ARCHIVE_URL="https://github.com/JacobK233811/MQuicker/archive/refs/heads/main.zip"

if ! command -v python3 >/dev/null 2>&1; then
    echo "Python 3 is required. Install it with your package manager, then run this script again."
    exit 1
fi

if [ ! -d "$INSTALL_DIR" ]; then
    echo "Downloading MQuicker to $INSTALL_DIR ..."
    TMP="$(mktemp -d)"
    curl -L -o "$TMP/MQuicker.zip" "$ARCHIVE_URL"
    unzip -q "$TMP/MQuicker.zip" -d "$TMP"
    mv "$TMP/MQuicker-main" "$INSTALL_DIR"
    rm -rf "$TMP"
fi

cd "$INSTALL_DIR"
echo "Creating the Python environment..."
python3 -m venv .venv
./.venv/bin/python -m pip install --upgrade pip
./.venv/bin/python -m pip install -r requirements.txt
./.venv/bin/python -m pip install -r requirements-optional.txt \
    || echo "Optional packages failed to install. Dynamic sources will be unavailable."

cp "$INSTALL_DIR/LinuxSetUp/launch.sh" "$HOME/launch.sh"
chmod +x "$HOME/launch.sh"

echo "MQuicker is ready. Start it with: bash ~/launch.sh"
bash "$HOME/launch.sh"
