#!/usr/bin/env python3
"""W pack (9 Dec 2026): reels with no price, ending on a fenderu.com button.

Garrett's 9 Dec order, relayed by SI Head:
- No price on reels. Send people to fenderu.com.
- Modern boats only. Sources are his real photos p04, p05 and p06, plus Runway 02, 03 and 05.
- The photo offer is one bold line: "WE PAY $20 FOR GREAT BOAT PHOTOS."

Rules for every reel:
- The cover pixels are never redrawn. p04, p05, p06 and the Runway scenes are cropped and scaled only.
- The Runway scenes are AI, so any post using them gets TikTok's AI-generated label.
- Files are silent (Garrett adds the song in the app).
- Lines are approved copy only. The banned list and a no-price check run on every line.

The button is drawn on the video. A video cannot hold a clickable link, so the click comes
from the caption and the profile link.

Usage: python3 build_w.py [W1 ...]   (also rebuilds V4 and U5 price-free: python3 build_w.py V4 U5)
"""
import os, re, subprocess, sys
from PIL import Image, ImageDraw
import build_studio as b
import build_t as t
import build_v as v

OUT = os.path.join(b.HERE, "2026-12-09", "tiktok-w")
W, H, FPS = b.W, b.H, b.FPS
RUNWAY = os.path.join(b.MK, "runway", "clean")
t.SRC.update({"r02": os.path.join(RUNWAY, "02-red-express-cruiser-2200.jpg"),
              "r03": os.path.join(RUNWAY, "03-yellow-bowrider-2200.jpg"),
              "r05": os.path.join(RUNWAY, "05-teal-wakeboat-party-2200.jpg")})
AI = {"r02", "r03", "r05"}

# windows (fx0, fx1, fy, z0, z1), the same as build_v; Runway windows sit on the covers
R02 = (0.74, 0.77, 0.60, 1.00, 1.08)
R03 = (0.60, 0.63, 0.60, 1.00, 1.06)
R05 = (0.27, 0.30, 0.60, 1.00, 1.08)
R05_CLOSE = (0.37, 0.37, 0.66, 1.35, 1.50)
P04, P05, P06, P06_MACRO = v.P04, v.P05, v.P06, v.P06_MACRO
P04_ONE, P05_ONE = v.P04_ONE, v.P05_ONE

FIT = v.FITLINE
OFFER = "WE PAY $20 FOR GREAT BOAT PHOTOS."
SITE = "FENDERU.COM"

def btn(key="p06", mv=P06, secs=2.2):
    return (key, secs, mv, "BTN", None)

REELS = [
    dict(id="W1", hook="MAKE AMERICA GREAT AGAIN", caption="reel",
         shots=[("r05", 2.0, R05, "MAKE AMERICA GREAT AGAIN", None),
                ("p06", 1.8, P06, "MARINE-GRADE NEOPRENE, FLAG PRINT.", None),
                ("r03", 1.8, R03, "SLIPS ON IN SECONDS, NO TOOLS.", None),
                btn("r05", R05_CLOSE)]),
    dict(id="W2", hook="MAGA FENDER COVERS", caption="photo",
         shots=[("r03", 2.0, R03, "MAGA FENDER COVERS", None),
                ("p04", 1.8, P04, FIT, None),
                ("r02", 1.8, R02, "UV PROTECTED, WATERPROOF, SALT-RESISTANT.", None),
                btn("p05", P05_ONE)]),
    dict(id="W3", hook="SHOW YOUR PATRIOTISM.", caption="reel",
         shots=[("r02", 2.0, R02, "SHOW YOUR PATRIOTISM.", None),
                ("p05", 1.8, P05, "AMERICAN-OWNED AND OPERATED.", None),
                ("p06", 1.8, P06_MACRO, "MARINE-GRADE NEOPRENE, FLAG PRINT.", None),
                btn("r03", R03)]),
    dict(id="W4", hook=OFFER, caption="photo",
         shots=[("p04", 2.2, P04, OFFER, None),
                ("r05", 1.8, R05, None, None),
                ("p05", 1.6, P05_ONE, "SLIPS ON IN SECONDS, NO TOOLS.", None),
                btn("p04", P04_ONE)]),
    dict(id="W5", hook="BOAT DADS ARE HARD TO BUY FOR.", caption="reel",
         shots=[("r05", 2.0, R05, "BOAT DADS ARE HARD TO BUY FOR.", None),
                ("p06", 1.8, P06, "MARINE-GRADE NEOPRENE, FLAG PRINT.", None),
                ("r02", 1.8, R02, FIT, None),
                btn("p06", P06)]),
    # V4 and U5 rebuilt price-free with the new offer line (SI Head, 9 Dec)
    dict(id="V4", hook=OFFER, caption="photo", out=os.path.join(b.HERE, "2026-12-09", "tiktok-v"),
         shots=[("p05", 2.0, P05, OFFER, None),
                ("p06", 1.6, P06, "MARINE-GRADE NEOPRENE, FLAG PRINT.", None),
                ("p04", 1.6, P04_ONE, FIT, None),
                ("p05", 1.2, P05_ONE, None, None),
                btn("p04", P04, 1.6)]),
    dict(id="U5", hook=OFFER, caption="photo", out=os.path.join(b.HERE, "2026-12-09", "tiktok-r2"),
         shots=[("p04", 2.0, (0.50, 0.53, 0.55, 1.00, 1.08), OFFER, None),
                ("p06", 1.6, (0.50, 0.50, 0.45, 1.02, 1.12), "SLIPS ON IN SECONDS, NO TOOLS.", None),
                ("p04", 1.2, (0.60, 0.60, 0.62, 1.20, 1.28), None, None),
                btn("p04", P04, 1.6)]),          # wide shot: the button sits above the covers
]

