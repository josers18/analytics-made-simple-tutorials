#!/usr/bin/env bash
# Analytics Made Simple (analyticsmadesimple.com)
# Tutorial: OpenClaw for beginners: run your own AI assistant on WhatsApp, Telegram, and Slack (https://analyticsmadesimple.com/tutorials/openclaw-from-zero-self-hosted-agent-whatsapp-telegram-slack/)
# License: MIT

# Reference commands. Read them and copy one at a time; this file does not run as a whole.
echo "Open this file and copy one command at a time."; exit 1

openclaw channels add --channel telegram --token YOUR_BOT_TOKEN
openclaw channels status --probe
