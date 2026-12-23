# How to keep an AI agent from running away, leaking secrets, or deleting files

> Companion code for [How to keep an AI agent from running away, leaking secrets, or deleting files](https://analyticsmadesimple.com/tutorials/safety-runaway-loops-secrets-and-destructive-commands/) on Analytics Made Simple.

## Files

- [`example_1.py`](./example_1.py)
- [`example_2.py`](./example_2.py)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## Catching loops that aren't exact repeats

To catch both kinds, a well-built system keeps a short memory of recent actions. On every turn, it turns the action, the tool used, plus its exact settings, into a short fingerprint, and keeps a running list of the last several fingerprints.

```python
import hashlib
import json
from collections import deque

class CycleDetector:
    def __init__(self, window_size: int = 10, max_frequency: int = 3):
        self.history = deque(maxlen=window_size)
        self.max_frequency = max_frequency

    def record_and_check(self, tool_name: str, arguments: dict) -> bool:
        canonical = json.dumps({"tool": tool_name, "args": arguments}, sort_keys=True)
        sig = hashlib.sha256(canonical.encode()).hexdigest()
        self.history.append(sig)
        return self.history.count(sig) >= self.max_frequency
```

The moment that fingerprint shows up too many times in a short window, the system cuts the loop off immediately, before it burns through hundreds of dollars going nowhere.

## Wrapping every task so it can always be undone

Here's a simple example of what that wrapper looks like in Python.

```python
import subprocess
from pathlib import Path

class GitTransaction:
    def __init__(self, workspace: Path):
        self.workspace = workspace
        self.checkpoint_hash = None

    def __enter__(self):
        res = subprocess.run(["git", "rev-parse", "HEAD"], cwd=self.workspace, capture_output=True, text=True, check=True)
        self.checkpoint_hash = res.stdout.strip()
        subprocess.run(["git", "stash", "push", "-u", "-m", "pre_agent_safety_stash"], cwd=self.workspace, check=True)
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is not None:
            subprocess.run(["git", "reset", "--hard", self.checkpoint_hash], cwd=self.workspace)
            subprocess.run(["git", "clean", "-fd"], cwd=self.workspace)
            subprocess.run(["git", "stash", "pop"], cwd=self.workspace)
            return False
```

Treat your local code like a database that can always roll back, and developers can let an assistant experiment freely, knowing that any bad deletion or broken change can be undone in under half a second.

---

Full explanation: [How to keep an AI agent from running away, leaking secrets, or deleting files](https://analyticsmadesimple.com/tutorials/safety-runaway-loops-secrets-and-destructive-commands/)
