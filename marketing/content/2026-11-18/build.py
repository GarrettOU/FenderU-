#!/usr/bin/env python3
"""Build the 18 Nov 2026 FenderU content pack: five vertical reels and one
five-slide carousel, from approved photos and approved lines only.

Every on-screen line is copy Garrett has already approved (marketing/captions.md,
the Facebook rotation, THE FACTS in the reply-desk prompt) or his own words
("They haven't seen these yet", 16 Oct). Nothing new is written here.
"""
import os, subprocess, sys, json
from PIL import Image, ImageDraw, ImageFont, ImageFilter

REPO = "/home/user/FenderU-"
SITE = "/tmp/claude-0/-home-user-FenderU-/915982c9-0f47-5539-8262-c4ac47bb61d8/scratchpad/site-photos"
OUT = os.path.join(REPO, "marketing/content/2026-11-18")
WORK = "/tmp/claude-0/-home-user-FenderU-/915982c9-0f47-5539-8262-c4ac47bb61d8/scratchpad/pack/work"
FONT_B = os.path.join(REPO, "marketing/fonts/Oswald_700Bold.ttf")
FONT_M = os.path.join(REPO, "marketing/fonts/Oswald_500Medium.ttf")
os.makedirs(OUT, exist_ok=True); os.makedirs(WORK, exist_ok=True)
os.makedirs(os.path.join(OUT, "reels"), exist_ok=True)
os.makedirs(os.path.join(OUT, "carousel"), exist_ok=True)
os.makedirs(os.path.join(OUT, "previews"), exist_ok=True)

S = 2  # render at 2x, encode at 1080x1920
W, H = 1080 * S, 1920 * S
FPS = 30
NAVY = (10, 18, 40)
RED, WHITE, BLUE = (191, 32, 46), (255, 255, 255), (36, 92, 170)

def img(path):
    return Image.open(path).convert("RGB")

CLEAN = os.path.join(REPO, "marketing/runway/clean")
SET4 = os.path.join(REPO, "marketing/graphics/set4")
P = {
    "02-45": f"{CLEAN}/02-red-express-cruiser-45.jpg",
    "02-detail": f"{CLEAN}/02-red-express-cruiser-detail.jpg",
    "03-45": f"{CLEAN}/03-yellow-bowrider-45.jpg",
    "03-detail": f"{CLEAN}/03-yellow-bowrider-detail.jpg",
    "05-45": f"{CLEAN}/05-teal-wakeboat-party-45.jpg",
    "05-detail": f"{CLEAN}/05-teal-wakeboat-party-detail.jpg",
    "g01": f"{SITE}/g01-pair-portrait.jpg",
    "g02": f"{SITE}/g02-dock-square.jpg",
    "g03": f"{SITE}/g03-wake-surf-portrait.jpg",
    "g04": f"{SITE}/g04-detail-portrait.jpg",
    "g05": f"{SITE}/g05-tige-square.jpg",
    "g06": f"{SITE}/g06-teal-square.jpg",
    "g07": f"{SITE}/g07-pair-story.jpg",
    "m04": f"{SITE}/m04-page-fit.jpg",
    "studio": f"{SET4}/04-two-pack-studio.jpg",
    "hero": f"{SET4}/01-hero-maga.jpg",
    "price": f"{SET4}/06-price-card.jpg",
}

def cover(im, w, h):
    r = max(w / im.width, h / im.height)
    im2 = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    x, y = (im2.width - w) // 2, (im2.height - h) // 2
    return im2.crop((x, y, x + w, y + h))

