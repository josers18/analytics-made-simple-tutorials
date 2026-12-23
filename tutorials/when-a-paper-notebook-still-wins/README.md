# When a Paper Notebook Still Wins: The Boundaries of Everyday AI Assistants

> Companion code for [When a Paper Notebook Still Wins: The Boundaries of Everyday AI Assistants](https://analyticsmadesimple.com/tutorials/when-a-paper-notebook-still-wins/) on Analytics Made Simple.

## Files

- [`example.py`](./example.py)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## A checker you can run today

The short Python program below plays the role of step three. It holds the kind of reply an AI might give after reading a photo of your sketch, with a few made-up mistakes, and compares it with the box names you typed yourself. It needs nothing beyond Python.

```python
# Check what an AI read from a photo of your notebook page before you use it.
# The "extracted" data below is made up for practice: it is the kind of reply
# a vision model might return after reading a hand-drawn sketch.
extracted = {
    "boxes": ["Signup form", "Email check", "Welcome email", "Databse"],
    "arrows": [
        ["Signup form", "Email check"],
        ["Email check", "Welcome email"],
        ["Email check", "Database"],
    ],
    "notes": ["Send welcome within 5 min?", "Retry twice if email fails"],
}

# The box names you actually wrote, typed once by you as the source of truth.
my_boxes = {"Signup form", "Email check", "Welcome email", "Database"}

problems = []
for box in extracted["boxes"]:
    if box not in my_boxes:
        problems.append(f"Box '{box}' is not on your page (misread handwriting?)")
for start, end in extracted["arrows"]:
    for name in (start, end):
        if name not in extracted["boxes"]:
            problems.append(f"Arrow {start} -> {end} points at '{name}', which is not a box")
for missing in sorted(my_boxes - set(extracted["boxes"])):
    problems.append(f"Box '{missing}' from your page was not read")
for note in extracted["notes"]:
    if note.endswith("?"):
        problems.append(f"Open question, decide before handing off: {note}")

if problems:
    print("Fix these before you give the spec to an agent:")
    for p in problems:
        print(" -", p)
else:
    print("Spec matches your page. Ready to hand off.")
```

Running it prints:

Output shown in the post:

```text
Fix these before you give the spec to an agent:
 - Box 'Databse' is not on your page (misread handwriting?)
 - Arrow Email check -> Database points at 'Database', which is not a box
 - Box 'Database' from your page was not read
 - Open question, decide before handing off: Send welcome within 5 min?
```

---

Full explanation: [When a Paper Notebook Still Wins: The Boundaries of Everyday AI Assistants](https://analyticsmadesimple.com/tutorials/when-a-paper-notebook-still-wins/)
