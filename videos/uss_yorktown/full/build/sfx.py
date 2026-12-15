"""TEST 3-MIN copy of full/build/sfx_full.py (2 chapters, segments looked up by file). USS Samuel B. Roberts sound cues (copied from Mallows Bay) for the whole video, one timeline (tools/sound/sfx_mix_lib.py v2: locked roles + levels, real Epidemic
recordings; every cue silent by the next picture cut after its event; beds start/stop with their shots).
Cues come from build/sfx_cNN.json (make_shotlists.py); every "@word" time is resolved with the chapter builder's own resolver
(templates/build_chapter.py Ctx.t), so a sound lands where the text animation lands.
Rules carried over from the Oriskany v8 fixes (SFX_FIX_v4-v6): whooshes only on a few big map moves; no horn (no liner here);
locked min gaps per role (a later cue that breaks one is dropped and logged).
Beds: projector loop under consecutive archive-film shots; waves (river) under today's aerials / NOAA photos of the bay;
drone under the price / cost gauges. Writes audio/sfx.wav, punch.wav, beds.wav, build/sfx_placed.json, build/SFX_PLACED.md."""
import json, os, sys, re
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); FULL = os.path.dirname(HERE); ROOT = os.path.abspath(os.path.join(FULL, "../../.."))
sys.path.insert(0, os.path.join(ROOT, "tools/sound")); sys.path.insert(0, os.path.join(ROOT, "templates"))
import sfx_mix_lib as L
import build_chapter as bc
FPS = 30
SEGF = {j["file"]: dict(j, reel=j.get("src", "")) for j in json.load(open(os.path.join(HERE, "segs.json")))}   # Enterprise: segments by file
KEYS = os.environ["KEYS"].split() if os.environ.get("KEYS") else sorted(f[:-5] for f in os.listdir(os.path.join(FULL, "chapter")) if re.fullmatch(r"c\d\d\.json", f))
CHJ = {k: json.load(open(os.path.join(FULL, "chapter", f"{k}.json"))) for k in KEYS}
TOTAL = round(CHJ[KEYS[-1]]["audio_offset"] + CHJ[KEYS[-1]]["duration"], 3)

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
        for f in ("file", "src", "len", "tail", "lead", "gain", "pan", "lowpass", "fade", "ring", "punch"):
            if f in c: q[f] = c[f]
        if "end_shot" in c: q["end_shot"] = f"{k}:{c['end_shot']}"
        CUES.append(q)
# SBR v2 (owner 2026-11-20: "sound effects too loud"; build/../CRITIQUE_SOUND_v1.md): per-cue trims, cuts only (the locked role
# levels stay as they are): hit -3, boom -2, impact -3, explosion -4.5 dB + 6 kHz lowpass (softer transient, less limiter clamp);
# a pop within 0.35 s of a hit / impact / boom / explosion is dropped (it stacked on the big beat).
TRIM = {"hit": -3.0, "boom": -2.0, "impact": -3.0, "explosion": -4.5}
for c in CUES:
    if c["role"] in TRIM: c["gain"] = min(TRIM[c["role"]], c.get("gain", 0.0))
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
        if nw >= WHOOSH_MAX or (not c.get("file") and not any(x["id"] == c["shot"].split(":")[1] for x in CHJ[k]["shots"][:3])):   # r22: a designed whoosh (own recording: pass-by, air launch) is kept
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
UNDER = ("l_deep",)                    # r21: the deep-sea drawings get the underwater bed
def bed_of(k, s):
    """r21 (earshot r20: beds only under film, silent gaps between): a bed under EVERY shot. Film -> projector (NOAA -> underwater);
    deep-sea drawings -> underwater; maps, sea photos, the horizon -> waves; boards, cards, documents, gauges -> drone."""
    clip = ((s.get("clip") or {}).get("file") or "")
    seg = SEGF.get(clip); tpl = s.get("template")
    if tpl == "anim_gauge" or clip.startswith(UNDER): return "underwater"
    if seg and seg["kind"] == "film": return "projector" if seg.get("grade", "ship") != "none" else None   # Enterprise: projector under B&W archive film only (modern colour Navy video gets no bed)
    # owner 2026-12-03 ("remove the sound of the water, it is annoying"): no waves bed; maps, sea photos and the horizon get no bed
    if tpl == "three_scene" or clip.startswith("p_") or clip in ("l_horizon.mp4",): return None
    if seg and seg["kind"] == "photo" and not any(w in clip for w in ("doc", "copeland")): return None
    return None   # owner 2026-12-03: no drone bed ("I don't like it"); boards, cards and documents get no bed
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
# r22 (owner 2026-12-03: "you just added sounds ... one sound used every time, annoying"): no automatic sound on every cut and no
# automatic sub layer any more. Every cue is designed in build/sfx_c01.json for what its shot shows, from the Epidemic kit and the
# credited Openverse recordings ("file": "ov:<name>" -> assets/sfx/openverse/<name>.wav, see assets/sfx/OPENVERSE_SFX.md);
# no recording plays more than MAX_USES times. Cuts without a cue are carried by the bed change.
MAX_USES = 3
for c in CUES:
    if str(c.get("file", "")).startswith("ov:"): c["file"] = os.path.join(OV, c["file"][3:] + ".wav")
