#!/usr/bin/env python3
"""T pack (9 Dec 2026): five TikTok-first test reels, 9.6 s each.

Garrett, 9 Dec: "get new reels with new photos ... concentrate on tik tok. keep
things to 8-10 seconds or less with the best hook. test different things to get
better. sell the fender covers."

One variable per reel: the hook (angle). Every reel has the same structure:
  0.0-2.4  hook card on a cover photo, up at frame 1
  2.4-4.8  free stock boat scene (Pexels) with one approved line
  4.8-7.2  close cover photo with one approved fact
  7.2-9.6  end card: price and site
Cover pixels come only from Garrett's real photos p04, p05 and p06, cropped and
scaled (never redrawn). Wide photos sit sharp in the middle of a blurred copy of
themselves rather than being upscaled. No music: silent AAC track. All text sits
in TikTok's safe zone (y 230-1440, right 230 px clear). Lines are approved copy
only and pass build_studio's banned list.

Usage: python3 build_t.py BROLL_DIR [T1 ...]
"""
import os, subprocess, sys
from PIL import Image, ImageFilter, ImageDraw
import build_studio as b

OUT = os.path.join(b.HERE, "2026-12-09", "tiktok")
W, H, FPS = b.W, b.H, b.FPS
SRC = {k: os.path.join(b.MK, "src", f"img_{k}.webp") for k in ("p04", "p05", "p06")}
SHIFT = -85            # band centre at x=455, so the right 230 px stay clear
MAXW = 700
FIT = b.FIT
FOCUS = {"p04": 0.47, "p05": 0.44}   # where the covers sit across each wide photo
BRANDS = "BASS PRO SHOPS, DOCK EDGE, SEACHOICE, TAYLOR MADE SUPER GARD, VEVOR, SKYSHALO"

# (photo or CLIP, seconds, motion, text, sub)
#   photo motion: (zoom_from, zoom_to, fx, fy) on the sharp layer
#   CLIP motion:  (pexels_id, start_s)
def reel(hook, hook_sub, clip, clip_line, close_line, close_sub=None, hero="p04", close="p06"):
    return [
        (hero, 2.4, (1.00, 1.06, 0.5, 0.5) if hero == "p06" else (1.70, 1.80, FOCUS[hero], 0.5), hook, hook_sub),
        ("CLIP", 2.4, clip, clip_line, None),
        (close, 2.4, (1.04 if close == "p06" else 1.80, 1.00 if close == "p06" else 1.70,
                      FOCUS.get(close, 0.5), 0.55), close_line, close_sub),
        ("END", 2.4, None, None, None),
    ]

REELS = [
    dict(id="T1", angle="offer: $20 back for a real photo (first 20 customers)",
         source="site offer, Garrett 8 Oct (HQ.md section 3)",
         caption="photo",
         shots=reel("FIRST 20 CUSTOMERS: $20 BACK FOR A REAL PHOTO.", None,
                    ("17717607", 1.0), "UV PROTECTED, WATERPROOF, SALT-RESISTANT.",
                    "MARINE-GRADE NEOPRENE, FLAG PRINT.", hero="p04")),
    dict(id="T2", angle="price first: $119, free shipping",
         source="captions.md price line",
         caption="photo",
         shots=reel("$119 FOR THE TWO-PACK, FREE SHIPPING.", None,
                    ("15459464", 1.0), FIT, "SLIPS ON IN SECONDS, NO TOOLS.", hero="p05")),
    dict(id="T3", angle="patriotic pride",
         source="captions.md reel line",
         caption="reel",
         shots=reel("MAKE AMERICA GREAT AGAIN.", None,
                    ("36482340", 1.0), "SHOW YOUR PATRIOTISM.",
                    "AMERICAN-OWNED AND OPERATED.", hero="p06", close="p05")),
    dict(id="T4", angle="fits your fenders (brand list)",
         source="captions.md fit line; site fit list, Garrett 29 Nov",
         caption="group",
         shots=reel(FIT, None,
                    ("17717607", 8.0), "SLIPS ON IN SECONDS, NO TOOLS.",
                    "MAGA FENDER COVERS", BRANDS, hero="p05")),
    dict(id="T5", angle="gift for the boat owner",
         source="P6 hook, launch-plan.md (approved 6 Nov)",
         caption="group",
         shots=reel("BOAT DADS ARE HARD TO BUY FOR.", None,
                    ("15459464", 5.0), "MAGA FENDER COVERS",
                    "IF IT DOESN'T FIT, HE'LL TAKE THE RETURN.", hero="p04")),
]

_img = {}
def src(k):
    if k not in _img:
        _img[k] = Image.open(SRC[k]).convert("RGB")
    return _img[k]

