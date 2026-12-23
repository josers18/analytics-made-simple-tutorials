# Will an AI model run on my laptop? Model size and quantization explained

> Companion code for [Will an AI model run on my laptop? Model size and quantization explained](https://analyticsmadesimple.com/tutorials/open-models-size-quantization-laptop/) on Analytics Made Simple.

## Files

- [`commands.sh`](./commands.sh)

## How to run

Terminal files: read before running. Files marked as reference commands are meant to be copied one line at a time.

## Worked example: 43 GB, 4 minutes, one Air

Here is a check you can run before the 43 GB mistake. Flags and tag names move, so read the help text the week you try this.

```bash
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
```

The point of this check is that your memory number hits the screen before the 70B badge does. If the 8B model's first word is already slow, quit the 40 browser tabs and try again. A hot laptop is not a request for a bigger model. If the 8B model runs fine, keep it for a week before you decide anything else.

---

Full explanation: [Will an AI model run on my laptop? Model size and quantization explained](https://analyticsmadesimple.com/tutorials/open-models-size-quantization-laptop/)
