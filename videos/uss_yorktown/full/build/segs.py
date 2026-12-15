"""USS Iowa (BB-61): cut film / photo segments into ../segments with the archive_shots engine (copied from the SBR test90
chain, test90/build/segs.py). Jobs come from build/segs.json (written by make_chapters.py):
{"file","kind":"film"|"photo","src","ss","dur","label","move","focus","crop","grade"}. Colour video (DVIDS) keeps its colour
(grade none); B&W archive film and photos get the ship grade (neutral B&W). Labels are burned in. Existing outputs are skipped.
Parallel: python3 segs.py [N_WORKERS]"""
import json, os, sys
from concurrent.futures import ProcessPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__)); FULL = os.path.dirname(HERE); V = os.path.dirname(FULL); ROOT = os.path.abspath(os.path.join(V, "../.."))
sys.path.insert(0, os.path.join(ROOT, "tools/maps")); os.environ.setdefault("ARCHIVE_GRADE", "ship")
import archive_shots as A
FT = os.path.join(V, "footage", "src"); OUT = os.path.join(FULL, "segments"); os.makedirs(OUT, exist_ok=True)
ENC = ["-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "16", "-preset", "veryfast", "-r", "30"]
FOC = json.load(open(os.path.join(HERE, "focus.json"))) if os.path.exists(os.path.join(HERE, "focus.json")) else {}

def one(j):
    out = os.path.join(OUT, j["file"]); st = out + ".job"; key = json.dumps(j, sort_keys=True)
    if os.path.exists(out) and (not os.path.exists(st) or open(st).read() == key): 
        if not os.path.exists(st): open(st, "w").write(key)   # first run with stamps: adopt the existing cut
        return None
    if os.path.exists(out[:-4] + ".part.mp4"): return None
    tmp = out[:-4] + ".part.mp4"
    if j["kind"] == "film":
        src = j["src"] if os.path.isabs(j["src"]) else os.path.join(FT, "film", j["src"])
        sh = {"film": src, "ss": j["ss"], "grade": j.get("grade", "ship")}
        if j.get("crop"): sh["crop"] = j["crop"]
        if j.get("label"): sh["label"] = j["label"]
        if j.get("fit"): sh["fit"] = j["fit"]
        A.film_shot(sh, j["dur"], tmp, 1920, 1080, ENC)
    else:
        src = j["src"] if os.path.isabs(j["src"]) else os.path.join(FT, "photos", j["src"])
        sh = {"photo": src, "move": j.get("move", "in"), "focus": j.get("focus") or FOC.get(os.path.basename(j["src"]).rsplit(".", 1)[0], [0.5, 0.5]),
              "grade": j.get("grade", "ship"), "depth": bool(j.get("depth", False))}
        if j.get("label"): sh["label"] = j["label"]
        if j.get("label_top"): sh["label_top"] = True
        A.photo_shot(sh, j["dur"], tmp, 1920, 1080, ENC)
    os.replace(tmp, out); open(st, "w").write(key); return j["file"]

if __name__ == "__main__":
    jobs = json.load(open(os.path.join(HERE, "segs.json")))
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    if "rev" in sys.argv: jobs = jobs[::-1]   # a second pass from the other end (outputs go through .part files, so two passes never clash on a finished file)
    with ProcessPoolExecutor(n) as ex:
        for f in ex.map(one, jobs):
            if f: print(f, "ok", flush=True)
