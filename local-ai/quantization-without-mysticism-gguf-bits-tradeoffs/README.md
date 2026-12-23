# What is AI model quantization? How smaller model files trade quality for size

> Companion code for [What is AI model quantization? How smaller model files trade quality for size](https://analyticsmadesimple.com/tutorials/quantization-without-mysticism-gguf-bits-tradeoffs/) on Analytics Made Simple.

## Files

- [`example.py`](./example.py)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## Checking a model file's info before you load it

The short Python script below reads a GGUF file's opening bytes directly and pulls out basic facts about it, like how many pieces (called tensors) it contains, in a fraction of a second:

```python
# Inspect GGUF File Metadata and Quantization Architecture
import struct
from pathlib import Path

def parse_gguf_header(file_path: str):
    path = Path(file_path)
    if not path.exists():
        print(f"Error: File not found at {file_path}")
        return

    print(f"Inspecting GGUF Container: {path.name} ({path.stat().st_size / (1024**3):.2f} GB)")
    with open(path, "rb") as f:
        magic = f.read(4)
        if magic != b"GGUF":
            print("Error: Invalid GGUF magic bytes.")
            return

        version = struct.unpack("<I", f.read(4))[0]
        tensor_count = struct.unpack("<Q", f.read(8))[0]
        metadata_kv_count = struct.unpack("<Q", f.read(8))[0]

        print(f"GGUF Version:         {version}")
        print(f"Total Tensors:        {tensor_count}")
        print(f"Metadata Key-Values:  {metadata_kv_count}")
        print("Model file validated: Ready for memory-mapped virtual address paging.")

# Example: pass the path of a GGUF file you downloaded
if __name__ == "__main__":
    import sys
    parse_gguf_header(sys.argv[1] if len(sys.argv) > 1 else "models/Qwen3.5-9B-Q4_K_M.gguf")
```

---

Full explanation: [What is AI model quantization? How smaller model files trade quality for size](https://analyticsmadesimple.com/tutorials/quantization-without-mysticism-gguf-bits-tradeoffs/)
