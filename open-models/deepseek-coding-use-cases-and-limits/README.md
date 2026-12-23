# How to use DeepSeek for coding without trusting untested changes

> Companion code for [How to use DeepSeek for coding without trusting untested changes](https://analyticsmadesimple.com/tutorials/deepseek-coding-use-cases-and-limits/) on Analytics Made Simple.

## Files

- [`example.py`](./example.py)
- [`commands.sh`](./commands.sh)

## How to run

- `example.py` needs the `invoices` library.

Python files: `python3 <file>`. Install any library named in an `import` line with `pip install`. Files that call a service need your own account and API key.

Terminal files: read before running. Files marked as reference commands are meant to be copied one line at a time.

## Run the test that would have caught tenant_id

Write the test before you enjoy the 0.4-second page. pytest-django gives you a test `client` and the `@pytest.mark.django_db` decorator. Fixtures build tenant 17 with three invoices and a second tenant with 4,812 invoices, then you log in as Acme Print's owner, send a `GET` request to `/app/invoices/`, and assert the paginator count rather than just the rows visible on page 1.

```python
import pytest
from invoices.models import Invoice

@pytest.mark.django_db
def test_invoice_list_stays_on_tenant(client, tenant_acme, tenant_other):
    Invoice.objects.bulk_create(
        [Invoice(tenant=tenant_acme, number=f"INV-17-{n:03d}") for n in (88, 89, 90)]
    )
    Invoice.objects.bulk_create(
        [Invoice(tenant=tenant_other, number=f"INV-X-{i:04d}") for i in range(4812)]
    )

    client.force_login(tenant_acme.owner)
    response = client.get("/app/invoices/")
    assert response.status_code == 200

    paginator = response.context["paginator"]
    rows = response.context["object_list"]

    assert paginator.count == 3
    assert all(inv.tenant_id == tenant_acme.id for inv in rows)
```

After Expert Mode's rewrite, that test fails loudly: `paginator.count` comes back 4,815 where 3 was expected, and those 4,812 extra rows are the other tenant. If you had written `assert len(rows) == 3` instead, and Acme Print later grew past 25 invoices, page 1 would still be length 25 whether or not a leak existed, and the assertion would quietly go stale. `paginator.count` is the number the header actually prints, so match the header.

## API backends vs the chat tab

A minimal Claude Code setup, trimmed from the docs, looks like this. Put the real key in your shell environment, never in the chat transcript itself:

```bash
export ANTHROPIC_BASE_URL=https://api.deepseek.com/anthropic
export ANTHROPIC_AUTH_TOKEN=YOUR_DEEPSEEK_KEY
export ANTHROPIC_MODEL=deepseek-v4-pro
export ANTHROPIC_DEFAULT_OPUS_MODEL=deepseek-v4-pro
export ANTHROPIC_DEFAULT_SONNET_MODEL=deepseek-v4-pro
export ANTHROPIC_DEFAULT_HAIKU_MODEL=deepseek-flash
export CLAUDE_CODE_SUBAGENT_MODEL=deepseek-flash
export CLAUDE_CODE_EFFORT_LEVEL=max
```

The agent can edit `invoices/views.py` and run pytest if you let it, which is the real upgrade from a manual chat tab, but it is also a faster way to drop `tenant_id` across three list views instead of just one. Same invariant, same test: if `test_invoice_list_stays_on_tenant` comes back red, you do not merge, and if the agent claims "all tests passed" and you cannot find that output on your own screen, you run it again yourself.

---

Full explanation: [How to use DeepSeek for coding without trusting untested changes](https://analyticsmadesimple.com/tutorials/deepseek-coding-use-cases-and-limits/)
