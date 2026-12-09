#!/usr/bin/env python3
"""V pack (9 Dec 2026): new TikTok-first reel formats from RESEARCH-2026-12-09.md.

Garrett, 9 Dec: "come up with new reels, key word being new. research the most
viral tik tok reels and develope my new reels using that expertise in order to
sell my maga fender covers."

What the research says (see the file for sources): the product on screen in the
first second, a price or deal opening, the key message inside 3 s, readable text,
fast cuts. So each V reel is a different FORMAT, not a hook swapped on a
slideshow:
  V1 price-tag pop     V2 rapid fit check     V3 detail showcase
  V4 deal opener       V5 gift + price tag
Shared: 8.0 s, the cover in every frame, whip-pan cuts with motion blur, a
punch-in on every cut, the navy price tag on the last beat, never over the cover. Covers come only from
p04, p05 and p06 (one Lanczos crop/scale, never redrawn). No music. TikTok safe
zone respected. Approved lines only; build_studio's banned list runs on all.

Usage: python3 build_v.py [V1 ...]
"""
import os, subprocess, sys
from PIL import Image, ImageDraw
import build_studio as b
import build_t as t

OUT = os.path.join(b.HERE, "2026-12-09", "tiktok-v")
W, H, FPS = b.W, b.H, b.FPS
RED = (178, 34, 52)
WHIP = 5                      # frames of whip-pan between shots

# full-frame windows: (fx0, fx1, fy, z0, z1)
P04 = (0.50, 0.53, 0.55, 1.00, 1.10)
P05 = (0.45, 0.47, 0.60, 1.00, 1.08)
P05_ONE = (0.57, 0.57, 0.62, 1.12, 1.22)
P04_ONE = (0.60, 0.60, 0.62, 1.15, 1.25)
P06 = (0.50, 0.50, 0.45, 1.00, 1.12)
P06_PAN = (0.38, 0.62, 0.50, 1.25, 1.25)
P06_MACRO = (0.52, 0.52, 0.42, 1.3, 2.1)      # long push into the print

BRANDS = ["BASS PRO SHOPS", "DOCK EDGE", "SEACHOICE", "TAYLOR MADE SUPER GARD", "VEVOR", "SKYSHALO"]
FITLINE = 'FITS STANDARD 8.5" x 26" CYLINDRICAL FENDERS.'

def price_tail(secs=1.6, key="p04", mv=P04):     # wide shot: the tag sits on the hull above the covers
    return (key, secs, mv, "TAG", None)

# shot: (photo, seconds, window, text | "TAG" | ("BIG", word), sub)
REELS = [
    dict(id="V1", fmt="price-tag pop", hook="$119 FOR THE TWO-PACK, FREE SHIPPING.",
         why="price/deal openings: about 1.5x average sales per view (MediaLabs, 492 videos)",
         caption="photo",
         shots=[("p04", 2.0, P04, "TAG", None),
                ("p06", 1.6, P06, "MARINE-GRADE NEOPRENE, FLAG PRINT.", None),
                ("p05", 1.6, P05_ONE, "SLIPS ON IN SECONDS, NO TOOLS.", None),
                ("p04", 1.2, P04_ONE, None, None),
                price_tail(1.6)]),
    dict(id="V2", fmt="rapid fit check", hook=FITLINE,
         why="bold claim opening (1.24x, MediaLabs); product in frame 1",
         caption="photo",
         shots=[("p05", 1.6, P05, FITLINE, None)] +
               [(k, 0.6, w, ("BIG", n), None) for k, w, n in zip(
                   ["p06", "p04", "p05", "p06", "p04", "p05"],
                   [P06, P04_ONE, P05_ONE, P06_PAN, P04, P05], BRANDS)] +
               [("p04", 1.2, P04_ONE, None, None), price_tail(1.6)]),
    dict(id="V3", fmt="detail showcase (push into the print)", hook="MARINE-GRADE NEOPRENE, FLAG PRINT.",
         why="product/outcome showcase is the top-viewed hook type (OpusClip, 34,635 clips)",
         caption="reel",
         shots=[("p06", 2.6, P06_MACRO, "MARINE-GRADE NEOPRENE, FLAG PRINT.", None),
                ("p04", 1.6, P04, "UV PROTECTED, WATERPROOF, SALT-RESISTANT.", None),
                ("p05", 1.4, P05_ONE, None, None),
                price_tail(2.4)]),
    dict(id="V4", fmt="deal opener", hook="$20 BACK: SEND A PHOTO WE CAN USE TO ADVERTISE THE COVERS.",
         why="deal opening (MediaLabs); keeps the site offer up front",
         caption="photo",
         shots=[("p05", 2.0, P05, ("BIG", "$20 BACK"), "SEND A PHOTO WE CAN USE TO ADVERTISE THE COVERS."),
                ("p06", 1.6, P06, "MARINE-GRADE NEOPRENE, FLAG PRINT.", None),
                ("p04", 1.6, P04_ONE, FITLINE, None),
                ("p05", 1.2, P05_ONE, None, None),
                price_tail(1.6)]),
    dict(id="V5", fmt="gift + price tag", hook="BOAT DADS ARE HARD TO BUY FOR.",
         why="December gift intent, answered by a price tag inside 3 s",
         caption="reel",
         shots=[("p04", 1.6, P04, "BOAT DADS ARE HARD TO BUY FOR.", None),
                ("p05", 1.6, P05, "TAG", None),
                ("p05", 1.6, P05_ONE, "MARINE-GRADE NEOPRENE, FLAG PRINT.", None),
                ("p04", 1.2, P04_ONE, "IF IT DOESN'T FIT, HE'LL TAKE THE RETURN.", None),
                price_tail(2.0)]),
]

