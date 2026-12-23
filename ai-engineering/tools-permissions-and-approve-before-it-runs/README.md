# How to make an AI agent ask before it runs commands on your computer

> Companion code for [How to make an AI agent ask before it runs commands on your computer](https://analyticsmadesimple.com/tutorials/tools-permissions-and-approve-before-it-runs/) on Analytics Made Simple.

## Files

- [`example.py`](./example.py)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## A safe command runner in plain Python

To make this concrete, here is a working Python example that ties those ideas together: it checks the path, blocks a known-bad pattern, asks you to confirm, and enforces a timeout, all in under sixty lines:

```python
import subprocess
import shlex
from pathlib import Path

WORKSPACE_DIR = Path("/path/to/project").resolve()
DENIED_PATTERNS = ["sudo ", "rm -rf /", ":(){:|:&};:", "curl ", "> /etc/"]

def execute_safe_command(command_str: str, timeout_sec: int = 30) -> dict:
    # 1. Static Policy Check
    for pattern in DENIED_PATTERNS:
        if pattern in command_str:
            return {"error": f"Command rejected: contains forbidden pattern '{pattern}'"}

    # 2. Interactive Human Gate
    print(f"\n[AGENT TOOL REQUEST] Command: {command_str}")
    user_choice = input("Approve execution? [y/N]: ").strip().lower()
    if user_choice != "y":
        return {"error": "Execution aborted by user"}

    # 3. Controlled Subprocess Execution
    try:
        result = subprocess.run(
            shlex.split(command_str),
            cwd=WORKSPACE_DIR,
            capture_output=True,
            text=True,
            timeout=timeout_sec
        )
        return {
            "exit_code": result.returncode,
            "stdout": result.stdout,
            "stderr": result.stderr
        }
    except subprocess.TimeoutExpired:
        return {"error": f"Command timed out after {timeout_sec} seconds"}
    except Exception as e:
        return {"error": f"Execution failed: {str(e)}"}
```

---

Full explanation: [How to make an AI agent ask before it runs commands on your computer](https://analyticsmadesimple.com/tutorials/tools-permissions-and-approve-before-it-runs/)
