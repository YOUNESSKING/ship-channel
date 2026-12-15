"""Fleet's End automatic quality check (QUALITY_SYSTEM.md section 3). Run before any critic or owner review.

usage: python3 tools/qa/check_video.py <video_dir> [--listen]
<video_dir> holds chapter/c*.json, build/segs.json (cut segments), build/sfx_placed.json (sfx_test output) and optionally the
final mp4; Lemo scene pages are read from <video_dir>/../lemo/*/index.html. Exit 1 on any FAIL; WARN lines do not fail.
"""
import glob, json, os, re, subprocess, sys
from collections import Counter

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
MAX_SHOT, MIN_SHOT, SHORT_WARN, STILL_HOLD, REUSE_GAP, MAX_USES, CUT_FX_SHARE = 6.0, 1.0, 1.5, 4.0, 180.0, 3, 0.60
# owner 2026-12-06: screen-time mix of the approved USS Enterprise master (film 30, animation 30, text-over 20, photo 14, map 7 %)
MIX = {'animation': (0.22, 0.35), 'film': (0.20, None), 'photo': (None, 0.25), 'map': (0.05, 0.18), 'text': (None, 0.25)}
ANIM_TPL = ('anim', 'hull_break', 'depth_bars', 'map_tracks', 'timeline_bar', 'scale_ruler', 'horizon_ships', 'charge', 'abyss')
def kind_of(s, f, j):
    tpl = s['template']
    if f.startswith('l_') or tpl.startswith(ANIM_TPL): return 'animation'
    if f.startswith('p_') or tpl == 'three_scene' or 'map' in tpl: return 'map'
    if tpl in ('kinetic', 'text_card', 'title_card', 'lower_third', 'doc_quote'): return 'text'
    return (j or {}).get('kind') or 'other'

FAILS, WARNS = [], []
fail = lambda m: FAILS.append(m); warn = lambda m: WARNS.append(m)


def shots_of(ch):
    sh = ch["shots"]; st = [float(s["start"][1:]) if isinstance(s["start"], str) else float(s["start"]) for s in sh]
    return [(s, a, b) for s, a, b in zip(sh, st, st[1:] + [float(ch["duration"])])]


def dhash(path, t):
    """64-bit difference hash of one frame (what the picture SHOWS, so two scans or crops of one photo match)."""
    import numpy as np
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.2f}", "-i", path, "-frames:v", "1", "-vf", "scale=9:8,format=gray",
                        "-f", "rawvideo", "-"], capture_output=True)
    if len(r.stdout) < 72: return None
    a = np.frombuffer(r.stdout[:72], np.uint8).reshape(8, 9).astype(int)
    return int("".join("1" if b else "0" for b in (a[:, 1:] > a[:, :-1]).flatten()), 2)


def same_picture_check(uses):
    """owner rule (CLAUDE.md): a picture is reused at most twice, 3+ min apart. uses = [(t, sid, file_path)] for film/photo shots.
    Groups shots whose middle frames look alike (dHash distance <= 10 of 64), whatever their file names (the Indianapolis
    v3 showed one 1945 photo 4 times from 3 different scans). Skipped when the clip files are not on this machine."""
    hs = []
    for t, sid, fp in uses:
        if not os.path.exists(fp): continue
        try: d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", fp], capture_output=True, text=True).stdout)
        except ValueError: continue
        h = dhash(fp, d / 2)
        if h is not None: hs.append((t, sid, os.path.basename(fp), h))
    if not hs: return 0
    groups, seen = [], set()
    for i, a in enumerate(hs):
        if i in seen: continue
        g = [a]; seen.add(i)
        for j in range(i + 1, len(hs)):
            if j not in seen and bin(a[3] ^ hs[j][3]).count("1") <= 10: g.append(hs[j]); seen.add(j)
        if len(g) > 1: groups.append(sorted(g))
    for g in groups:
        files = {x[2] for x in g}
        tag = " / ".join(f"{x[1]} {x[0]:.0f}s" for x in g)
        if len(g) > 2: fail(f"same picture used {len(g)} times ({tag}; files {', '.join(sorted(files))}): max 2, 3+ min apart")
        else:
            gap = g[1][0] - g[0][0]
            if gap < REUSE_GAP: fail(f"same picture twice {gap:.0f} s apart ({tag}; files {', '.join(sorted(files))}): needs 3+ min")
    return len(hs)


