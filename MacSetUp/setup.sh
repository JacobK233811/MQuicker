#!/bin/bash
# MQuicker one-step installer for macOS. Uses Python's built-in venv.
set -e

INSTALL_DIR="${MQUICKER_DIR:-$HOME/MQuicker}"
ARCHIVE_URL="https://github.com/JacobK233811/MQuicker/archive/refs/heads/main.zip"

if ! command -v python3 >/dev/null 2>&1; then
    echo "Python 3 is required. Install it from https://www.python.org/downloads/ or with Homebrew:"
    echo "  brew install python"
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

cp "$INSTALL_DIR/MacSetUp/launch.sh" "$HOME/launch.sh"
chmod +x "$HOME/launch.sh"

DESKTOP="$HOME/Desktop"
[ -d "$DESKTOP" ] || DESKTOP="$HOME"
cp "$INSTALL_DIR/MacSetUp/launch.command" "$DESKTOP/MQuicker.command" \
    || echo "Could not copy MQuicker.command to $DESKTOP."
chmod +x "$DESKTOP/MQuicker.command" 2>/dev/null || true

echo "MQuicker is ready."
echo "Start it with: bash ~/launch.sh"
echo "Or double-click MQuicker.command, or drag it to the Dock."
bash "$HOME/launch.sh"
