"""USS Maine sound design (STYLE_LOCK_V6 "Sound"): effects only on moments that earn one, never on every cut; each big reveal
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
 # c01 hook
 ("Right now, on the seafront", "Right", "whoosh", "first map: down to Havana", {"at_shot": 0.25}),
 ("She blew up in this harbour", "blew", "boom", "sub thud: she blew up (wreck photo)", E("ov:sub_thunder") | {"lowpass": 140}),
 ("Two Navy boards blamed a mine", "boards", "tick", "pen: the two boards' marks", E("ov:pen")),
 ("A third study found", "evidence", "tick", "typewriter: Rickover's words", E("ov:typewriter")),
 ("Today she lies", "Today", "pop", "sonar: depth of the wreck", E("ov:sonar")),
 ("Most people know the slogan", "Remember", "hit", "REMEMBER THE MAINE stamp", E("ov:stamp")),
 # c03 (the explosion: one deep thud over the artist's print, then quiet; no sound over the dead or the burial film)
 ("Then the front of his ship exploded", "exploded", "boom", "sub thud: the explosion (lithograph)", E("ov:sub_thunder") | {"lowpass": 140}),
 ("And then it said this", "Public", "tick", "typewriter: the telegram", E("ov:typewriter")),
 ("In the same telegram", "Spanish", "tick", "typewriter: the telegram", E("ov:typewriter")),
 # c04
 ("the Maine was destroyed by a mine", "mine", "tick", "shutter: the court's finding", E("ov:shutter")),
 ("at about frame eighteen", "eighteen", "tick", "pen: frame 18", E("ov:pen")),
 ("The court was unable", "unable", "tick", "shutter: nobody named", E("ov:shutter")),
 ("A mine, but nobody", "nobody", "hit", "NOBODY NAMED stamp", E("ov:stamp")),
 ("On the twenty-fifth of April", "war", "hit", "WAR lands", {}),
 # c05
 ("Twenty steel cylinders", "Twenty", "pop", "20 cylinders", {}),
 ("Congress spent six hundred", "fifty", "hit", "$650,000", {}),
 ("The external explosion, it wrote", "vicinity", "tick", "page turn: the 1911 report", E("ov:page_turn")),
# ("Two official boards", "places", "hit", "TWO PLACES", {}),
 # c06
# ("The guns fired a salute", "salute", "boom", "a salute fired (1899 film)", {"gun": ("loc_98501276", 158.0), "file": "charges_c__f6f10ea4.wav"}),
 ("That same year, Sigsbee", "suspected", "tick", "page turn: Sigsbee's words", E("ov:page_turn")),
 # c07
 ("Its answer was blunt", "evidence", "tick", "shutter: no evidence of a mine", E("ov:shutter")),
 ("Between them, a steel plate", "plate", "tick", "pen: the 1/4-inch plate", E("ov:pen")),
 ("And between 1894 and 1908", "twenty", "pop", "20+ bunker fires", {}),
 ("heating the wall until", "powder", "boom", "the powder goes off (drawing)", E("boom_a__2f0a40ab.wav")),
 ("Its verdict", "proved", "hit", "NOT PROVEN stamp", E("ov:stamp")),
 # c08
 ("was lying more than three", "three", "pop", "sonar: the depth", E("ov:sonar")),
 ("About three miles off Havana", "found", "pop", "sonar: found, 2000", E("ov:sonar")),
 ("said in an interview", "Cuba", "tick", "page turn: the quote", E("ov:page_turn")),
 ("So why is the USS Maine still at the bottom off Cuba? Because", "So", "riser", "into the answer", {"at_shot": 0.0, "lead": True}),
 ("Because America raised her", "raised", "tick", "tick 1", {}),
 ("and then chose to bury her", "evidence", "tick", "tick 2", {}),
 ("Because the investigations that followed", "agreed", "tick", "tick 3", {}),
# ("still waiting for someone to look", "look", "boom", "last word: the ship still waiting", E("ov:sub_thunder") | {"lowpass": 140}),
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
