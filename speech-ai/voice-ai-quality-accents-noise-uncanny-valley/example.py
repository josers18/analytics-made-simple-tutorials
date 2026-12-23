# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to fix common quality problems in AI-generated voices (https://analyticsmadesimple.com/tutorials/voice-ai-quality-accents-noise-uncanny-valley/)
# License: MIT

# Flag likely listening problems in a generated voice clip from a few measurements.
# Measure the numbers with any audio editor's spectrum and silence tools.
# The clips and the limits are made up for practice; tune the limits by ear.
from statistics import mean, pstdev

clips = {
    "lesson 1, raw": {"speech_band_db": -18.0, "hiss_band_db": -9.0,
                      "pauses_s": [0.40, 0.40, 0.41, 0.40, 0.40], "has_room_tone": False},
    "lesson 1, mixed": {"speech_band_db": -18.0, "hiss_band_db": -21.0,
                        "pauses_s": [0.30, 0.45, 0.25, 0.50, 0.35], "has_room_tone": True},
}

HISS_LIMIT_DB = 0.0       # the "s" range should not be louder than the main speech range
PAUSE_SPREAD_MIN_S = 0.03 # pauses that are all the same length sound mechanical

for name, c in clips.items():
    problems = []
    if c["hiss_band_db"] - c["speech_band_db"] > HISS_LIMIT_DB:
        problems.append(f"harsh 's' sounds ({c['hiss_band_db'] - c['speech_band_db']:+.0f} dB vs speech): add a de-esser")
    spread = pstdev(c["pauses_s"])
    if spread < PAUSE_SPREAD_MIN_S:
        problems.append(f"pauses all about {mean(c['pauses_s']):.2f}s: vary them")
    if not c["has_room_tone"]:
        problems.append("dead silence between phrases: add quiet room tone")
    print(f"{name}: " + ("; ".join(problems) if problems else "no flags, now listen on headphones"))
