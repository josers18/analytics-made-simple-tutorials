# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to use voice dictation and AI speech tools for everyday work (https://analyticsmadesimple.com/tutorials/voice-dictation-speech-interaction-everyday-work/)
# License: MIT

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
