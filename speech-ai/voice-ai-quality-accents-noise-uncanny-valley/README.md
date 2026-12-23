# How to fix common quality problems in AI-generated voices

> Companion code for [How to fix common quality problems in AI-generated voices](https://analyticsmadesimple.com/tutorials/voice-ai-quality-accents-noise-uncanny-valley/) on Analytics Made Simple.

## Files

- [`example.py`](./example.py)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## A quick check you can run

The short Python program below flags likely problems from three measurements you can take in most audio editors: the loudness of the main speech range versus the hiss range, the length of each pause, and whether there is room tone. The clips and the limits are made up for practice, so tune the limits by ear. It needs nothing beyond Python. For measuring real files in code, the [librosa](https://librosa.org/doc/latest/index.html) library is a common choice.

```python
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
```

Running it prints:

Output shown in the post:

```text
lesson 1, raw: harsh 's' sounds (+9 dB vs speech): add a de-esser; pauses all about 0.40s: vary them; dead silence between phrases: add quiet room tone
lesson 1, mixed: no flags, now listen on headphones
```

---

Full explanation: [How to fix common quality problems in AI-generated voices](https://analyticsmadesimple.com/tutorials/voice-ai-quality-accents-noise-uncanny-valley/)
