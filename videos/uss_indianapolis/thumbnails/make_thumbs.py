"""3 thumbnails for Test & Compare (1280x720, 1-3 true words, Oswald 700, brand red #D9572B, no gold/yellow).
Photo: USS Indianapolis (CA-35) off Mare Island, 10 July 1945 (NARA 19-LCM-CA35-86911, U.S. Navy, public domain) — her last photos."""
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
import numpy as np, os
H = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.join(H, "../footage/src/photos/nara_148727930.jpg")
FONT = os.path.join(H, "../../../map-kit/tools/oswald-latin-700-normal.ttf")
NAVY = (11, 26, 44); RED = (217, 87, 43); ICE = (236, 246, 250)
im = Image.open(SRC).convert("L")
def crop(box):   # box in fractions of the source (x0,y0,x1) -> 16:9
    W, Hh = im.size; x0, y0, x1 = box; w = (x1 - x0) * W; h = w * 9 / 16
    c = im.crop((int(x0 * W), int(y0 * Hh), int(x0 * W + w), int(y0 * Hh + h))).resize((1280, 720), Image.LANCZOS)
    c = ImageEnhance.Contrast(c).enhance(1.35)
    a = np.asarray(c).astype(np.float32) / 255
    rgb = np.stack([a * 0.92 + 0.02, a * 0.97 + 0.04, a * 1.0 + 0.07], -1)          # neutral cold B&W
    return Image.fromarray((np.clip(rgb, 0, 1) * 255).astype(np.uint8))
def grad(img, side="left", k=0.85):
    a = np.asarray(img).astype(np.float32); W = a.shape[1]
    x = np.linspace(1, 0, W) if side == "left" else np.linspace(0, 1, W)
    m = np.clip((x - 0.35) / 0.65, 0, 1)[None, :, None] * k
    a = a * (1 - m) + np.array(NAVY)[None, None, :] * m
    return Image.fromarray(a.astype(np.uint8))
def text(img, lines, x, y, size, out):
    d = ImageDraw.Draw(img)
    for t, col, s in lines:
        f = ImageFont.truetype(FONT, s); d.text((x + 4, y + 4), t, font=f, fill=(0, 0, 0)); d.text((x, y), t, font=f, fill=col); y += int(s * 1.08)
    img.save(os.path.join(H, out + ".jpg"), quality=92); img.resize((168, 94), Image.LANCZOS).save(os.path.join(H, out + "_168.png"))
text(grad(crop((0.05, 0.2, 0.99))), [("ONE", RED, 230), ("LEFT", ICE, 230)], 60, 40, 0, "T1_one_left")
text(grad(crop((0.38, 0.27, 0.99))), [("12", RED, 300), ("MINUTES", ICE, 140)], 60, 30, 0, "T2_12_minutes")
text(grad(crop((0.05, 0.2, 0.99))), [("1", RED, 260), ("OF 1,195", ICE, 150)], 60, 30, 0, "T3_1_of_1195")
