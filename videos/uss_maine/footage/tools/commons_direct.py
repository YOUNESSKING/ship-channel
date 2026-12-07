#!/usr/bin/env python3
"""commons_direct.py META.jsonl "File:Name.jpg|origW|licence|credit" ... : when the Commons API answers 429, download a thumbnail
straight from upload.wikimedia.org (widths tried: min(orig,3840), 2560, 1920, 1280) using the licence already read from a search/file page."""
import sys, os, json, subprocess, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from commons_html import thumb_url, stem_for, UA
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
mf = sys.argv[1]
for a in sys.argv[2:]:
    t, w, lic, cred = (a.split("|") + ["", "", ""])[:4]; w = int(w); stem = stem_for(t); f = f"src/photos/{stem}.jpg"
    ok = False
    for ww in sorted({min(w, 3840), 2560, 1920, 1280}, reverse=True):
        if ww > w: continue
        u = thumb_url(t, ww) if ww < w else "https://upload.wikimedia.org/wikipedia/commons/" + thumb_url(t, ww).split("/thumb/")[1].rsplit("/", 1)[0]
        rc = subprocess.run(["curl", "-sS", "-L", "-A", UA, "-o", f + ".part", "-w", "%{http_code}", u], capture_output=True, text=True).stdout.strip()
        time.sleep(2)
        if rc == "200":
            try:
                im = Image.open(f + ".part"); im.load(); im = im.convert("RGB")
                if max(im.size) > 3840: s = 3840 / max(im.size); im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
                im.save(f, "JPEG", quality=90); os.remove(f + ".part"); ok = True; break
            except Exception as e: print("bad", e)
        print("http", rc, ww, t)
    if ok:
        open(mf, "a").write(json.dumps(dict(stem=stem, title=t, page="https://commons.wikimedia.org/wiki/" + t.replace(" ", "_"), w=w, licence=lic, credit=cred, file=f, thumb_w=ww)) + "\n")
        print("ok", stem, im.size, flush=True)
    else: print("FAIL", t)
