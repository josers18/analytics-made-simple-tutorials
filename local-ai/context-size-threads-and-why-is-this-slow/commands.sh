#!/usr/bin/env bash
# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to make llama.cpp run faster on your computer (https://analyticsmadesimple.com/tutorials/context-size-threads-and-why-is-this-slow/)
# License: MIT

# Reference commands. Read them and copy one at a time; this file does not run as a whole.
echo "Open this file and copy one command at a time."; exit 1

# On Linux: Inspect physical core count (excluding hyperthreads)
lscpu -p | egrep -v '^#' | sort -u -t, -k 2,4 | wc -l

# On macOS: Inspect physical performance core count
sysctl -n hw.perflevel0.physicalcpu

# Run with 6 threads, the performance-core count on our M5 Max
llama-cli -m ~/models/Qwen3.5-9B-Q4_K_M.gguf -t 6 -rea off -st -p "Test prompt"
