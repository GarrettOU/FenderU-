// fenderu-front: serves fenderu.com. Pages and files come from the `fenderu`
// Worker over the ASSETS service binding; this code owns /api/* and adds the
// checkout wiring to every page.
//
// Payment at checkout (one Place Order button, the method is chosen above it):
//   Card   -> Stripe Checkout when STRIPE_SECRET_KEY is set (cards, Apple Pay,
//             Google Pay and whatever else is switched on in the Stripe
//             dashboard); otherwise PayPal's hosted page, which takes cards
//             without a PayPal account.
//   PayPal -> PayPal's hosted page; the sale comes back through the IPN.
//   Venmo  -> PayPal's Venmo button, shown only when PAYPAL_CLIENT_ID and
//             PAYPAL_SECRET are set. Stripe has no Venmo for US businesses,
//             and PayPal's hosted page doesn't offer it, so this is the only
//             verified way to take Venmo.
// An order is only ever recorded from a verified payment.

// Filled in by build.mjs from wire-checkout.js.
const WIRE_CHECKOUT = __WIRE_CHECKOUT__;

const JSON_HEADERS = { "Content-Type": "application/json" };
const PRICE_CENTS = 11900; // $119 per 2-pack, free shipping
// Cyber Monday (Garrett, 25 Nov 2026: "$89 ... for cyber Monday only").
// Mon 30 Nov 2026, midnight to midnight Central. Outside this window every
// price is $119 again on its own; nothing needs switching back.
const SALE_START = Date.parse("2026-11-30T06:00:00Z");
const SALE_END = Date.parse("2026-12-01T06:00:00Z");
const SALE_CENTS = 8900;
export function saleOn(now = Date.now()) { return now >= SALE_START && now < SALE_END; }
export function priceCents(now = Date.now()) { return saleOn(now) ? SALE_CENTS : PRICE_CENTS; }
export function applySalePrice(html) {
  return html
    .replace(/"price":"119\.00"/g, '"price":"89.00"')
    .replace(/var PRICE(\s*)=\s*119;/g, (m, sp) => `var PRICE${sp}= 89;`)
    .replace(/\$119\.00/g, "$89.00")
    .replace(/\$119\b/g, "$89");
}
const PRODUCT_NAME = "FenderU MAGA Fender Cover 2-Pack";
const CARRIER = "UPS";
const PAYPAL_RECEIVER = "garrettfrench1979@gmail.com";
// Make scenario "FenderU - new order alert" emails each new order to Garrett.
const ORDER_ALERT_URL = "https://hook.us2.make.com/vnrslz7r1mgscxh8ff28dx32gkghy33g";

// Reels built in marketing/reels after the site's files were frozen, served
// from the repo at a pinned commit so Facebook gets a real video/mp4 URL.
const REELS = {
  "/media/fb/reel-d-make-america-great-again.mp4":
    "https://raw.githubusercontent.com/GarrettOU/FenderU-/9c0a5e0/marketing/reels/maga-on-the-water.mp4",
  // 18 Nov 2026 pack (Garrett: "post the pack") and the 6 Nov approved P1-P6, all rebuilt
  // 3 Dec 2026 without "sold as a 2-pack" on screen (commit 08f909f). R4 was retired
  // 11 Dec 2026 (its opener was the banned "dock grit" line, Garrett 21 Nov) and is no
  // longer served; P2 is mapped but out of every rotation until there is a bare-fender
  // photo (Garrett, 3 Dec: "you need to show a bare fender"). R3 and P3 lost their
  // "right down to the fenders" line (Garrett, 20 Nov) and live at 2bc49b3.
  "/media/fb/R1-fits-your-fenders.mp4":
    "https://raw.githubusercontent.com/GarrettOU/FenderU-/08f909f7bb7243cb96305ea82c580480b8d62bb1/marketing/content/2026-11-18/reels/R1-fits-your-fenders.mp4",
  "/media/fb/R2-show-your-patriotism.mp4":
    "https://raw.githubusercontent.com/GarrettOU/FenderU-/08f909f7bb7243cb96305ea82c580480b8d62bb1/marketing/content/2026-11-18/reels/R2-show-your-patriotism.mp4",
  "/media/fb/R3-make-america-great-again.mp4":
    "https://raw.githubusercontent.com/GarrettOU/FenderU-/2bc49b3e47c80e9780b623c52198510ae62d95f0/marketing/content/2026-11-18/reels/R3-make-america-great-again.mp4",
  "/media/fb/R5-they-havent-seen-these-yet.mp4":
    "https://raw.githubusercontent.com/GarrettOU/FenderU-/08f909f7bb7243cb96305ea82c580480b8d62bb1/marketing/content/2026-11-18/reels/R5-they-havent-seen-these-yet.mp4",
  "/media/fb/P1-they-havent-seen-these-yet.mp4":
    "https://raw.githubusercontent.com/GarrettOU/FenderU-/08f909f7bb7243cb96305ea82c580480b8d62bb1/marketing/tiktok-instagram/drafts/P1-they-havent-seen-these-yet.mp4",
  "/media/fb/P2-bare-fenders.mp4":
    "https://raw.githubusercontent.com/GarrettOU/FenderU-/08f909f7bb7243cb96305ea82c580480b8d62bb1/marketing/tiktok-instagram/drafts/P2-bare-fenders.mp4",
  "/media/fb/P3-make-america-great-again.mp4":
    "https://raw.githubusercontent.com/GarrettOU/FenderU-/2bc49b3e47c80e9780b623c52198510ae62d95f0/marketing/tiktok-instagram/drafts/P3-make-america-great-again.mp4",
  "/media/fb/P4-show-your-patriotism.mp4":
    "https://raw.githubusercontent.com/GarrettOU/FenderU-/08f909f7bb7243cb96305ea82c580480b8d62bb1/marketing/tiktok-instagram/drafts/P4-show-your-patriotism.mp4",
  "/media/fb/P5-plain-white-fenders.mp4":
    "https://raw.githubusercontent.com/GarrettOU/FenderU-/08f909f7bb7243cb96305ea82c580480b8d62bb1/marketing/tiktok-instagram/drafts/P5-plain-white-fenders.mp4",
  "/media/fb/P6-boat-dads.mp4":
    "https://raw.githubusercontent.com/GarrettOU/FenderU-/08f909f7bb7243cb96305ea82c580480b8d62bb1/marketing/tiktok-instagram/drafts/P6-boat-dads.mp4"
};

