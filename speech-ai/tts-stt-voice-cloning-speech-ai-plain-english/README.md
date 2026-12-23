# How speech AI works: text to speech, speech to text, and voice cloning

> Companion code for [How speech AI works: text to speech, speech to text, and voice cloning](https://analyticsmadesimple.com/tutorials/tts-stt-voice-cloning-speech-ai-plain-english/) on Analytics Made Simple.

## Files

- [`example.py`](./example.py)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## Two numbers for checking a speech tool

The short Python program below works out both for a made-up example. It needs nothing beyond Python, and you can paste in a real transcript and your own timings.

```python
# Two numbers for checking a speech tool: word error rate and real-time factor.
# The transcript and timings below are made up for practice.


def word_error_rate(reference, heard):
    """Share of words that had to be changed, added, or removed to fix the transcript."""
    ref, hyp = reference.lower().split(), heard.lower().split()
    # d[i][j] = fewest edits to turn the first i reference words into the first j heard words
    d = [[i + j if i * j == 0 else 0 for j in range(len(hyp) + 1)] for i in range(len(ref) + 1)]
    for i in range(1, len(ref) + 1):
        for j in range(1, len(hyp) + 1):
            same = ref[i - 1] == hyp[j - 1]
            d[i][j] = min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + (0 if same else 1))
    return d[len(ref)][len(hyp)] / len(ref)


said = "please move the budget review to thursday at three"
heard = "please move the budget view to thursday at three pm"
print(f"Word error rate: {word_error_rate(said, heard):.0%}")

# Real-time factor: processing time divided by audio length. Under 1.0 keeps up with live speech.
audio_seconds, processing_seconds = 12.0, 3.0
print(f"Real-time factor: {processing_seconds / audio_seconds:.2f}")
```

Running it prints:

Output shown in the post:

```text
Word error rate: 22%
Real-time factor: 0.25
```

---

Full explanation: [How speech AI works: text to speech, speech to text, and voice cloning](https://analyticsmadesimple.com/tutorials/tts-stt-voice-cloning-speech-ai-plain-english/)
