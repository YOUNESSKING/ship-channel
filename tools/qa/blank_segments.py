"""Blank-film gate (Maine critic r1, 2026-12-07): fail any film/photo segment whose picture is plain white, plain black or flat.
A shot fails when more than 30 % of its frames (2 fps, 64x36 grey) have mean < 25, mean > 235 or std < 6.
usage: python3 tools/qa/blank_segments.py videos/<ship>/full      (reads build/segs.json, checks segments/<file>)
exit 1 on any failure."""
import json, os, subprocess, sys
import numpy as np

full = sys.argv[1]
segs = json.load(open(os.path.join(full, "build", "segs.json")))
bad = []
for j in segs:
    f = os.path.join(full, "segments", j["file"])
    if not os.path.exists(f): bad.append((j["file"], "missing")); continue
    raw = subprocess.run(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", f, "-vf", "fps=2,scale=64:36,format=gray", "-f", "rawvideo", "-"],
                         capture_output=True).stdout
    a = np.frombuffer(raw, np.uint8).reshape(-1, 64 * 36).astype(float)
    if not len(a): bad.append((j["file"], "no frames")); continue
    m, sd = a.mean(1), a.std(1)
    frac = float(((m < 25) | (m > 235) | (sd < 6)).mean())
    if frac > 0.3: bad.append((j["file"], f"{frac:.0%} blank frames, mean luma {m.mean():.0f} ({j.get('src', '')} @ {j.get('ss', '')})"))
for b in bad: print("FAIL", *b)
print(f"blank-film gate: {len(bad)} fail of {len(segs)}")
sys.exit(1 if bad else 0)
