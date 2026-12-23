# How to update local AI models without breaking your setup

> Companion code for [How to update local AI models without breaking your setup](https://analyticsmadesimple.com/tutorials/updating-local-models-without-breaking-setup/) on Analytics Made Simple.

## Files

- [`commands.sh`](./commands.sh)

## How to run

Terminal files: read before running. Files marked as reference commands are meant to be copied one line at a time.

## Test one prompt, then delete

Here is a checklist you can paste. Flags and model names change, so read the help text the week you run it. This is a shape to follow and not a promise that every runner uses the same subcommand.

```bash
# 1. Snapshot what you already run (size + digest).
ollama ls
curl -s http://localhost:11434/api/tags
# 2. Pin Friday before anyone pulls.
# Replace the source name with whatever `ollama ls` showed.
ollama cp qwen3:8b ops-2026-08-15
# 3. Pull the candidate. The short tag may move. The copy should not.
ollama pull qwen3:8b
ollama show qwen3:8b
ollama show ops-2026-08-15
# 4. One canned prompt only. Same text you already trust.
# Example: "Write the 7am delay note: Lane B late 40 min, no reroute."
# If it invents dock 4, keep ops-2026-08-15 as the daily name.
# 5. After the new file wins, free the loser. Check disk.
# ollama rm qwen3:8b
# Then confirm the models folder actually shrank.
```

The numbers in the table below are toy numbers for teaching, and they are not from a live library listing.

---

Full explanation: [How to update local AI models without breaking your setup](https://analyticsmadesimple.com/tutorials/updating-local-models-without-breaking-setup/)
