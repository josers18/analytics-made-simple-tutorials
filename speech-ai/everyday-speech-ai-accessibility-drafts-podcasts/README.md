# Everyday ways to use speech AI, from reading text aloud to quick podcasts

> Companion code for [Everyday ways to use speech AI, from reading text aloud to quick podcasts](https://analyticsmadesimple.com/tutorials/everyday-speech-ai-accessibility-drafts-podcasts/) on Analytics Made Simple.

## Files

- [`speech.ssml.xml`](./speech.ssml.xml)
- [`example.py`](./example.py)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

Send this markup to a speech service that accepts SSML.

## Tell the voice exactly how to say a word

Pronunciation is the hard part. Getting it right is often harder than getting a natural sound. A technical article is full of acronyms, product names, and code words that a voice will guess at. Speech Synthesis Markup Language (SSML), a [W3C standard](https://www.w3.org/TR/speech-synthesis11/), lets you mark up text with instructions such as “say this word like that” or “pause here.” Many speech services accept it, though each supports a different set of tags, so check your tool’s documentation.

```xml
<speak>
  Today we query the data with <sub alias="sequel">SQL</sub>.
  <break time="250ms"/>
  Then we load it into <sub alias="A W S">AWS</sub>.
</speak>
```

In plain words, the `sub` tag tells the voice to say “sequel” where the text says SQL (the standard language for asking a database for data), and the `break` tag adds a quarter-second pause so the listener can take in one idea before the next.

## A script for pronunciation and volume

The short Python program below does two jobs. It turns plain text into SSML (a way to mark up text with speaking instructions), swapping in the pronunciations you choose and adding a pause after each sentence. Then it works out how much to raise or lower a file to hit two loudness targets. The text and the measured loudness are made up for practice, and it needs nothing beyond Python.

```python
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
```

Running it prints:

Output shown in the post:

```text
<speak>
  Today we copy a <sub alias="post gress Q L">PostgreSQL</sub> table to <sub alias="A W S">AWS</sub>. <break time="250ms"/>
  Then we check it with <sub alias="sequel">SQL</sub> &amp; a quick count. <break time="250ms"/>
</speak>
Apple Podcasts: change gain by +3.4 dB
EBU R128 broadcast: change gain by -3.6 dB
```

---

Full explanation: [Everyday ways to use speech AI, from reading text aloud to quick podcasts](https://analyticsmadesimple.com/tutorials/everyday-speech-ai-accessibility-drafts-podcasts/)
