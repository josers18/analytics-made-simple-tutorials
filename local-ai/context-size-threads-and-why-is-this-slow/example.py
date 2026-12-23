# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to make llama.cpp run faster on your computer (https://analyticsmadesimple.com/tutorials/context-size-threads-and-why-is-this-slow/)
# License: MIT

import json
import subprocess
from pathlib import Path

MODEL_PATH = Path.home() / "models" / "Qwen3.5-9B-Q4_K_M.gguf"
THREADS = "2,4,6,12,18"   # include your core counts, then one setting above them

# llama-bench comes with llama.cpp. -ngl 0 keeps the test on the processor,
# -p 256 reads a 256-token prompt, -n 64 writes 64 tokens, -r 2 repeats each test.
cmd = ["llama-bench", "-m", str(MODEL_PATH), "-ngl", "0", "-t", THREADS,
       "-p", "256", "-n", "64", "-r", "2", "-o", "json"]
runs = json.loads(subprocess.run(cmd, capture_output=True, text=True, check=True).stdout)

speeds = {}
for run in runs:
    kind = "reading" if run["n_prompt"] else "writing"
    speeds.setdefault(run["n_threads"], {})[kind] = run["avg_ts"]

print("threads | reading tokens/s | writing tokens/s")
for t, s in sorted(speeds.items()):
    print(f"{t:7d} | {s['reading']:16.1f} | {s['writing']:16.1f}")
