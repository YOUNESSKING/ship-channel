"""USS Yorktown (CV-5): 3 thumbnails for Test & Compare (1280x720, 1-3 true words, Oswald 700, brand red #D9572B, no gold/yellow).
Photos (U.S. Navy, public domain, NHHC): NH 95575 Yorktown capsized, 7 June 1942; 80-G-13065 in Dry Dock No. 1, 29 May 1942; 80-G-32300 burning, 4 June 1942."""
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
import numpy as np, os
H = os.path.dirname(os.path.abspath(__file__)); P = lambda n: os.path.join(H, "../footage/src/photos/" + n + ".jpg")
FONT = os.path.join(H, "../../../map-kit/tools/oswald-latin-700-normal.ttf")
NAVY = (11, 26, 44); RED = (217, 87, 43); ICE = (236, 246, 250)
def crop(src, box):
    im = Image.open(P(src)).convert("L"); W, Hh = im.size; x0, y0, x1 = box; w = (x1 - x0) * W; h = w * 9 / 16
    c = im.crop((int(x0 * W), int(y0 * Hh), int(x0 * W + w), int(y0 * Hh + h))).resize((1280, 720), Image.LANCZOS)
    c = ImageEnhance.Contrast(c).enhance(1.35); a = np.asarray(c).astype(np.float32) / 255
    rgb = np.stack([a * 0.92 + 0.02, a * 0.97 + 0.04, a * 1.0 + 0.07], -1)
    return Image.fromarray((np.clip(rgb, 0, 1) * 255).astype(np.uint8))
def grad(img, side="left", k=0.85):
    a = np.asarray(img).astype(np.float32); W = a.shape[1]
    x = np.linspace(1, 0, W) if side == "left" else np.linspace(0, 1, W)
    m = np.clip((x - 0.35) / 0.65, 0, 1)[None, :, None] * k
    a = a * (1 - m) + np.array(NAVY)[None, None, :] * m
    return Image.fromarray(a.astype(np.uint8))
def text(img, lines, x, y, out):
    d = ImageDraw.Draw(img)
    for t, col, s in lines:
        f = ImageFont.truetype(FONT, s); d.text((x + 4, y + 4), t, font=f, fill=(0, 0, 0)); d.text((x, y), t, font=f, fill=col); y += int(s * 1.08)
    img.save(os.path.join(H, out + ".jpg"), quality=92); img.resize((168, 94), Image.LANCZOS).save(os.path.join(H, out + "_168.png"))
text(grad(crop("cm_USS_Yorktown_CV_5_sinking_7_June_1942", (0.0, 0.18, 1.0))), [("OFF", ICE, 190), ("LIMITS", RED, 190)], 50, 30, "T1_off_limits")
text(grad(crop("cm_80_G_13065", (0.0, 0.1, 1.0))), [("3", RED, 330), ("DAYS", ICE, 170)], 60, 20, "T2_3_days")
text(grad(crop("cm_USS_Yorktown_CV_5_burning_after_first_Japanese_a", (0.0, 0.12, 1.0))), [("DON'T", ICE, 175), ("TOUCH", RED, 175)], 50, 30, "T3_dont_touch")
