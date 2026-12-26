/**
 * Telegram -> OpenBot bridge, as a Cloudflare Worker.
 *
 * It checks that a request really comes from Telegram, drops people who are not on your list,
 * and passes the message on as a signed OpenBot webhook. The setup is in README.md.
 */

const encoder = new TextEncoder();
const REQUIRED = ["TELEGRAM_WEBHOOK_SECRET", "ALLOWED_CHAT_IDS", "OPENBOT_WEBHOOK_URL", "OPENBOT_WEBHOOK_SECRET"];

async function hmacSha256Hex(secret, text) {
  const key = await crypto.subtle.importKey(
    "raw",
    encoder.encode(secret),
    { name: "HMAC", hash: "SHA-256" },
    false,
    ["sign"],
  );
  const signature = await crypto.subtle.sign("HMAC", key, encoder.encode(text));
  return [...new Uint8Array(signature)].map((byte) => byte.toString(16).padStart(2, "0")).join("");
}

/** Compare without stopping at the first difference, so the time gives no hint. */
function sameText(a, b) {
  if (a.length !== b.length) return false;
  let difference = 0;
  for (let i = 0; i < a.length; i++) difference |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return difference === 0;
}

function messageText(message) {
  if (message.text) return message.text;
  const kind = ["photo", "video", "voice", "audio", "document", "location"].find((name) => message[name]);
  if (!kind) return "";
  return message.caption ? `[${kind}] ${message.caption}` : `[${kind}]`;
}

const reply = (text, status) => new Response(text, { status });

export default {
  async fetch(request, env) {
    if (request.method !== "POST") return reply("Method not allowed", 405);

    const missing = REQUIRED.filter((name) => !env[name]);
    if (missing.length > 0) {
      console.error(`Missing settings: ${missing.join(", ")}`);
      return reply("Not configured", 500);
    }

    const secret = request.headers.get("x-telegram-bot-api-secret-token") ?? "";
    if (!sameText(secret, env.TELEGRAM_WEBHOOK_SECRET)) return reply("Unauthorized", 401);

    let update;
    try {
      update = await request.json();
    } catch {
      return reply("Invalid JSON", 400);
    }

    // From here on, answer 200 to everything we drop. Telegram repeats a message that gets an error.
    const message = update?.message;
    if (!message?.chat || !Number.isInteger(update.update_id) || message.from?.is_bot) return reply("Ignored", 200);

    const allowed = env.ALLOWED_CHAT_IDS.split(",").map((id) => id.trim());
    if (!allowed.includes(String(message.chat.id))) return reply("Ignored", 200);

    const text = messageText(message);
    if (!text) return reply("Ignored", 200);

    // The same update always gives the same id and body, so OpenBot can drop a repeated delivery.
    const deliveryId = `tg_${update.update_id}`;
    const body = JSON.stringify({
      type: "telegram.message.received",
      occurredAt: new Date(message.date * 1000).toISOString(),
      data: {
        chat_id: message.chat.id,
        message_id: message.message_id,
        from_name: message.from?.first_name ?? "",
        text,
      },
    });
    const timestamp = String(Math.floor(Date.now() / 1000));
    const signature = await hmacSha256Hex(env.OPENBOT_WEBHOOK_SECRET, `${timestamp}.${deliveryId}.${body}`);

    const response = await fetch(env.OPENBOT_WEBHOOK_URL, {
      method: "POST",
      headers: {
        "content-type": "application/json",
        "x-openbot-timestamp": timestamp,
        "x-openbot-delivery-id": deliveryId,
        "x-openbot-signature": `sha256=${signature}`,
      },
      body,
    });

    // Busy or offline: an error makes Telegram try again later.
    if (response.status === 429 || response.status >= 500) return reply("Try again", 502);
    // Wrong secret or body: trying again does not help, so log it for the owner.
    if (!response.ok) console.error(`OpenBot refused ${deliveryId}: ${response.status}`);
    return reply("OK", 200);
  },
};
