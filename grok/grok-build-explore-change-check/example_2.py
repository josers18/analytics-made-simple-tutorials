# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to use the Grok Build coding agent safely on your project (https://analyticsmadesimple.com/tutorials/grok-build-explore-change-check/)
# License: MIT

from datetime import datetime

def format_ship_date(value):
    """Scanner contract: YYYY-MM-DD only."""
    parsed = datetime.strptime(value, "%Y-%m-%d")
    return parsed.strftime("%Y-%m-%d")

samples = ["2026-08-18", "2026-08-19", "2026-01-05"]
for raw in samples:
    print(raw, "->", format_ship_date(raw))
