#!/bin/sh
# Bouwt de site en zet het resultaat in de hoofdmap van de repository (dat is wat Hostinger publiceert).
set -e
cd "$(dirname "$0")"
python3 build.py
cd ..
find . -mindepth 1 -maxdepth 1 ! -name .git ! -name _bron ! -name README.md -exec rm -rf {} +
cp -a _bron/dist/. .
rm -rf _bron/dist _bron/__pycache__
