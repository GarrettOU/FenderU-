# Reel 7 "pendulum wave": three real covers swing at slightly different rates (8, 9 and 10
# swings in 8 s), drift out of step into a wave and line up again at 8 s, so the clip loops exactly.
import sys; from studio_lib import *
bg = grad((240, 232, 216), (206, 194, 172), vig=.24)          # plain warm sand wall
Wd = 180; I = [cover_img(n, Wd) for n in (5, 5, 5)]
D = 8.0; N = [8, 9, 10]; A = math.radians(3.5); PY = -300; L = 980
PX = [540 + (i - 1) * 300 for i in range(3)]
t1 = boxes(["MAGA fender covers"], 190, 66); t2 = boxes(["FENDERU.COM"], 1660, 72)
def frame(t):
    fr = bg.copy(); tot = np.zeros((H, W, 4), np.float32)
    for i in range(3):
        b, ax = I[i]; an = A * math.cos(2 * math.pi * N[i] * t / D)
        g = hang(b, ax, (PX[i], PY), L, an, 12); tot = g + tot * (1 - g[..., 3:])
    fr = over(shadow(fr, tot, 34, 52, 36, .30), tot)
    for tx, a, b2 in ((t1, -1, D + 1), (t2, -1, D + 1)):       # both boxes stay up, so the loop has no jump
        fr = over(fr, tx * fade(t, a, b2))
    return fr
if sys.argv[1:]:
    for t in map(float, sys.argv[1:]): Image.fromarray((np.clip(frame(t), 0, 1) * 255).astype(np.uint8)).save(f'pwave_{t}.jpg')
else:
    o = Out('pwave_v.mp4')
    for k in range(int(D * F)): o.add(frame(k / F))
    o.end()
    ev = sorted({round(D * (j + .5) / N[i], 3) for i in range(3) for j in range(N[i])})   # a soft tick at each end of a swing
    sfx('pwave.wav', D, [(e, 'knock', .25) for e in ev])
    mux('pwave_v.mp4', 'pwave.wav', '../7-pendulum-wave.mp4')
