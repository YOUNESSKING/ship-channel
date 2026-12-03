"""TEST 3-MIN copy of full/build/sfx_full.py (2 chapters, segments looked up by file). USS Samuel B. Roberts sound cues (copied from Mallows Bay) for the whole video, one timeline (tools/sound/sfx_mix_lib.py v2: locked roles + levels, real Epidemic
recordings; every cue silent by the next picture cut after its event; beds start/stop with their shots).
Cues come from build/sfx_cNN.json (make_shotlists.py); every "@word" time is resolved with the chapter builder's own resolver
(templates/build_chapter.py Ctx.t), so a sound lands where the text animation lands.
Rules carried over from the Oriskany v8 fixes (SFX_FIX_v4-v6): whooshes only on a few big map moves; no horn (no liner here);
locked min gaps per role (a later cue that breaks one is dropped and logged).
Beds: projector loop under consecutive archive-film shots; waves (river) under today's aerials / NOAA photos of the bay;
drone under the price / cost gauges. Writes audio/sfx.wav, punch.wav, beds.wav, build/sfx_placed.json, build/SFX_PLACED.md."""
import json, os, sys, re
HERE = os.path.dirname(os.path.abspath(__file__)); FULL = os.path.dirname(HERE); ROOT = os.path.abspath(os.path.join(FULL, "../../.."))
sys.path.insert(0, os.path.join(ROOT, "tools/sound")); sys.path.insert(0, os.path.join(ROOT, "templates"))
import sfx_mix_lib as L
import build_chapter as bc
FPS = 30
SEGF = {s["file"]: s for s in json.load(open(os.path.join(FULL, "..", "full", "build", "segments.json")))}
SEGF.update({j["file"]: dict(kind=j["kind"], reel=j["src"]) for j in json.load(open(os.path.join(HERE, "segs.json")))})   # test3: segments by file
KEYS = ["c01"]
CHJ = {k: json.load(open(os.path.join(FULL, "chapter", f"{k}.json"))) for k in KEYS}
TOTAL = round(CHJ["c01"]["audio_offset"] + CHJ["c01"]["duration"], 3)

SHOTS, LOCAL = [], {}
for k in KEYS:
    B = bc.Builder(os.path.join(FULL, "chapter", f"{k}.json"), media=False); ch = B.chapter; sh = ch["shots"]
    starts = []
    for s in sh:
        st = s.get("start", 0.0)
        starts.append(float(st) if isinstance(st, (int, float)) else bc.Ctx(B, s, starts[-1] if starts else 0.0, 0.0).t(st))
    ends = starts[1:] + [float(ch["duration"])]
    off = float(ch["audio_offset"])
    for s, a, b in zip(sh, starts, ends):
        SHOTS.append((f"{k}:{s['id']}", round(off + a, 3), round(off + b, 3)))
        LOCAL[(k, s["id"])] = (B, s, a, b)
ST = {s[0]: (s[1], s[2]) for s in SHOTS}

CUES, BEDS, LOG = [], [], []
WHOOSH_MAX = 6
for k in KEYS:
    d = json.load(open(os.path.join(HERE, f"sfx_{k}.json")))
    for c in d["cues"]:
        B, s, a, b = LOCAL[(k, c["shot"])]
        ev = bc.Ctx(B, s, a, b).t(c["at"]) + float(c.get("offset_after", 0.0))
        q = dict(shot=f"{k}:{c['shot']}", at=round(round((ev - a) * FPS) / FPS, 4), role=c["role"], note=c["note"])
        for f in ("file", "src", "len", "tail", "lead"):
            if f in c: q[f] = c[f]
        if "end_shot" in c: q["end_shot"] = f"{k}:{c['end_shot']}"
        CUES.append(q)
# SBR v2 (owner 2026-11-20: "sound effects too loud"; build/../CRITIQUE_SOUND_v1.md): per-cue trims, cuts only (the locked role
# levels stay as they are): hit -3, boom -2, impact -3, explosion -4.5 dB + 6 kHz lowpass (softer transient, less limiter clamp);
# a pop within 0.35 s of a hit / impact / boom / explosion is dropped (it stacked on the big beat).
TRIM = {"hit": -3.0, "boom": -2.0, "impact": -3.0, "explosion": -4.5}
for c in CUES:
    if c["role"] in TRIM: c["gain"] = TRIM[c["role"]]
    if c["role"] == "explosion": c["lowpass"] = 6000
