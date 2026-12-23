# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to keep an AI agent from running away, leaking secrets, or deleting files (https://analyticsmadesimple.com/tutorials/safety-runaway-loops-secrets-and-destructive-commands/)
# License: MIT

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
