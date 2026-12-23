# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to fix the most common llama.cpp problems (https://analyticsmadesimple.com/tutorials/troubleshooting-the-usual-fails-in-llama-cpp/)
# License: MIT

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
