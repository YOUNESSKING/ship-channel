"""USS Cole sound design (copied from the Maine) (STYLE_LOCK_V6 "Sound"): effects only on moments that earn one, never on every cut; each big reveal
its own recording; no recording more than 3 times; no drone, no waves (beds: projector under B&W archive film only, chosen in sfx.py).
Maine: NO sound over the photos or film of the dead, the burials, or the 1912 sinking (owner: no sinking SFX); a gun only on the 1899
film that shows a salute being fired, synced to the measured flash of the cut segment (flash()).
Cues are anchored to words: (phrase, word, role, note, extra). The cue lands on `word` (first occurrence at/after `phrase`), in the
shot that is on screen then. "file": "ov:<name>" = credited Openverse recording (assets/sfx/OPENVERSE_SFX.md), else an Epidemic file.
Writes build/sfx_cNN.json for sfx.py. Music silences (music_plan.json) are keyed to cue notes."""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); FULL = os.path.dirname(HERE)
W = json.load(open(os.path.join(HERE, "words.json")))
norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
NW = [norm(x["w"]) for x in W]

def t_of(phrase, word, after=0.0):
    toks = [norm(x) for x in phrase.replace("-", " ").split() if norm(x)]
    for i in range(len(W) - len(toks) + 1):
        if W[i]["start"] >= after and NW[i:i + len(toks)] == toks:
            for j in range(i, len(W)):
                if NW[j] == norm(word): return W[j]["start"]
    raise SystemExit(f"cue anchor not found: {phrase} / {word}")

E = lambda f: {"file": f}
import subprocess, numpy as np
SEG = os.path.join(FULL, "segments")
def flash(seg, lo=0.15):
    """time (s into the cut segment) of the biggest frame-to-frame brightness jump = the muzzle flash"""
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(SEG, seg), "-vf", "scale=96:54,format=gray", "-f", "rawvideo", "-"], capture_output=True)
    y = np.frombuffer(r.stdout, np.uint8).reshape(-1, 54 * 96).mean(1)
    # a muzzle flash = a short brightness spike above the frames around it (a scene cut is a step, not a spike)
    sp = np.array([y[i] - max(y[max(0, i - 4)], y[min(len(y) - 1, i + 4)]) for i in range(len(y))]); k = int(lo * 30)
    i = int(np.argmax(sp[k:])) + k
    return round(i / 30, 3)
def G(seg, file, note, pan=0.0, at=None):
    return {"abs_seg": seg, "file": file, "note": note, "pan": pan, "at_fix": at}
