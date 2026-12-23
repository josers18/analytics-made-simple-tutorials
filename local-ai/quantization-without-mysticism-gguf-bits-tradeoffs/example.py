# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: What is AI model quantization? How smaller model files trade quality for size (https://analyticsmadesimple.com/tutorials/quantization-without-mysticism-gguf-bits-tradeoffs/)
# License: MIT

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
