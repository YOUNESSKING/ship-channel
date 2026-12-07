#!/usr/bin/env python3
"""autocrop.py [--stereo] STEM... : find the photo inside a card mount (or the LEFT image of a stereo card) and write src/photos/<stem>_c.jpg;
prints the crop as fractions [x0,y0,x1,y1] of the source and stores it in scratch/crops.json. Detection: local-texture mask (card stock and
borders are flat), largest connected blob, shrunk 1.5 % to drop the edge. Check the result by eye; override fractions in overrides.json ('crop')."""
import sys, os, json
import numpy as np
from PIL import Image
from scipy import ndimage
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
Image.MAX_IMAGE_PIXELS = None
st = '--stereo' in sys.argv; stems = [a for a in sys.argv[1:] if not a.startswith('--')]
CF = 'scratch/crops.json'; C = json.load(open(CF)) if os.path.exists(CF) else {}
for s in stems:
    im = Image.open(f'src/photos/{s}.jpg').convert('L'); W, H = im.size
    sm = np.asarray(im.resize((400, round(400 * H / W))), dtype=float); h, w = sm.shape
    x1lim = w // 2 if st else w
    loc = ndimage.generic_filter(sm, np.std, size=5)
    if st:  # stereo: keep texture present in BOTH halves at the same place (card printing differs left/right, the photos repeat)
        hw = w // 2; L, R = loc[:, :hw], loc[:, hw:hw * 2]
        both = np.minimum(ndimage.uniform_filter(L, 9), ndimage.uniform_filter(R, 9))
        mask = np.zeros_like(sm, bool); mask[:, :hw] = both > np.percentile(both, 45)
        rowf = mask[:, :hw].mean(1) > 0.35; colf = mask[:, :hw].mean(0) > 0.35   # rows/cols mostly photo
        mask[:, :hw] &= rowf[:, None] & colf[None, :]
    else:
        mask = (loc > 9) & (sm < 235) & (sm > 8)
    mask[:, x1lim:] = False
    mask = ndimage.binary_closing(mask, iterations=4); mask = ndimage.binary_opening(mask, iterations=2)
    lab, n = ndimage.label(mask)
    if not n: print('none', s); continue
    big = 1 + np.argmax(ndimage.sum(mask, lab, range(1, n + 1)))
    ys, xs = np.where(lab == big)
    x0, x1, y0, y1 = xs.min() / w, (xs.max() + 1) / w, ys.min() / h, (ys.max() + 1) / h
    dx, dy = (x1 - x0) * 0.015, (y1 - y0) * 0.015
    fr = [float(round(x0 + dx, 4)), float(round(y0 + dy, 4)), float(round(x1 - dx, 4)), float(round(y1 - dy, 4))]
    Image.open(f'src/photos/{s}.jpg').crop((round(fr[0] * W), round(fr[1] * H), round(fr[2] * W), round(fr[3] * H))).save(f'src/photos/{s}_c.jpg', quality=92)
    C[s] = dict(crop=fr, stereo=st, file=f'src/photos/{s}_c.jpg'); print(s, fr)
json.dump(C, open(CF, 'w'), indent=1)
