# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to check the tests ChatGPT Codex writes before you accept a fix (https://analyticsmadesimple.com/tutorials/chatgpt-codex-review-tests-green-checkmarks/)
# License: MIT

# The old version: counts every order in the month
def monthly_total_old(orders, month):
    return sum(o["amount"] for o in orders if o["month"] == month)

# The fixed version: skips orders placed by internal test accounts
def monthly_total_new(orders, month):
    return sum(o["amount"] for o in orders
               if o["month"] == month and not o["test_account"])

# The test the agent wrote: no test accounts in the sample
weak_sample = [
    {"month": "2026-09", "amount": 100, "test_account": False},
    {"month": "2026-09", "amount": 50, "test_account": False},
]

# A test that includes the case the fix is about
strong_sample = weak_sample + [
    {"month": "2026-09", "amount": 999, "test_account": True},
]

for name, fn in [("old code", monthly_total_old), ("new code", monthly_total_new)]:
    weak = fn(weak_sample, "2026-09") == 150
    strong = fn(strong_sample, "2026-09") == 150
    print(f"{name}: agent's test passes={weak}, stronger test passes={strong}")
