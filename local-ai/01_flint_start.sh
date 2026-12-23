#!/usr/bin/env bash
# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: What is Flint? A free AI coding model you can run on your own computer (https://analyticsmadesimple.com/tutorials/what-is-flint-recursive-free-coding-model-run-locally/)
# License: MIT

set -euo pipefail

# Download Flint (about 23 GB the first time) and start a chat
ollama run flint:40b-a2b-qat-int4
