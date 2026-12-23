# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to use voice dictation and AI speech tools for everyday work (https://analyticsmadesimple.com/tutorials/voice-dictation-speech-interaction-everyday-work/)
# License: MIT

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
