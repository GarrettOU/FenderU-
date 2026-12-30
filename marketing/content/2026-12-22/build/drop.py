# Reel 6 "pair drop": two real covers fall in on their ropes, bounce on the stretch of the rope,
# swing to rest side by side, then lift out so the clip loops. One plain wall colour, white boxes.
import sys; from studio_lib import *
bg = grad((206, 214, 222), (168, 178, 190), vig=.25)          # plain blue-grey wall
Wd = 330; I = [cover_img(n, Wd) for n in (5, 5)]
PX = [540 - Wd * .78, 540 + Wd * .78]; PY = -260; L0 = 900; D = 6.4
t1 = boxes(["MAGA fender covers"], 200, 66); t2 = boxes(["FENDERU.COM"], 1640, 72)
def rope_len(t, delay):
    t = t - delay
    if t < 0: return 120.0                                   # still above the frame
    fall = 0.42                                              # free fall to full length
    if t < fall: return 120 + (L0 - 120) * (t / fall) ** 2
    u = t - fall; return L0 + 70 * math.exp(-5.5 * u) * math.sin(2 * math.pi * 2.6 * u)
def angle(t, delay, side):
    u = max(0, t - delay - .42); return math.radians(4) * math.exp(-1.6 * u) * math.sin(2 * math.pi * .9 * u)
def lift(t):                                                 # last 0.5 s: both pulled up and out
    s = max(0, (t - (D - .5)) / .5); return 1400 * s * s
def layers(t):
    out = []
    for i, (dl, sd) in enumerate(((0, -1), (.18, 1))):
        b, ax = I[i]; out.append(hang(b, ax, (PX[i], PY - lift(t)), rope_len(t, dl), angle(t, dl, sd), 14))
    return out
def frame(t):
    fr = bg.copy(); tot = np.zeros((H, W, 4), np.float32)
    for g in layers(t): tot = g + tot * (1 - g[..., 3:])
    fr = over(shadow(fr, tot, 38, 56, 40, .32), tot)
    for tx, a, b2 in ((t1, .9, D - .6), (t2, 2.6, D - .6)):
        o = fade(t, a, b2)
        if o > 0: fr = over(fr, tx * o)
    return fr
if sys.argv[1:]:
    for t in map(float, sys.argv[1:]): Image.fromarray((np.clip(frame(t), 0, 1) * 255).astype(np.uint8)).save(f'drop_{t}.jpg')
else:
    o = Out('drop_v.mp4')
    for k in range(int(D * F + .5)): o.add(frame(k / F))
    o.end(); sfx('drop.wav', D, [(.42, 'thud', 1.), (.60, 'thud', .9), (.62, 'knock', .5), (D - .5, .45, .5)])
    mux('drop_v.mp4', 'drop.wav', '../6-pair-drop.mp4')
