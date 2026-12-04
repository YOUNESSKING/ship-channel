"""Render the Lemo scene-library shots of the Enterprise video (videos/uss_enterprise/lemo/ent-*): build/lemo_jobs.json
[{"file": "l_xxx.mp4", "scene": "ent-reactors", "p": {...params...}}] -> ../segments/<file>. A job is re-rendered only when its
scene page, its params or the shared cvn65.js changed (stamp file). Frame-exact (Lemo-Opuscar core/render/video.mjs)."""
import hashlib, json, os, shutil, subprocess, sys, urllib.parse
HERE = os.path.dirname(os.path.abspath(__file__)); FULL = os.path.dirname(HERE); V = os.path.dirname(FULL)
LEMO = os.path.join(V, "lemo"); LIB = os.environ.get("LIB", "/home/user/lemomo-ai/lemo-opuscar"); SEG = os.path.join(FULL, "segments")
jobs = json.load(open(os.path.join(HERE, "lemo_jobs.json")))
only = sys.argv[1:]
for j in jobs:
    if only and j["file"] not in only: continue
    d = os.path.join(LEMO, j["scene"]); shutil.copy(os.path.join(LEMO, "common", "cvn65.js"), d)
    if not os.path.isdir(os.path.join(d, "fonts")): shutil.copytree(os.path.join(LEMO, "common", "fonts"), os.path.join(d, "fonts"))
    for k, v in (j.get("assets") or {}).items(): shutil.copy(v if os.path.isabs(v) else os.path.join(V, v), os.path.join(d, k))
    stamp = hashlib.md5((open(os.path.join(d, "index.html")).read() + open(os.path.join(d, "cvn65.js")).read() + json.dumps(j, sort_keys=True)).encode()).hexdigest()
    out = os.path.join(SEG, j["file"]); sf = out + ".stamp"
    if os.path.exists(out) and os.path.exists(sf) and open(sf).read() == stamp: continue
    tmp = os.path.join(d, "out_" + j["file"])
    q = "p=" + urllib.parse.quote(json.dumps(j.get("p", {})))
    r = subprocess.run(["node", "core/render/video.mjs", d, "--fps", "30", "--workers", "3", "--q", q, "--out", tmp], cwd=LIB, capture_output=True, text=True)
    if r.returncode or not os.path.exists(tmp): print("FAIL", j["file"], r.stderr[-800:]); continue
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "16", "-preset", "veryfast", "-r", "30", "-an", out], check=True)
    os.remove(tmp); open(sf, "w").write(stamp); print(j["file"], "ok", flush=True)
