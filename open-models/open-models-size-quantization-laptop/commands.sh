#!/usr/bin/env bash
# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: Will an AI model run on my laptop? Model size and quantization explained (https://analyticsmadesimple.com/tutorials/open-models-size-quantization-laptop/)
# License: MIT

# Reference commands. Read them and copy one at a time; this file does not run as a whole.
echo "Open this file and copy one command at a time."; exit 1

# RAM pick, then a toy pull.
# As of October 4, 2026, the Ollama library lists:
# qwen3.5:4b 3.32 GB Q4_K_M
# qwen3.5:9b 6.55 GB Q4_K_M
# qwen3.5:27b 17.48 GB Q4_K_M
# qwen3.5:122b 81.37 GB # macOS bytes of RAM:
sysctl hw.memsize
# Linux:
# free -h # 8 to 16 GB RAM: stay here.
ollama run qwen3.5:9b # Toy prompt only. Time the first token with a watch.
# Reply in one sentence: what is 17 times 4? # 32 GB RAM: you may try this after the 9B feels thin.
# ollama run qwen3.5:27b # Do not run this on 16 GB:
# ollama run qwen3.5:122b
