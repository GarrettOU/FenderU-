"""FenderU photo-post set 5 (9 Dec 2026): eight 1080x1350 files, one file per
post that works unchanged on Instagram (feed 4:5), Facebook (feed) and TikTok
(photo post, shown with a little letterbox).

Only the three real photos p04, p05 and p06 (marketing/src), untouched apart
from crop, scale and a light unsharp. No AI scene, no redraw, no person.
Every line on an image is copy already approved, except the three lines the
Head asked for on 9 Dec (gift, the first-20 photo offer); those are marked
NEW in set5/README.md and need Garrett's yes before the file posts.

Usage: python3 marketing/make_set5.py
"""
import os
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "src")
OUT = os.path.join(HERE, "graphics", "set5")
FONTS = os.path.join(HERE, "fonts")
W, H = 1080, 1350
WHITE, RED, NAVY, INK, SOFT = (255, 255, 255), (204, 34, 0), (27, 42, 74), (22, 24, 28), (196, 200, 206)
os.makedirs(OUT, exist_ok=True)


def font(w, s):
    return ImageFont.truetype(os.path.join(FONTS, f"Oswald_{w}.ttf"), s)


def photo(name):
    return Image.open(os.path.join(SRC, f"img_{name}.webp")).convert("RGB")


def fit(im, w, h, fx=0.5, fy=0.5):
    """Scale to cover w x h, crop around (fx, fy), light unsharp."""
    r = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    x = round((im.width - w) * fx)
    y = round((im.height - h) * fy)
    im = im.crop((x, y, x + w, y + h))
    return im.filter(ImageFilter.UnsharpMask(radius=1.2, percent=55, threshold=3))


def tw(d, text, f, sp=0):
    return sum(d.textlength(c, font=f) + sp for c in text) - sp


def track(d, xy, text, f, fill, sp=0, align="left"):
    w = tw(d, text, f, sp)
    x, y = xy
    if align == "center":
        x -= w / 2
    elif align == "right":
        x -= w
    for c in text:
        d.text((x, y), c, font=f, fill=fill)
        x += d.textlength(c, font=f) + sp
    return w


def stripe(d, x, y, scale=1.0, align="left"):
    total = (2 * 46 + 38) * scale
    if align == "center":
        x -= total / 2
    elif align == "right":
        x -= total
    for i, c in enumerate((RED, WHITE, (70, 100, 170))):
        d.rectangle([x + i * 46 * scale, y, x + i * 46 * scale + 38 * scale, y + 4 * scale], fill=c)


def shade(img, top, bottom, strength=0.82):
    """Darken a band so white type reads on a photo."""
    g = Image.new("L", (W, H), 0)
    gd = ImageDraw.Draw(g)
    for i in range(top, bottom):
        t = (i - top) / max(1, bottom - top)
        gd.line([(0, i), (W, i)], fill=int(255 * strength * t))
    dark = Image.new("RGB", (W, H), (6, 8, 12))
    return Image.composite(dark, img, g)


def save(img, name):
    img.save(os.path.join(OUT, name), quality=93, subsampling=0)
    print("wrote", name)


def wordmark(d, x, y, fill=WHITE, align="left"):
    track(d, (x, y), "FENDERU.COM", font("500Medium", 30), fill, 7, align)


# ---------------------------------------------------------------- 01 price
def s01_price():
    """p04 full-bleed, the price as the headline. Price first."""
    c = fit(photo("p04"), W, H, fx=0.55, fy=0.45)
    c = shade(c, 760, H, 0.9)
    d = ImageDraw.Draw(c)
    stripe(d, 72, 880, 1.2)
    big = font("700Bold", 200)
    d.text((70, 870), "$119", font=big, fill=WHITE, anchor="la")
    bottom = d.textbbox((70, 870), "$119", font=big, anchor="la")[3]
    track(d, (76, bottom + 18), "FOR THE TWO-PACK  ·  FREE SHIPPING", font("500Medium", 40), WHITE, 4)
    wordmark(d, 76, bottom + 90)
    save(c, "01-price-first.jpg")


