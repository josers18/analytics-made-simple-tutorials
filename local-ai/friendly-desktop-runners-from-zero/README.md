# How to run an AI chatbot on your laptop with a free desktop app

> Companion code for [How to run an AI chatbot on your laptop with a free desktop app](https://analyticsmadesimple.com/tutorials/friendly-desktop-runners-from-zero/) on Analytics Made Simple.

## Files

- [`commands.sh`](./commands.sh)

## How to run

Terminal files: read before running. Files marked as reference commands are meant to be copied one line at a time.

## Pull one small model, send one prompt

Ollama needs two verbs on night one, and they are in the block below.

```bash
# Shape only. Confirm the tag on https://ollama.com/search.
# Pick a small LOCAL model. Skip anything labeled cloud.
ollama --version
# If this tag 404s, take the current small local model from the library.
ollama pull qwen3.5:4b
ollama list
# A NAME ending in :cloud means the prompt leaves your computer.
ollama run qwen3.5:4b
# >>> Summarize this public sentence: The warehouse delay was ours.
# >>> /bye
```

If the first words take 20 seconds to appear, that is your hardware talking, not a broken install. Do not "fix" it by switching to a cloud name in the same window. Write the number of seconds on the sticky note, and keep the prompt public. A vendor's confidential PDF still belongs under the [paste test](https://analyticsmadesimple.com/tutorials/ai-privacy-run-it-yourself/).

---

Full explanation: [How to run an AI chatbot on your laptop with a free desktop app](https://analyticsmadesimple.com/tutorials/friendly-desktop-runners-from-zero/)