SEGJ = json.load(open(os.path.join(HERE, "segs.json")))
def seg_of(src, ss): return next(j["file"] for j in SEGJ if j["src"].startswith(src) and abs(j["ss"] - ss) < 0.01)
CUES = [
 # Cole (owner rules): effects only on moments that earn one; NO explosion sound over the blast, the damage or the dead (the blast at 11:18
 # gets a planned music silence instead); no hull-groan / flood / sinking sounds; no gun (no film here shows a gun firing); each recording <= 3 times.
 # c01 hook
 ("So why did it take twenty-six years to put", "twenty", "hit", "26 YEARS? lands", E("boom_a__2f0a40ab.wav")),
 ("a secret prison, and a courtroom", "prison", "tick", "light table: card 2", E("pop_a__9da883ac.wav")),
 # c02
 ("The ship was at Threat Condition", "Bravo", "tick", "typewriter: THREAT CONDITION BRAVO", E("ov:typewriter")),
 ("Twenty-seven times before", "Twenty", "hit", "27 lands", E("boom_a__2f0a40ab.wav")),
 ("That was wrong", "wrong", "hit", "CORRECTED stamp", E("ov:stamp")),
 ("The Navy's history office puts it", "sixty", "tick", "pen: 40 x 60 ft", E("ov:pen")),
 # c03
 ("For more than ninety-six hours", "ninety", "hit", "96+ HOURS lands", E("boom_a__2f0a40ab.wav")),
 ("In his view", "sunk", "tick", "page turn: the NHHC director's words", E("ov:page_turn")),
 # c04
 ("She took the long way", "Cape", "tick", "pen: the Cape of Good Hope", E("ov:pen")),
 ("It took fourteen months", "fourteen", "hit", "14 MONTHS lands", E("boom_b__240e5b47.wav")),
 ("It looked like a happy ending. It wasn't", "wasn't", "boom", "sub thud: IT WASN'T", E("ov:sub_thunder") | {"lowpass": 140}),
 # c05
 ("Its investigating officer found", "half", "tick", "shutter: about half not in place", E("ov:shutter")),
 ("But the admirals who reviewed", "reasonably", "tick", "shutter: acted reasonably", E("ov:shutter")),
 ("the system, all of us", "system", "tick", "typewriter: the CNO's words", E("ov:typewriter")),
 ("It made fifty-three", "fifty", "hit", "53 lands", E("boom_b__240e5b47.wav")),
 ("the Cole attack a full", "operation", "tick", "page turn: the 9/11 Commission", E("ov:page_turn")),
 # c06
 ("when the Senate committee published", "published", "tick", "page turn: the Senate report", E("ov:page_turn")),
 # c07
 ("That was fifteen years ago", "fifteen", "hit", "15 YEARS AGO lands", E("boom_b__240e5b47.wav")),
 ("In 2019, a federal appeals court", "threw", "hit", "THROWN OUT stamp", E("ov:stamp")),
 ("Years of work, gone", "gone", "boom", "sub thud: GONE", E("ov:sub_thunder") | {"lowpass": 140}),
 # c08
 ("could not be used", "used", "hit", "SUPPRESSED stamp", E("ov:stamp")),
 ("on a technicality", "technicality", "tick", "shutter: a technicality", E("ov:shutter")),
 ("one that would have taken death", "rejected", "pop", "REJECTED lands", E("pop_b__844f57e0.wav")),
 # c09
 ("Twenty are needed", "Twenty", "pop", "20 lands", E("pop_b__844f57e0.wav")),
 ("So why did it take twenty-six years? Because", "So", "riser", "into the answer", {"at_shot": 0.0, "lead": True}),
 ("Because the attack came", "harbour", "tick", "light table: tick 1", E("pop_a__9da883ac.wav")),
 ("Because the man accused", "secret", "tick", "light table: tick 2", E("pop_a__9da883ac.wav")),
 ("And underneath even that", "justice", "tick", "pen: tick 4", E("ov:pen")),
]

if __name__ == "__main__":
    import glob
    chs = {}
    for p in sorted(glob.glob(os.path.join(FULL, "chapter", "c0*.json"))):
        c = json.load(open(p)); chs[c["key"]] = c
    out = {k: [] for k in chs}
    for phrase, word, role, note, ex in CUES:
        ex = dict(ex); t = t_of(phrase, word, ex.pop("after", 0.0)) if phrase else ex["abs"]
        if "gun" in ex:   # a gun on film: the segment that cuts this film window, landed on its measured flash
            src_, ss_ = ex.pop("gun"); ex["abs_seg"] = seg_of(src_, ss_); ex["note"] = note; ex.setdefault("pan", 0.0)
        if "abs_seg" in ex:   # a gun on film: land on the measured muzzle flash of that segment
            ex = dict(ex); seg = ex.pop("abs_seg"); ck_, sid_ = seg[:3], seg[4:7]; c_ = chs[ck_]; sh_ = next(s for s in c_["shots"] if s["id"] == sid_)
            out[ck_].append(dict(shot=sid_, at=ex.get("at_fix") if ex.get("at_fix") is not None else flash(seg), role=role, note=ex.pop("note"), file=ex["file"], pan=ex.get("pan", 0.0))); continue
        ck = max(k for k, c in chs.items() if c["audio_offset"] <= t + 1e-6); c = chs[ck]
        local = t - c["audio_offset"]; sh = [s for s in c["shots"] if float(s["start"][1:]) <= local + 1e-6][-1]
        st = float(sh["start"][1:]); ex = dict(ex); ex.pop("role_note", None)
        at = ex.pop("at_shot", None); t += ex.pop("shift", 0.0); t = ex.pop("abs", t); local = t - c["audio_offset"]; sh = [s for s in c["shots"] if float(s["start"][1:]) <= local + 1e-6][-1]; st = float(sh["start"][1:])
        cue = dict(shot=sh["id"], at=round(at if at is not None else local - st, 3), role=role, note=note, **ex)
        out[ck].append(cue)
    for ck, cues in out.items():
        json.dump({"chapter": ck, "cues": cues}, open(os.path.join(HERE, f"sfx_{ck}.json"), "w"), indent=1, ensure_ascii=False)
    from collections import Counter
    print(sum(len(v) for v in out.values()), "cues;", Counter(c.get("file", c["role"]) for v in out.values() for c in v).most_common(8))