# ---------------------------------------------------------------- 02 fit
def s02_fit():
    """p05 on top, a white fit panel below with the six brands. Fit."""
    c = Image.new("RGB", (W, H), (246, 246, 244))
    c.paste(fit(photo("p05"), W, 760, fx=0.45, fy=0.5), (0, 0))
    d = ImageDraw.Draw(c)
    stripe(d, 72, 812, 1.2)
    track(d, (72, 838), "FITS STANDARD 8.5\" x 26\" FENDERS", font("700Bold", 60), INK, 2)
    f = font("400Regular", 34)
    brands = ["BASS PRO SHOPS", "DOCK EDGE", "SEACHOICE", "TAYLOR MADE SUPER GARD", "VEVOR", "SKYSHALO"]
    y = 935
    for i in range(0, 6, 2):
        track(d, (72, y), brands[i], f, NAVY, 3)
        track(d, (560, y), brands[i + 1], f, NAVY, 3)
        y += 58
    track(d, (72, 1140), "SLIPS ON IN SECONDS  ·  NO TOOLS  ·  DRAWSTRINGS AT BOTH ENDS", font("400Regular", 26), (110, 114, 120), 3)
    d.rectangle([0, 1250, W, H], fill=NAVY)
    track(d, (72, 1278), "$119  ·  FREE SHIPPING", font("500Medium", 36), WHITE, 4)
    wordmark(d, W - 72, 1283, align="right")
    save(c, "02-fit-six-brands.jpg")


# ---------------------------------------------------------------- 03 gift
def s03_gift():
    """p06 full-bleed, gift line on a red top band. NEW lines, need his yes."""
    c = fit(photo("p06"), W, H, fx=0.5, fy=0.55)
    d = ImageDraw.Draw(c)
    d.rectangle([0, 0, W, 250], fill=RED)
    track(d, (W / 2, 40), "GIFT FOR BOATERS", font("700Bold", 92), WHITE, 6, "center")
    track(d, (W / 2, 160), "THE ONE THEY DON'T HAVE YET", font("400Regular", 40), WHITE, 5, "center")
    c = shade(c, 1050, H, 0.85)
    d = ImageDraw.Draw(c)
    stripe(d, W / 2, 1150, 1.2, "center")
    track(d, (W / 2, 1170), "$119  ·  FREE SHIPPING", font("500Medium", 48), WHITE, 5, "center")
    wordmark(d, W / 2, 1255, align="center")
    save(c, "03-gift-for-boaters.jpg")


# ---------------------------------------------------------------- 04 offer
def s04_offer():
    """p04 wide on top, navy offer panel. NEW wording, needs his yes."""
    c = Image.new("RGB", (W, H), NAVY)
    c.paste(fit(photo("p04"), W, 700, fx=0.55, fy=0.6), (0, 0))
    d = ImageDraw.Draw(c)
    stripe(d, 72, 760, 1.2)
    big = font("700Bold", 140)
    d.text((66, 775), "$20 BACK", font=big, fill=WHITE, anchor="la")
    bottom = d.textbbox((66, 775), "$20 BACK", font=big, anchor="la")[3]
    track(d, (72, bottom + 16), "FOR A REAL PHOTO OF THEM ON YOUR BOAT", font("500Medium", 42), WHITE, 3)
    track(d, (72, bottom + 84), "FIRST 20 CUSTOMERS", font("400Regular", 36), SOFT, 5)
    d.line([(72, 1130), (W - 72, 1130)], fill=(70, 100, 170), width=2)
    track(d, (72, 1168), "$119  ·  FREE SHIPPING", font("500Medium", 36), WHITE, 4)
    wordmark(d, W - 72, 1173, align="right")
    save(c, "04-photo-offer.jpg")


