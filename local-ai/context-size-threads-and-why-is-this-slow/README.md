# How to make llama.cpp run faster on your computer

> Companion code for [How to make llama.cpp run faster on your computer](https://analyticsmadesimple.com/tutorials/context-size-threads-and-why-is-this-slow/) on Analytics Made Simple.

## Files

- [`commands.sh`](./commands.sh)
- [`example.py`](./example.py)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

Terminal files: read before running. Files marked as reference commands are meant to be copied one line at a time.

## More threads can mean less speed

**A good starting rule:** set the thread count (-t) to the number of real physical performance cores, never the logical thread count. Current builds already pick that number by default; on our M5 Max, llama.cpp chose 6 threads for its 6 performance cores. Treat it as a starting point and measure, because on that same machine 12 threads wrote faster than 6. On modern Intel chips with a mix of performance and efficiency cores, count only the performance cores. On Ryzen or EPYC chips from AMD, a maker of computer processors (EPYC is AMD's server line), set -t to the core count of a single processor die, to avoid the extra delay of talking across separate dies.

```bash
# On Linux: Inspect physical core count (excluding hyperthreads)
lscpu -p | egrep -v '^#' | sort -u -t, -k 2,4 | wc -l

# On macOS: Inspect physical performance core count
sysctl -n hw.perflevel0.physicalcpu

# Run with 6 threads, the performance-core count on our M5 Max
llama-cli -m ~/models/Qwen3.5-9B-Q4_K_M.gguf -t 6 -rea off -st -p "Test prompt"
```

## A script that measures your own hardware

To find your machine’s real numbers, measure instead of guessing. llama.cpp ships a tool called llama-bench for exactly this, and the Python script below runs it across several thread counts and prints a small table. It uses only Python’s built-in tools.

```python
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
```

We ran it on October 4, 2026, on an M5 Max laptop with 6 performance cores and 12 efficiency cores, using llama.cpp build b11398, and it printed:

Output shown in the post:

```text
threads | reading tokens/s | writing tokens/s
      2 |             32.0 |             14.4
      4 |             56.4 |             22.8
      6 |             76.6 |             25.0
     12 |            135.5 |             34.5
     18 |            153.4 |             19.9
```

---

Full explanation: [How to make llama.cpp run faster on your computer](https://analyticsmadesimple.com/tutorials/context-size-threads-and-why-is-this-slow/)
