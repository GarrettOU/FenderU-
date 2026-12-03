// Uploads dist/worker.js as `fenderu-front`, which serves fenderu.com. Its
// ASSETS binding is a service binding to `fenderu`, the Worker that holds the
// site's files (and its own small router for /returns, /privacy, /terms).
// `fenderu` is never touched here: its code and files are left as they are.
// fenderu-front is checked on its workers.dev address first; fenderu.com is
// then (re)attached to it and checked live. If that fails it goes back to
// `fenderu`, which serves the plain site.
// Secrets already set on fenderu-front some other way are kept (keep_bindings).
// Needs CLOUDFLARE_API_TOKEN (Workers Scripts: Edit).
// With STRIPE_SECRET_KEY set, also turns on card checkout: checks the key is
// the FenderU Stripe account and (re)creates the paid-order webhook.
// With PAYPAL_CLIENT_ID and PAYPAL_SECRET set, also turns on Venmo: checks
// the pair signs in to PayPal (live) before binding it.
import { readFileSync } from "node:fs";
import { createHash } from "node:crypto";

const TOKEN = process.env.CLOUDFLARE_API_TOKEN;
if (!TOKEN) { console.error("CLOUDFLARE_API_TOKEN is not set"); process.exit(1); }
const API = "https://api.cloudflare.com/client/v4";
const SCRIPT = "fenderu";
const D1_ID = "0487edf4-30e2-40ca-a3a8-a89c3de1d48c";
const auth = { Authorization: `Bearer ${TOKEN}` };

async function cf(path, init = {}) {
  const r = await fetch(API + path, { ...init, headers: { ...auth, ...(init.headers || {}) } });
  const text = await r.text();
  const j = text ? JSON.parse(text) : { success: r.ok, result: null, errors: [r.status] };
  if (!j.success) throw new Error(`${path}: ${JSON.stringify(j.errors)}`);
  return j.result;
}

let account = process.env.CLOUDFLARE_ACCOUNT_ID;
if (!account) {
  const accounts = await cf("/accounts");
  if (accounts.length !== 1) throw new Error(`Set CLOUDFLARE_ACCOUNT_ID; token sees ${accounts.length} accounts`);
  account = accounts[0].id;
}

const FRONT = "fenderu-front";
const shared = [{ type: "d1", name: "DB", id: D1_ID }];
// Key for the read-only /api/orders-summary endpoint: the SHA-256 of the deploy
// token. The Orders report Action derives the same value; the token itself
// never leaves GitHub's secrets.
shared.push({ type: "secret_text", name: "REPORT_KEY", text: createHash("sha256").update(TOKEN).digest("hex") });

const STRIPE_KEY = process.env.STRIPE_SECRET_KEY;
const FENDERU_STRIPE_ACCOUNT = "acct_1TbxBGQ7zed58VML";
const WEBHOOK_URL = "https://fenderu.com/api/stripe-webhook";
let newWebhookId = null;

async function stripeApi(method, path, params) {
  const r = await fetch("https://api.stripe.com" + path, {
    method,
    headers: { Authorization: `Bearer ${STRIPE_KEY}`, "Content-Type": "application/x-www-form-urlencoded" },
    body: params ? new URLSearchParams(params).toString() : undefined
  });
  const j = await r.json();
  if (!r.ok) throw new Error(`Stripe ${path}: ${j?.error?.message || r.status}`);
  return j;
}

if (STRIPE_KEY) {
  const acct = await stripeApi("GET", "/v1/account");
  if (acct.id !== FENDERU_STRIPE_ACCOUNT) throw new Error(`Stripe key is for ${acct.id}, not the FenderU account`);
  if (!acct.charges_enabled) throw new Error("FenderU Stripe account cannot take charges yet");
  const hooks = await stripeApi("GET", "/v1/webhook_endpoints?limit=100");
  for (const h of hooks.data.filter((h) => h.url === WEBHOOK_URL)) {
    await stripeApi("DELETE", `/v1/webhook_endpoints/${h.id}`);
  }
  const hook = await stripeApi("POST", "/v1/webhook_endpoints", {
    url: WEBHOOK_URL,
    "enabled_events[0]": "checkout.session.completed",
    "enabled_events[1]": "checkout.session.async_payment_succeeded",
    "enabled_events[2]": "checkout.session.async_payment_failed",
    description: "fenderu.com paid orders"
  });
  newWebhookId = hook.id;
  shared.push({ type: "secret_text", name: "STRIPE_SECRET_KEY", text: STRIPE_KEY });
  shared.push({ type: "secret_text", name: "STRIPE_WEBHOOK_SECRET", text: hook.secret });
  console.log("card checkout: on (Stripe", acct.id + ")");
} else {
  console.log("card checkout: STRIPE_SECRET_KEY not set, card orders go through PayPal");
}

const PP_ID = process.env.PAYPAL_CLIENT_ID, PP_SECRET = process.env.PAYPAL_SECRET;
if (PP_ID && PP_SECRET) {
  const r = await fetch("https://api-m.paypal.com/v1/oauth2/token", {
    method: "POST",
    headers: { Authorization: "Basic " + Buffer.from(`${PP_ID}:${PP_SECRET}`).toString("base64"),
      "Content-Type": "application/x-www-form-urlencoded" },
    body: "grant_type=client_credentials"
  });
  if (!r.ok) throw new Error(`PayPal keys did not sign in (live): ${r.status}`);
  shared.push({ type: "plain_text", name: "PAYPAL_CLIENT_ID", text: PP_ID });
  shared.push({ type: "secret_text", name: "PAYPAL_SECRET", text: PP_SECRET });
  console.log("venmo: on (PayPal live keys)");
} else {
  console.log("venmo: PAYPAL_CLIENT_ID / PAYPAL_SECRET not set, Venmo not offered");
}
if (process.env.PAYPAL_MERCHANT_ID) {
  shared.push({ type: "plain_text", name: "PAYPAL_MERCHANT_ID", text: process.env.PAYPAL_MERCHANT_ID.trim() });
  console.log("paypal standard: merchant ID in place of the account email");
}

