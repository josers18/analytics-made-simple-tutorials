# When real video footage still beats AI-generated video

> Companion code for [When real video footage still beats AI-generated video](https://analyticsmadesimple.com/tutorials/when-stock-video-or-phone-clip-still-wins/) on Analytics Made Simple.

## Files

- [`example.py`](./example.py)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## A shot planner you can run

The short Python program below asks four plain questions about each shot and suggests a method. The shots are made up for practice, and it needs nothing beyond Python. It is a starting point for a conversation, not a rule.

```python
# Suggest a way to make each shot in a video, based on a few plain questions.
# The shots are made up for practice. It is a starting point for a conversation,
# not a rule: you still decide.
shots = [
    {"name": "founder explains why the company started", "real_person_on_camera": True,
     "needs_trust": True, "impossible_or_unsafe_to_film": False, "generic": False},
    {"name": "product floats through a glass galaxy", "real_person_on_camera": False,
     "needs_trust": False, "impossible_or_unsafe_to_film": True, "generic": False},
    {"name": "customer talks on a rainy rooftop at night", "real_person_on_camera": True,
     "needs_trust": True, "impossible_or_unsafe_to_film": True, "generic": False},
    {"name": "plane takes off at sunset", "real_person_on_camera": False,
     "needs_trust": False, "impossible_or_unsafe_to_film": False, "generic": True},
]


def suggest(shot):
    if shot["real_person_on_camera"] and shot["impossible_or_unsafe_to_film"]:
        return "hybrid: film the person, build the setting with AI"
    if shot["real_person_on_camera"] or shot["needs_trust"]:
        return "film it for real"
    if shot["generic"]:
        return "license stock footage"
    if shot["impossible_or_unsafe_to_film"]:
        return "generate it with AI"
    return "any method; pick the cheapest"


for shot in shots:
    print(f"{shot['name']}: {suggest(shot)}")
```

Running it prints:

Output shown in the post:

```text
founder explains why the company started: film it for real
product floats through a glass galaxy: generate it with AI
customer talks on a rainy rooftop at night: hybrid: film the person, build the setting with AI
plane takes off at sunset: license stock footage
```

---

Full explanation: [When real video footage still beats AI-generated video](https://analyticsmadesimple.com/tutorials/when-stock-video-or-phone-clip-still-wins/)
