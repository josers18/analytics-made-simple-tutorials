# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How speech AI works: text to speech, speech to text, and voice cloning (https://analyticsmadesimple.com/tutorials/tts-stt-voice-cloning-speech-ai-plain-english/)
# License: MIT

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
