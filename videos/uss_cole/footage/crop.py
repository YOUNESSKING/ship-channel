"""Clean single-frame copies of mounted / stereo prints: crops.json {stem: [x0, y0, x1, y1] fractions of the scan} ->
src/photos/<stem>_c.jpg (one stereo half, no card, caption, colour bar or mount). Re-run after editing crops.json; outputs are git-ignored."""
import json, os
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
H = os.path.dirname(os.path.abspath(__file__)); PH = os.path.join(H, "src/photos")
for stem, (a, b, c, d) in json.load(open(os.path.join(H, "crops.json"))).items():
    src = os.path.join(PH, stem + ".jpg"); out = os.path.join(PH, stem + "_c.jpg")
    if not os.path.exists(src): print("missing", stem); continue
    im = Image.open(src).convert("RGB"); w, h = im.size
    im.crop((int(a * w), int(b * h), int(c * w), int(d * h))).save(out, quality=93); print(stem, "->", os.path.basename(out), int((c - a) * w), "x", int((d - b) * h))
