# Deepfakes and likeness rights: what you can legally generate with AI

> Companion code for [Deepfakes and likeness rights: what you can legally generate with AI](https://analyticsmadesimple.com/tutorials/generative-video-rights-likeness-deepfakes-enterprise-policy/) on Analytics Made Simple.

## Files

- [`example.py`](./example.py)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## A checklist you can run

The short Python program below runs the four checks on a list of clips. The people and clips are made up for practice, and it needs nothing beyond Python. It does not decide anything legal for you. It only makes sure the questions get asked and the paperwork exists.

```python
# A pre-release checklist for AI video clips. Not legal advice: it only makes sure
# the questions get asked and the paperwork exists before a clip goes out.
from datetime import date

today = date(2026, 10, 3)

# Signed consent forms on file: person -> last day the consent covers.
consents = {"Actor A": date(2027, 3, 31), "Actor B": date(2026, 9, 30)}

# Made-up clips for practice.
clips = [
    {"name": "spring ad, cut 1", "real_people": ["Actor A"], "shown_in_eu": True,
     "ai_label": True, "content_credentials": True, "vendor_terms_checked": True},
    {"name": "spring ad, cut 2", "real_people": ["Actor B", "Actor C"], "shown_in_eu": True,
     "ai_label": False, "content_credentials": False, "vendor_terms_checked": True},
    {"name": "abstract background", "real_people": [], "shown_in_eu": False,
     "ai_label": False, "content_credentials": True, "vendor_terms_checked": False},
]

for clip in clips:
    problems = []
    for person in clip["real_people"]:
        until = consents.get(person)
        if until is None:
            problems.append(f"no signed consent for {person}")
        elif until < today:
            problems.append(f"consent for {person} ended {until}")
    if clip["real_people"] and clip["shown_in_eu"] and not clip["ai_label"]:
        problems.append("realistic people shown in the EU: add a clear AI-made label")
    if not clip["content_credentials"]:
        problems.append("no content credentials attached")
    if not clip["vendor_terms_checked"]:
        problems.append("check the tool's terms for commercial use")
    status = "OK  " if not problems else "HOLD"
    print(f"{status} {clip['name']}" + (": " + "; ".join(problems) if problems else ""))
```

Running it prints:

Output shown in the post:

```text
OK   spring ad, cut 1
HOLD spring ad, cut 2: consent for Actor B ended 2026-09-30; no signed consent for Actor C; realistic people shown in the EU: add a clear AI-made label; no content credentials attached
HOLD abstract background: check the tool's terms for commercial use
```

---

Full explanation: [Deepfakes and likeness rights: what you can legally generate with AI](https://analyticsmadesimple.com/tutorials/generative-video-rights-likeness-deepfakes-enterprise-policy/)
