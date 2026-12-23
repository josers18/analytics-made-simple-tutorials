# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: How to use DeepSeek for coding without trusting untested changes (https://analyticsmadesimple.com/tutorials/deepseek-coding-use-cases-and-limits/)
# License: MIT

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
