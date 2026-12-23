# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to upload documents to AI tools safely (https://analyticsmadesimple.com/tutorials/ai-uploading-docs-safely/)
# License: MIT

import re
from pathlib import Path

EMAIL = re.compile(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}")

raw = Path("p18-clause9.txt").read_text()
found = EMAIL.findall(raw)
cleaned = EMAIL.sub("[EMAIL]", raw)
Path("p18-clause9-redacted.txt").write_text(cleaned)

print(f"emails_found\t{len(found)}")
print("token\tafter")
for token in found:
    print(f"{token}\t[EMAIL]")
