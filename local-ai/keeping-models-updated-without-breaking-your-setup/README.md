# How to keep local AI models updated without breaking your setup

> Companion code for [How to keep local AI models updated without breaking your setup](https://analyticsmadesimple.com/tutorials/keeping-models-updated-without-breaking-your-setup/) on Analytics Made Simple.

## Files

- [`commands.sh`](./commands.sh)

## How to run

Terminal files: read before running. Files marked as reference commands are meant to be copied one line at a time.

## Cleaning up safely

In Ollama, start with `ollama list` to see what you have. Look for models you tried once and never used again. To remove one, run:

```bash
# Remove unneeded model tag and free underlying layer blobs
ollama rm qwen3.5:27b
ollama rm deepseek-r1:14b

# Verify disk space reclamation
du -sh ~/.ollama/models
```

When you remove a model, Ollama deletes its index file. If no other model uses the same big files, Ollama deletes those too, and you get the space back right away.

---

Full explanation: [How to keep local AI models updated without breaking your setup](https://analyticsmadesimple.com/tutorials/keeping-models-updated-without-breaking-your-setup/)