def wrap(draw, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if draw.textlength(t, font=font) <= maxw:
            cur = t
        else:
            lines.append(cur); cur = w_
    if cur: lines.append(cur)
    return lines

def accent(draw, cx, y):
    # the set-4 red / white / blue dash mark
    w, g = 28 * S, 10 * S
    x = cx - (3 * w + 2 * g) // 2
    for c in (RED, WHITE, BLUE):
        draw.rectangle((x, y, x + w, y + 5 * S), fill=c); x += w + g

def frame(photo, text, sub=None, full=False, size=76):
    """Compose one 2160x3840 frame: blurred cover background, the photo whole
    and centred, the text on a dark band above it."""
    base = img(photo)
    bg = cover(base, W, H).filter(ImageFilter.GaussianBlur(40 * S))
    dark = Image.new("RGB", (W, H), NAVY)
    bg = Image.blend(bg, dark, 0.45)
    if full:
        fg = cover(base, W, H)
        bg.paste(fg, (0, 0))
    else:
        fw = W
        fh = round(base.height * fw / base.width)
        if fh > H * 0.72:
            fh = round(H * 0.72); fw = round(base.width * fh / base.height)
        fg = base.resize((fw, fh), Image.LANCZOS)
        fy = round(H * 0.56 - fh / 2) if fh < H * 0.7 else round(H * 0.58 - fh / 2)
        fx = (W - fw) // 2
        bg.paste(fg, (fx, fy))
    d = ImageDraw.Draw(bg, "RGBA")
    if text:
        f = ImageFont.truetype(FONT_B, size * S)
        lines = wrap(d, text, f, W - 140 * S)
        lh = round(size * S * 1.18)
        th = lh * len(lines)
        fs = ImageFont.truetype(FONT_M, 40 * S)
        sh = round(40 * S * 1.3) if sub else 0
        top = round(H * 0.155) if not full else round(H * 0.17)
        band_h = th + sh + 110 * S
        d.rectangle((60 * S, top, W - 60 * S, top + band_h), fill=(8, 14, 32, 205))
        accent(d, W // 2, top + 34 * S)
        y = top + 62 * S
        for ln in lines:
            tw = d.textlength(ln, font=f)
            d.text(((W - tw) / 2, y), ln, font=f, fill=WHITE); y += lh
        if sub:
            tw = d.textlength(sub, font=fs)
            d.text(((W - tw) / 2, y + 8 * S), sub, font=fs, fill=(220, 226, 240))
    return bg

def seg(i, name, photo, text, sub, secs, full=False, size=76):
    png = f"{WORK}/{name}-{i:02d}.png"
    frame(photo, text, sub, full, size).save(png)
    mp4 = f"{WORK}/{name}-{i:02d}.mp4"
    n = int(secs * FPS)
    # slow push-in; rendered from the 2x frame so the zoom stays smooth
    vf = (f"zoompan=z='1+0.07*on/{n}':d={n}:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
          f":s=1080x1920:fps={FPS},format=yuv420p")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", png,
                    "-vf", vf, "-t", str(secs), "-c:v", "libx264", "-preset", "medium",
                    "-crf", "18", "-r", str(FPS), mp4], check=True)
    return mp4, secs

def reel(name, segs):
    parts = [seg(i, name, *s) for i, s in enumerate(segs)]
    inputs, filt, acc, t = [], [], "[0:v]", 0.0
    for i, (p, d) in enumerate(parts):
        inputs += ["-i", p]
    for i in range(1, len(parts)):
        t += parts[i - 1][1] - 0.45
        out = f"[v{i}]"
        filt.append(f"{acc}[{i}:v]xfade=transition=fade:duration=0.45:offset={t:.2f}{out}")
        acc = out
    total = sum(d for _, d in parts) - 0.45 * (len(parts) - 1)
    out = f"{OUT}/reels/{name}.mp4"
    cmd = ["ffmpeg", "-y", "-loglevel", "error"] + inputs + [
        "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=48000",
        "-filter_complex", ";".join(filt) if filt else "[0:v]null[v0]",
        "-map", acc if filt else "[v0]", "-map", f"{len(parts)}:a",
        "-t", f"{total:.2f}", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
        "-pix_fmt", "yuv420p", "-r", str(FPS), "-c:a", "aac", "-b:a", "96k",
        "-movflags", "+faststart", out]
    subprocess.run(cmd, check=True)
    # frame grid preview
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", out,
                    "-vf", "fps=0.5,scale=270:-1,tile=6x2", "-frames:v", "1",
                    f"{OUT}/previews/{name}.jpg"], check=True)
    return out, total

