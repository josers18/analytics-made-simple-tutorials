# Zapier from Zero: Building Your First Production Integration

> Companion code for [Zapier from Zero: Building Your First Production Integration](https://analyticsmadesimple.com/tutorials/zapier-from-zero-first-production-integration/) on Analytics Made Simple.

## Files

- [`example.py`](./example.py)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

## Code by Zapier for the cases the menus miss

This example strips a website address down to its host name and picks an onboarding fee tier from the team size:

```python
# Zapier fills input_data from the fields you map in the step.
# To test outside Zapier, define it yourself, for example:
# input_data = {"raw_url": "https://www.example.com/about", "team_size": "45"}
#
# Mapped fields in this example:
# raw_url -> "https://subdomain.acmecorp.com/landing?ref=promo"
# team_size -> "45"

import re

raw_url = input_data.get("raw_url", "").lower().strip()
team_size_raw = input_data.get("team_size", "1")

# 1. Strip the protocol, www, and path to get the host name
url_clean = re.sub(r"^https?://", "", raw_url)
url_clean = re.sub(r"^www\.", "", url_clean)
domain_match = re.search(r"^([a-z0-9.-]+\.[a-z]{2,})", url_clean)
clean_domain = domain_match.group(1) if domain_match else "unknown"

# 2. Calculate dynamic onboarding fee tier
try:
    team_size = int(team_size_raw)
except ValueError:
    team_size = 1

if team_size > 50:
    fee_tier = "ENTERPRISE"
    setup_deposit = 2500.0
elif team_size > 10:
    fee_tier = "GROWTH"
    setup_deposit = 1200.0
else:
    fee_tier = "STARTER"
    setup_deposit = 500.0

# 3. Return dictionary to expose variables to downstream Zap steps
output = {
    "clean_domain": clean_domain,
    "fee_tier": fee_tier,
    "setup_deposit": setup_deposit,
    "requires_security_review": team_size > 100
}
```

In plain words: it lowercases the address and removes "https://", "www.", and everything after the host name. Then it turns the team size into a number, falling back to 1 if someone typed text, and picks a tier. Whatever you put in the `output` dictionary shows up as fields the next steps can use.

---

Full explanation: [Zapier from Zero: Building Your First Production Integration](https://analyticsmadesimple.com/tutorials/zapier-from-zero-first-production-integration/)