// Garrett's on-the-boat photos (28 Oct 2026, marketing/runway). 9 Nov 2026: the
// sharp/ set was over-sharpened (halos); the gallery now serves marketing/runway/clean/
// (one Lanczos downscale from the 2752 px originals, one light unsharp pass) at
// 720/1100/1440/2200 under /media/runway/v3/, pinned to a commit. The old paths map
// to the same clean files so nothing cached breaks.
const PHOTOS = {
  "/media/runway/v3/02-red-express-cruiser-720.jpg":
    "https://raw.githubusercontent.com/GarrettOU/FenderU-/a5f35af91e8ac3e3ee2fb35aa0dfa3851f8e71c1/marketing/runway/clean/02-red-express-cruiser-720.jpg",
  "/media/runway/v3/02-red-express-cruiser-1100.jpg":
    "https://raw.githubusercontent.com/GarrettOU/FenderU-/a5f35af91e8ac3e3ee2fb35aa0dfa3851f8e71c1/marketing/runway/clean/02-red-express-cruiser-1100.jpg",
  "/media/runway/v3/02-red-express-cruiser-1440.jpg":
    "https://raw.githubusercontent.com/GarrettOU/FenderU-/a5f35af91e8ac3e3ee2fb35aa0dfa3851f8e71c1/marketing/runway/clean/02-red-express-cruiser-1440.jpg",
  "/media/runway/v3/02-red-express-cruiser-2200.jpg":
    "https://raw.githubusercontent.com/GarrettOU/FenderU-/a5f35af91e8ac3e3ee2fb35aa0dfa3851f8e71c1/marketing/runway/clean/02-red-express-cruiser-2200.jpg",
  "/media/runway/02-red-express-cruiser-720.jpg":
    "https://raw.githubusercontent.com/GarrettOU/FenderU-/a5f35af91e8ac3e3ee2fb35aa0dfa3851f8e71c1/marketing/runway/clean/02-red-express-cruiser-720.jpg",
  "/media/runway/02-red-express-cruiser-1100.jpg":
    "https://raw.githubusercontent.com/GarrettOU/FenderU-/a5f35af91e8ac3e3ee2fb35aa0dfa3851f8e71c1/marketing/runway/clean/02-red-express-cruiser-1100.jpg",
  "/media/runway/02-red-express-cruiser.jpg":
    "https://raw.githubusercontent.com/GarrettOU/FenderU-/a5f35af91e8ac3e3ee2fb35aa0dfa3851f8e71c1/marketing/runway/clean/02-red-express-cruiser-1440.jpg",
  "/media/runway/v3/03-yellow-bowrider-720.jpg":
    "https://raw.githubusercontent.com/GarrettOU/FenderU-/a5f35af91e8ac3e3ee2fb35aa0dfa3851f8e71c1/marketing/runway/clean/03-yellow-bowrider-720.jpg",
  "/media/runway/v3/03-yellow-bowrider-1100.jpg":
    "https://raw.githubusercontent.com/GarrettOU/FenderU-/a5f35af91e8ac3e3ee2fb35aa0dfa3851f8e71c1/marketing/runway/clean/03-yellow-bowrider-1100.jpg",
  "/media/runway/v3/03-yellow-bowrider-1440.jpg":
    "https://raw.githubusercontent.com/GarrettOU/FenderU-/a5f35af91e8ac3e3ee2fb35aa0dfa3851f8e71c1/marketing/runway/clean/03-yellow-bowrider-1440.jpg",
  "/media/runway/v3/03-yellow-bowrider-2200.jpg":
    "https://raw.githubusercontent.com/GarrettOU/FenderU-/a5f35af91e8ac3e3ee2fb35aa0dfa3851f8e71c1/marketing/runway/clean/03-yellow-bowrider-2200.jpg",
  "/media/runway/03-yellow-bowrider-720.jpg":
    "https://raw.githubusercontent.com/GarrettOU/FenderU-/a5f35af91e8ac3e3ee2fb35aa0dfa3851f8e71c1/marketing/runway/clean/03-yellow-bowrider-720.jpg",
  "/media/runway/03-yellow-bowrider-1100.jpg":
    "https://raw.githubusercontent.com/GarrettOU/FenderU-/a5f35af91e8ac3e3ee2fb35aa0dfa3851f8e71c1/marketing/runway/clean/03-yellow-bowrider-1100.jpg",
  "/media/runway/03-yellow-bowrider.jpg":
    "https://raw.githubusercontent.com/GarrettOU/FenderU-/a5f35af91e8ac3e3ee2fb35aa0dfa3851f8e71c1/marketing/runway/clean/03-yellow-bowrider-1440.jpg",
  "/media/runway/v3/05-teal-wakeboat-party-720.jpg":
    "https://raw.githubusercontent.com/GarrettOU/FenderU-/a5f35af91e8ac3e3ee2fb35aa0dfa3851f8e71c1/marketing/runway/clean/05-teal-wakeboat-party-720.jpg",
  "/media/runway/v3/05-teal-wakeboat-party-1100.jpg":
    "https://raw.githubusercontent.com/GarrettOU/FenderU-/a5f35af91e8ac3e3ee2fb35aa0dfa3851f8e71c1/marketing/runway/clean/05-teal-wakeboat-party-1100.jpg",
  "/media/runway/v3/05-teal-wakeboat-party-1440.jpg":
    "https://raw.githubusercontent.com/GarrettOU/FenderU-/a5f35af91e8ac3e3ee2fb35aa0dfa3851f8e71c1/marketing/runway/clean/05-teal-wakeboat-party-1440.jpg",
  "/media/runway/v3/05-teal-wakeboat-party-2200.jpg":
    "https://raw.githubusercontent.com/GarrettOU/FenderU-/a5f35af91e8ac3e3ee2fb35aa0dfa3851f8e71c1/marketing/runway/clean/05-teal-wakeboat-party-2200.jpg",
  "/media/runway/05-teal-wakeboat-party-720.jpg":
    "https://raw.githubusercontent.com/GarrettOU/FenderU-/a5f35af91e8ac3e3ee2fb35aa0dfa3851f8e71c1/marketing/runway/clean/05-teal-wakeboat-party-720.jpg",
  "/media/runway/05-teal-wakeboat-party-1100.jpg":
    "https://raw.githubusercontent.com/GarrettOU/FenderU-/a5f35af91e8ac3e3ee2fb35aa0dfa3851f8e71c1/marketing/runway/clean/05-teal-wakeboat-party-1100.jpg",
  "/media/runway/05-teal-wakeboat-party.jpg":
    "https://raw.githubusercontent.com/GarrettOU/FenderU-/a5f35af91e8ac3e3ee2fb35aa0dfa3851f8e71c1/marketing/runway/clean/05-teal-wakeboat-party-1440.jpg"
};

const json = (body, status = 200) => new Response(JSON.stringify(body), { status, headers: JSON_HEADERS });
const clip = (v, n = 300) => typeof v === "string" ? v.trim().slice(0, n) : "";


