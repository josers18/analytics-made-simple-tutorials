# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How much can Kimi really read at once? Long documents explained (https://analyticsmadesimple.com/tutorials/kimi-long-context-windows-without-mythology/)
# License: MIT

import re

# Made-up filing text and quotes for practice
filing = """Item 3. Legal Proceedings. In March the state Department of
Environmental Quality opened an investigation into groundwater at the
Riverside facility. The Company has not recorded a reserve because the
amount of any loss cannot yet be estimated."""

quotes = [
    "opened an investigation into groundwater at the Riverside facility",
    "The Company has recorded a reserve of $2 million",
    "the amount of any loss cannot yet be estimated",
]


def norm(text):
    """Lowercase and squeeze line breaks and spaces, so wrapping does not matter."""
    return re.sub(r"\s+", " ", text).strip().lower()


source = norm(filing)
for q in quotes:
    status = "found" if norm(q) in source else "NOT IN SOURCE"
    print(f"{status:14} {q}")
