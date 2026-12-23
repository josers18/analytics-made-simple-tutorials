#!/usr/bin/env bash
# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: What is llama.cpp, and why do so many local AI apps use it? (https://analyticsmadesimple.com/tutorials/llamacpp-idea-the-engine-under-many-apps/)
# License: MIT

# Reference commands. Read them and copy one at a time; this file does not run as a whole.
echo "Open this file and copy one command at a time."; exit 1

# Compile llama.cpp from source with Metal acceleration (macOS)
git clone https://github.com/ggml-org/llama.cpp
cd llama.cpp
cmake -B build -DGGML_METAL=ON
cmake --build build --config Release -j

# Launch the native production HTTP server
./build/bin/llama-server \
    -m /path/to/models/Qwen3.5-9B-Q4_K_M.gguf \
    -c 8192 \
    -ngl 99 \
    -t 8 \
    --port 8080 \
    --host 127.0.0.1
