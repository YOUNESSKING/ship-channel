#!/usr/bin/env python3
"""ia_get.py OUTDIR META.jsonl IDENTIFIER[:FILENAME] ... : download one video file per archive.org item (best .mp4/.mov by size,
or the named file), transcode .mov/.mpeg to H.264 mp4 (crf 18), write a meta line with title, licenseurl, rights, description, creator."""
import sys, os, json, subprocess, urllib.parse
UA = "FleetsEndResearch/1.0"
outdir, mf = sys.argv[1:3]; os.makedirs(outdir, exist_ok=True)
for a in sys.argv[3:]:
    ident, _, fname = a.partition(":")
    d = json.loads(subprocess.run(["curl", "-sS", "-A", UA, f"https://archive.org/metadata/{ident}"], capture_output=True, text=True).stdout)
    m = d.get("metadata", {})
    vids = [f for f in d.get("files", []) if f["name"].lower().endswith((".mp4", ".mov", ".mpeg", ".mpg"))]
    f = [x for x in vids if x["name"] == fname][0] if fname else max(vids, key=lambda x: int(x.get("size") or 0))
    stem = "ia_" + ident.replace("-", "_").replace(".", "_").strip("_")
    out = os.path.join(outdir, stem + ".mp4")
    if not os.path.exists(out):
        u = f"https://archive.org/download/{ident}/" + urllib.parse.quote(f["name"])
        tmp = os.path.join(outdir, stem + ".part" + os.path.splitext(f["name"])[1])
        subprocess.run(["curl", "-sS", "-L", "--retry", "3", "-A", UA, "-o", tmp, u], check=True)
        if f["name"].lower().endswith(".mp4"): os.rename(tmp, out)
        else:
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", out], check=True); os.remove(tmp)
    meta = dict(stem=stem, id=ident, file=out, src_file=f["name"], url=f"https://archive.org/details/{ident}", title=m.get("title"), licenseurl=m.get("licenseurl"),
                rights=m.get("rights"), creator=m.get("creator"), date=m.get("date") or m.get("year"), description=str(m.get("description"))[:900], collection=m.get("collection"))
    open(mf, "a").write(json.dumps(meta) + "\n"); print("ok", stem, f["name"], m.get("licenseurl"))
