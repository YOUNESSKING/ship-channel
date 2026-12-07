#!/usr/bin/env python3
"""crop_fixed.py : write src/photos/<stem>_c.jpg from hand-set crop fractions [x0,y0,x1,y1] (read off the review sheets) for stereo cards
and mounted prints; records them in scratch/crops.json (build_catalog copies them into footage.json as 'crop' + 'clean_file')."""
import json, os
from PIL import Image
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
Image.MAX_IMAGE_PIXELS = None
CROPS = {
 'loc_2002705705': [0.075, 0.06, 0.48, 0.79], 'loc_2002707948': [0.075, 0.06, 0.48, 0.80], 'loc_2003680303': [0.075, 0.06, 0.48, 0.79],
 'loc_2004682801': [0.075, 0.06, 0.48, 0.80], 'loc_2004682802': [0.075, 0.06, 0.48, 0.79], 'loc_2004682803': [0.075, 0.06, 0.48, 0.79],
 'loc_2005675861': [0.075, 0.08, 0.48, 0.80], 'loc_2015646664': [0.09, 0.10, 0.49, 0.85], 'loc_2019634858': [0.06, 0.10, 0.48, 0.82],
 'loc_95518056': [0.06, 0.10, 0.48, 0.82], 'loc_93504905': [0.10, 0.14, 0.49, 0.75], 'loc_95512865': [0.04, 0.03, 0.96, 0.80],
 'loc_91482484': [0.10, 0.14, 0.49, 0.75], 'loc_2022637221': [0.02, 0.02, 0.98, 0.84], 'loc_2022637220': [0.02, 0.02, 0.98, 0.86]}
CF = 'tools/crops.json'; C = {}
for s, fr in CROPS.items():
    if not os.path.exists(f'src/photos/{s}.jpg'): continue
    im = Image.open(f'src/photos/{s}.jpg'); W, H = im.size
    im.crop((round(fr[0] * W), round(fr[1] * H), round(fr[2] * W), round(fr[3] * H))).save(f'src/photos/{s}_c.jpg', quality=92)
    C[s] = dict(crop=fr, stereo=True, file=f'src/photos/{s}_c.jpg')
json.dump(C, open(CF, 'w'), indent=1); print(len(C))