const code = readFileSync(new URL("dist/worker.js", import.meta.url));
async function upload(name, extra) {
  const form = new FormData();
  form.append("metadata", new Blob([JSON.stringify({
    main_module: "worker.js", compatibility_date: "2025-01-01", ...extra
  })], { type: "application/json" }));
  form.append("worker.js", new Blob([code], { type: "application/javascript+module" }), "worker.js");
  const r = await cf(`/accounts/${account}/workers/scripts/${name}`, { method: "PUT", body: form });
  console.log("uploaded", name, r.etag || "");
}

try {
  await upload(FRONT, {
    bindings: [{ type: "service", name: "ASSETS", service: SCRIPT, environment: "production" }, ...shared],
    keep_bindings: ["secret_text", "secret_key"]
  });
} catch (e) {
  if (newWebhookId) await stripeApi("DELETE", `/v1/webhook_endpoints/${newWebhookId}`).catch(() => {});
  throw e;
}

// Check fenderu-front on its own workers.dev address.
const sub = (await cf(`/accounts/${account}/workers/subdomain`)).subdomain;
if (!sub) throw new Error("account has no workers.dev subdomain");
await cf(`/accounts/${account}/workers/scripts/${FRONT}/subdomain`, {
  method: "POST", headers: { "Content-Type": "application/json" },
  body: JSON.stringify({ enabled: true, previews_enabled: false })
});
const preview = `https://${FRONT}.${sub}.workers.dev`;
let ok = false, why = "";
for (let i = 0; i < 12 && !ok; i++) {
  await new Promise((r) => setTimeout(r, 10000));
  try {
    const page = await fetch(`${preview}/?check=${Date.now()}`);
    const html = await page.text();
    const img = await fetch(`${preview}/og-image.jpg`);
    const terms = await fetch(`${preview}/terms`);
    const copyClean = !/elastic top|edge[\s-]to[\s-]edge|like fabric covers|missouri|down to (your|the) (fenders|dock lines)|sold as a (2|two)[\s-]*pack/i.test(html);
    why = `page ${page.status}, wiring ${html.includes("__fuWired")}, price ${html.includes("$119")}, ` +
      `how-to-order ${html.includes('id="how"')}, image ${img.status}, terms ${terms.status}, copy ${copyClean}`;
    ok = page.ok && html.includes("__fuWired") && html.includes("$119") && !html.includes('id="how"') && img.ok && terms.ok && copyClean;
  } catch (e) { why = String(e); }
  console.log("front check:", why);
}
console.log(`FRONT_URL=${preview}`);
if (!ok) {
  const d = (await cf(`/accounts/${account}/workers/domains`)).find((x) => x.hostname === "fenderu.com");
  if (!d) await cf(`/accounts/${account}/workers/domains`, { method: "PUT", headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ hostname: "fenderu.com", service: SCRIPT, environment: "production",
      zone_id: "c7fe0e0a04190f31b593c231f44272f9", override_existing_origin: true }) });
  throw new Error(`fenderu-front failed its check (${why})`);
}
console.log("fenderu-front passed its check");

// Point fenderu.com at fenderu-front, then check it live; revert on failure.
const HOSTNAME = "fenderu.com";
const ZONE_ID = "c7fe0e0a04190f31b593c231f44272f9";
const attach = (service) => cf(`/accounts/${account}/workers/domains`, {
  method: "PUT", headers: { "Content-Type": "application/json" },
  body: JSON.stringify({ hostname: HOSTNAME, service, environment: "production", zone_id: ZONE_ID })
});
const current = (await cf(`/accounts/${account}/workers/domains`)).find((d) => d.hostname === HOSTNAME);
console.log(`${HOSTNAME} currently on ${current ? current.service : "nothing"}`);
if (!current || current.service !== FRONT) {
  try {
    await attach(FRONT);
  } catch (e) {
    // Never leave fenderu.com unattached: fall back to the original Worker.
    await attach(SCRIPT).catch((e2) => console.log("restore failed:", e2.message));
    throw e;
  }
  console.log(`${HOSTNAME} pointed at ${FRONT}`);
}

let live = false;
for (let i = 0; i < 12 && !live; i++) {
  await new Promise((r) => setTimeout(r, 10000));
  try {
    const page = await fetch(`https://${HOSTNAME}/?check=${Date.now()}`);
    const html = await page.text();
    const img = await fetch(`https://${HOSTNAME}/og-image.jpg`);
    why = `page ${page.status}, wiring ${html.includes("__fuWired")}, price ${html.includes("$119")}, ` +
      `how-to-order ${html.includes('id="how"')}, image ${img.status}`;
    live = page.ok && html.includes("__fuWired") && html.includes("$119") && !html.includes('id="how"') && img.ok;
  } catch (e) { why = String(e); }
  console.log("live check:", why);
}
if (!live) {
  console.log(`${HOSTNAME} failed its live check; switching it back to ${SCRIPT}`);
  await attach(SCRIPT);
  throw new Error(`live check failed (${why}); ${HOSTNAME} restored to ${SCRIPT}`);
}
console.log(`LIVE: ${HOSTNAME} is serving the fixed site`);