// Free visit counter for the Dec 2026 test: one row per page view or checkout
// start. Stores where the visitor came from (?from= tag or the referring site),
// never an IP address or anything about the person.
const BOT_RE = /bot|crawl|spider|slurp|preview|facebookexternalhit|bingpreview|headless|lighthouse|curl|wget|python|node-fetch/i;
function sourceOf(request, url) {
  const tag = clip(url.searchParams.get("from") || "", 40).toLowerCase().replace(/[^a-z0-9_-]/g, "");
  let refHost = "";
  try { refHost = new URL(request.headers.get("Referer") || "").hostname.toLowerCase(); } catch (e) {}
  if (refHost.endsWith("fenderu.com")) refHost = "";
  return { src: tag || refHost || "direct", ref: refHost };
}
// Coarse, non-personal bucket of the client that opened the page.
function agentBucket(ua) {
  if (/FBAN|FBAV|FB_IAB|FBIOS|FB4A/i.test(ua)) return "fbapp";
  if (/Instagram/i.test(ua)) return "igapp";
  if (/TikTok|musical_ly|BytedanceWebview|Bytedance/i.test(ua)) return "tiktokapp";
  if (/Pinterest/i.test(ua)) return "pinterest";
  if (!ua || /HeadlessChrome|Playwright|Puppeteer|PhantomJS|Selenium|Go-http-client|Java\/|okhttp|axios|libwww|HttpClient|Scrapy|WebFetch|Claude|Anthropic/i.test(ua)) return "automation";
  if (/Mozilla\//.test(ua) && /(Chrome|Safari|Firefox|Edg|OPR)\//.test(ua)) return "browser";
  return "other";
}
// Our own checks: open the site once with ?nocount=1 and that browser is
// left out of every count from then on (cookie fu_nocount).
function isOwnCheck(request, url) {
  // The deploy's own page checks (?check=) and server-side fetches don't count either.
  return url.searchParams.get("nocount") === "1" || url.searchParams.has("check") ||
    /^(node|undici)/i.test(request.headers.get("User-Agent") || "") ||
    /(?:^|;\s*)fu_nocount=1/.test(request.headers.get("Cookie") || "");
}
async function logVisit(env, request, url, kind) {
  if (!env.DB) return;
  if (BOT_RE.test(request.headers.get("User-Agent") || "")) return;
  if (isOwnCheck(request, url)) return;
  let { src, ref } = sourceOf(request, url);
  // 5 Dec 2026: an untagged, unreferred view keeps a coarse bucket of what
  // opened the page (the Facebook, Instagram, TikTok or Pinterest app, a plain
  // browser, or automation), so real people from the posts can be told apart
  // from crawlers and this account's own agents. No IP, no raw user agent.
  if (src === "direct") src = "direct-" + agentBucket(request.headers.get("User-Agent") || "");
  await env.DB.prepare("INSERT INTO visits (kind, path, src, ref) VALUES (?, ?, ?, ?)")
    .bind(kind, clip(url.pathname, 120), src, ref || null).run();
}
// Buttons on the page report clicks here (Add to Cart, Proceed to Checkout,
// Continue to Payment), so a buyer who leaves for PayPal is still counted.
// The page sends the visit's own ?from= tag and referring site along.
const TRACK_KINDS = { cart: "cart", start: "checkout-start", pay: "pay-click" };
async function trackClick(request, env, url) {
  const kind = TRACK_KINDS[url.searchParams.get("kind") || ""];
  if (!kind || !env.DB) return new Response(null, { status: 204 });
  if (BOT_RE.test(request.headers.get("User-Agent") || "")) return new Response(null, { status: 204 });
  if (isOwnCheck(request, url)) return new Response(null, { status: 204 });
  const tag = clip(url.searchParams.get("from") || "", 40).toLowerCase().replace(/[^a-z0-9_-]/g, "");
  let ref = clip(url.searchParams.get("ref") || "", 120).toLowerCase().replace(/[^a-z0-9.-]/g, "");
  if (ref.endsWith("fenderu.com")) ref = "";
  await env.DB.prepare("INSERT INTO visits (kind, path, src, ref) VALUES (?, ?, ?, ?)")
    .bind(kind, "/", tag || ref || "direct", ref || null).run().catch(() => {});
  return new Response(null, { status: 204 });
}

export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);
    const post = request.method === "POST";

    if (url.pathname === "/api/orders-summary") return ordersSummary(request, env);
    if (url.pathname === "/api/order") {
      return json({ error: "This endpoint is closed. Orders are only recorded from a verified payment." }, 410);
    }
    if (post && url.pathname === "/api/track") return trackClick(request, env, url);
    if (post && (url.pathname === "/api/checkout" || url.pathname === "/api/paypal/order")) ctx.waitUntil(logVisit(env, request, url, "checkout").catch(() => {}));
    if (post && url.pathname === "/api/checkout") return cardCheckout(request, env, url);
    if (post && url.pathname === "/api/stripe-webhook") return stripeWebhook(request, env, ctx);
    if (post && url.pathname === "/api/paypal-ipn") return paypalIpn(request, env, ctx);
    if (post && url.pathname === "/api/paypal/order") return paypalCreateOrder(request, env);
    if (post && url.pathname === "/api/paypal/capture") return paypalCapture(request, env, ctx);
    if (url.pathname === "/merchant-feed.xml") return merchantFeed();
    if (REELS[url.pathname]) return serveReel(request, REELS[url.pathname]);
    if (PHOTOS[url.pathname]) return servePhoto(request, PHOTOS[url.pathname]);

    // Back from Stripe (/?thanks=1&sid=cs_...): save the paid order right away,
    // in case Stripe's webhook is slow or missed.
    const sid = url.searchParams.get("sid");
    if (sid && env.STRIPE_SECRET_KEY && /^cs_[A-Za-z0-9_]+$/.test(sid)) {
      ctx.waitUntil(confirmSession(env, sid, ctx).catch(() => {}));
    }

    const raw = await env.ASSETS.fetch(request);
    const type = raw.headers.get("Content-Type") || "";
    // The sitemap's photo titles come from the page files, so they get the same copy rules.
    if (url.pathname === "/sitemap.xml" && request.method === "GET" && raw.status === 200) {
      const h = new Headers(raw.headers);
      ["content-length", "etag"].forEach((k) => h.delete(k));
      return new Response(scrubCopy(await raw.text()), { status: 200, headers: h });
    }
    if (!type.includes("text/html")) return raw;
    if (request.method === "GET") ctx.waitUntil(logVisit(env, request, url, "view").catch(() => {}));
    const headers = new Headers(raw.headers);
    headers.delete("content-length");
    let html = scrubCopy(await raw.text());
    if (saleOn()) html = applySalePrice(html);
    html = pageFixes(html);
    // Pages are never cached, so the Cyber Monday price comes and goes on time.
    headers.set("Cache-Control", "no-cache");
    if (url.searchParams.get("nocount") === "1") headers.append("Set-Cookie", "fu_nocount=1; Path=/; Max-Age=31536000; Secure; SameSite=Lax");
    // PayPal Standard takes the merchant ID in place of the account email, so
    // the page source doesn't carry Garrett's address.
    if (env.PAYPAL_MERCHANT_ID) html = html.split("business=garrettfrench1979%40gmail.com").join("business=" + encodeURIComponent(env.PAYPAL_MERCHANT_ID));
    const res = new Response(html, { status: raw.status, statusText: raw.statusText, headers });

    const flags = (/^https:\/\/buy\.stripe\.com\/[A-Za-z0-9]+$/.test(STRIPE_LINK) ? `window.FU_STRIPE_LINK=${JSON.stringify(STRIPE_LINK)};` : "") +
      (env.STRIPE_SECRET_KEY ? "window.FU_CARD_CHECKOUT=true;" : "") +
      (env.PAYPAL_CLIENT_ID && env.PAYPAL_SECRET ? `window.FU_PAYPAL_CLIENT_ID=${JSON.stringify(env.PAYPAL_CLIENT_ID)};` : "");
    return new HTMLRewriter()
      .on(".hero-cta", {
        element(el) {
          el.before(`<p class="fu-gift" style="margin:0 0 .65rem;font-weight:700;font-size:1.02rem;color:#ffffff;letter-spacing:.01em">${GIFT_LINE}</p>`, { html: true });
        }
      })
      .on("footer", {
        element(el) {
          el.append(FOLLOW_COL, { html: true });
        }
      })
      .on("body", {
        element(el) {
          el.append(`<script>${flags}${WIRE_CHECKOUT}</script>`, { html: true });
        }
      })
      .transform(res);
  }
};

