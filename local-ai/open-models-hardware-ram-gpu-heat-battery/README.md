# Will an AI model run on your laptop? Memory, graphics chips, and heat explained

> Companion code for [Will an AI model run on your laptop? Memory, graphics chips, and heat explained](https://analyticsmadesimple.com/tutorials/open-models-hardware-ram-gpu-heat-battery/) on Analytics Made Simple.

## Files

- [`commands.sh`](./commands.sh)

## How to run

Terminal files: read before running. Files marked as reference commands are meant to be copied one line at a time.

## Pre-flight: a hardware checklist in Terminal

Run this before you pull a new model. It prints your RAM, NVIDIA memory if a driver is present, and battery status on macOS. Flags and program names change, and as of August 2026 this shape is enough to read your memory pools.

```bash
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
```

The script prints a RAM number for your sticky note, a VRAM line if the PC has an NVIDIA card, and whether you are on battery. If physical RAM is 16 GB and `pmset` says discharging, plug in before the 13B experiment. If `nvidia-smi` shows 8 GB total, plan for a 7B fully on the card. If that command is missing and you are on a Mac, you are in the unified-memory row. Then run `ollama list`, or look at LM Studio's model sidebar, and confirm the model is local and not cloud.

---

Full explanation: [Will an AI model run on your laptop? Memory, graphics chips, and heat explained](https://analyticsmadesimple.com/tutorials/open-models-hardware-ram-gpu-heat-battery/)
