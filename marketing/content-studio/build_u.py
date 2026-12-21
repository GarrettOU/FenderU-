#!/usr/bin/env python3
"""U pack (9 Dec 2026): round two of the TikTok tests.

SI Head's notes on round one: the cover in every frame (no stock-only shot), fill
the frame (no blurred bars), movement on every still with a cut every 1.5 to 2.4
s, two reels at 6 to 7 s, hooks that score higher on the ig-reel rules. One
variable per reel; see TESTLOG.md.

Cover pixels come only from Garrett's real photos p04, p05, p06, cropped and
scaled with one Lanczos pass (never redrawn). No music (silent AAC track). Text
stays in TikTok's safe zone (y 230-1440, right 230 px clear). Approved lines
only; build_studio's banned list runs on every line.

Usage: python3 build_u.py [U1 ...]
"""
import os, subprocess, sys
from PIL import Image
import build_studio as b
import build_t as t

OUT = os.path.join(b.HERE, "2026-12-09", "tiktok-r2")
W, H, FPS = b.W, b.H, b.FPS
PRICE = "$119 FOR THE TWO-PACK, FREE SHIPPING."

# shot = (photo, seconds, (fx0, fx1, fy, z0, z1), text, sub)
#   fx: horizontal centre of the 9:16 window, drifting fx0 -> fx1 (a pan);
#   z: zoom drifting z0 -> z1 (a push-in or pull-out). Every shot moves.
P04_BOTH = (0.50, 0.53, 0.55, 1.00, 1.08)     # both covers, push in
P05_BOTH = (0.42, 0.46, 0.60, 1.00, 1.07)
P05_ONE = (0.57, 0.57, 0.62, 1.15, 1.25)      # one cover, tight
P04_ONE = (0.60, 0.60, 0.62, 1.20, 1.28)
P06_CLOSE = (0.50, 0.50, 0.45, 1.02, 1.12)    # close cover, push in
P06_PAN = (0.40, 0.60, 0.50, 1.25, 1.25)      # close cover, pan

def long_reel(hook, line2, line3):            # 9.4 s, cuts every 1.8-2.2 s
    return [("p04", 2.2, P04_BOTH, hook, None),
            ("p06", 1.8, P06_CLOSE, line2, None),
            ("p05", 1.8, P05_ONE, line3, None),
            ("p04", 1.6, P04_ONE, None, None),
            ("p06", 2.0, P06_PAN, PRICE, "FENDERU.COM")]

def short_reel(hook, line2):                  # 6.4 s
    return [("p04", 2.0, P04_BOTH, hook, None),
            ("p06", 1.6, P06_CLOSE, line2, None),
            ("p04", 1.2, P04_ONE, None, None),
            ("p06", 1.6, P06_PAN, PRICE, "FENDERU.COM")]

REELS = [
    dict(id="U1", angle="easy install + price", score="58 OK (address 35)",
         hook_spoken="Slips on in seconds, no tools. $119 for the two-pack, free shipping.",
         caption="photo",
         shots=long_reel("SLIPS ON IN SECONDS, NO TOOLS.", "MARINE-GRADE NEOPRENE, FLAG PRINT.",
                         'FITS STANDARD 8.5" x 26" CYLINDRICAL FENDERS.')),
    dict(id="U2", angle="risk-free (return)", score="44 WEAK (specificity 15)",
         hook_spoken="If it doesn't fit, he'll take the return.",
         caption="group",
         shots=long_reel("IF IT DOESN'T FIT, HE'LL TAKE THE RETURN.", 'FITS STANDARD 8.5" x 26" CYLINDRICAL FENDERS.',
                         "SLIPS ON IN SECONDS, NO TOOLS.")),
    dict(id="U3", angle="made by Americans + price", score="62 OK (address 35)",
         hook_spoken="American-owned and operated. $119 for the two-pack, free shipping.",
         caption="group",
         shots=long_reel("AMERICAN-OWNED AND OPERATED.", "MAGA FENDER COVERS",
                         "MARINE-GRADE NEOPRENE, FLAG PRINT.")),
    dict(id="U4", angle="length test: product + price at 6.4 s", score="63 OK (address 35)",
         hook_spoken="MAGA fender covers. $119 for the two-pack, free shipping.",
         caption="reel",
         shots=short_reel("MAGA FENDER COVERS", "MARINE-GRADE NEOPRENE, FLAG PRINT.")),
    dict(id="U5", angle="length test: T1's offer hook at 6.4 s (T1 ran 9.6 s)", score="66 OK (address 35)",
         hook_spoken="$20 back: send a photo we can use to advertise the covers.",
         caption="photo",
         shots=short_reel("$20 BACK: SEND A PHOTO WE CAN USE TO ADVERTISE THE COVERS.", "SLIPS ON IN SECONDS, NO TOOLS.")),
]

def frame(key, mv, u):
    fx0, fx1, fy, z0, z1 = mv
    e = b.ease(u)
    im = t.src(key)
    box = b.window(im, fx0 + (fx1 - fx0) * e, fy, z0 + (z1 - z0) * e, W / H)
    return im.resize((W, H), Image.LANCZOS, box=box)

def onscreen(r):
    out = []
    for s in r["shots"]:
        if s[3]: out.append(s[3])
        if s[4]: out.append(s[4])
    return out

def build(r):
    d = os.path.join(OUT, r["id"]); os.makedirs(d, exist_ok=True)
    mp4 = os.path.join(d, f"{r['id']}.mp4")
    enc = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
         "-r", str(FPS), "-i", "-", "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=44100",
         "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-profile:v", "high", "-pix_fmt", "yuv420p",
         "-preset", "slow", "-crf", "18", "-g", "30", "-c:a", "aac", "-b:a", "128k", "-shortest",
         "-movflags", "+faststart", mp4], stdin=subprocess.PIPE)
    thumbs, n, first = [], 0, None
    for i, (key, secs, mv, text, sub) in enumerate(r["shots"]):
        nf = round(secs * FPS)
        layer = t.band(text, sub, i == 0) if text else None
        for k in range(nf):
            im = b.overlay(frame(key, mv, k / max(nf - 1, 1)), layer)
            enc.stdin.write(im.tobytes())
            if first is None: first = im
            if k == nf // 2: thumbs.append(im.resize((270, 480), Image.LANCZOS))
            n += 1
    enc.stdin.close(); enc.wait(); assert enc.returncode == 0
    strip = Image.new("RGB", (270 * len(thumbs), 480))
    for i, th in enumerate(thumbs): strip.paste(th, (270 * i, 0))
    strip.save(os.path.join(d, f"{r['id']}-strip.jpg"), quality=88)
    first.save(os.path.join(d, f"{r['id']}-frame1.jpg"), quality=92)
    return n / FPS

if __name__ == "__main__":
    want = set(sys.argv[1:])
    bad = [(r["id"], x) for r in REELS for x in onscreen(r) if b.banned_hits(x)]
    if bad: sys.exit(f"BANNED: {bad}")
    for r in REELS:
        if want and r["id"] not in want: continue
        print(r["id"], build(r), "s")