// Garrett's yes, 1 Dec 2026 ("Make all four"):
// - The reviews block leads with the first-20 photo offer; "No reviews yet" and
//   "New Product, First Season" come off.
// - The boat-dad gift line (his approved post wording) sits above the hero button.
const GIFT_LINE = "Christmas gift for the boat dad.";
// Social links (Garrett's yes to the sales plan, 13 Dec 2026: "social links on
// fenderu.com"). FenderU business accounts only, never his personal profiles.
// A fourth footer column; on desktop the footer grid gets a fourth track.
const SOCIAL = [
  ["Facebook", "https://www.facebook.com/profile.php?id=61591956353899"],
  ["Instagram", "https://www.instagram.com/fenderu.kc/"],
  ["TikTok", "https://www.tiktok.com/@fenderullc"],
  ["YouTube", "https://www.youtube.com/@FenderUcom"]
];
const FOLLOW_COL = `<style>@media (min-width:741px){footer{grid-template-columns:2fr 1fr 1fr 1fr}}</style><div class="fc"><h4>Follow</h4>` +
  SOCIAL.map(([n, u]) => `<a href="${u}" target="_blank" rel="noopener">${n}</a>`).join("") + `</div>`;
// Stripe card checkout (Garrett, 1 Dec 2026: "Set up Stripe"). PayPal has refused
// payments to his account since his switch to a Business account. When this
// holds his Stripe Payment Link (https://buy.stripe.com/...), Proceed to Checkout
// opens Stripe's own card page ($119 two-pack, shipping address collected there).
// Empty = the site's PayPal checkout. Never point this at eBay (Garrett, 1 Dec).
const STRIPE_LINK = "https://buy.stripe.com/00wfZjfnW9SZ7zP2cH2kw02";
export function pageFixes(html) {
  return html
    .replace(/<p class="sec-tag">Reviews<\/p>(\s*)<h2 class="sec-title">New Product, First Season<\/h2>/,
      (m, a) => `<p class="sec-tag">First 20 Customers</p>${a}<h2 class="sec-title">We Pay $20 for Great Boat Photos</h2>`)
    // Garrett, 9 Dec 2026: "dont say $20 for real photos ... If someone sends me a picture that i can
    // use on my website, i'll pay them $20 for that." His line #3 is the heading; the card is his words.
    .replace(/<strong>The first 20 customers get \$20 back for a real photo of the covers on your boat\.<\/strong>\s*Email it to info@fenderu\.com and I(['’]|&rsquo;|&#8217;|&#39;)ll send the refund and post the photo right here\./,
      () => `<strong>Send a photo of the covers on your boat to info@fenderu.com.</strong> If I can use it on the website, I'll pay you $20.`)
    .replace(/No reviews yet\s*(—|&mdash;|&#8212;)\s*here(['’]|&rsquo;|&#8217;|&#39;)s the deal instead/, () => "How it works")
    .replace(/These just went on sale, so I(['’]|&rsquo;|&#8217;|&#39;)m not going to put words in anybody(['’]|&rsquo;|&#8217;|&#39;)s mouth\.\s*/, "")
    // Garrett's 21 Nov 2026 ban (HQ.md section 3), applied to the site 11 Dec 2026: every line
    // of that kind in the Why Neoprene section comes out, and nothing goes in its place.
    .replace(/Your fenders take a beating every time you dock\s*(—|&mdash;|&#8212;|-)\s*sun, salt, dock rub, and grit grind them down year after year\.\s*/, "")
    .replace(/<div class="neo-card">\s*<div class="neo-icon">[^<]*<\/div>\s*<div class="neo-card-title">Zero-Scuff Barrier[^<]*<\/div>\s*<div class="neo-card-body">Every time your boat rubs against a dock or piling, bare fenders transfer grit and dock residue directly onto your hull finish\. A soft neoprene surface sits between the fender and your hull instead of bare vinyl and dock grit\.<\/div>\s*<\/div>\s*/, "")
    .replace(/Fenders are not cheap to replace, and sun and dock grit are what wear them out\.\s*/, "")
    .replace(/<li>Salt-resistant\s*(—|&mdash;|&#8212;|-)\s*no grit buildup<\/li>\s*/, "");
}

// Garrett banned "edge to edge" and "Made for American Boats" everywhere.
// The page source is clean now; this stays as a backstop.
export function scrubCopy(html) {
  return html
    .replace(/,?\s*(printed\s+)?edge[\s-]to[\s-]edge/gi, "")
    .replace(/made for american boats\.?\s*/gi, "")
    .replace(/([^.])\.\.(?=\s)/g, "$1.")
    // Hidden Netlify order form left over from the old host; nothing posts to it.
    .replace(/<form name="fenderu-order"[^>]*data-netlify[^>]*>[\s\S]*?<\/form>\s*/i, "")
    // Garrett banned "the pair" (21 Oct). The link-preview tags still had it.
    .replace(/\$119 the pair with free shipping\./g, () => "$119 for the two-pack, free shipping.")
    .replace(/\$119 the pair/g, () => "$119 for the two-pack")
    // COPY RULES (Garrett, approved wording). The page files in the `fenderu`
    // Worker still carry the old lines, so these rewrites are the fix. They
    // live only here, on this repo's default branch; build.mjs refuses to
    // build if any of them stops working. Lost once already (16 Nov fix sat on
    // a side branch, 18 Nov deploy went out without it), so never remove them.
    .replace(/<strong>Elastic top<\/strong>(\s*)(—|&mdash;|&#8212;)(\s*)stretches over the fender and holds its shape/g,
      (m, a, d, b) => `<strong>Drawstring at both ends</strong>${a}${d}${b}cinches snug over the fender`)
    .replace(/The elastic top stretches a bit to take up small differences, so here/g, () => "Drawstrings at both ends cinch it snug, so here")
    .replace(/won(['’]|&rsquo;|&#8217;|&#39;)t absorb water like fabric covers/g, (m, q) => `won${q}t absorb water like other fabrics`)
    .replace(/\bMissouri\b/g, () => "Kansas")
    // Garrett banned "Right Down to Your Fenders" and its family (20 Nov 2026).
    .replace(/(\s*(—|&mdash;|&#8212;)\s*)?<span>\s*Right Down to Your Fenders\s*<\/span>/gi, "")
    .replace(/\s*(—|&mdash;|&#8212;)\s*right down to (your|the) (fenders|dock lines)/gi, "")
    // Garrett banned "sold as a 2-pack" (3 Dec 2026: "don't say sold as a two pack").
    // Whole list items first, then the sentence wherever else it sits.
    .replace(/\s*<li>\s*(?:<span>\s*<strong>\s*)?Sold as a (?:2|two)[\s-]*pack\.?\s*(?:<\/strong>\s*<\/span>\s*)?<\/li>/gi, "")
    .replace(/\s*Sold as a (?:2|two)[\s-]*pack\.?/gi, "")
    // Garrett, 14 Dec 2026: "I only sell the MAGA fender covers. I don't sell American and MAGA
    // fender covers." No American-flag product wording anywhere; the print is "MAGA print".
    .replace(/American[\s-]flag and MAGA print/gi, () => "MAGA print")
    .replace(/\b[Ff]lag print\b/g, () => "MAGA print")
    // Garrett banned "matched pair" (8 Oct 2026). The sitemap's first photo title still had it.
    .replace(/, a matched pair on the boat/gi, "")
    // Fit list (Garrett, 29 Nov 2026: "yes it fits all those" for the six brands checked against
    // each maker's own listing). Extreme Max BoatTector is a banned name; Taylor Made Hull Gard
    // (oval), Five Oceans and Shoreline Marine (no 8.5" model) were checked and dropped.
    .replace(/Fits 8\.5(?:"|&quot;|″|&#8243;)\s*(?:×|&times;)\s*26(?:"|&quot;|″|&#8243;) cylindrical fenders<\/strong>(\s*(?:—|&mdash;|&#8212;)\s*)Taylor Made, Bass Pro Shops, Dock Edge, Seachoice, Extreme Max and more/g,
      (m, d) => `Fits 8.5" round fenders, 26" to 27" long</strong>${d}Bass Pro Shops, Dock Edge, Seachoice, Taylor Made Super Gard, VEVOR and SKYSHALO`)
    .replace(/>Exact match \(8\.5(?:"|&quot;|″)\s*(?:×|&times;)\s*26(?:"|&quot;|″)\):</g, () => '>Fits, 8.5" × 26":<')
    .replace(/>Close fit \(8\.5(?:"|&quot;|″)\s*(?:×|&times;)\s*27(?:"|&quot;|″)[^)<]*\):<(\/p>\s*<ul[^>]*>)[\s\S]*?(<\/ul>)/g,
      (m, ul, end) => '>Fits, 8.5" × 27":<' + ul + "\n          <li>Bass Pro Shops Inflatable Boat Fender</li>\n          <li>Dock Edge Dolphin Twin Eye</li>\n          <li>Seachoice Twin Eye Ribbed</li>\n        " + end)
    // Dead code and notes from the old Netlify host. The live-rates block is
    // replaced by inert stubs because other functions still reference them.
    .replace(/<!--\s*FIX #8:[\s\S]*?-->\s*/, "")
    .replace(/\/\* Where Venmo orders get recorded[\s\S]*?\*\/\s*/, "")
    .replace(/\/\* ---- LIVE CARRIER RATES[\s\S]*?(?=var US_STATES=)/, () => "var LIVE_RATES=null;\nfunction scheduleLiveRates(){}\n")
    // Six more boats in the gallery section (Garrett's photos, 28 Oct 2026).
    .replace(/(<section class="gallery-sec">[\s\S]*?)(<\/div>\s*<\/section>)/, (m, a, b) => a + GALLERY_CARDS + b);
}
const GALLERY_CARDS = "<div class=\"gallery-card\"><img src=\"/media/runway/v3/02-red-express-cruiser-1100.jpg\" srcset=\"/media/runway/v3/02-red-express-cruiser-720.jpg 720w, /media/runway/v3/02-red-express-cruiser-1100.jpg 1100w, /media/runway/v3/02-red-express-cruiser-1440.jpg 1440w, /media/runway/v3/02-red-express-cruiser-2200.jpg 2200w\" sizes=\"(max-width: 640px) 100vw, (max-width: 1024px) 50vw, 360px\" alt=\"Boat with FenderU MAGA fender covers\" loading=\"lazy\"></div><div class=\"gallery-card\"><img src=\"/media/runway/v3/03-yellow-bowrider-1100.jpg\" srcset=\"/media/runway/v3/03-yellow-bowrider-720.jpg 720w, /media/runway/v3/03-yellow-bowrider-1100.jpg 1100w, /media/runway/v3/03-yellow-bowrider-1440.jpg 1440w, /media/runway/v3/03-yellow-bowrider-2200.jpg 2200w\" sizes=\"(max-width: 640px) 100vw, (max-width: 1024px) 50vw, 360px\" alt=\"Boat with FenderU MAGA fender covers\" loading=\"lazy\"></div><div class=\"gallery-card\"><img src=\"/media/runway/v3/05-teal-wakeboat-party-1100.jpg\" srcset=\"/media/runway/v3/05-teal-wakeboat-party-720.jpg 720w, /media/runway/v3/05-teal-wakeboat-party-1100.jpg 1100w, /media/runway/v3/05-teal-wakeboat-party-1440.jpg 1440w, /media/runway/v3/05-teal-wakeboat-party-2200.jpg 2200w\" sizes=\"(max-width: 640px) 100vw, (max-width: 1024px) 50vw, 360px\" alt=\"Boat with FenderU MAGA fender covers\" loading=\"lazy\"></div>";

// Google Merchant Center product feed (free listings), 20 Dec 2026. A separate
// address only; nothing on the page changes. The price follows the page.
export function merchantFeed(now = Date.now()) {
  const price = (priceCents(now) / 100).toFixed(2);
  const xml = `<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:g="http://base.google.com/ns/1.0">
<channel>
<title>FenderU</title>
<link>https://fenderu.com/</link>
<description>FenderU MAGA fender covers</description>
<item>
<g:id>FU-MAGA-2PK</g:id>
<g:title>MAGA Boat Fender Covers, Marine-Grade Neoprene, 2-Pack</g:title>
<g:description>MAGA fender covers. Marine-grade neoprene boat fender covers with a MAGA print. Two covers in every order. Fits 8.5 inch round fenders, 26 to 27 inches long. Drawstrings at both ends cinch it snug. Slips on in seconds, no tools. Waterproof, salt-resistant, UV protected. Free shipping.</g:description>
<g:link>https://fenderu.com/</g:link>
<g:image_link>https://fenderu.com/og-image.jpg</g:image_link>
<g:additional_image_link>https://fenderu.com/media/southern/g01-pair-portrait.jpg</g:additional_image_link>
<g:availability>in_stock</g:availability>
<g:price>${price} USD</g:price>
<g:condition>new</g:condition>
<g:brand>FenderU</g:brand>
<g:mpn>FU-MAGA-2PK</g:mpn>
<g:identifier_exists>no</g:identifier_exists>
<g:product_type>Boat Fender Covers</g:product_type>
<g:multipack>2</g:multipack>
<g:shipping><g:country>US</g:country><g:price>0.00 USD</g:price></g:shipping>
</item>
</channel>
</rss>
`;
  return new Response(xml, { status: 200, headers: { "Content-Type": "application/xml; charset=utf-8", "Cache-Control": "public, max-age=3600" } });
}

async function serveReel(request, src) {
  const range = request.headers.get("Range");
  const r = await fetch(src, { method: request.method === "HEAD" ? "HEAD" : "GET", headers: range ? { Range: range } : {} });
  const headers = new Headers({ "Content-Type": "video/mp4", "Accept-Ranges": "bytes", "Cache-Control": "public, max-age=86400" });
  for (const h of ["Content-Length", "Content-Range"]) if (r.headers.get(h)) headers.set(h, r.headers.get(h));
  return new Response(r.body, { status: r.status, headers });
}

async function servePhoto(request, src) {
  const r = await fetch(src, { method: request.method === "HEAD" ? "HEAD" : "GET", cf: { cacheTtl: 86400, cacheEverything: true } });
  if (!r.ok) return new Response("Not found", { status: 404 });
  const headers = new Headers({ "Content-Type": "image/jpeg", "Cache-Control": "public, max-age=86400" });
  if (r.headers.get("Content-Length")) headers.set("Content-Length", r.headers.get("Content-Length"));
  return new Response(r.body, { status: 200, headers });
}

// Shipping details from the checkout form; null if anything required is missing.
function shipTo(d) {
  const f = {
    first: clip(d.first, 100), last: clip(d.last, 100), email: clip(d.email, 200), phone: clip(d.phone, 40),
    addr1: clip(d.addr1, 200), addr2: clip(d.addr2, 200), city: clip(d.city, 100),
    state: clip(d.state, 2).toUpperCase(), zip: clip(d.zip, 10)
  };
  if (!f.first || !f.last || !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(f.email) || !f.addr1 || !f.city ||
      !/^[A-Z]{2}$/.test(f.state) || !/^\d{5}(-\d{4})?$/.test(f.zip)) return null;
  f.name = `${f.first} ${f.last}`;
  f.address = f.addr1 + (f.addr2 ? `, ${f.addr2}` : "");
  return f;
}
const quantity = (v) => Math.min(20, Math.max(1, parseInt(v, 10) || 1));

async function saveOrder(env, ctx, o, ref, note) {
  const cols = "created_at,name,email,phone,address,city,state,zip,quantity,carrier,total,payment_method,ref";
  const vals = [o.created_at, o.name, o.email, o.phone, o.address, o.city, o.state, o.zip,
    o.quantity, o.carrier, o.total, o.payment_method, ref];
  let r;
  try {
    // The store's link tag goes in the src column (added 16 Dec 2026).
    r = await env.DB.prepare(`INSERT OR IGNORE INTO orders (${cols},src) VALUES (${vals.map(() => "?").join(",")},?)`)
      .bind(...vals, o.src || null).run();
  } catch (e) {
    // Until that column exists, save the order without it: an order is never lost over the tag.
    if (!/no such column|no column named/i.test(String(e && e.message))) throw e;
    r = await env.DB.prepare(`INSERT OR IGNORE INTO orders (${cols}) VALUES (${vals.map(() => "?").join(",")})`)
      .bind(...vals).run();
  }
  if (r.meta.changes > 0) {
    const alert = alertOrder(env, { ...o, order_id: r.meta.last_row_id, note });
    if (ctx) ctx.waitUntil(alert); else await alert;
  }
}

async function alertOrder(env, order) {
  try {
    const r = await fetch(env.ORDER_ALERT_URL || ORDER_ALERT_URL, {
      method: "POST", headers: JSON_HEADERS, body: JSON.stringify(order)
    });
    if (!r.ok || !order.order_id) return;
    await env.DB.prepare("UPDATE orders SET notified = 1 WHERE id = ?").bind(order.order_id).run();
  } catch (e) {}
}

// ---------- Orders summary (counts only, for the daily sales check) ----------
// Read-only. Needs the X-Report-Key header to equal REPORT_KEY, which deploy.mjs
// sets to the SHA-256 of the Cloudflare deploy token; the Orders report Action
// computes the same value. Returns counts and dates only: never a name,
// address, email or phone number.
async function ordersSummary(request, env) {
  const key = request.headers.get("x-report-key") || "";
  if (!env.REPORT_KEY || key.length !== env.REPORT_KEY.length || key !== env.REPORT_KEY) {
    return json({ error: "forbidden" }, 403);
  }
  try {
    const summary = await env.DB.prepare(
      `SELECT COUNT(*) AS lifetime, MAX(substr(created_at,1,10)) AS latest,
              SUM(CASE WHEN substr(created_at,1,10) >= date('now','-1 day') THEN 1 ELSE 0 END) AS last_24h,
              SUM(CASE WHEN substr(created_at,1,10) >= date('now','-7 day') THEN 1 ELSE 0 END) AS last_7d,
              SUM(CASE WHEN notified = 0 THEN 1 ELSE 0 END) AS unnotified
       FROM orders`).first();
    const recentSql = (cols) => `SELECT id, substr(created_at,1,10) AS day, quantity, payment_method${cols} FROM orders ORDER BY id DESC LIMIT 5`;
    // Fall back to the query without src only when that column is missing; any other error is reported.
    const recent = (await env.DB.prepare(recentSql(", src")).all()
      .catch((e) => {
        if (!/no such column|no column named/i.test(String(e && e.message))) throw e;
        return env.DB.prepare(recentSql("")).all();
      })).results;
    return new Response(JSON.stringify({ summary, recent }), { status: 200, headers: { ...JSON_HEADERS, "Cache-Control": "no-store" } });
  } catch (e) {
    return json({ error: "query failed" }, 500);
  }
}

// ---------- Stripe (cards, Apple Pay, Google Pay) ----------

async function stripe(env, method, path, params) {
  const base = env.STRIPE_API_BASE || "https://api.stripe.com";
  const res = await fetch(base + path, {
    method,
    headers: {
      Authorization: `Bearer ${env.STRIPE_SECRET_KEY}`,
      ...(params ? { "Content-Type": "application/x-www-form-urlencoded" } : {})
    },
    body: params ? new URLSearchParams(params).toString() : undefined
  });
  const body = await res.json();
  if (!res.ok) throw new Error(body?.error?.message || `Stripe ${res.status}`);
  return body;
}

async function cardCheckout(request, env, url) {
  if (!env.STRIPE_SECRET_KEY) return json({ error: "card checkout not configured" }, 503);
  try {
    const d = await request.json();
    const qty = quantity(d.qty);
    const f = shipTo(d);
    if (!f) return json({ error: "missing shipping details" }, 400);
    // No payment_method_types: Checkout shows every method switched on in the
    // Stripe dashboard (cards, Apple Pay, Google Pay, Link, ...). A delayed
    // method such as a bank debit is only recorded once it settles
    // (checkout.session.async_payment_succeeded), never on "unpaid".
    const params = {
      mode: "payment",
      "line_items[0][price_data][currency]": "usd",
      "line_items[0][price_data][unit_amount]": String(priceCents()),
      "line_items[0][price_data][product_data][name]": PRODUCT_NAME,
      "line_items[0][quantity]": String(qty),
      customer_email: f.email,
      success_url: `${url.origin}/?thanks=1&q=${qty}&sid={CHECKOUT_SESSION_ID}`,
      cancel_url: `${url.origin}/`,
      "payment_intent_data[description]": `${PRODUCT_NAME} x ${qty} - ${CARRIER}`,
      "payment_intent_data[shipping][name]": f.name,
      "payment_intent_data[shipping][phone]": f.phone,
      "payment_intent_data[shipping][address][line1]": f.addr1,
      "payment_intent_data[shipping][address][line2]": f.addr2,
      "payment_intent_data[shipping][address][city]": f.city,
      "payment_intent_data[shipping][address][state]": f.state,
      "payment_intent_data[shipping][address][postal_code]": f.zip,
      "payment_intent_data[shipping][address][country]": "US",
      "metadata[name]": f.name, "metadata[email]": f.email, "metadata[phone]": f.phone,
      "metadata[address]": f.address, "metadata[city]": f.city, "metadata[state]": f.state,
      "metadata[zip]": f.zip, "metadata[quantity]": `${qty} x 2-pack`, "metadata[carrier]": CARRIER
    };
    const session = await stripe(env, "POST", "/v1/checkout/sessions", params);
    return json({ url: session.url });
  } catch (e) {
    return json({ error: String(e.message || e).slice(0, 200) }, 502);
  }
}

function stripeOrder(s, method) {
  const m = s.metadata || {};
  // The payment link (buy.stripe.com) collects name, address and phone on
  // Stripe's own page, so those orders carry no metadata: take the ship-to
  // from what Stripe collected (16 Dec 2026, blank ship-to fix).
  const cd = s.customer_details || {};
  const ship = s.collected_information?.shipping_details || s.shipping_details || {};
  const a = ship.address || cd.address || {};
  // Quantity: the line items if Stripe gave them; else the total divided by the
  // pack price when it divides evenly; else say so, so the order is never
  // shipped on a guess.
  const total = s.amount_total || 0;
  const qty = (s.line_items?.data?.[0]?.quantity) ||
    [PRICE_CENTS, SALE_CENTS].map((c) => total / c).find((n) => n >= 1 && Number.isInteger(n)) || null;
  return {
    created_at: new Date().toISOString(),
    name: clip(m.name) || clip(ship.name) || clip(cd.name),
    email: clip(m.email || s.customer_email || cd.email), phone: clip(m.phone) || clip(cd.phone),
    address: clip(m.address) || [clip(a.line1), clip(a.line2)].filter(Boolean).join(", "),
    city: clip(m.city) || clip(a.city), state: clip(m.state) || clip(a.state), zip: clip(m.zip) || clip(a.postal_code),
    quantity: clip(m.quantity) || (qty ? `${qty} x 2-pack` : "unknown, check Stripe"), carrier: clip(m.carrier) || CARRIER,
    total: "$" + ((s.amount_total || 0) / 100).toFixed(2), payment_method: method,
    // The store's link tag (?from=name), sent to Stripe as client_reference_id.
    src: clip(s.client_reference_id || "", 40).toLowerCase().replace(/[^a-z0-9_-]/g, "") || null
  };
}

async function recordStripeOrder(env, s, ctx) {
  if (!s || s.payment_status !== "paid") return false;
  // Payment-link orders carry no quantity in metadata; read it from the line items.
  if (!s.metadata?.quantity && !s.line_items && s.id) {
    try { s = { ...s, line_items: await stripe(env, "GET", `/v1/checkout/sessions/${s.id}/line_items`) }; } catch (e) {}
  }
  await saveOrder(env, ctx, stripeOrder(s, "Card (Stripe)"), s.id, `Paid in full through Stripe. ${s.id}`);
  return true;
}

async function confirmSession(env, sid, ctx) {
  return recordStripeOrder(env, await stripe(env, "GET", `/v1/checkout/sessions/${sid}`), ctx);
}

async function hmacHex(secret, text) {
  const key = await crypto.subtle.importKey("raw", new TextEncoder().encode(secret), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  const sig = await crypto.subtle.sign("HMAC", key, new TextEncoder().encode(text));
  return [...new Uint8Array(sig)].map((b) => b.toString(16).padStart(2, "0")).join("");
}

async function stripeWebhook(request, env, ctx) {
  if (!env.STRIPE_WEBHOOK_SECRET) return json({ error: "not configured" }, 503);
  const raw = await request.text();
  const header = request.headers.get("Stripe-Signature") || "";
  const t = parseInt((header.match(/(?:^|,)t=(\d+)/) || [])[1], 10);
  const sigs = header.split(",").filter((p) => p.startsWith("v1=")).map((p) => p.slice(3));
  if (!t || !sigs.length || Math.abs(Date.now() / 1000 - t) > 300) return json({ error: "bad signature" }, 400);
  if (!sigs.includes(await hmacHex(env.STRIPE_WEBHOOK_SECRET, `${t}.${raw}`))) return json({ error: "bad signature" }, 400);
  const event = JSON.parse(raw);
  const s = event.data?.object;
  if (event.type === "checkout.session.completed" || event.type === "checkout.session.async_payment_succeeded") {
    await recordStripeOrder(env, s, ctx);
  } else if (event.type === "checkout.session.async_payment_failed") {
    ctx.waitUntil(alertOrder(env, {
      ...stripeOrder(s || {}, "Bank payment FAILED"),
      note: "A delayed (bank) payment did not clear. No order was recorded. Do not ship."
    }));
  }
  return json({ received: true });
}

// ---------- PayPal hosted page (PayPal, and cards when Stripe is off) ----------

async function paypalIpn(request, env, ctx) {
  const raw = await request.text();
  try {
    const verify = await fetch(env.PAYPAL_IPN_VERIFY_URL || "https://ipnpb.paypal.com/cgi-bin/webscr", {
      method: "POST",
      headers: { "Content-Type": "application/x-www-form-urlencoded", "User-Agent": "fenderu-ipn" },
      body: "cmd=_notify-validate&" + raw
    });
    if ((await verify.text()).trim() !== "VERIFIED") return new Response("", { status: 200 });
    const f = new URLSearchParams(raw);
    const receiver = (f.get("receiver_email") || f.get("business") || "").toLowerCase();
    const ours = receiver === PAYPAL_RECEIVER || (env.PAYPAL_MERCHANT_ID && f.get("receiver_id") === env.PAYPAL_MERCHANT_ID);
    if (f.get("payment_status") !== "Completed" || !ours || f.get("mc_currency") !== "USD") {
      return new Response("", { status: 200 });
    }
    const txn = clip(f.get("txn_id"), 64);
    const packs = (clip(f.get("item_name")).match(/Qty (\d+)/) || [])[1] || f.get("quantity") || "1";
    await saveOrder(env, ctx, {
      created_at: new Date().toISOString(),
      name: clip(f.get("address_name")) || `${clip(f.get("first_name"))} ${clip(f.get("last_name"))}`.trim(),
      email: clip(f.get("payer_email")), phone: clip(f.get("contact_phone")),
      address: clip(f.get("address_street")).replace(/\r?\n/g, ", "),
      city: clip(f.get("address_city")), state: clip(f.get("address_state")), zip: clip(f.get("address_zip")),
      quantity: `${packs} x 2-pack`, carrier: CARRIER,
      total: "$" + Number(f.get("mc_gross") || 0).toFixed(2), payment_method: "PayPal"
    }, "paypal:" + txn, `Paid in full through PayPal. Transaction ${txn}`);
  } catch (e) {}
  return new Response("", { status: 200 });
}

// ---------- PayPal Orders API (Venmo button) ----------

async function paypalApi(env, method, path, body) {
  const base = env.PAYPAL_API_BASE || "https://api-m.paypal.com";
  const tok = await fetch(base + "/v1/oauth2/token", {
    method: "POST",
    headers: {
      Authorization: "Basic " + btoa(`${env.PAYPAL_CLIENT_ID}:${env.PAYPAL_SECRET}`),
      "Content-Type": "application/x-www-form-urlencoded"
    },
    body: "grant_type=client_credentials"
  }).then((r) => r.json());
  if (!tok.access_token) throw new Error("PayPal sign-in failed");
  const r = await fetch(base + path, {
    method,
    headers: { Authorization: `Bearer ${tok.access_token}`, "Content-Type": "application/json" },
    body: body ? JSON.stringify(body) : undefined
  });
  const j = await r.json();
  if (!r.ok) throw new Error(j?.details?.[0]?.description || j?.message || `PayPal ${r.status}`);
  return j;
}

async function paypalCreateOrder(request, env) {
  if (!env.PAYPAL_CLIENT_ID || !env.PAYPAL_SECRET) return json({ error: "PayPal API not configured" }, 503);
  try {
    const d = await request.json();
    const qty = quantity(d.qty);
    const f = shipTo(d);
    if (!f) return json({ error: "missing shipping details" }, 400);
    const unit = priceCents();
    const total = ((unit * qty) / 100).toFixed(2);
    const meta = { n: f.name, e: f.email, p: f.phone, q: qty };
    const order = await paypalApi(env, "POST", "/v2/checkout/orders", {
      intent: "CAPTURE",
      purchase_units: [{
        description: `${PRODUCT_NAME} x ${qty}`,
        custom_id: JSON.stringify(meta).slice(0, 127),
        amount: {
          currency_code: "USD", value: total,
          breakdown: { item_total: { currency_code: "USD", value: total } }
        },
        items: [{ name: PRODUCT_NAME, quantity: String(qty), unit_amount: { currency_code: "USD", value: (unit / 100).toFixed(2) } }],
        shipping: {
          name: { full_name: f.name },
          address: {
            address_line_1: f.addr1, address_line_2: f.addr2 || undefined, admin_area_2: f.city,
            admin_area_1: f.state, postal_code: f.zip, country_code: "US"
          }
        }
      }],
      application_context: { shipping_preference: "SET_PROVIDED_ADDRESS", brand_name: "FenderU", user_action: "PAY_NOW" }
    });
    return json({ id: order.id });
  } catch (e) {
    return json({ error: String(e.message || e).slice(0, 200) }, 502);
  }
}

async function paypalCapture(request, env, ctx) {
  if (!env.PAYPAL_CLIENT_ID || !env.PAYPAL_SECRET) return json({ error: "PayPal API not configured" }, 503);
  try {
    const { id } = await request.json();
    if (!/^[A-Z0-9]{10,40}$/.test(String(id))) return json({ error: "bad order id" }, 400);
    const o = await paypalApi(env, "POST", `/v2/checkout/orders/${id}/capture`, {});
    const unit = o.purchase_units?.[0] || {};
    const cap = unit.payments?.captures?.[0];
    if (o.status !== "COMPLETED" || !cap || cap.status !== "COMPLETED") return json({ error: "payment not completed" }, 402);
    let meta = {};
    try { meta = JSON.parse(unit.custom_id || "{}"); } catch (e) {}
    const a = unit.shipping?.address || {};
    const method = o.payment_source?.venmo ? "Venmo" : o.payment_source?.card ? "Card (PayPal)" : "PayPal";
    await saveOrder(env, ctx, {
      created_at: new Date().toISOString(),
      name: clip(meta.n) || clip(unit.shipping?.name?.full_name), email: clip(meta.e), phone: clip(meta.p),
      address: [a.address_line_1, a.address_line_2].filter(Boolean).join(", "),
      city: clip(a.admin_area_2), state: clip(a.admin_area_1), zip: clip(a.postal_code),
      quantity: `${quantity(meta.q)} x 2-pack`, carrier: CARRIER,
      total: "$" + Number(cap.amount?.value || 0).toFixed(2), payment_method: method
    }, "ppo:" + cap.id, `Paid in full through ${method}. Capture ${cap.id}`);
    return json({ ok: true });
  } catch (e) {
    return json({ error: String(e.message || e).slice(0, 200) }, 502);
  }
}
