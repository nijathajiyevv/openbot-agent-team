import assert from "node:assert/strict";
import { createHmac } from "node:crypto";
import { afterEach, beforeEach, test } from "node:test";

import worker from "./worker.js";

const env = {
  TELEGRAM_WEBHOOK_SECRET: "telegram-test",
  ALLOWED_CHAT_IDS: "100, 200",
  OPENBOT_WEBHOOK_URL: "https://hooks.example.com/route",
  OPENBOT_WEBHOOK_SECRET: "openbot-test",
};
const realFetch = globalThis.fetch;
const realError = console.error;
let sent;
let upstream;
let errors;

beforeEach(() => {
  sent = [];
  errors = [];
  upstream = 202;
  console.error = (line) => errors.push(line);
  globalThis.fetch = async (url, options) => {
    sent.push({ url, ...options });
    return new Response("", { status: upstream });
  };
});
afterEach(() => {
  globalThis.fetch = realFetch;
  console.error = realError;
});

const update = (message = {}) => ({
  update_id: 7,
  message: { message_id: 1, date: 1_798_300_800, chat: { id: 200 }, from: { first_name: "Maya" }, text: "Hi", ...message },
});
const send = (body, { secret = env.TELEGRAM_WEBHOOK_SECRET, settings = env } = {}) =>
  worker.fetch(
    new Request("https://bridge.example.com/", {
      method: "POST",
      headers: { "x-telegram-bot-api-secret-token": secret },
      body: typeof body === "string" ? body : JSON.stringify(body),
    }),
    settings,
  );

test("passes a message on with a signature that OpenBot can check", async () => {
  assert.equal((await send(update())).status, 200);
  const [{ url, headers, body }] = sent;
  const expected = createHmac("sha256", env.OPENBOT_WEBHOOK_SECRET)
    .update(`${headers["x-openbot-timestamp"]}.${headers["x-openbot-delivery-id"]}.${body}`)
    .digest("hex");
  assert.equal(url, env.OPENBOT_WEBHOOK_URL);
  assert.equal(headers["x-openbot-signature"], `sha256=${expected}`);
  assert.equal(JSON.parse(body).data.text, "Hi");
});

test("a repeated update has the same id and body", async () => {
  await send(update());
  await send(update());
  assert.equal(sent[0].headers["x-openbot-delivery-id"], sent[1].headers["x-openbot-delivery-id"]);
  assert.equal(sent[0].body, sent[1].body);
});

test("refuses a wrong secret", async () => {
  assert.equal((await send(update(), { secret: "telegram-tesT" })).status, 401);
  assert.equal(sent.length, 0);
});

test("drops a chat that is not on the list", async () => {
  assert.equal((await send(update({ chat: { id: 300 } }))).status, 200);
  assert.equal(sent.length, 0);
});

test("drops bots, empty messages and updates without a message", async () => {
  await send(update({ from: { is_bot: true } }));
  await send(update({ text: undefined }));
  await send({ update_id: 8 });
  await send("null");
  assert.equal(sent.length, 0);
});

test("names the kind of a message without text", async () => {
  await send(update({ text: undefined, photo: [{}], caption: "Receipt" }));
  assert.equal(JSON.parse(sent[0].body).data.text, "[photo] Receipt");
});

test("asks Telegram to try again only when OpenBot is busy or offline", async () => {
  upstream = 503;
  assert.equal((await send(update())).status, 502);
  upstream = 401;
  assert.equal((await send(update())).status, 200);
  assert.match(errors[0], /refused tg_7: 401/);
});

test("does not start without its settings, and names the missing one", async () => {
  const response = await send(update(), { settings: { ...env, ALLOWED_CHAT_IDS: "" } });
  assert.equal(response.status, 500);
  assert.match(errors[0], /ALLOWED_CHAT_IDS/);
  assert.equal(sent.length, 0);
});

test("refuses broken JSON", async () => {
  assert.equal((await send("{")).status, 400);
});
