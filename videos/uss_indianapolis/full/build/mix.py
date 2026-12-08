"""USS Enterprise full mix (copied from the SBR test90 r25 mix_test.py). 3-minute test mix (same locked chain as full/build/mix_full.py): frame-exact join of the 2 chapter renders, the music bed
(Zabriskie "Stories About the World That Once Was", the v2 hook music, at the v2 TARGET -20.5 LUFS before the locked mix level),
build/sfx_test.py stems, tools/sound/mix_clip.py v2, measure_mix.py, check_sound_lock.py. Out: test3/uss_samuel_b_roberts_test90.mp4"""
import json, os, re, subprocess, sys, numpy as np, soundfile as sf, pyloudnorm as pyln
HERE = os.path.dirname(os.path.abspath(__file__)); T3 = os.path.dirname(HERE); ROOT = os.path.abspath(os.path.join(T3, "../../.."))
SND = os.path.join(ROOT, "tools/sound"); WK = os.path.join(T3, "audio/mix"); A = os.path.join(T3, "audio"); OUT = os.environ.get("OUT") or os.path.join(T3, "uss_indianapolis_full_v1.mp4")
FPS = 30; KEYS = os.environ["KEYS"].split() if os.environ.get("KEYS") else sorted(f[:-5] for f in os.listdir(os.path.join(T3, "chapter")) if re.fullmatch(r"c\d\d\.json", f))
CH = {k: json.load(open(os.path.join(T3, "chapter", f"{k}.json"))) for k in KEYS}
TOTAL = CH[KEYS[-1]]["audio_offset"] + CH[KEYS[-1]]["duration"]
frames = lambda p: int(subprocess.check_output(["ffprobe", "-v", "error", "-count_packets", "-select_streams", "v:0", "-show_entries",
                                               "stream=nb_read_packets", "-of", "csv=p=0", p]).decode().strip())
py = lambda *a: subprocess.run([sys.executable, *a], check=True)

def join():
    out = os.path.join(T3, "chapter", "joined_silent_" + "_".join(KEYS) + ".mp4"); lst = []
    rs = [os.path.join(T3, "chapter", f"render_{k}.mp4") for k in KEYS]
    if os.path.exists(out) and all(os.path.getmtime(out) > os.path.getmtime(r) for r in rs) and frames(out) == round(TOTAL * FPS):
        print("joined (cached)", out); return out
    for k in KEYS:
        r = os.path.join(T3, "chapter", f"render_{k}.mp4"); a = CH[k]["audio_offset"]; b = a + CH[k]["duration"]
        need = round(b * FPS) - round(a * FPS); have = frames(r)
        if have == need: lst.append(r); continue
        fx = os.path.join(T3, "chapter", f"fix_{k}.mp4")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", r, "-vf", f"tpad=stop_mode=clone:stop={max(0, need - have)},trim=end_frame={need},setpts=PTS-STARTPTS",
                        "-an", "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", "-r", str(FPS), fx], check=True)
        lst.append(fx); print(k, "frames", have, "->", need)
    L = os.path.join(T3, "chapter", "join_list.txt"); open(L, "w").write("".join(f"file '{p}'\n" for p in lst))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", L, "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16",
                    "-pix_fmt", "yuv420p", "-r", str(FPS), "-movflags", "+faststart", out], check=True)
    print("joined", frames(out), "frames, want", round(TOTAL * FPS)); return out

