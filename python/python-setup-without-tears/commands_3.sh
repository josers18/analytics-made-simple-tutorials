#!/usr/bin/env bash
# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to set up Python for data analysis without getting stuck (https://analyticsmadesimple.com/tutorials/python-setup-without-tears/)
# License: MIT

# Reference commands. Read them and copy one at a time; this file does not run as a whole.
echo "Open this file and copy one command at a time."; exit 1

python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install pandas
