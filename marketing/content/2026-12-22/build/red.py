# Reel 5: the red wake surf boat (AI clip from vidIQ, 28 Dec) with a FENDERU.COM ending.
# Keeps the clip's 8 s. The last 1.8 s fade in the site's own logo (fenderu.com/img/p01.webp)
# and a white FENDERU.COM box. No price, no slogan. Silent track: Garrett adds the song.
import subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont
W, H, F = 1080, 1920, 30
FONT = '/home/user/FenderU-/marketing/fonts/Oswald_700Bold.ttf'
raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', 'red_ai.mp4', '-vf',
    'scale=1080:1920:flags=lanczos,unsharp=5:5:0.4', '-r', str(F), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'],
    capture_output=True, check=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3); N = len(fr); D = N / F

def card():
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    logo = Image.open('site_logo.webp').convert('RGBA')
    lw = 560; logo = logo.resize((lw, int(logo.height * lw / logo.width)), Image.LANCZOS)
    la = np.array(logo); m = Image.fromarray(((la[..., 3] > 8) * 255).astype(np.uint8))
    pad = Image.new('L', (m.width + 2, m.height + 2), 0); pad.paste(m, (1, 1))
    ImageDraw.floodfill(pad, (0, 0), 128)                                     # mark everything outside the badge
    hull = (np.array(pad)[1:-1, 1:-1] != 128).astype(np.uint8)              # the whole badge, letters included
    # the wordmark letters are cut out of the badge (the site shows them on its light grey page): fill them grey
    solid = Image.new('RGBA', logo.size, (150, 150, 150, 255)); solid.alpha_composite(logo)
    sa = np.array(solid); sa[..., 3] = np.where(hull > 0, 255, 0); logo = Image.fromarray(sa)
    im.alpha_composite(logo, ((W - lw) // 2, 640))
    f = ImageFont.truetype(FONT, 84); t = 'FENDERU.COM'; L = d.textlength(t, font=f)
    y = 640 + logo.height + 60
    d.rounded_rectangle(((W - L) / 2 - 44, y, (W + L) / 2 + 44, y + 130), radius=34, fill=(255, 255, 255, 255))
    d.text((W / 2, y + 65), t, font=f, fill=(12, 14, 20, 255), anchor='mm')
    a = np.array(im).astype(np.float32) / 255; return a
C = card(); T0 = D - 1.8
p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(F), '-i', '-',
    '-f', 'lavfi', '-i', 'anullsrc=channel_layout=stereo:sample_rate=48000', '-map', '0:v', '-map', '1:a',
    '-c:v', 'libx264', '-preset', 'slow', '-crf', '17', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-shortest', '-movflags', '+faststart',
    '../5-red-boat.mp4'], stdin=subprocess.PIPE)
for i in range(N):
    t = i / F; f = fr[i].astype(np.float32) / 255
    k = max(0, min(1, (t - T0) / 0.35))
    if k > 0:
        f = f * (1 - 0.8 * k)                                    # dim the boat behind the card
        a = C[..., 3:] * k; f = f * (1 - a) + C[..., :3] * a
    p.stdin.write((np.clip(f, 0, 1) * 255 + .5).astype(np.uint8).tobytes())
p.stdin.close(); assert p.wait() == 0
print(N, D)
