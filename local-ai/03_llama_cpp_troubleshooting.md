# How to fix the most common llama.cpp problems

> Companion code for [How to fix the most common llama.cpp problems](https://analyticsmadesimple.com/tutorials/troubleshooting-the-usual-fails-in-llama-cpp/) on Analytics Made Simple.

## Files
- [`03_check_gguf.py`](./03_check_gguf.py)
- [`03_fallback_runner.py`](./03_fallback_runner.py)

## How to run

`python3 03_check_gguf.py path/to/model.gguf`. The second script needs `llama-cli` on your PATH and a model in `~/models`.

## A script that checks a model file before you load it

Before you load a big model file, check that it is even valid. The short Python program below reads only the first 24 bytes of the file. That is enough to confirm it really is a model file, with a known version, without using much memory:

```python
import struct
import sys
from pathlib import Path

GGUF_MAGIC = b"GGUF"

def inspect_gguf_header(filepath: Path):
    if not filepath.exists():
        print(f"[FAIL] File does not exist: {filepath}")
        return False

    size_mb = filepath.stat().st_size / (1024 * 1024)
    print(f"Inspecting: {filepath.name} ({size_mb:.2f} MB)")

    with open(filepath, "rb") as f:
        header = f.read(24)

    if len(header) < 24:
        print("[FAIL] File too small to contain a valid GGUF header (truncated download).")
        return False

    magic, version, tensor_count, kv_count = struct.unpack("<4sIQQ", header[:24])

    if magic != GGUF_MAGIC:
        # Check if file starts with HTML redirect text
        if header.startswith(b"<!DO") or header.startswith(b"<htm"):
            print("[FAIL] File is an HTML redirect page! You downloaded a CDN redirect instead of model weights.")
            print("Fix: Re-download using 'curl -L -O <URL>' to follow HTTP redirects.")
        else:
            print(f"[FAIL] Invalid magic header: {magic} (Expected: {GGUF_MAGIC})")
        return False

    print(f"[PASS] Valid GGUF container detected!")
    print(f"  - Format Version: {version}")
    print(f"  - Tensors Count:  {tensor_count}")
    print(f"  - Metadata Items: {kv_count}")
    return True

if __name__ == "__main__":
    target = Path.home() / "models" / "Qwen3.5-9B-Q4_K_M.gguf"
    if len(sys.argv) > 1:
        target = Path(sys.argv[1])
    inspect_gguf_header(target)
```

On October 4, 2026, we saved it as check_gguf.py and ran it twice: once on a real Qwen3.5 9B file in ~/models, and once on bad.gguf, a fake file holding the start of a web page. It printed:

Output shown in the post:

```text
$ python3 check_gguf.py
Inspecting: Qwen3.5-9B-Q4_K_M.gguf (5417.37 MB)
[PASS] Valid GGUF container detected!
  - Format Version: 3
  - Tensors Count:  427
  - Metadata Items: 46

$ python3 check_gguf.py bad.gguf
Inspecting: bad.gguf (0.00 MB)
[FAIL] File is an HTML redirect page! You downloaded a CDN redirect instead of model weights.
Fix: Re-download using 'curl -L -O <URL>' to follow HTTP redirects.
```

## A wrapper that backs off instead of crashing

On a machine that runs with nobody watching, your program has to handle failure on its own. The Python program below runs `llama-cli` with a simple backup plan. If the graphics processing unit (GPU) runs out of memory, it tries again with less of the model on the graphics card, then with none. The answer comes slower, but it still comes.

```python
import subprocess
import time
from pathlib import Path

MODEL_PATH = Path.home() / "models" / "Qwen3.5-9B-Q4_K_M.gguf"

def execute_with_self_healing(prompt: str, max_tokens: int = 150):
    # Progressive fallback tiers: Full GPU -> Partial GPU -> CPU Only
    tiers = [
        {"name": "Full GPU Acceleration", "ngl": 99, "kv_q": "q8_0"},
        {"name": "Conservative GPU Offload", "ngl": 20, "kv_q": "q8_0"},
        {"name": "Safe CPU Memory Fallback", "ngl": 0, "kv_q": "f16"}
    ]

    for tier in tiers:
        print(f"[SUPERVISOR] Attempting execution tier: {tier['name']} (-ngl {tier['ngl']})")

        cmd = [
            "llama-cli",
            "-m", str(MODEL_PATH),
            "-p", prompt,
            "-n", str(max_tokens),
            "-c", "4096",
            "-ngl", str(tier['ngl']),
            "--cache-type-k", tier['kv_q'],
            "-rea", "off",   # no step-by-step thinking, so the token limit goes to the answer
            "-st",           # answer once and exit; current llama-cli otherwise waits for more
            "--simple-io"
        ]

        proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)

        # Check for clean execution
        if proc.returncode == 0:
            print(f"[SUCCESS] Output generated successfully via {tier['name']}:")
            print(proc.stdout.strip())
            return proc.stdout.strip()

        # Check if error is memory-related
        stderr_lower = proc.stderr.lower()
        if "out of memory" in stderr_lower or "cuda error" in stderr_lower or "metal" in stderr_lower:
            print(f"[WARNING] GPU Memory exhausted under {tier['name']}. Degrading to next tier...")
            time.sleep(1)  # Allow driver to reclaim buffers
            continue
        else:
            print(f"[CRITICAL] Unrecoverable error encountered: {proc.stderr.strip()[:200]}")
            break

    raise RuntimeError("All execution tiers failed. System requires manual hardware intervention.")

if __name__ == "__main__":
    execute_with_self_healing("Summarize autonomous mission telemetry in one concise paragraph.")
```

With a backup plan like this, a sudden jump in memory use costs you a slower answer, not a crashed program. We ran it with llama.cpp build b11398, and the first tier answered in one try. llama-cli also prints a short banner before the answer, so for clean text inside a program, the server from Part 5 is a better fit.

## Stopping Linux from killing your model process

llama.cpp holds a big model file and its working notes in memory, so the system often mistakes it for the troublemaker and shuts it down first, even though it is doing exactly what you asked. You can tell the system to leave it alone by lowering its OOM score (OOM is short for out of memory), either through the `/proc` folder or in a systemd settings file:

```bash
# Protect running llama-server process (PID 1420) from Linux OOM killer
echo -500 | sudo tee /proc/1420/oom_score_adj

# Or configure statically within systemd service definition:
# [Service]
# OOMScoreAdjust=-500
```

Setting `OOMScoreAdjust=-500` tells the kernel (the core of the operating system) to kill something else first, a background job or a stray process, before it ever touches your model. That way a temporary memory spike somewhere else on the machine doesn't cancel a query someone is actually waiting on.

---

Full explanation: [How to fix the most common llama.cpp problems](https://analyticsmadesimple.com/tutorials/troubleshooting-the-usual-fails-in-llama-cpp/)