# ---------------------------------------------------------------- 05 neoprene
def s05_neoprene():
    """p06 close, the material facts stacked down the left."""
    c = fit(photo("p06"), W, H, fx=0.35, fy=0.5)
    c = shade(c, 700, H, 0.88)
    d = ImageDraw.Draw(c)
    stripe(d, 72, 850, 1.2)
    track(d, (72, 870), "MARINE-GRADE", font("700Bold", 96), WHITE, 3)
    track(d, (72, 980), "NEOPRENE", font("700Bold", 96), WHITE, 3)
    f = font("400Regular", 32)
    y = 1105
    for line in ("UV PROTECTED  ·  WATERPROOF  ·  SALT-RESISTANT", "DRAWSTRINGS AT BOTH ENDS"):
        track(d, (72, y), line, f, SOFT, 4)
        y += 48
    track(d, (72, 1215), "$119  ·  FREE SHIPPING", font("500Medium", 36), WHITE, 4)
    wordmark(d, W - 72, 1220, align="right")
    save(c, "05-marine-grade-neoprene.jpg")


# ---------------------------------------------------------------- 06 maga
def s06_maga():
    """p05, the big line up in the sky, type over the photo rather than a band."""
    c = fit(photo("p05"), W, H, fx=0.5, fy=0.35)
    g = Image.new("L", (W, H), 0)
    gd = ImageDraw.Draw(g)
    for i in range(0, 420):
        gd.line([(0, i), (W, i)], fill=int(200 * (1 - i / 420)))
    c = Image.composite(Image.new("RGB", (W, H), (8, 12, 22)), c, g)
    d = ImageDraw.Draw(c)
    f = font("700Bold", 118)
    y = 70
    for line in ("MAKE", "AMERICA", "GREAT AGAIN"):
        track(d, (72, y), line, f, WHITE, 4)
        y += 118
    stripe(d, 72, 478, 1.2)
    c = shade(c, 1130, H, 0.85)
    d = ImageDraw.Draw(c)
    track(d, (72, 1200), "MARINE-GRADE NEOPRENE  ·  FLAG PRINT  ·  $119  ·  FREE SHIPPING", font("400Regular", 28), WHITE, 3)
    wordmark(d, 72, 1255)
    save(c, "06-make-america-great-again.jpg")


# ---------------------------------------------------------------- 07 grit
def s07_grit():
    """p04 tight on the hull and covers, the hull-protection line."""
    c = fit(photo("p04"), W, H, fx=0.62, fy=0.5)
    c = shade(c, 820, H, 0.9)
    d = ImageDraw.Draw(c)
    stripe(d, 72, 940, 1.2)
    track(d, (72, 960), "KEEPS DOCK GRIT", font("700Bold", 92), WHITE, 3)
    track(d, (72, 1065), "OFF THE HULL.", font("700Bold", 92), WHITE, 3)
    track(d, (72, 1190), "MAGA FENDER COVERS  ·  $119  ·  FREE SHIPPING", font("400Regular", 30), SOFT, 4)
    wordmark(d, 72, 1255)
    save(c, "07-keeps-dock-grit-off.jpg")


# ---------------------------------------------------------------- 08 two boats
def s08_two_boats():
    """p04 and p05 stacked with a white gutter, one line between them."""
    c = Image.new("RGB", (W, H), WHITE)
    c.paste(fit(photo("p04"), W, 560, fx=0.55, fy=0.8), (0, 0))
    c.paste(fit(photo("p05"), W, 560, fx=0.45, fy=0.55), (0, H - 560))
    d = ImageDraw.Draw(c)
    band_top, band_bot = 560, H - 560
    d.rectangle([0, band_top, W, band_bot], fill=WHITE)
    track(d, (W / 2, band_top + 40), "SHOW YOUR PATRIOTISM.", font("700Bold", 74), INK, 3, "center")
    stripe(d, W / 2, band_top + 140, 1.2, "center")
    track(d, (W / 2, band_top + 165), "$119  ·  FREE SHIPPING  ·  FENDERU.COM", font("400Regular", 30), NAVY, 4, "center")
    save(c, "08-show-your-patriotism.jpg")


if __name__ == "__main__":
    for fn in (s01_price, s02_fit, s03_gift, s04_offer, s05_neoprene, s06_maga, s07_grit, s08_two_boats):
        fn()
