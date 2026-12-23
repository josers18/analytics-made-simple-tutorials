# Voice cloning scams: how to protect yourself and get consent right

> Companion code for [Voice cloning scams: how to protect yourself and get consent right](https://analyticsmadesimple.com/tutorials/voice-cloning-ethics-consent-deepfake-defense/) on Analytics Made Simple.

## Files

- [`example.py`](./example.py)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## A call policy you can run

The short Python program below applies that policy to three made-up calls. Any high-risk request needs a call back on a known number and a code from a second channel, no matter whose voice it is. It needs nothing beyond Python.

```python
# A call policy that never treats a voice as proof of who is calling.
# The calls below are made up for practice.
HIGH_RISK = {"wire money", "change bank details", "reset password", "buy gift cards"}
RED_FLAGS = {"urgent", "secret", "gift cards", "crypto"}

calls = [
    {"sounds_like": "your CFO", "asks_to": "wire money", "says": "urgent, keep this secret",
     "called_back_on_known_number": False, "code_from_second_channel": False},
    {"sounds_like": "your CFO", "asks_to": "wire money", "says": "pay the approved invoice",
     "called_back_on_known_number": True, "code_from_second_channel": True},
    {"sounds_like": "a coworker", "asks_to": "share the meeting notes", "says": "when you have a minute",
     "called_back_on_known_number": False, "code_from_second_channel": False},
]

for call in calls:
    flags = sorted(f for f in RED_FLAGS if f in call["says"].lower() or f in call["asks_to"])
    if call["asks_to"] in HIGH_RISK:
        checked = call["called_back_on_known_number"] and call["code_from_second_channel"]
        decision = "go ahead" if checked else "stop: call back on a known number and confirm a code"
    else:
        decision = "low risk, carry on"
    note = f" (red flags: {', '.join(flags)})" if flags else ""
    print(f"Sounds like {call['sounds_like']}, wants to {call['asks_to']}: {decision}{note}")
```

Running it prints:

Output shown in the post:

```text
Sounds like your CFO, wants to wire money: stop: call back on a known number and confirm a code (red flags: secret, urgent)
Sounds like your CFO, wants to wire money: go ahead
Sounds like a coworker, wants to share the meeting notes: low risk, carry on
```

---

Full explanation: [Voice cloning scams: how to protect yourself and get consent right](https://analyticsmadesimple.com/tutorials/voice-cloning-ethics-consent-deepfake-defense/)
