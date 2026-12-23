# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to turn meeting transcripts into action items you can trust (https://analyticsmadesimple.com/tutorials/meeting-intelligence-transcripts-synthesis-action-verification/)
# License: MIT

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
