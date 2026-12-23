#!/usr/bin/env bash
# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: What is the easiest way to install llama.cpp on your computer? (https://analyticsmadesimple.com/tutorials/install-paths-for-normal-people-and-when-to-stop/)
# License: MIT

# Reference commands. Read them and copy one at a time; this file does not run as a whole.
echo "Open this file and copy one command at a time."; exit 1

# Install official pre-compiled llama.cpp suite on macOS
brew install llama.cpp

# Verify installation and active compiler flags
llama-cli --version
