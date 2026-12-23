# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: When a Paper Notebook Still Wins: The Boundaries of Everyday AI Assistants (https://analyticsmadesimple.com/tutorials/when-a-paper-notebook-still-wins/)
# License: MIT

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
