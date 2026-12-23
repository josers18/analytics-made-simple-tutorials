# Can a small business use Mistral 5 Nano and Flash instead of a paid AI model?

> Companion code for [Can a small business use Mistral 5 Nano and Flash instead of a paid AI model?](https://analyticsmadesimple.com/tutorials/mistral-5-nano-flash-small-business-open-model/) on Analytics Made Simple.

## Files
- [`02_mistral_invoice_line.sh`](./02_mistral_invoice_line.sh)

## How to run

`export MISTRAL_API_KEY=...`, then `bash 02_mistral_invoice_line.sh`. It stops if the key is missing. Replace `Invoice: ...` with your own invoice text.

## A one-hour test before you switch

You can call Nano without writing a program by using Mistral's online playground, or with a single command like this one, after creating a key in your Mistral account. The key goes in an environment variable, a named value your computer keeps for the session, so it never appears in a file you might share.

```bash
curl https://api.mistral.ai/v1/chat/completions \
  -H "Authorization: Bearer $MISTRAL_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "mistral-5-nano",
    "messages": [
      {"role": "user",
       "content": "From the invoice below, return one line: supplier | invoice date | total. Invoice: ..."}
    ]
  }'
```

If Nano gets 19 or 20 right, it is good enough for this job and the cost difference is real money over a year. If it gets fewer than 18, try Flash. If Flash also misses, keep your current tool for this task: a few cents saved is not worth a wrong total in your accounts.

---

Full explanation: [Can a small business use Mistral 5 Nano and Flash instead of a paid AI model?](https://analyticsmadesimple.com/tutorials/mistral-5-nano-flash-small-business-open-model/)
