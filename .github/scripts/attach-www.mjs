// One job: makes www.fenderu.com open the store, by attaching it to
// fenderu-front, the Worker that already serves fenderu.com.
// Garrett's yes: 24 Dec 2026. Touches no code, files or settings, and stops
// if www.fenderu.com is already attached or already has a DNS record.
const TOKEN = process.env.CLOUDFLARE_API_TOKEN;
if (!TOKEN) { console.error("CLOUDFLARE_API_TOKEN is not set"); process.exit(1); }
const API = "https://api.cloudflare.com/client/v4";
const HOSTNAME = "www.fenderu.com";
const SERVICE = "fenderu-front";
const ZONE_ID = "c7fe0e0a04190f31b593c231f44272f9";

async function cf(path, init = {}) {
  const r = await fetch(API + path, { ...init, headers: {
    Authorization: `Bearer ${TOKEN}`, "Content-Type": "application/json", ...(init.headers || {}) } });
  const j = await r.json();
  if (!j.success) throw new Error(`${path}: ${JSON.stringify(j.errors)}`);
  return j.result;
}

let account = process.env.CLOUDFLARE_ACCOUNT_ID;
if (!account) {
  const accounts = await cf("/accounts");
  if (accounts.length !== 1) throw new Error(`Set CLOUDFLARE_ACCOUNT_ID; token sees ${accounts.length} accounts`);
  account = accounts[0].id;
}

const domains = `/accounts/${account}/workers/domains`;
const list = await cf(domains);
const store = list.find((d) => d.hostname === "fenderu.com");
if (store?.service !== SERVICE) throw new Error(`fenderu.com is on ${store?.service || "nothing"}, not ${SERVICE}; nothing changed`);
const now = list.find((d) => d.hostname === HOSTNAME);
if (now && now.service !== SERVICE) throw new Error(`${HOSTNAME} is already on ${now.service}; nothing changed`);
if (now) {
  console.log(`${HOSTNAME} is already on ${SERVICE}`);
} else {
  // Without override flags Cloudflare refuses if a DNS record is in the way.
  await cf(domains, { method: "PUT", body: JSON.stringify({
    hostname: HOSTNAME, service: SERVICE, environment: "production", zone_id: ZONE_ID }) });
  console.log(`${HOSTNAME} attached to ${SERVICE}`);
}

let why = "";
for (let i = 0; i < 18; i++) {
  try {
    const page = await fetch(`https://${HOSTNAME}/?check=${Date.now()}`);
    const html = await page.text();
    why = `page ${page.status}, price ${html.includes("$119")}`;
    if (page.ok && html.includes("$119")) { console.log("LIVE:", why); process.exit(0); }
  } catch (e) { why = String(e.cause || e); }
  console.log("waiting:", why);
  await new Promise((r) => setTimeout(r, 10000));
}
console.log(`attached, but not answering yet (${why}); a new certificate can take a while`);
