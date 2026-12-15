"""Verify critic (v2): pre-rendered maps can hold a single bad WebGL frame (a black/grey diagonal band, one frame).
Scan every segments/p_*.mp4; a frame that differs strongly from BOTH neighbours while the neighbours match each other is
replaced by the previous frame (re-encoded crf 16). Usage: python3 fix_map_glitch.py [--dry]"""
import glob, os, subprocess, sys, numpy as np
SEG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "segments")
def frames(f, w, h, gray=False):
    fmt = "gray" if gray else "rgb24"
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-vf", f"scale={w}:{h},format={fmt}" if gray else f"format={fmt}", "-f", "rawvideo", "-"], capture_output=True).stdout
    return np.frombuffer(r, np.uint8).reshape((-1, h, w) if gray else (-1, h, w, 3))
for f in sorted(glob.glob(os.path.join(SEG, "p_*.mp4"))):
    a = frames(f, 160, 90, True).astype(float)
    if len(a) < 3: continue
    bad = []
    for k in range(1, len(a) - 1):
        dp = np.abs(a[k] - a[k - 1]).mean(); dn = np.abs(a[k] - a[k + 1]).mean(); dnb = np.abs(a[k + 1] - a[k - 1]).mean()
        if min(dp, dn) > 4 and dnb < min(dp, dn) / 4: bad.append(k)
    if not bad: continue
    print(os.path.basename(f), "bad frames", bad)
    if "--dry" in sys.argv: continue
    pr = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=width,height", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.split(",")
    W, H = int(pr[0]), int(pr[1]); v = frames(f, W, H).copy()
    for k in bad: v[k] = v[k - 1]
    tmp = f + ".tmp.mp4"
    p = subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "30", "-i", "-", "-c:v", "libx264",
                        "-pix_fmt", "yuv420p", "-crf", "16", "-preset", "veryfast", tmp], input=v.tobytes())
    if p.returncode == 0: os.replace(tmp, f); print("  fixed")
