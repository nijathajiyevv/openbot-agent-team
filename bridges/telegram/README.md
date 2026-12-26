# Telegram bridge

A small Cloudflare Worker that passes messages from a Telegram bot to an OpenBot webhook routine.

```mermaid
sequenceDiagram
    participant P as You
    participant T as Telegram
    participant W as Worker
    participant A as OpenBot agent
    P->>T: message
    T->>W: update + secret header
    W->>W: check the secret, check the chat list
    W->>A: signed webhook
    A-->>P: answer, sent by the agent with the bot key
```

## What it protects against

| Risk | Protection |
|---|---|
| Somebody finds the address and sends fake messages | Telegram's secret header is checked on every request |
| A stranger writes to your bot | Only chats in `ALLOWED_CHAT_IDS` pass. No list means nothing passes |
| Telegram sends the same message twice | A fixed delivery id, so OpenBot drops the second one |
| OpenBot is offline | The bridge answers with an error, and Telegram tries again |
| A key ends up in the code | All keys are Worker secrets |

The bridge only brings messages in. The agent sends the answer. The text of a message is still data from outside, so the agent's own approval rules must hold.

## Set up

1. In OpenBot, create a routine with **When to run** set to **Webhook**. Copy its URL and secret. The request format is in the [OpenBot webhook guide](https://github.com/openbot-hub/openbot/blob/main/docs/webhooks.md).
2. Make a bot with [BotFather](https://core.telegram.org/bots#botfather).
3. Deploy `worker.js` as a Cloudflare Worker and add four secrets: `TELEGRAM_WEBHOOK_SECRET` (a long random text that you make up), `ALLOWED_CHAT_IDS` (separated by commas), `OPENBOT_WEBHOOK_URL` and `OPENBOT_WEBHOOK_SECRET`.
4. Point the bot to the Worker with Telegram's [`setWebhook`](https://core.telegram.org/bots/api#setwebhook). Use the same text as `secret_token`.

## Test

```bash
node --test bridges/telegram/worker.test.mjs
```

The tests use a fake OpenBot. They need no account and no key.
