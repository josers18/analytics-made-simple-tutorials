# How to check the tests ChatGPT Codex writes before you accept a fix

> Companion code for [How to check the tests ChatGPT Codex writes before you accept a fix](https://analyticsmadesimple.com/tutorials/chatgpt-codex-review-tests-green-checkmarks/) on Analytics Made Simple.

## Files

- [`example.py`](./example.py)
- [`commands_1.sh`](./commands_1.sh)
- [`commands_2.sh`](./commands_2.sh)

## How to run

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

Terminal files: read before running. Files marked as reference commands are meant to be copied one line at a time.

## See it happen: a test that passes before and after the fix

Here is the sales total example as a small Python program you can run. It holds the old version of the function, the fixed version, the test Codex wrote, and a stronger test that includes one test-account order. It then runs both tests against both versions.

```python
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
```

Running it prints:

Output shown in the post:

```text
old code: agent's test passes=True, stronger test passes=False
new code: agent's test passes=True, stronger test passes=True
```

## Proof one: make the new test fail on purpose

The fastest proof is to put the fix aside, keep the new test, and run it. If the test still passes without the fix, it does not test the fix. Git, the tool that tracks every change to the code, can set one file aside for a moment with `git stash` and bring it back afterward.

```bash
# Set the fixed code aside, keep the new test file as it is
git stash push -- src/reports/totals.py

# Run only the new test. It should FAIL now.
pytest tests/test_totals.py -q

# Bring the fix back and run it again. It should pass.
git stash pop
pytest tests/test_totals.py -q
```

Swap in your own file names and your project's test command (for example `npm test` in a JavaScript project). The order matters: fail without the fix, then pass with it. If the first run passes, go straight to proof three and ask for a test that includes the missing case. You can also ask Codex to do this check itself and paste you the failing output, but run it yourself the first few times so you know what a real failure looks like.

## Proof two: check whether the old tests were weakened

New tests are only half the story. The old tests were your safety net before Codex started, so any change to them deserves a careful read. Look at the changes to test files on their own, apart from the rest of the work, because they are easy to miss inside a long list of edits.

```bash
# Which test files changed, and by how much?
git diff --stat -- tests/

# Show removed or added lines that check answers or skip tests
git diff -- tests/ | grep -nE '^[-+].*(assert|expect|skip|xfail|only)'
```

A line that starts with a minus was removed and a line with a plus was added. Here is the kind of pair that should stop you, an old expected value swapped for whatever the new code returns:

---

Full explanation: [How to check the tests ChatGPT Codex writes before you accept a fix](https://analyticsmadesimple.com/tutorials/chatgpt-codex-review-tests-green-checkmarks/)
