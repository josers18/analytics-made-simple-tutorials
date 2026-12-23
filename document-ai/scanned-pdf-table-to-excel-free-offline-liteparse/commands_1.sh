#!/usr/bin/env bash
# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to copy a table from a scanned PDF into Excel for free, without uploading the file (https://analyticsmadesimple.com/tutorials/scanned-pdf-table-to-excel-free-offline-liteparse/)
# License: MIT

# Reference commands. Read them and copy one at a time; this file does not run as a whole.
echo "Open this file and copy one command at a time."; exit 1

pip install liteparse
lit models pull ocria-nano
lit parse statement.pdf --format markdown -o table.md
