# Checks a reel script for any overlap between covers: 12 samples a second, cover alpha > 0.5 on both.
import sys, importlib, numpy as np
name = sys.argv[1]; sys.argv = sys.argv[:1]; m = importlib.import_module(name); D = m.D; bad = []; minx = 9e9; edge = 0
for k in range(int(D * 12)):
    t = k / 12; ls = m.layers(t); a = [l[..., 3] > .5 for l in ls]
    ov = (a[0] & a[1]).sum()
    if ov: bad.append((round(t, 2), int(ov)))
    cols = [np.where(x.any(0))[0] for x in a]
    if all(len(c) for c in cols):
        if any(c.min() <= 0 or c.max() >= m.W - 1 for c in cols): edge += 1
print(name, 'overlap frames:', len(bad), bad[:6], 'edge-touch frames:', edge)
