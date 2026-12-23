# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: Voice cloning scams: how to protect yourself and get consent right (https://analyticsmadesimple.com/tutorials/voice-cloning-ethics-consent-deepfake-defense/)
# License: MIT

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