from collections import Counter
_u = Counter(os.path.basename(c.get("file") or L.KINDS[c["role"]][0][0]) for c in CUES)
_over = {f: n for f, n in _u.items() if n > MAX_USES}
if _over: sys.exit(f"recordings used more than {MAX_USES} times: {_over}")
for c in CUES:                                       # reveals and hits: pan toward their text (most big numbers sit right of centre)
    if c["role"] in ("hit", "pop") and "pan" not in c: c["pan"] = 0.15
    if c["role"] in ("boom", "explosion", "impact") and "pan" not in c: c["pan"] = -0.12
CUES.sort(key=lambda c: ST[c["shot"]][0] + c["at"])
last, keep = {}, []
for c in CUES:
    t = ST[c["shot"]][0] + c["at"]; gap = L.KINDS[c["role"]][2]
    if t - last.get(c["role"], -99) < gap: LOG.append(("c01", c["shot"], c["role"], f"r21 dropped: {gap} s min gap ({c['note']})")); continue
    last[c["role"]] = t; keep.append(c)
CUES = keep

def widen(path, side_db=6.0):
    """owner 2026-12-03 (critics: near-mono): the beds' side channel +6 dB, mid unchanged (their L/R difference only)"""
    import soundfile as sf
    x, sr = sf.read(path, dtype="float32", always_2d=True); m = (x[:, 0] + x[:, 1]) / 2; sd = (x[:, 0] - x[:, 1]) / 2 * 10 ** (side_db / 20)
    sf.write(path, np.stack([m + sd, m - sd], 1).astype("float32"), sr, subtype="FLOAT")

def tame(path, f0=6000.0, g=-3.0, q=0.9):
    from scipy.signal import lfilter
    import soundfile as sf
    x, sr = sf.read(path, dtype="float32", always_2d=True); b, a = L._biquad("peak", f0, sr=sr, gain_db=g, q=q)
    sf.write(path, lfilter(b, a, x, axis=0).astype("float32"), sr, subtype="FLOAT")

if __name__ == "__main__":
    A = os.path.join(FULL, "audio"); os.makedirs(A, exist_ok=True)
    placed, pb = L.render(CUES, SHOTS, TOTAL, os.path.join(A, "sfx.wav"), BEDS, os.path.join(A, "beds.wav"), punch_out=os.path.join(A, "punch.wav"))
    for st_ in ("sfx.wav", "punch.wav", "beds.wav"): tame(os.path.join(A, st_))
    widen(os.path.join(A, "beds.wav"))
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
