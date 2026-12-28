#!/usr/bin/env bash
# Update MQuicker code. Your saved reading list stays in place.
set -euo pipefail

INSTALL_DIR="${MQUICKER_DIR:-$HOME/MQuicker}"
ARCHIVE_URL="https://github.com/JacobK233811/MQuicker/archive/refs/heads/main.zip"
cd "$INSTALL_DIR"

if [ -d .git ]; then
    echo "Updating with git..."
    git pull --ff-only
    exit 0
fi

echo "Downloading the latest code..."
TMP="$(mktemp -d)"
curl -L -o "$TMP/MQuicker.zip" "$ARCHIVE_URL"
unzip -q "$TMP/MQuicker.zip" -d "$TMP"
for item in checker.py mquicker requirements.txt requirements-optional.txt; do
    rm -rf "${INSTALL_DIR:?}/$item"
    cp -R "$TMP/MQuicker-main/$item" "$INSTALL_DIR/$item"
done
rm -rf "$TMP"
echo "Updated. Run bash ~/launch.sh to start MQuicker."
