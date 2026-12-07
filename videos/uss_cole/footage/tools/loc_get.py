#!/usr/bin/env python3
"""loc_get.py photo|film OUTDIR META.jsonl GROUP ID [ID ...] - download LoC items (best file) and write one meta line per item.
photo: largest JPEG/TIFF rendition (TIFF converted), long side capped at 3840 px, JPEG q90. film: prefers mp4 with the largest size (or mov/mpeg).
Stem = loc_<id with dots/dashes as _>. Rights statement (rights_advisory) is stored verbatim."""
import sys, os, json, subprocess, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from loc import item, files, UA
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
kind, outdir, mf, grp = sys.argv[1:5]; ids = sys.argv[5:]; os.makedirs(outdir, exist_ok=True)
done = set()
if os.path.exists(mf):
    for l in open(mf): done.add(json.loads(l)["stem"])
for x in ids:
    sid = re.sub(r"[^A-Za-z0-9]+", "_", x.strip("/").split("/")[-1]); stem = "loc_" + sid
    if stem in done: print("have", stem); continue
    try:
        d = item(x); it = d.get("item", {}); fs = files(d)
        bj = None
        if kind == "photo":
            c = [f for f in fs if (f["mime"] or "") in ("image/jpeg", "image/tiff")]
            jp = [f for f in c if f["mime"] == "image/jpeg"]; tf = [f for f in c if f["mime"] == "image/tiff"]
            bj = max(jp, key=lambda f: f.get("w") or 0) if jp else None; bt = max(tf, key=lambda f: f.get("size") or 0) if tf else None
            o = bt if bt and (not bj or (bj.get("w") or 0) < 2400) else bj
            if not o or ((o.get("w") or 0) < 2400 and o is not bt):
                # API lists no master: derive the archival TIFF (or 1024 px 'v' jpeg) from the 150 px preview path
                im150 = next((r.get("image") for r in d.get("resources", []) if r.get("image")), None) or ((it.get("image_url") or [None])[0] or "").split("#")[0]
                mm = re.search(r"(https://tile\.loc\.gov/storage-services/)service(/pnp/.+/)([0-9a-z]+?)(?:_150px|t|r|v)?\.(?:jpg|gif)", im150 or "")
                if mm:
                    for cand in (mm.group(1) + "master" + mm.group(2) + mm.group(3) + "u.tif", mm.group(1) + "service" + mm.group(2) + mm.group(3) + "v.jpg"):
                        rc = subprocess.run(["curl", "-sI", "-o", "/dev/null", "-w", "%{http_code}", "-A", UA, cand], capture_output=True, text=True).stdout
                        if rc.strip().endswith("200"): o = dict(url=cand); break
            if not o: raise RuntimeError("no image file")
            out = os.path.join(outdir, stem + ".jpg")
        else:
            c = [f for f in fs if (f["mime"] or "").startswith("video")]
            o = max(c, key=lambda f: (f.get("size") or 0))
            ext = os.path.splitext(o["url"].split("?")[0])[1] or ".mp4"; out = os.path.join(outdir, stem + ext)
        tmp = out + ".part"
        if not os.path.exists(out):
            subprocess.run(["curl", "-sS", "-L", "--http1.1", "-C", "-", "--retry", "6", "--retry-all-errors", "-A", UA, "-o", tmp, o["url"]], check=True)
            if kind == "photo":
                im = Image.open(tmp); im.load()
                if bj and max(im.size) < (bj.get("w") or 0) and o is not bj:  # some masters are smaller than the 1024 px service jpeg
                    o = bj; subprocess.run(["curl", "-sS", "-L", "--http1.1", "--retry", "6", "-A", UA, "-o", tmp, o["url"]], check=True); im = Image.open(tmp); im.load()
                if im.mode in ("I;16", "I;16B", "I;16L", "I"): im = im.convert("I").point(lambda v: v * (1 / 256)).convert("L")  # 16-bit greyscale masters
                if im.mode not in ("RGB", "L"): im = im.convert("RGB")
                s = int(os.environ.get("CAP", 3840)) / max(im.size)
                if s < 1: im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
                im.save(out, "JPEG", quality=90); os.remove(tmp)
            else: os.rename(tmp, out)
        m = dict(stem=stem, group=grp, id=d.get("id") or x, url=(it.get("id") or d.get("id") or x), title=it.get("title"), date=it.get("date"),
                 rights=it.get("rights_advisory") or it.get("rights"), notes=it.get("notes"), summary=it.get("summary"),
                 contributors=it.get("contributor_names"), call=it.get("call_number"), src_url=o["url"], src_w=o.get("w"), src_h=o.get("h"), file=out)
        if kind == "photo": m["w"], m["h"] = Image.open(out).size
        open(mf, "a").write(json.dumps(m) + "\n"); print("ok", stem, m.get("w", ""), m.get("h", ""), (m["title"] or "")[:60], flush=True)
    except Exception as e: print("FAIL", x, e, flush=True)
