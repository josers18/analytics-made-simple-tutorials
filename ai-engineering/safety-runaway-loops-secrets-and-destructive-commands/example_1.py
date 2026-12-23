# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to keep an AI agent from running away, leaking secrets, or deleting files (https://analyticsmadesimple.com/tutorials/safety-runaway-loops-secrets-and-destructive-commands/)
# License: MIT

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
