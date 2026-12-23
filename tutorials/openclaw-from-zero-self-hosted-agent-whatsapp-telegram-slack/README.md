# OpenClaw for beginners: run your own AI assistant on WhatsApp, Telegram, and Slack

> Companion code for [OpenClaw for beginners: run your own AI assistant on WhatsApp, Telegram, and Slack](https://analyticsmadesimple.com/tutorials/openclaw-from-zero-self-hosted-agent-whatsapp-telegram-slack/) on Analytics Made Simple.

## Files

- [`commands_1.sh`](./commands_1.sh)
- [`commands_2.sh`](./commands_2.sh)

## How to run

Terminal files: read before running. Files marked as reference commands are meant to be copied one line at a time.

## Setting it up with Telegram

**3. Connect Telegram:** in Telegram, message `@BotFather`, send `/newbot`, follow the prompts, and save the token it gives you, the password for your bot. Then give OpenClaw the token and check the channel, following [the Telegram setup guide](https://docs.openclaw.ai/channels/telegram/setup):

```bash
openclaw channels add --channel telegram --token YOUR_BOT_TOKEN
openclaw channels status --probe
```

**4. Approve yourself:** send your bot any message. That creates a pairing request, which you approve from your computer:

```bash
openclaw pairing list telegram
openclaw pairing approve telegram CODE
```

The guide notes that pairing codes expire after an hour. Until you approve someone, their messages do not reach the assistant, so a stranger who finds your bot cannot give it orders.

---

Full explanation: [OpenClaw for beginners: run your own AI assistant on WhatsApp, Telegram, and Slack](https://analyticsmadesimple.com/tutorials/openclaw-from-zero-self-hosted-agent-whatsapp-telegram-slack/)
