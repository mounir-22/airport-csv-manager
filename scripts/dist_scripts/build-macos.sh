#!/usr/bin/env bash
set -euo pipefail

ENV_NAME="airport-build"
PYTHON=${PYTHON:-python3}

echo "Creating virtual environment and installing dependencies..."
$PYTHON -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install pyinstaller

if [ -f pinned-requirements.txt ]; then
  # Remove pywin32 (Windows-only) before installing
  grep -v -i pywin32 pinned-requirements.txt > req-mac.txt || true
  pip install -r req-mac.txt || true
fi

echo "Running PyInstaller..."
# For macs use ':' as data separator
pyinstaller --noconfirm --clean --windowed --name AirportReport \
  --add-data "file.csv:." \
  --add-data "ss.csv:." \
  --add-data "./fonts/Arial.ttf:fonts" \
  app.py

echo "Build finished. Result is in dist/AirportReport or dist/AirportReport.app depending on PyInstaller settings."
echo "If distributing outside your Mac, follow the README_PACKAGING.md steps to codesign and notarize."
