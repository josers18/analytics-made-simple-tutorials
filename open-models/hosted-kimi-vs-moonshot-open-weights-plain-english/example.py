# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: Should you use Kimi's hosted service or download its open models? (https://analyticsmadesimple.com/tutorials/hosted-kimi-vs-moonshot-open-weights-plain-english/)
# License: MIT

# Decide where each request goes, based on how its data is labeled.
# The labels and requests are made up for practice.
PRIVATE_LABELS = {"customer_pii", "financial_record", "health_record"}


def route(labels):
    """Send anything with a sensitive label to your own servers."""
    if PRIVATE_LABELS & set(labels):
        return "private: open weights on your own servers"
    return "hosted: Kimi API, model kimi-k2.6"


requests = [
    ("Summarize a public annual report", ["public"]),
    ("Check a loan file with a tax return", ["financial_record"]),
    ("Draft a reply about shipping times", ["public", "internal"]),
]
for task, labels in requests:
    print(f"{task:40} -> {route(labels)}")
