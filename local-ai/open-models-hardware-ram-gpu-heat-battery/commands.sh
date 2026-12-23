#!/usr/bin/env bash
# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: Will an AI model run on your laptop? Memory, graphics chips, and heat explained (https://analyticsmadesimple.com/tutorials/open-models-hardware-ram-gpu-heat-battery/)
# License: MIT

# Reference commands. Read them and copy one at a time; this file does not run as a whole.
echo "Open this file and copy one command at a time."; exit 1

# Check RAM, GPU memory if any, and battery before you download a bigger model.
# Written August 2026. Run in Terminal. Skip any line that errors.

echo "=== RAM ==="
if command -v sysctl >/dev/null 2>&1; then
  sysctl -n hw.memsize | awk '{printf "Physical RAM: %.0f GB\n", $1/1024/1024/1024}'
fi
command -v free >/dev/null 2>&1 && free -h

echo "=== NVIDIA GPU (skip on Apple Silicon) ==="
if command -v nvidia-smi >/dev/null 2>&1; then
  nvidia-smi --query-gpu=name,memory.total,memory.free --format=csv,noheader
else
  echo "No nvidia-smi. Fine for Macs and CPU-only PCs."
fi

echo "=== Battery (macOS) ==="
command -v pmset >/dev/null 2>&1 && pmset -g batt

echo "=== Starter ==="
echo "16 GB with Chrome open: pull 7B or 8B Q4. Time a toy prompt."
echo "Do not pull 70B. Do not buy a 4090 to rewrite a standup."
