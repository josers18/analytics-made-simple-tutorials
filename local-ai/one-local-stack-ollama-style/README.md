# How to set up one local AI stack with Ollama, from start to finish

> Companion code for [How to set up one local AI stack with Ollama, from start to finish](https://analyticsmadesimple.com/tutorials/one-local-stack-ollama-style/) on Analytics Made Simple.

## Files

- [`commands_1.sh`](./commands_1.sh)
- [`commands_2.sh`](./commands_2.sh)

## How to run

Terminal files: read before running. Files marked as reference commands are meant to be copied one line at a time.

## A 30-minute Ollama path

From minute five to minute eighteen, download one model of about 7 billion settings that fits in your memory (RAM, the short-term workspace your computer uses while it runs programs). On October 5, 2026, the library page listed `qwen3.5:9b`, a current Alibaba model, at about 6.6 GB, which is the neighborhood the [guide to size and compression](https://analyticsmadesimple.com/tutorials/open-models-size-quantization-laptop/) called laptop-sized. On a machine with 8 GB of RAM, switch to `qwen3.5:4b`, which is about 3.3 GB. Do not pull a model name with no size tag and hope for the best, because a name with no tag can resolve to a bigger default than you expect. Read the size on [ollama.com/library](https://ollama.com/library) the morning you download, since names and sizes move. The commands below show the shape of the job as of October 2026, not a permanent recipe.

```bash
# One local stack. Paste in order. Do not open LM Studio this hour.
# Re-check the tag and size on https://ollama.com/library this week (checked October 5, 2026).
# 16 GB RAM example: qwen3.5:9b (about 6.6 GB, Q4_K_M).
# 8 GB RAM: qwen3.5:4b instead (about 3.3 GB). Never pull an untagged 70B default.
ollama --version
ollama pull qwen3.5:9b
ollama list
ollama run qwen3.5:9b "Summarize this public sentence: The warehouse delay was ours."
ollama ps
```

Here is what that block does. The version command proves the CLI exists, and `pull` writes the model files to disk. `list` is your receipt, and `run` with a public toy sentence is your first chat. Finally `ps` shows whether the 6.6 GB model is now in memory, and whether the PROCESSOR column says the main chip (CPU, which runs your programs), the graphics chip (GPU, which does the heavy math), or a split between them. Time the reply. If the first sentence takes 20 seconds on the CPU, that is your hardware talking, not a broken install. Stay put, and do not add a second runner to go faster. One more public prompt in the same session is enough, and a confidentiality agreement is not something to paste in. The [privacy paste test](https://analyticsmadesimple.com/tutorials/ai-privacy-run-it-yourself/) still applies even when the fan noise is yours.

## Stop the extra apps

Then confirm that exactly one listener remains.

```bash
# Expect one healthy local server, not a cloud id.
curl -s http://127.0.0.1:11434/api/tags
ollama ps
# Optional, macOS / Linux: who owns 11434, 1234, 8080
lsof -nP -iTCP:11434 -sTCP:LISTEN
lsof -nP -iTCP:1234 -sTCP:LISTEN
lsof -nP -iTCP:8080 -sTCP:LISTEN
```

What you want to see is tag information from port 11434, one row in `ollama ps` (or none, if you already stopped the model), and nothing listening on 1234 or 8080. If 8080 still answers, that is the Docker habit. If 1234 answers, LM Studio's server toggle is still on. In our story, the command itself was perfect. It was just pointed at a program that was no longer running, and memory goes to whichever process loaded the model, not to whichever icon you clicked last.

---

Full explanation: [How to set up one local AI stack with Ollama, from start to finish](https://analyticsmadesimple.com/tutorials/one-local-stack-ollama-style/)
