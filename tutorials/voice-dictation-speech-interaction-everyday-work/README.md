# How to use voice dictation and AI speech tools for everyday work

> Companion code for [How to use voice dictation and AI speech tools for everyday work](https://analyticsmadesimple.com/tutorials/voice-dictation-speech-interaction-everyday-work/) on Analytics Made Simple.

## Files

- [`example_1.py`](./example_1.py)
- [`example_2.py`](./example_2.py)

## How to run

Install with `pip install faster-whisper "av<19"`. As of December 22, 2026, a plain install pulls `av` 19, which stops `example_1.py` with a `metadata_errors` error.

- `example_1.py` needs the `faster_whisper` library.

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## Try it: transcribe a recording on your laptop

```python
from faster_whisper import WhisperModel

# Words the model should expect, so it spells them correctly.
WORD_LIST = "Terms: churn, cohort, Postgres, dbt, Snowflake."

model = WhisperModel("small", device="cpu", compute_type="int8")
segments, info = model.transcribe(
    "note.wav",
    vad_filter=True,
    initial_prompt=WORD_LIST,
)
print("Language:", info.language)
for seg in segments:
    print(f"[{seg.start:.1f}s - {seg.end:.1f}s] {seg.text.strip()}")
```

In plain words, the script loads the “small” Whisper model on your processor using 8-bit numbers to save memory, turns on the built-in speech detector with `vad_filter=True`, and passes your word list as `initial_prompt`. It then prints each phrase with its start and end time. The first run downloads the model, so it needs internet once. After that, it runs offline. On a stronger computer you can try a larger model, such as `large-v3`, for better accuracy at the cost of speed.

The second script is the cleanup step. It runs anywhere Python runs, with nothing to install, so you can test it right now on a made-up sentence.

```python
import re

FILLERS = r",?\s*\b(?:um+|uh+|you know)\b,?"


def clean(text):
    text = re.sub(FILLERS, "", text, flags=re.I)
    text = re.sub(r"\s*\bperiod\b", ".", text, flags=re.I)
    text = re.sub(r"\s*\bnew line\b\s*", "\n", text, flags=re.I)
    text = re.sub(r" {2,}", " ", text)
    lines = [line.strip() for line in text.split("\n")]
    return "\n".join(line[:1].upper() + line[1:] for line in lines)


raw = "um so the churn number, uh, went up in March period new line you know check the cohort table before Friday period"
print(clean(raw))
```

Running it prints:

Output shown in the post:

```text
So the churn number went up in March.
Check the cohort table before Friday.
```

---

Full explanation: [How to use voice dictation and AI speech tools for everyday work](https://analyticsmadesimple.com/tutorials/voice-dictation-speech-interaction-everyday-work/)
