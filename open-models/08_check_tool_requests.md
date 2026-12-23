# How do you use GLM's coding tools and check the code they write?

> Companion code for [How do you use GLM's coding tools and check the code they write?](https://analyticsmadesimple.com/tutorials/glm-code-agent-surfaces-light/) on Analytics Made Simple.

## Files
- [`08_check_tool_requests.py`](./08_check_tool_requests.py)

## How to run

`python3 08_check_tool_requests.py`

## How do you keep an agent on a leash?

Give it three limits: a list of allowed tools, a check on every input, and a cap on the number of calls. The script below shows all three with made-up requests a model might send. It needs only Python.

```python
import json

# One tool your program offers, and the inputs it accepts.
TOOLS = {"lookup_price": {"part_number": str}}
MAX_CALLS = 3

# Made-up tool requests a model might send, in order.
model_requests = [
    '{"name": "lookup_price", "arguments": {"part_number": "C-104-X"}}',
    '{"name": "lookup_price", "arguments": {"part_number": 104}}',
    '{"name": "delete_order", "arguments": {"order_id": "A-77"}}',
    '{"name": "lookup_price", "arguments": {"part_number": "R-310-K"}}',
]
PRICES = {"C-104-X": "10.05", "R-310-K": "0.42"}


def check(request):
    """Return an error message, or None if the request is allowed."""
    name, args = request["name"], request["arguments"]
    if name not in TOOLS:
        return f"refused: no tool called {name}"
    for field, kind in TOOLS[name].items():
        if not isinstance(args.get(field), kind):
            return f"refused: {field} must be {kind.__name__}"
    return None


calls = 0
for raw in model_requests:
    if calls == MAX_CALLS:
        print("stopped: call limit reached, handing to a person")
        break
    calls += 1
    request = json.loads(raw)
    error = check(request)
    if error:
        print(error)
    else:
        part = request["arguments"]["part_number"]
        print(f"ran lookup_price({part}) -> {PRICES.get(part, 'not found')}")
```

Running it prints:

Output shown in the post:

```text
ran lookup_price(C-104-X) -> 10.05
refused: part_number must be str
refused: no tool called delete_order
stopped: call limit reached, handing to a person
```

---

Full explanation: [How do you use GLM's coding tools and check the code they write?](https://analyticsmadesimple.com/tutorials/glm-code-agent-surfaces-light/)
