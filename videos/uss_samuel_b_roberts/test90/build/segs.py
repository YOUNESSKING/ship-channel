"""90 s test: cut NEW segments into test90/segments with the archive_shots engine (no grade on NOAA colour, ship grade on NARA B&W).
Jobs in build/segs.json: {"file","kind":"film"|"photo","src","ss","dur","label","move","focus"}. Photos: move "still" (portraits,
documents), "in_s" (slow push straight at the checked subject point, build/focus_fix.json). Labels are burned in (fade in, out at 2.8 s),
so the chapter shots carry no extra tag. Existing outputs are skipped."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); T = os.path.dirname(HERE); ROOT = os.path.abspath(os.path.join(T, "../../.."))
sys.path.insert(0, os.path.join(ROOT, "tools/maps")); os.environ.setdefault("ARCHIVE_GRADE", "ship")
import archive_shots as A
FT = os.path.join(ROOT, "videos/uss_samuel_b_roberts/footage/src"); OUT = os.path.join(T, "segments"); os.makedirs(OUT, exist_ok=True)
ENC = ["-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "16", "-preset", "veryfast", "-r", "30"]
FOC = json.load(open(os.path.join(HERE, "focus_fix.json")))
for j in json.load(open(os.path.join(HERE, "segs.json"))):
    out = os.path.join(OUT, j["file"])
    if os.path.exists(out): continue
    if j["kind"] == "film":
        src = j["src"] if os.path.isabs(j["src"]) else os.path.join(FT, "film", j["src"])
        sh = {"film": src, "ss": j["ss"], "grade": j.get("grade", "none" if "noaa" in j["src"] else "ship")}
        if j.get("crop"): sh["crop"] = j["crop"]
        elif os.path.basename(src).startswith("nara_77"): sh["crop"] = "700:380:10:22"   # the old NARA Betacam copies (77xxx) carry timecode
        if j.get("label"): sh["label"] = j["label"]
        A.film_shot(sh, j["dur"], out, 1920, 1080, ENC)
    else:
        sh = {"photo": os.path.join(FT, "photos", j["src"]), "move": j.get("move", "still"), "focus": j.get("focus") or FOC.get(j["src"].rsplit(".", 1)[0], [0.5, 0.5]), "grade": "ship"}
        if j.get("label"): sh["label"] = j["label"]
        A.photo_shot(sh, j["dur"], out, 1920, 1080, ENC)
    print(j["file"], "ok", flush=True)
