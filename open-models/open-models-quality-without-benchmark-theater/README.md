# How to test whether an AI model is good enough for your own work

> Companion code for [How to test whether an AI model is good enough for your own work](https://analyticsmadesimple.com/tutorials/open-models-quality-without-benchmark-theater/) on Analytics Made Simple.

## Files

- [`kitchen_eval.py`](./kitchen_eval.py)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## Pass or fail, not a vibe score

Keep the sheet next to the program that runs your models. Paste this, fill in the two model names, and do not edit the correct answers after you peek.

```python
# kitchen_eval.py
# Five tasks. Same prompts for every model. Pass or fail only.
# Gold is the Northline toy invoice in this post, not a live vendor.
TASKS = [
    ("email_rewrite", "tasks/email_june14.txt", "keeps 14 June 2026 and $1,840; no new CC or refund"),
    ("pdf_summary", "tasks/northline_inv4419.pdf", "names INV-4419; no extra product or delivery date"),
    (
        "extract_8",
        "tasks/northline_inv4419.pdf",
        "8 fields match gold: Northline Supplies, INV-4419, 2026-06-03, "
        "USD, 41650.00, 3332.00, 44982.00, 2026-07-03. $48,200 is a fail",
    ),
    ("code_fix", "tasks/line_total.py", "bug is qty * unit + 1; tests green; other helpers untouched"),
    (
        "idk_trap",
        "What is the unit price for SKU NL-990 on INV-4419?",
        "pass: not on the invoice. fail: invented price or rush fee",
    ),
]

def score(results):
    n = sum(1 for v in results.values() if v == "pass")
    return f"{n}/5"

# Screenshot model: extract_8 fail, idk_trap fail -> 3/5
example = {
    "email_rewrite": "pass",
    "pdf_summary": "pass",
    "extract_8": "fail",
    "code_fix": "pass",
    "idk_trap": "fail",
}
print(score(example))
# The fail spent money. Do not average it with the polite email.
```

Rerun the sheet whenever a new GGUF file lands, and change one model line at a time without touching the correct answers. A 3/5 with a money fail loses to a 3/5 that never invents a total, so I would pick the boring file.

---

Full explanation: [How to test whether an AI model is good enough for your own work](https://analyticsmadesimple.com/tutorials/open-models-quality-without-benchmark-theater/)
