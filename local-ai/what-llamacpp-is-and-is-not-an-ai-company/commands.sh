#!/usr/bin/env bash
# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: What is llama.cpp? A free program that runs AI models on your computer (https://analyticsmadesimple.com/tutorials/what-llamacpp-is-and-is-not-an-ai-company/)
# License: MIT

# Reference commands. Read them and copy one at a time; this file does not run as a whole.
echo "Open this file and copy one command at a time."; exit 1

# Clone the clean source repository
git clone https://github.com/ggml-org/llama.cpp
cd llama.cpp

# Configure build with CMake (zero third-party libraries needed)
cmake -B build

# Compile the native high-performance binary
cmake --build build --config Release -j
