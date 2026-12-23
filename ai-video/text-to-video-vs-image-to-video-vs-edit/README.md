# How to choose between text-to-video, image-to-video, and AI video editing

> Companion code for [How to choose between text-to-video, image-to-video, and AI video editing](https://analyticsmadesimple.com/tutorials/text-to-video-vs-image-to-video-vs-edit/) on Analytics Made Simple.

## Files

- [`example_1.py`](./example_1.py)
- [`example_2.py`](./example_2.py)

## How to run

- `example_2.py` needs an API key.

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## A checker you can run before spending credits

Most wasted money in AI video comes from sending shots that were never ready. The short Python program below checks a shot plan against Runway’s published limits for gen4_turbo and estimates the cost. The shots are made up for practice, and it needs nothing beyond Python.

```python
# Check an image-to-video shot brief before you spend credits on it.
# Limits below are from Runway's API reference for the gen4_turbo model, as of October 3, 2026.
ALLOWED_RATIOS = {"1280:720", "720:1280", "1104:832", "832:1104", "960:960", "1584:672"}
MIN_SECONDS, MAX_SECONDS = 2, 10
MAX_PROMPT_CHARS = 1000
CREDITS_PER_SECOND = 5      # gen4_turbo
DOLLARS_PER_CREDIT = 0.01
VAGUE_WORDS = {"epic", "cinematic", "amazing", "cool", "beautiful"}

# Made-up practice shots for a coffee mug ad.
shots = [
    {"name": "mug close-up", "image_approved": True, "ratio": "1280:720", "seconds": 5,
     "motion": "Slow push in toward the mug. Steam rises. The logo stays still."},
    {"name": "kitchen wide", "image_approved": False, "ratio": "1920:1080", "seconds": 12,
     "motion": "Make it epic and cinematic."},
]

total = 0
for shot in shots:
    problems = []
    if not shot["image_approved"]:
        problems.append("still image not approved yet")
    if shot["ratio"] not in ALLOWED_RATIOS:
        problems.append(f"ratio {shot['ratio']} is not allowed")
    if not MIN_SECONDS <= shot["seconds"] <= MAX_SECONDS:
        problems.append(f"{shot['seconds']} seconds is outside {MIN_SECONDS}-{MAX_SECONDS}")
    if len(shot["motion"]) > MAX_PROMPT_CHARS:
        problems.append("motion brief is too long")
    vague = sorted(w for w in VAGUE_WORDS if w in shot["motion"].lower())
    if vague:
        problems.append("vague words: " + ", ".join(vague))
    cost = shot["seconds"] * CREDITS_PER_SECOND * DOLLARS_PER_CREDIT
    if problems:
        print(f"HOLD  {shot['name']}: " + "; ".join(problems))
    else:
        total += cost
        print(f"READY {shot['name']}: about ${cost:.2f} per try")
print(f"Spend if every ready shot runs once: ${total:.2f}")
```

Running it prints:

Output shown in the post:

```text
READY mug close-up: about $0.25 per try
HOLD  kitchen wide: still image not approved yet; ratio 1920:1080 is not allowed; 12 seconds is outside 2-10; vague words: cinematic, epic
Spend if every ready shot runs once: $0.25
```

Once a shot passes, you can send it. The next program, a short script (a small program you run yourself), does that through Runway’s API. It sends the approved still and the brief, checks every ten seconds until the clip is ready, and saves it. Without a key, it stops before sending anything.

```python
# Send one approved still image and a motion brief to Runway, wait, and save the video.
# Needs a Runway developer API key in the RUNWAY_API_KEY environment variable.
import json, os, sys, time, urllib.request

KEY = os.environ.get("RUNWAY_API_KEY")
if not KEY:
    sys.exit("Set RUNWAY_API_KEY first (from the Runway developer portal). Nothing was sent.")

API = "https://api.dev.runwayml.com/v1"
HEADERS = {"Authorization": f"Bearer {KEY}", "X-Runway-Version": "2024-11-06",
           "Content-Type": "application/json"}


def call(method, path, body=None):
    data = json.dumps(body).encode() if body else None
    req = urllib.request.Request(API + path, data=data, method=method, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read())


task = call("POST", "/image_to_video", {
    "model": "gen4_turbo",
    "promptImage": "https://example.com/approved-mug.jpg",  # your approved still, as an HTTPS link
    "promptText": "Slow push in toward the mug. Steam rises. The logo stays still.",
    "ratio": "1280:720",
    "duration": 5,
})
print("Task started:", task["id"])

while True:
    time.sleep(10)
    status = call("GET", f"/tasks/{task['id']}")
    print("Status:", status["status"])
    if status["status"] == "SUCCEEDED":
        urllib.request.urlretrieve(status["output"][0], "shot.mp4")
        print("Saved shot.mp4")
        break
    if status["status"] in ("FAILED", "CANCELLED"):
        print("Failed:", status.get("failure"))
        break
```

If you run it before setting a key, it stops right away so nothing is sent, and prints:

Output shown in the post:

```text
Set RUNWAY_API_KEY first (from the Runway developer portal). Nothing was sent.
```

---

Full explanation: [How to choose between text-to-video, image-to-video, and AI video editing](https://analyticsmadesimple.com/tutorials/text-to-video-vs-image-to-video-vs-edit/)
