// Bundles worker.js + wire-checkout.js into dist/worker.js.
import { readFileSync, writeFileSync, mkdirSync } from "node:fs";
const here = new URL(".", import.meta.url);
const wire = readFileSync(new URL("wire-checkout.js", here), "utf8").replace(/<\/script/gi, "<\\/script");
const src = readFileSync(new URL("worker.js", here), "utf8").replace("__WIRE_CHECKOUT__", () => JSON.stringify(wire));
mkdirSync(new URL("dist/", here), { recursive: true });
writeFileSync(new URL("dist/worker.js", here), src);
console.log("built dist/worker.js");

// Copy guard: the corrected wording must survive every deploy. Run the built
// Worker's scrubCopy over the old lines the page files still carry and stop the
// deploy if any banned phrase gets through.
const { scrubCopy } = await import(new URL("dist/worker.js", here).href + "?t=" + Date.now());
const OLD_LINES = [
  "<li><span><strong>Elastic top</strong> — stretches over the fender and holds its shape</span></li>",
  "<li><span><strong>Elastic top</strong> &mdash; stretches over the fender and holds its shape</span></li>",
  "The elastic top stretches a bit to take up small differences, so here's exactly what we've checked",
  "<li>Waterproof &amp; salt-resistant — won't absorb water like fabric covers</li>",
  "<li>Waterproof &amp; salt-resistant — won&rsquo;t absorb water like fabric covers</li>",
  "<p>Neoprene fender covers, printed edge to edge.</p>",
  "<p>Shipped from Missouri.</p>",
  "<image:title>MAGA boat fender covers, a matched pair on the boat</image:title>",
  "<image:title>American flag and MAGA print on marine-grade neoprene</image:title>",
  "<li>Sold as a 2-pack</li>",
  "<p>Flag print. Sold as a 2-pack.</p>",
  "<li><span><strong>Sold as a 2-pack</strong></span></li>",
  "\"description\":\"Marine-grade neoprene boat fender covers with a flag print. Fits standard 8.5in x 26in cylindrical fenders. Sold as a 2-pack.\",",
  "<h2>Make America Great Again — <span>Right Down to Your Fenders</span></h2>",
  "<p class=\"ft\">Make America Great Again — right down to your dock lines. Premium neoprene fender covers",
  "<li><span><strong>Fits 8.5\" × 26\" cylindrical fenders</strong> — Taylor Made, Bass Pro Shops, Dock Edge, Seachoice, Extreme Max and more<span class=\"ft-note\">",
  "<p style=\"margin:0.5rem 0 0.35rem;font-weight:700;color:var(--black)\">Close fit (8.5\" × 27\" — 1\" longer, still snug with the stretch):</p>\n        <ul style=\"margin:0 0 0.5rem;padding-left:1.1rem\">\n          <li>Taylor Made Hull Gard</li>\n          <li>Dock Edge</li>\n          <li>Seachoice Twin Eye Fender</li>\n          <li>Extreme Max BoatTector</li>\n          <li>Five Oceans</li>\n          <li>Bass Pro Shops Inflatable Boat Fender (8.5\"×27\" size option)</li>\n          <li>Shoreline Marine (sold at Academy Sports)</li>\n        </ul>"
].join("\n");
const out = scrubCopy(OLD_LINES);
const BANNED = [/elastic/i, /edge[\s-]to[\s-]edge/i, /like fabric covers/i, /missouri/i, /matched pair/i, /port and starboard/i, /sold as a pair/i, /dock grit/i, /questions welcome/i, /flag print/i, /american[\s-]flag/i, /sold as a (2|two)[\s-]*pack/i,/down to (your|the) (fenders|dock lines)/i, /extreme max/i, /boattector/i, /five oceans/i, /shoreline marine/i, /hull gard/i];
const leaks = BANNED.filter((r) => r.test(out)).map(String);
const REQUIRED = ["<image:title>MAGA boat fender covers</image:title>", "<image:title>MAGA print on marine-grade neoprene</image:title>", "Drawstring at both ends</strong>", "cinches snug over the fender", "Drawstrings at both ends cinch it snug, so here", "absorb water like other fabrics", "Kansas", "Dock Edge Dolphin Twin Eye", "VEVOR and SKYSHALO"];
const missing = REQUIRED.filter((x) => !out.includes(x));
if (leaks.length || missing.length) {
  console.error("COPY GUARD FAILED. Banned:", leaks, "Missing:", missing);
  process.exit(1);
}
console.log("copy guard: ok");
