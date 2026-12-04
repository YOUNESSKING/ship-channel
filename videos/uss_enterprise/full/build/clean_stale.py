"""Remove outputs whose job changed (segments .job, Lemo .stamp, pre-rendered maps whose spec differs), so render_all.sh never
picks up a stale clip that only shares a file name. Run after make_chapters.py and the --no-media spec export."""
import json, os, glob, hashlib, filecmp
H = os.path.dirname(os.path.abspath(__file__)); FULL = os.path.dirname(H); SEG = os.path.join(FULL, "segments"); LEMO = os.path.join(os.path.dirname(FULL), "lemo")
rm = []
for j in json.load(open(os.path.join(H, "segs.json"))):
    o = os.path.join(SEG, j["file"]); st = o + ".job"
    if os.path.exists(o) and (not os.path.exists(st) or open(st).read() != json.dumps(j, sort_keys=True)): rm += [o, st]
for j in json.load(open(os.path.join(H, "lemo_jobs.json"))):
    d = os.path.join(LEMO, j["scene"]); o = os.path.join(SEG, j["file"]); sf = o + ".stamp"
    if not os.path.exists(o): continue
    s = hashlib.md5((open(os.path.join(d, "index.html")).read() + open(os.path.join(LEMO, "common", "cvn65.js")).read() + json.dumps(j, sort_keys=True)).encode()).hexdigest()
    if not os.path.exists(sf) or open(sf).read() != s: rm += [o, sf]
PR = os.path.join(LEMO, "prerender", "three_specs")
for f in glob.glob(os.path.join(FULL, "chapter", "work", "c0*", "three_specs", "*.json")):
    i = f.split("/")[-3] + "_" + os.path.basename(f)[:-5]; o = os.path.join(SEG, "p_" + i + ".mp4"); old = os.path.join(PR, i + ".json")
    if os.path.exists(o) and (not os.path.exists(old) or not filecmp.cmp(f, old, shallow=False)): rm.append(o)
for f in rm:
    if os.path.exists(f): os.remove(f)
print(len([f for f in rm if f.endswith(".mp4")]), "stale outputs removed:", " ".join(os.path.basename(f) for f in rm if f.endswith(".mp4")))