def main():
    vd = os.path.abspath(sys.argv[1]); listen = "--listen" in sys.argv
    chs = [json.load(open(p)) for p in sorted(glob.glob(os.path.join(vd, "chapter", "c*.json"))) if re.search(r"/c\d+\.json$", p)]
    segs = {j["file"]: j for j in json.load(open(os.path.join(vd, "build", "segs.json")))} if os.path.exists(os.path.join(vd, "build", "segs.json")) else {}
    last_use = {}; mix = {}; tot = 0.0; looks = set(); pic_uses = []
    for ch in chs:
        ch_anim = ch_n = 0
        off = float(ch.get("audio_offset", 0.0))
        for s, a, b in shots_of(ch):
            sid, d = f"{ch.get('key', '?')}:{s['id']}", b - a
            f = (s.get("clip") or {}).get("file") or (s.get("bg_clip") or {}).get("file") or ""
            if d > MAX_SHOT + 0.01 and s["template"] != "anim_gauge": fail(f"{sid} {d:.2f} s > {MAX_SHOT} s cap")
            if d < MIN_SHOT: fail(f"{sid} {d:.2f} s < {MIN_SHOT} s (too short to read)")
            elif d < SHORT_WARN: warn(f"{sid} {d:.2f} s: quick cut, fine for action film, too short for text")
            if s["template"] == "three_scene": fail(f"{sid} live WebGL three_scene: pre-render it (lemo/prerender/render_all.sh)")
            j = segs.get(f)
            k = kind_of(s, f, j); mix[k] = mix.get(k, 0) + d; tot += d; ch_n += 1; ch_anim += k == "animation"
            if f.startswith("l_"): looks.add(re.sub(r"[_\d]+$", "", f[2:-4]))
            if j and j.get("kind") == "photo" and (j.get("move") in (None, "still")) and d > STILL_HOLD and "copeland" not in f and "doc" not in f:
                warn(f"{sid} still photo held {d:.1f} s ({f})")
            if j and j.get("kind") in ("film", "photo") and not j.get("label"):
                fail(f"{sid} {f}: no burned-in label (stand-in film must say ILLUSTRATIVE)")
            if f and not f.startswith(("l_", "p_")) and k in ("film", "photo", "text"):
                pic_uses.append((off + (a + b) / 2, sid, os.path.normpath(os.path.join(vd, "chapter", ch.get("clips_dir", "../segments"), f))))
            if f and not f.startswith(("l_", "p_")):
                t = off + a
                if f in last_use and t - last_use[f] < REUSE_GAP: fail(f"{sid} {f} reused {t - last_use[f]:.0f} s after its last use (< {REUSE_GAP:.0f} s)")
                last_use[f] = t
        if ch_n >= 8 and ch_anim / ch_n < 0.18: fail(f"{ch.get('key', '?')}: {ch_anim}/{ch_n} shots animated (rule: about 1 in 4 in every chapter)")
    for k, (lo, hi) in MIX.items():
        sh = mix.get(k, 0) / max(tot, 1e-9)
        if (lo is not None and sh < lo) or (hi is not None and sh > hi): fail(f"screen mix: {k} {sh:.0%} (target {lo or 0:.0%}-{hi or 1:.0%}, approved Enterprise mix)")
    print("screen mix: " + ", ".join(f"{k} {v / max(tot, 1e-9):.0%}" for k, v in sorted(mix.items(), key=lambda x: -x[1])))
    if tot > 300 and len(looks) < 4: fail(f"only {len(looks)} different animation scenes (rule: at least 4 looks per video)")
    # Lemo scene pages: Oswald (+ document serif) only, no gold / yellow
    used = set()   # only the scene pages this video's build scripts name ("lemo/<page>")
    for py in glob.glob(os.path.join(vd, "build", "*.py")): used |= set(re.findall(r"lemo/([\w-]+)", open(py).read()))
    for page in glob.glob(os.path.join(vd, "..", "lemo", "*", "index.html")):
        if os.path.basename(os.path.dirname(page)) not in used: continue
        h = open(page).read(); name = os.path.relpath(page, ROOT)
        for src in re.findall(r'src:url\("fonts/([^"]+)"\)', h):
            if not re.search(r"oswald|Serif|serif", src): fail(f"{name}: font {src} (Oswald only, + document serif)")
        for col in re.findall(r"#(?:c9a45c|d4af37|ffd700|e6c35c|f2c94c|ffcc00)", h, re.I): fail(f"{name}: gold/yellow {col}")
    n_h = same_picture_check(pic_uses)
    print(f"same-picture check: {n_h} film/photo shots compared" if n_h else "same-picture check: skipped (clip files not on this machine)")
    # sound
    sp = os.path.join(vd, "build", "sfx_placed.json")
    if os.path.exists(sp):
        P = json.load(open(sp))
        for f, n in Counter(os.path.basename(c["file"]) for c in P["cues"]).items():
            if n > MAX_USES: fail(f"sound {f} used {n} times (max {MAX_USES})")
        for bd in P.get("beds", []):
            if bd["role"] in ("drone", "waves"): fail(f"{bd['role']} bed at {bd['start']:.1f}-{bd['end']:.1f} s (owner: no drone, no waves)")
        cuts = [s[1] for s in P["shots"][1:]]; ev = [c["event"] for c in P["cues"]]
        share = sum(any(a - 0.1 <= t <= a + 0.35 for t in ev) for a in cuts) / max(1, len(cuts))
        if share > CUT_FX_SHARE: fail(f"effects on {share:.0%} of cuts (long form: no sound on every cut, max {CUT_FX_SHARE:.0%})")
        offs = [abs(c["offset_frames"]) for c in P["cues"]]
        if offs and max(offs) > 3: fail(f"a sound is {max(offs):.1f} frames off its event (max 3)")
    r = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "sound", "check_sound_lock.py")], capture_output=True, text=True)
    if r.returncode: fail("static sound lock: " + (r.stdout + r.stderr).strip().splitlines()[-1])
    if listen:
        mp4 = sorted(glob.glob(os.path.join(vd, "*.mp4")), key=os.path.getmtime)[-1:]
        if mp4:
            out = subprocess.run(["earshot", "critique", mp4[0]], capture_output=True, text=True).stdout
            for ln in out.splitlines():
                if re.search(r"\[(critical|major)\]", ln) and not re.search(r"music is heard|silent|no sound at all", ln): fail("earshot: " + ln.strip()[:160])
                if "integrated loudness" in ln and "ok" not in ln: fail("earshot: " + ln.strip())
    print(f"QA {os.path.relpath(vd, ROOT)}: {len(FAILS)} fail, {len(WARNS)} warn")
    for m in FAILS: print("  FAIL", m)
    for m in WARNS: print("  warn", m)
    sys.exit(1 if FAILS else 0)


if __name__ == "__main__":
    main()