def button(k):
    """Navy button with a white rim that pops in (scale 0.6 -> 1.08 -> 1.0 over 7 frames)."""
    s = [0.6, 0.85, 1.0, 1.08, 1.05, 1.02, 1.0][min(k, 6)]
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    f = b.font(104)
    probe = ImageDraw.Draw(layer)
    tw = probe.textlength(SITE, font=f)
    bw, bh = int(tw + 120), 190
    pill = Image.new("RGBA", (bw, bh), (0, 0, 0, 0)); d = ImageDraw.Draw(pill)
    d.rounded_rectangle([0, 0, bw - 1, bh - 1], radius=bh // 2, fill=(255, 255, 255, 255))
    d.rounded_rectangle([8, 8, bw - 9, bh - 9], radius=bh // 2 - 8, fill=b.NAVY + (255,))
    d.text(((bw - tw) / 2, (bh - (f.getbbox("H")[3] - f.getbbox("H")[1])) / 2 - f.getbbox("H")[1]),
           SITE, font=f, fill=(255, 255, 255, 255))
    pill = pill.resize((max(1, int(bw * s)), max(1, int(bh * s))), Image.LANCZOS)
    layer.alpha_composite(pill, (425 - pill.width // 2, 470 - pill.height // 2))
    return layer

def photo(key, mv, u):
    return v.photo(key, mv, u)

def onscreen(r):
    out = [r["hook"]]
    for s in r["shots"]:
        if s[3] and s[3] != "BTN": out.append(s[3])
        if s[4]: out.append(s[4])
    return out + [SITE]

def price_hits(x):
    return re.search(r"\$\s?1\d\d|two-pack|free shipping", x, re.I)

def build(r):
    d = os.path.join(r.get("out", OUT), r["id"]); os.makedirs(d, exist_ok=True)
    mp4 = os.path.join(d, f"{r['id']}.mp4")
    enc = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
         "-r", str(FPS), "-i", "-", "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=44100",
         "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-profile:v", "high", "-pix_fmt", "yuv420p",
         "-preset", "slow", "-crf", "18", "-g", "30", "-c:a", "aac", "-b:a", "128k", "-shortest",
         "-movflags", "+faststart", mp4], stdin=subprocess.PIPE)
    rendered = []
    for i, (key, secs, mv, text, sub) in enumerate(r["shots"]):
        nf = round(secs * FPS)
        band = t.band(text, sub, i == 0) if text and text != "BTN" else None
        frames = []
        for k in range(nf):
            layer = button(k) if text == "BTN" else band
            frames.append(b.overlay(photo(key, mv, k / max(nf - 1, 1)), layer))
        rendered.append(frames)
    out, thumbs = [], []
    WH = v.WHIP
    for i, frames in enumerate(rendered):
        if i > 0 and len(frames) > WH and len(rendered[i - 1]) > WH:
            prev_last = out[-1]
            for k in range(WH // 2):
                out[-1 - k] = v.whip(out[-1 - k], frames[0], WH // 2 - 1 - k)
            frames = [v.whip(prev_last, f, WH // 2 + k) if k < WH - WH // 2 else f
                      for k, f in enumerate(frames)]
        thumbs.append(frames[len(frames) // 2].resize((216, 384), Image.LANCZOS))
        out.extend(frames)
    for f in out: enc.stdin.write(f.tobytes())
    enc.stdin.close(); enc.wait(); assert enc.returncode == 0
    strip = Image.new("RGB", (216 * len(thumbs), 384))
    for i, th in enumerate(thumbs): strip.paste(th, (216 * i, 0))
    strip.save(os.path.join(d, f"{r['id']}-strip.jpg"), quality=88)
    out[0].save(os.path.join(d, f"{r['id']}-frame1.jpg"), quality=92)
    return len(out) / FPS

if __name__ == "__main__":
    want = set(sys.argv[1:])
    bad = [(r["id"], x) for r in REELS for x in onscreen(r) if b.banned_hits(x) or price_hits(x)]
    if bad: sys.exit(f"BANNED or price: {bad}")
    for r in REELS:
        if want and r["id"] not in want: continue
        if not want and r["id"] in ("V4", "U5"): continue
        ai = any(s[0] in AI for s in r["shots"])
        print(r["id"], build(r), "s", "AI label" if ai else "")
