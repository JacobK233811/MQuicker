#!/bin/bash
# macOS users who already have Python can use the same one-step installer.
DIR="$(cd "$(dirname "$0")" && pwd)"
exec bash "$DIR/setup.sh"