def photo_frame(key, mv, t):
    z0, z1, fx, fy = mv
    z = z0 + (z1 - z0) * b.ease(t)
    im = src(key)
    iw, ih = im.size
    if iw / ih > 0.75:                       # wide photo: sharp band on a blurred copy
        bg = im.resize((int(H * iw / ih), H), Image.LANCZOS)
        x = (bg.width - W) // 2
        bg = bg.crop((x, 0, x + W, H)).filter(ImageFilter.GaussianBlur(28))
        bg = Image.eval(bg, lambda v: int(v * 0.55))
        cw = iw / z                           # zoom in on the covers, crop only
        x0 = min(max(fx * iw - cw / 2, 0), iw - cw)
        fh = int(W * ih / cw)
        fg = im.resize((W, fh), Image.LANCZOS, box=(x0, 0, x0 + cw, ih))
        bg.paste(fg, (0, int(H * 0.60) - fh // 2))
        return bg
    win = b.window(im, fx, fy, z, W / H)     # tall photo: fill the frame
    return im.resize((W, H), Image.LANCZOS, box=win)

def shifted(layer):
    out = Image.new("RGBA", layer.size, (0, 0, 0, 0))
    out.alpha_composite(layer, (SHIFT, 0))
    return out

def band(text, sub, hook):
    return shifted(b.text_band((W, H), text, sub, y_top=300, size=84 if hook else 70, maxw=MAXW))

def end_card():
    im = Image.new("RGB", (W, H), b.CHAR); d = ImageDraw.Draw(im)
    f1, f2 = b.font(88), b.font(70, med=True)
    lines = b.wrap(d, b.END_PRICE.upper(), f1, 640)
    cx = W // 2 + SHIFT
    y = 620
    for l in lines:
        d.text((cx - d.textlength(l, font=f1) / 2, y), l, font=f1, fill=b.WHITE); y += 108
    y += 70
    s = b.END_SITE.upper()
    d.text((cx - d.textlength(s, font=f2) / 2, y), s, font=f2, fill=(225, 227, 231))
    return im

def onscreen(r):
    t = []
    for s in r["shots"]:
        if s[3]: t.append(s[3])
        if s[4]: t.append(s[4])
    return t + [b.END_PRICE, b.END_SITE]

def build(r, broll):
    d = os.path.join(OUT, r["id"]); os.makedirs(d, exist_ok=True)
    mp4 = os.path.join(d, f"{r['id']}.mp4")
    enc = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
         "-r", str(FPS), "-i", "-", "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=44100",
         "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-profile:v", "high", "-pix_fmt", "yuv420p",
         "-preset", "slow", "-crf", "19", "-g", "30", "-c:a", "aac", "-b:a", "128k", "-shortest",
         "-movflags", "+faststart", mp4], stdin=subprocess.PIPE)
    b.BROLL = broll
    total = sum(round(s[1] * FPS) for s in r["shots"])
    keep = {0, round(1.0 * FPS), round(3.6 * FPS), round(6.0 * FPS), round(8.4 * FPS)}
    thumbs, n = [], 0
    for key, secs, mv, text, sub in r["shots"]:
        nf = round(secs * FPS)
        if key == "END":
            frames = [end_card()] * nf; layer = None
        elif key == "CLIP":
            frames = b.clip_frames(mv[0], mv[1], nf, (W, H))
            layer = band(text, sub, False)
        else:
            frames = [photo_frame(key, mv, i / max(nf - 1, 1)) for i in range(nf)]
            layer = band(text, sub, n == 0)
        for fr in frames:
            im = b.overlay(fr, layer)
            enc.stdin.write(im.tobytes())
            if n in keep: thumbs.append(im.resize((270, 480), Image.LANCZOS))
            n += 1
    enc.stdin.close(); enc.wait(); assert enc.returncode == 0
    strip = Image.new("RGB", (270 * len(thumbs), 480))
    for i, t in enumerate(thumbs): strip.paste(t, (270 * i, 0))
    strip.save(os.path.join(d, f"{r['id']}-strip.jpg"), quality=88)
    thumbs and b.overlay(photo_frame(r["shots"][0][0], r["shots"][0][2], 0), band(r["shots"][0][3], None, True)) \
        .save(os.path.join(d, f"{r['id']}-frame1.jpg"), quality=92)
    return total / FPS

if __name__ == "__main__":
    broll, want = sys.argv[1], set(sys.argv[2:])
    bad = [(r["id"], t) for r in REELS for t in onscreen(r) if b.banned_hits(t)]
    if bad: sys.exit(f"BANNED: {bad}")
    for r in REELS:
        if want and r["id"] not in want: continue
        print(r["id"], build(r, broll), "s")
