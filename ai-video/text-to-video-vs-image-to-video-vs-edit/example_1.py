# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to choose between text-to-video, image-to-video, and AI video editing (https://analyticsmadesimple.com/tutorials/text-to-video-vs-image-to-video-vs-edit/)
# License: MIT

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
