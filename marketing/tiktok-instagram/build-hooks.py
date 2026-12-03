#!/usr/bin/env python3
"""Rebuild the six 6 Nov TikTok/Instagram drafts (P1-P6): the set-3 / set-4 reel
with the approved hook burned in for the first 3.6 s (white Oswald on a dark
band, upper third, clear of the TikTok UI). The base reels were regenerated on
3 Dec 2026 without "sold as a 2-pack" (Garrett: "don't say sold as a two pack").
Hooks are the ones Garrett approved on 6 Nov ("Approve the post."), except P3,
whose "right down to the fenders" tail he banned on 20 Nov ("Stop saying right down
to your fenders."), so it now carries the approved line alone; P2 stays out
of every rotation until there is a bare-fender photo (Garrett, 3 Dec)."""
import os, subprocess
from PIL import Image, ImageDraw, ImageFont

REPO = "/home/user/FenderU-"
OUT = os.path.join(REPO, "marketing/tiktok-instagram")
WORK = os.path.join(os.path.dirname(os.path.abspath(__file__)), "hookwork")
os.makedirs(WORK, exist_ok=True)
FONT_B = os.path.join(REPO, "marketing/fonts/Oswald_700Bold.ttf")
S = 2
W, H = 1080 * S, 1920 * S

DRAFTS = [
    ("P1-they-havent-seen-these-yet", "reels/set4/A-campaign-15s.mp4", "THEY HAVEN'T SEEN THESE YET."),
    ("P2-bare-fenders", "reels/set4/B-on-the-water-12s.mp4", "BARE FENDERS ARE A WASTED OPPORTUNITY."),
    ("P3-make-america-great-again", "reels/set3/r2-on-the-boat.mp4", "MAKE AMERICA GREAT AGAIN."),
    ("P4-show-your-patriotism", "reels/set3/r3-print-reveal.mp4", "SHOW YOUR PATRIOTISM."),
    ("P5-plain-white-fenders", "reels/set4/C-studio-10s.mp4", "PLAIN WHITE FENDERS ON A MAGA BOAT?"),
    ("P6-boat-dads", "reels/set3/r1-studio-lineup.mp4", "BOAT DADS ARE HARD TO BUY FOR."),
]


def wrap(d, text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines


def band(text):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(FONT_B, 58 * S)
    lines = wrap(d, text, f, 880 * S)
    lh = round(58 * S * 1.22)
    pad = 26 * S
    bw = max(d.textlength(l, font=f) for l in lines) + 2 * 44 * S
    bh = lh * len(lines) + 2 * pad
    x0 = (W - bw) / 2
    y0 = round(H * 0.175)
    d.rounded_rectangle((x0, y0, x0 + bw, y0 + bh), radius=10 * S, fill=(8, 12, 24, 196))
    y = y0 + pad - 4 * S
    for l in lines:
        tw = d.textlength(l, font=f)
        d.text(((W - tw) / 2, y), l, font=f, fill=(255, 255, 255, 255))
        y += lh
    return im.resize((1080, 1920), Image.LANCZOS)


def main():
    os.makedirs(os.path.join(OUT, "drafts"), exist_ok=True)
    os.makedirs(os.path.join(OUT, "previews"), exist_ok=True)
    for name, base, hook in DRAFTS:
        png = os.path.join(WORK, name + ".png")
        band(hook).save(png)
        src = os.path.join(REPO, "marketing", base)
        dst = os.path.join(OUT, "drafts", name + ".mp4")
        fc = ("[1:v]format=rgba,fade=t=in:st=0:d=0.3:alpha=1,fade=t=out:st=3.3:d=0.3:alpha=1[h];"
              "[0:v][h]overlay=0:0:enable='between(t,0,3.6)':format=auto,format=yuv420p[v]")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-loop", "1", "-i", png,
                        "-filter_complex", fc, "-map", "[v]", "-map", "0:a", "-c:v", "libx264",
                        "-preset", "medium", "-crf", "18", "-c:a", "copy", "-movflags", "+faststart",
                        "-shortest", dst], check=True)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", dst, "-vf",
                        "fps=0.5,scale=270:-1,tile=6x2", "-frames:v", "1",
                        os.path.join(OUT, "previews", name + ".jpg")], check=True)
        print("built", name)


if __name__ == "__main__":
    main()
