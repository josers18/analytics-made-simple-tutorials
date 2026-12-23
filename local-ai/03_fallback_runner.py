# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to fix the most common llama.cpp problems (https://analyticsmadesimple.com/tutorials/troubleshooting-the-usual-fails-in-llama-cpp/)
# License: MIT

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
