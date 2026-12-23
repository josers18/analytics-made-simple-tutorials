# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to make an AI agent ask before it runs commands on your computer (https://analyticsmadesimple.com/tutorials/tools-permissions-and-approve-before-it-runs/)
# License: MIT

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