_big = [ST[c["shot"]][0] + c["at"] for c in CUES if c["role"] in TRIM]
_n = len(CUES)
CUES = [c for c in CUES if not (c["role"] == "pop" and any(abs(ST[c["shot"]][0] + c["at"] - t) < 0.35 for t in _big))]
LOG.append(("all", "-", "pop", f"dropped {_n - len(CUES)} pop(s) stacked on a big beat (SBR v2)"))
# whooshes: only on the first map of a chapter (big moves), at most WHOOSH_MAX
out, nw = [], 0
for c in CUES:
    if c["role"] == "whoosh":
        k = c["shot"].split(":")[0]; first = CHJ[k]["shots"][0]["id"]
        if nw >= WHOOSH_MAX or not any(x["id"] == c["shot"].split(":")[1] for x in CHJ[k]["shots"][:3]):
            LOG.append((k, c["shot"], "whoosh", "dropped (whoosh only on the big chapter-opening map moves)")); continue
        nw += 1
    out.append(c)
CUES = out
CUES.sort(key=lambda c: ST[c["shot"]][0] + c["at"])
last, keep = {}, []
for c in CUES:
    t = ST[c["shot"]][0] + c["at"]; gap = L.KINDS[c["role"]][2]
    if t - last.get(c["role"], -99) < gap: LOG.append((c["shot"].split(":")[0], c["shot"], c["role"], f"dropped: {gap} s min gap ({c['note']})")); continue
    last[c["role"]] = t; keep.append(c)
CUES = keep
# SBR: a cue whose event falls on (or after) its own shot's cut has no length left: drop it (the lib cannot shape a 0-sample cue)
keep = []
for c in CUES:
    a_, b_ = ST[c["shot"]][0], ST[c["shot"]][1]
    if a_ + c["at"] >= b_ - 0.06 and not c.get("lead"): LOG.append((c["shot"].split(":")[0], c["shot"], c["role"], f"dropped: event on/after its shot cut ({c['note']})")); continue
    keep.append(c)
CUES = keep

TODAY = re.compile(r"^(p|b)_c0\d_s\d+\.mp4$")
UNDER = ("l_depth", "l_sonar")                    # r21: the deep-sea drawings get the underwater bed
def bed_of(k, s):
    """r21 (earshot r20: beds only under film, silent gaps between): a bed under EVERY shot. Film -> projector (NOAA -> underwater);
    deep-sea drawings -> underwater; maps, sea photos, the horizon -> waves; boards, cards, documents, gauges -> drone."""
    clip = ((s.get("clip") or {}).get("file") or "")
    seg = SEGF.get(clip); tpl = s.get("template")
    if tpl == "anim_gauge" or clip.startswith(UNDER): return "underwater"
    if seg and seg["kind"] == "film": return "underwater" if str(seg.get("reel", "")).startswith("noaa_") else "projector"
    if tpl == "three_scene" or clip.startswith("p_") or clip in ("l_horizon.mp4",): return "waves"
    if seg and seg["kind"] == "photo" and not any(w in clip for w in ("doc", "copeland")): return "waves"
    return "drone"
SRC = {"projector": 0.0, "waves": 0.0, "drone": 0.0, "underwater": 0.0}
for k in KEYS:
    run = None
    for s in CHJ[k]["shots"]:
        bd = bed_of(k, s); sid = f"{k}:{s['id']}"
        if run and run["role"] == bd: run["end_shot"] = sid; continue
        if run: BEDS.append(run)
        run = None
        if bd:
            SRC[bd] = (SRC[bd] + 37.0) % 100.0
            run = dict(role=bd, shot=sid, end_shot=sid, note={"projector": "projector loop under archive film", "waves": "water under today's bay pictures",
                                                               "drone": "low tension drone (gauges)", "underwater": "underwater bed (depth of the wreck)"}[bd], fade=0.15 if bd == "projector" else 0.4, src=SRC[bd])
    if run: BEDS.append(run)

