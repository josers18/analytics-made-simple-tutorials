#!/usr/bin/env bash
# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: What is the easiest way to install llama.cpp on your computer? (https://analyticsmadesimple.com/tutorials/install-paths-for-normal-people-and-when-to-stop/)
# License: MIT

# Reference commands. Read them and copy one at a time; this file does not run as a whole.
echo "Open this file and copy one command at a time."; exit 1

# Step 1: Clone the repository with submodules
git clone https://github.com/ggml-org/llama.cpp
cd llama.cpp

# Scenario A: Standard CPU Build (Auto-detects AVX/AVX2/AVX-512/NEON)
cmake -B build
cmake --build build --config Release -j$(nproc)

# Scenario B: Nvidia CUDA GPU Build (Requires nvcc and CUDA Toolkit)
cmake -B build -DGGML_CUDA=ON
cmake --build build --config Release -j$(nproc)

# Scenario C: Apple Silicon Metal Build (Default on macOS)
cmake -B build -DGGML_METAL=ON
cmake --build build --config Release -j$(sysctl -n hw.logicalcpu)