def music():
    SR = 48000; m = pyln.Meter(SR)
    # one bed under the whole film (STYLE_LOCK_V6): Neptune Flux tracks in the order of build/music_plan.json, 3 s crossfades
    plan = json.load(open(os.path.join(HERE, "music_plan.json")))
    parts = []
    for tr in plan["tracks"]:
        Z = os.path.join(ROOT, "assets/music/candidates/zabriskie", tr["file"])
        raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(tr.get("ss", 0)), "-i", Z, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
        y = np.frombuffer(raw, np.float32).reshape(-1, 2).copy(); y *= 10 ** ((-20.5 - m.integrated_loudness(y)) / 20); parts.append(y)
    XF = int(3.0 * SR); x = parts[0]
    for y in parts[1:]:
        r = np.linspace(1, 0, XF, dtype=np.float32)[:, None]; x = np.concatenate([x[:-XF], x[-XF:] * r + y[:XF] * (1 - r), y[XF:]])
    while len(x) < TOTAL * SR + SR: x = np.concatenate([x, parts[-1]])
    n = int(round(TOTAL * SR)); bed = np.zeros((n, 2), np.float32); bed[:min(n, len(x))] = x[:n]
    t = np.arange(n) / SR
    # SBR music_bed N1: end screen (after the last word) +14 dB over 1.5 s so the ending does not sound dead (earshot: final moment within 5.6 LU of the body); final fade 1.5 s
    vend = json.load(open(os.path.join(HERE, "words.json")))[-1]["end"] + 0.9
    bed *= (10 ** (14.0 * np.clip((t - vend) / 1.5, 0, 1) / 20))[:, None].astype(np.float32)
    bed *= np.clip((TOTAL - t) / 1.5, 0, 1)[:, None].astype(np.float32)
    # owner 2026-12-03 (option 2): planned music silences on the two biggest lines; out 0.4 s before the beat, back after HOLD s over 1.2 s
    pl = json.load(open(os.path.join(HERE, "sfx_placed.json")))["cues"]
    for key in json.load(open(os.path.join(HERE, "music_plan.json")))["silences"]:
        key, _, hold = key.partition("|"); HOLD = float(hold) if hold else 2.6   # Indianapolis: 'phrase|seconds' = per-silence hold
        if key.startswith("@"):   # Iowa: a silence keyed to a spoken phrase (no sound cue there, e.g. over the 1989 photo)
            ws = json.load(open(os.path.join(HERE, "words.json"))); toks = key[1:].lower().split()
            ev = next((ws[i]["start"] for i in range(len(ws) - len(toks)) if [w["w"].lower().strip(",.:;") for w in ws[i:i + len(toks)]] == toks), None)
        else: ev = next((c["event"] for c in pl if c["note"].startswith(key) or key in c["note"]), None)
        if ev is None: continue
        env = np.ones(n, np.float32)
        a, b = ev - 0.4, ev
        env = np.minimum(env, np.clip((a + 0.4 - t) / 0.4, 0, 1) + np.clip((t - (ev + HOLD)) / 1.2, 0, 1))
        bed *= np.clip(env, 0, 1)[:, None]
    sf.write(os.path.join(A, "music_bed.wav"), bed, SR, subtype="FLOAT")

if __name__ == "__main__":
    os.makedirs(WK, exist_ok=True)
    video = join(); py(os.path.join(HERE, "sfx.py")); music()
    py(os.path.join(SND, "mix_clip.py"), "--video", video, "--voice", f"{A}/voice_archive.wav", "--chunks", f"{HERE}/chunks.json",
       "--sfx", f"{A}/sfx.wav", "--beds", f"{A}/beds.wav", "--punch", f"{A}/punch.wav", "--music", f"{A}/music_bed.wav", "--out", OUT, "--work", WK,
       "--music-trim", "-0.5", "--music-ratio", "3")   # owner 2026-12-03: one music bed heard under the whole film, ducked gently
    py(os.path.join(SND, "measure_mix.py"), "--out", OUT, "--work", WK, "--words", f"{HERE}/words.json", "--cues", f"{HERE}/sfx_placed.json", "--ref", "")
    # the lock's LRA >= 5 LU floor is for short hook tests; this 3-min body sample is judged on the full-master range (1.7-8 LU)
    r = subprocess.run([sys.executable, os.path.join(SND, "check_sound_lock.py"), "--render", f"{WK}/master.json", "--cues", f"{HERE}/sfx_placed.json",
                        "--measure", f"{WK}/measure.json", "--words", f"{HERE}/words.json"], capture_output=True, text=True)
    print(r.stdout[-1500:]); print("check_sound_lock exit", r.returncode)
    print("DONE", OUT)
