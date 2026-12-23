# When to use a human voice instead of an AI voice in audio production

> Companion code for [When to use a human voice instead of an AI voice in audio production](https://analyticsmadesimple.com/tutorials/when-a-human-voice-is-required-audio-production/) on Analytics Made Simple.

## Files

- [`example.py`](./example.py)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## A project sorter you can run

The short Python program below sorts five made-up projects into the four tiers using a few yes-or-no questions. It needs nothing beyond Python, and it is a starting point for a conversation, not a rule.

```python
# Sort voice projects into four tiers by what is at stake.
# The projects are made up for practice. The tiers are a starting point, not a rule.
TIER_ADVICE = {
    1: "AI voice is fine (clear information, changes often)",
    2: "AI voice or a consented clone, with a human review",
    3: "hire a voice actor; AI only for the scratch track",
    4: "real human voice only; no AI voice at all",
}

projects = [
    {"name": "gate change announcement", "asks_for_trust": False, "real_testimony": False,
     "needs_humor_or_feeling": False, "internal_training": False},
    {"name": "software how-to in 12 languages", "asks_for_trust": False, "real_testimony": False,
     "needs_humor_or_feeling": False, "internal_training": True},
    {"name": "national ad with dry humor", "asks_for_trust": False, "real_testimony": False,
     "needs_humor_or_feeling": True, "internal_training": False},
    {"name": "CEO apology after an outage", "asks_for_trust": True, "real_testimony": False,
     "needs_humor_or_feeling": True, "internal_training": False},
    {"name": "survivor interview in a documentary", "asks_for_trust": True, "real_testimony": True,
     "needs_humor_or_feeling": True, "internal_training": False},
]


def tier(p):
    if p["asks_for_trust"] or p["real_testimony"]:
        return 4
    if p["needs_humor_or_feeling"]:
        return 3
    if p["internal_training"]:
        return 2
    return 1


for p in projects:
    t = tier(p)
    print(f"Tier {t} | {p['name']}: {TIER_ADVICE[t]}")
```

Running it prints:

Output shown in the post:

```text
Tier 1 | gate change announcement: AI voice is fine (clear information, changes often)
Tier 2 | software how-to in 12 languages: AI voice or a consented clone, with a human review
Tier 3 | national ad with dry humor: hire a voice actor; AI only for the scratch track
Tier 4 | CEO apology after an outage: real human voice only; no AI voice at all
Tier 4 | survivor interview in a documentary: real human voice only; no AI voice at all
```

---

Full explanation: [When to use a human voice instead of an AI voice in audio production](https://analyticsmadesimple.com/tutorials/when-a-human-voice-is-required-audio-production/)
