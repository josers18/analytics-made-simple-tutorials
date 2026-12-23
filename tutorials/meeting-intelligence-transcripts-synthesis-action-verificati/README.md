# How to turn meeting transcripts into action items you can trust

> Companion code for [How to turn meeting transcripts into action items you can trust](https://analyticsmadesimple.com/tutorials/meeting-intelligence-transcripts-synthesis-action-verification/) on Analytics Made Simple.

## Files

- [`example.py`](./example.py)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## A checker you can run today

The most useful code in this pipeline is the part that refuses bad output. The short Python script below takes three tasks an AI might have extracted and checks each one against the attendee list and the transcript. It needs nothing beyond Python itself, and the meeting is made up for practice.

```python
from datetime import date

attendees = {"pm@example.com", "analyst@example.com"}
transcript = """pm: I'll send the vendor comparison by Friday.
analyst: Maybe we could rewrite the whole billing system someday.
analyst: I can update the dashboard filters by November 20."""

extracted = [
    {"task": "Send vendor comparison", "owner": "pm@example.com",
     "due": "2026-11-13", "quote": "I'll send the vendor comparison by Friday"},
    {"task": "Rewrite billing system", "owner": "analyst@example.com",
     "due": "2026-12-01", "quote": "we will rewrite billing next sprint"},
    {"task": "Update dashboard filters", "owner": "designer@example.com",
     "due": "2026-11-20", "quote": "I can update the dashboard filters by November 20"},
]


def problems(item):
    found = []
    if item["owner"] not in attendees:
        found.append("owner was not in the meeting")
    if item["quote"] not in transcript:
        found.append("quote is not in the transcript")
    try:
        date.fromisoformat(item["due"])
    except ValueError:
        found.append("due date is not a real date")
    return found


for item in extracted:
    issues = problems(item)
    status = "READY FOR REVIEW" if not issues else "REJECTED: " + "; ".join(issues)
    print(f"{item['task']}: {status}")
```

Running it prints:

Output shown in the post:

```text
Send vendor comparison: READY FOR REVIEW
Rewrite billing system: REJECTED: quote is not in the transcript
Update dashboard filters: REJECTED: owner was not in the meeting
```

---

Full explanation: [How to turn meeting transcripts into action items you can trust](https://analyticsmadesimple.com/tutorials/meeting-intelligence-transcripts-synthesis-action-verification/)