# ---- r21 sound (earshot r20: 44 % of cuts had a sound onset, near-mono, thin sub, harsh 4-8 kHz). Inside the locked roles and levels:
# 1) a transition on every silent cut: a whoosh ON the cut into a graphic (the lib's whoosh-on-the-cut exception, -6 dB trim),
#    a page turn (tick role) into a document / card, a film tick into film; 2) a balance pan on every cue (cut sounds alternate
#    sides, reveals follow their text); 3) a sub layer (boom role, real underwater thunder lowpassed at 140 Hz) under the big
#    reveals; 4) a 6 kHz cut (-3 dB) on the SFX stems after rendering.
OV = os.path.join(ROOT, "assets", "sfx", "openverse")
PAGE = os.path.join(OV, "page_turn.wav"); SUB = os.path.join(OV, "sub_thunder.wav")
CUTW = 0.35                                          # a cut already has a sound if a cue event lands within -0.1 .. +CUTW s of it
ev_t = [ST[c["shot"]][0] + c["at"] for c in CUES]
side = 1; nwh = 0; WH = [("whoosh_a__689b1489.wav", 0.47), ("whoosh_b__8d9712d2.wav", 0.30)]
for n, (sid, a, b) in enumerate(SHOTS[1:], 1):
    if any(a - 0.1 <= t <= a + CUTW for t in ev_t): continue
    k, x = sid.split(":"); s = next(q for q in CHJ[k]["shots"] if q["id"] == x)
    clip = ((s.get("clip") or {}).get("file") or ""); seg = SEGF.get(clip); tpl = s.get("template")
    side = -side; prev, pa, pb_ = SHOTS[n - 1]
    if clip.startswith(("l_", "p_")) or tpl in ("three_scene",):
        wf, ws = WH[nwh % 2]; nwh += 1     # start 0.3 s before the whoosh's peak, so its body crosses the cut
        CUES.append(dict(shot=prev, at=round(a - 0.08 - pa, 4), role="whoosh", file=wf, src=ws, len=0.8, gain=-6.0, pan=0.3 * side, note=f"r21 cut whoosh into {x}"))
    elif tpl == "doc_quote" or "doc" in clip:
        CUES.append(dict(shot=sid, at=0.15, role="tick", file=PAGE, src=0.095, len=1.2, pan=0.35 * side, note=f"r21 page turn into {x}"))
    else:
        CUES.append(dict(shot=sid, at=0.03, role="tick", gain=-2.0, pan=0.35 * side, note=f"r21 tick into {x}"))
for c in CUES:                                       # reveals and hits: pan toward their text (most big numbers sit right of centre)
    if c["role"] in ("hit", "pop") and "pan" not in c: c["pan"] = 0.15
    if c["role"] in ("boom", "explosion", "impact") and "pan" not in c: c["pan"] = -0.12
booms = [ST[c["shot"]][0] + c["at"] for c in CUES if c["role"] == "boom"]
for c in [c for c in CUES if c["role"] == "hit"]:
    t = ST[c["shot"]][0] + c["at"]
    if any(abs(t - u) < 0.55 for u in booms): continue
    CUES.append(dict(shot=c["shot"], at=c["at"], role="boom", file=SUB, src=0.0, len=1.6, lowpass=140, gain=-2.0, note="r21 sub under " + c["note"]))
    booms.append(t)
CUES.sort(key=lambda c: ST[c["shot"]][0] + c["at"])
last, keep = {}, []
for c in CUES:
    t = ST[c["shot"]][0] + c["at"]; gap = L.KINDS[c["role"]][2]
    if t - last.get(c["role"], -99) < gap: LOG.append(("c01", c["shot"], c["role"], f"r21 dropped: {gap} s min gap ({c['note']})")); continue
    last[c["role"]] = t; keep.append(c)
CUES = keep

def tame(path, f0=6000.0, g=-3.0, q=0.9):
    from scipy.signal import lfilter
    import soundfile as sf
    x, sr = sf.read(path, dtype="float32", always_2d=True); b, a = L._biquad("peak", f0, sr=sr, gain_db=g, q=q)
    sf.write(path, lfilter(b, a, x, axis=0).astype("float32"), sr, subtype="FLOAT")

if __name__ == "__main__":
    A = os.path.join(FULL, "audio"); os.makedirs(A, exist_ok=True)
    placed, pb = L.render(CUES, SHOTS, TOTAL, os.path.join(A, "sfx.wav"), BEDS, os.path.join(A, "beds.wav"), punch_out=os.path.join(A, "punch.wav"))
    for st_ in ("sfx.wav", "punch.wav", "beds.wav"): tame(os.path.join(A, st_))
    json.dump({"cues": placed, "beds": pb, "shots": SHOTS, "total": TOTAL}, open(os.path.join(HERE, "sfx_placed.json"), "w"), indent=1, ensure_ascii=False)
    bad = [p for p in placed if abs(p["offset_frames"]) > 3]
    R = ["# SFX placed (generated by build/sfx_full.py)", "",
         f"{len(placed)} cues over {TOTAL:.1f} s = {len(placed) / TOTAL * 60:.1f}/min; {len(pb)} bed segments. "
         f"Rendered sync: max |offset| {max(abs(p['offset_frames']) for p in placed):.1f} frames, {len(bad)} cue(s) over 3 frames.", ""]
    R += ["## Dropped", ""] + [f"- {a} {b} {c}: {d}" for a, b, c, d in LOG]
    R += ["", "## Beds", "", "| role | start | end | dB |", "|---|---|---|---|"] + [f"| {b['role']} | {b['start']:.2f} | {b['end']:.2f} | {b['level_db']} |" for b in pb]
    open(os.path.join(HERE, "SFX_PLACED.md"), "w").write("\n".join(R) + "\n")
    print(R[2]); print(len(LOG), "dropped")
    if bad: sys.exit("cues more than 3 frames off: " + ", ".join(f"{p['shot']} {p['role']} {p['offset_frames']}" for p in bad))