def photo(key, mv, u):
    fx0, fx1, fy, z0, z1 = mv
    e = b.ease(u)
    im = t.src(key)
    return im.resize((W, H), Image.LANCZOS,
                     box=b.window(im, fx0 + (fx1 - fx0) * e, fy, z0 + (z1 - z0) * e, W / H))

def price_tag(k):
    """Navy price tag that pops in (scale 0.6 -> 1.08 -> 1.0 over 8 frames)."""
    s = [0.6, 0.85, 1.0, 1.08, 1.05, 1.02, 1.0][min(k, 6)]
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    tag = Image.new("RGBA", (700, 430), (0, 0, 0, 0)); d = ImageDraw.Draw(tag)
    d.rounded_rectangle([0, 0, 699, 429], radius=28, fill=b.NAVY + (240,))   # navy, as HQ photo set 5
    f1, f2, f3 = b.font(190), b.font(54), b.font(46, med=True)
    for txt, f, y in (("$119", f1, 22), ("FOR THE TWO-PACK", f2, 240), ("FREE SHIPPING · FENDERU.COM", f3, 320)):
        d.text(((700 - d.textlength(txt, font=f)) / 2, y), txt, font=f, fill=(255, 255, 255, 255))
    s *= 0.85
    tag = tag.resize((int(700 * s), int(430 * s)), Image.LANCZOS)
    layer.alpha_composite(tag, (455 - tag.width // 2, 455 - tag.height // 2))
    return layer

def big_word(word, sub):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
    size = 120
    while d.textlength(word, font=b.font(size)) > 720 and size > 60: size -= 6
    f = b.font(size)
    tw = d.textlength(word, font=f)
    x0 = 455 - tw / 2
    d.rounded_rectangle([x0 - 36, 430, x0 + tw + 36, 430 + size + 60], radius=16, fill=b.CHAR + (225,))
    d.text((x0, 430 + 30 - f.getbbox("H")[1]), word, font=f, fill=(255, 255, 255, 255))
    if sub:
        layer.alpha_composite(t.band(sub, None, False).crop((0, 0, W, H)), (0, 290 + size))
    return layer

def whip(a, bb, k):
    """Whip-pan: a slides out left, bb slides in from the right, motion-blurred."""
    p = (k + 1) / (WHIP + 1)
    off = int(W * p)
    canvas = Image.new("RGB", (W, H))
    canvas.paste(a, (-off, 0)); canvas.paste(bb, (W - off, 0))
    return canvas.resize((W // 24, H), Image.BILINEAR).resize((W, H), Image.BILINEAR)

def onscreen(r):
    out = [r["hook"]]
    for s in r["shots"]:
        x = s[3]
        if isinstance(x, tuple): out.append(x[1])
        elif x and x != "TAG": out.append(x)
        if s[4]: out.append(s[4])
    return out + ["$119 FOR THE TWO-PACK", "FREE SHIPPING · FENDERU.COM"]

def build(r):
    d = os.path.join(OUT, r["id"]); os.makedirs(d, exist_ok=True)
    mp4 = os.path.join(d, f"{r['id']}.mp4")
    enc = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
         "-r", str(FPS), "-i", "-", "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=44100",
         "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-profile:v", "high", "-pix_fmt", "yuv420p",
         "-preset", "slow", "-crf", "18", "-g", "30", "-c:a", "aac", "-b:a", "128k", "-shortest",
         "-movflags", "+faststart", mp4], stdin=subprocess.PIPE)
    shots = r["shots"]
    rendered = []                                     # list of frame lists per shot
    for i, (key, secs, mv, text, sub) in enumerate(shots):
        nf = round(secs * FPS)
        frames = []
        for k in range(nf):
            base = photo(key, mv, k / max(nf - 1, 1))
            if text == "TAG": layer = price_tag(k)
            elif isinstance(text, tuple): layer = big_word(text[1], sub)
            elif text: layer = t.band(text, sub, i == 0)
            else: layer = None
            frames.append(b.overlay(base, layer))
        rendered.append(frames)
    out, thumbs = [], []
    for i, frames in enumerate(rendered):
        if i > 0 and len(frames) > WHIP and len(rendered[i - 1]) > WHIP:   # replace last/first frames with a whip
            prev_last = out[-1]
            for k in range(WHIP // 2):
                out[-1 - k] = whip(out[-1 - k], frames[0], WHIP // 2 - 1 - k)
            frames = [whip(prev_last, f, WHIP // 2 + k) if k < WHIP - WHIP // 2 else f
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
    bad = [(r["id"], x) for r in REELS for x in onscreen(r) if b.banned_hits(x)]
    if bad: sys.exit(f"BANNED: {bad}")
    for r in REELS:
        if want and r["id"] not in want: continue
        print(r["id"], build(r), "s")