# ---------------------------------------------------------------- reels
FIT = 'Fits standard 8.5" x 26" cylindrical fenders.'
PRICE = "$119 for the two-pack, free shipping."
reels = {
  # 1. search-first fit guide
  "R1-fits-your-fenders": [
    (P["g04"], FIT, None, 3.6),
    (P["02-detail"], "Bass Pro Shops. Dock Edge. Seachoice. Taylor Made Super Gard. VEVOR. SKYSHALO.", "the fenders it fits", 3.4),
    (P["g01"], "Drawstrings at both ends. Slips on in seconds, no tools.", None, 3.2),
    (P["03-detail"], "Marine-grade neoprene. American flag and MAGA print.", None, 3.2),
    (P["03-45"], "Keeps dock grit off the hull.", None, 2.8),
    (P["price"], None, None, 4.0),
  ],
  # 2. approved line, product facts
  "R2-show-your-patriotism": [
    (P["05-45"], "Show your patriotism.", None, 3.6),
    (P["02-detail"], "Marine-grade neoprene.", None, 3.0),
    (P["g05"], "UV protected. Waterproof. Salt-resistant.", None, 3.2),
    (P["g06"], "Keeps dock grit off the hull.", None, 3.0),
    (P["g01"], "American flag and MAGA print.", None, 2.8),
    (P["price"], None, None, 4.0),
  ],
  # 3. the approved line (the "right down to the fenders" tail came out: Garrett, 20 Nov, "Stop saying right down to your fenders.")
  "R3-make-america-great-again": [
    (P["03-45"], "Make America Great Again.", None, 3.8),
    (P["g03"], "Marine-grade neoprene, flag print.", None, 3.0),
    (P["02-45"], "American flag and MAGA print.", None, 3.0),
    (P["g04"], "UV protected. Waterproof. Salt-resistant.", None, 2.8),
    (P["price"], None, None, 4.0),
  ],
  # 4. product facts (the "Bare fenders" opener came out 3 Dec: Garrett wants a bare fender shown with that line)
  "R4-keeps-dock-grit-off": [
    (P["g02"], "Keeps dock grit off the hull.", None, 3.8),
    (P["05-detail"], "Marine-grade neoprene, American flag and MAGA print.", None, 3.2),
    (P["g06"], "UV protected, waterproof, salt-resistant.", None, 3.0),
    (P["g07"], FIT, None, 3.2, True),
    (P["price"], None, None, 4.0),
  ],
  # 5. his own words, longer cut
  "R5-they-havent-seen-these-yet": [
    (P["g01"], "They haven't seen these yet.", None, 3.8),
    (P["02-45"], "American flag and MAGA print. Marine-grade neoprene.", None, 3.2),
    (P["g04"], FIT, None, 3.2),
    (P["05-45"], "Drawstrings at both ends. Slips on in seconds, no tools.", None, 3.0),
    (P["g02"], "American-owned and operated.", None, 2.8),
    (P["price"], None, None, 4.0),
  ],
}

# ---------------------------------------------------------------- carousel
def slide(i, photo, text, sub=None):
    base = img(photo)
    w, h = 1080 * S, 1350 * S
    if text is None:  # the approved price card, as it is
        p = f"{OUT}/carousel/C1-{i}.jpg"; base.resize((1080, 1350), Image.LANCZOS).save(p, quality=92, subsampling=0); return p
    im = cover(base, w, h)
    d = ImageDraw.Draw(im, "RGBA")
    f = ImageFont.truetype(FONT_B, 64 * S)
    lines = wrap(d, text, f, w - 120 * S)
    lh = round(64 * S * 1.18); th = lh * len(lines)
    fs = ImageFont.truetype(FONT_M, 36 * S)
    sublines = wrap(d, sub, fs, w - 140 * S) if sub else []
    sh = round(36 * S * 1.3) * len(sublines)
    band_h = th + sh + 100 * S
    top = h - band_h - 70 * S
    d.rectangle((50 * S, top, w - 50 * S, top + band_h), fill=(8, 14, 32, 210))
    accent(d, w // 2, top + 30 * S)
    y = top + 56 * S
    for ln in lines:
        tw = d.textlength(ln, font=f); d.text(((w - tw) / 2, y), ln, font=f, fill=WHITE); y += lh
    for sl in sublines:
        tw = d.textlength(sl, font=fs); d.text(((w - tw) / 2, y + 6 * S), sl, font=fs, fill=(220, 226, 240)); y += round(36 * S * 1.3)
    im = im.resize((1080, 1350), Image.LANCZOS)
    p = f"{OUT}/carousel/C1-{i}.jpg"; im.save(p, quality=92, subsampling=0); return p

if __name__ == "__main__":
    which = sys.argv[1:] or list(reels) + ["carousel"]
    made = {}
    for name in which:
        if name == "carousel":
            made["carousel"] = [
                slide(1, P["g01"], "Patriotic neoprene fender covers.", "American flag and MAGA print"),
                slide(2, P["05-detail"], "Waterproof, salt-resistant, UV protected.", "marine-grade neoprene"),
                slide(3, P["g02"], "Keeps dock grit off the hull."),
                slide(4, P["g04"], FIT, "Bass Pro Shops, Dock Edge, Seachoice, Taylor Made Super Gard, VEVOR and SKYSHALO"),
                slide(5, P["price"], None),
            ]
            continue
        out, total = reel(name, reels[name])
        made[name] = {"file": out, "seconds": round(total, 1)}
        print(name, round(total, 1), "s")
    print(json.dumps(made, indent=1))
