# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: Everyday ways to use speech AI, from reading text aloud to quick podcasts (https://analyticsmadesimple.com/tutorials/everyday-speech-ai-accessibility-drafts-podcasts/)
# License: MIT

# Prepare text for a speech engine, then check the loudness of the result.
# The sentences and the measured loudness are made up for practice.
import re
from xml.sax.saxutils import escape

# How you want tricky words said, written the way they sound.
SAY_AS = {"SQL": "sequel", "AWS": "A W S", "PostgreSQL": "post gress Q L"}


def to_ssml(text):
    """Wrap text in SSML: swap in pronunciations and add a short pause after each sentence."""
    parts = []
    for sentence in re.split(r"(?<=[.!?])\s+", text.strip()):
        safe = escape(sentence)  # turns & < > into safe forms
        for word, spoken in SAY_AS.items():
            safe = re.sub(rf"\b{word}\b", f'<sub alias="{spoken}">{word}</sub>', safe)
        parts.append(safe + ' <break time="250ms"/>')
    return "<speak>\n  " + "\n  ".join(parts) + "\n</speak>"


print(to_ssml("Today we copy a PostgreSQL table to AWS. Then we check it with SQL & a quick count."))

# Loudness: how much to turn the file up or down to hit a platform's target.
TARGETS = {"Apple Podcasts": -16.0, "EBU R128 broadcast": -23.0}
measured = -19.4  # what a loudness meter reported for your file, in LUFS
for platform, target in TARGETS.items():
    print(f"{platform}: change gain by {target - measured:+.1f} dB")
