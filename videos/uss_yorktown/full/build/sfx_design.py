"""USS Yorktown (CV-5) sound design (copied from the Indianapolis build) (STYLE_LOCK_V6 "Sound"): effects only on moments that earn one, never on every cut; each big reveal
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
 # Yorktown (owner rules + V11 brief): effects only on moments that earn one; NO bomb-hit, torpedo-hit, explosion, sinking, flood or
 # hull sound; nothing over photos of the crew; the Hammann loss and the sinking get planned music silences instead; guns only on film
 # showing them (none used); no recording more than 3 times. Paper/pen/stamp sounds only on documents, cards and charts.
 # c01 hook
 ("Not even scientists, unless the Navy signs a permit", "permit", "tick", "pen: the law's own words (SEC. 1402)", E("ov:pen")),
 ("So why is no one allowed to touch the USS Yorktown", "touch", "hit", "the title question lands", E("boom_a__2f0a40ab.wav")),
 ("and a law that says finders are not keepers", "finders", "tick", "page turn: the law page (marker on FINDERS)", E("ov:page_turn")),
 # c02
 ("It hit her flight deck near the island and punched down", "punched", "whoosh", "falling bomb on the schematic cutaway (no impact sound)", E("ov:whistle")),
 ("And American code breakers at Pearl Harbor", "messages", "tick", "typewriter: the Japanese messages", E("ov:typewriter")),
 # c03
 ("is said to have told the yard they had three days", "three", "hit", "THREE DAYS lands", E("boom_b__240e5b47.wav")),
 ("They did not repair her. They patched her", "patched", "hit", "PATCHED stamp", E("ov:stamp")),
 ("The yard's own count for the whole job", "seventy", "tick", "pen: 72 hours on the route chart", E("ov:pen")),
 # c04
 ("Just before noon, the Yorktown's radar picked them up", "radar", "tick", "radar contact on the chart", E("ov:sonar")),
 ("Seven got through", "Seven", "pop", "7 lands", E("pop_b__844f57e0.wav")),
 ("Remember those three days in dry dock", "bought", "tick", "typewriter: FIGHTING AGAIN on the timeline", E("ov:typewriter")),
 # c05 (the torpedo hits: no effect)
 ("Seventeen minutes after the torpedoes hit", "abandon", "tick", "shutter: 17 MIN / ABANDON SHIP", E("ov:shutter")),
 ("Remember that destroyer", "destroyer", "boom", "sub thud: REMEMBER THAT DESTROYER", E("ov:sub_thunder") | {"lowpass": 140}),
 # c06
 ("It looked like the end of the Yorktown. It wasn't", "wasn't", "boom", "sub thud: IT WASN'T", E("ov:sub_thunder") | {"lowpass": 140}),
 ("Four of the six carriers that had struck Pearl Harbor", "six", "pop", "4 OF 6 card", E("pop_a__9da883ac.wav")),
 # c07 (I-168's four torpedoes: compressed-air launch on the schematic only; the hits, the Hammann and the sinking: silence)
 ("lookouts saw four torpedoes coming in", "four", "whoosh", "compressed-air launch on the top-view schematic", E("ov:airblast")),
 # c08
 ("found her more than three miles down", "found", "tick", "sonar ping: the depth", E("ov:sonar")),
 ("A hand painted mural", "mural", "tick", "shutter: the mural card", E("ov:shutter")),
 ("What looks like a 1941 Ford station wagon", "Ford", "tick", "shutter: the Ford card", E("ov:shutter")),
 # c09
 ("In 2004, Congress passed the Sunken Military Craft Act", "Act", "tick", "page turn: the Act", E("ov:page_turn")),
 ("Finders are not keepers. There are no salvage rights", "salvage", "tick", "pen: the law of salvage line", E("ov:pen")),
 ("Look. Record. Leave", "Leave", "hit", "LEAVE lands", E("ov:stamp")),
 ("So why is no one allowed to touch the USS Yorktown? Because", "So", "riser", "into the answer", {"at_shot": 0.0, "lead": True}),
 ("Because American law never lets the sea keep", "law", "tick", "answer card 1", E("pop_a__9da883ac.wav")),
 ("Because she lies inside one of the largest", "largest", "tick", "answer card 2", E("pop_a__9da883ac.wav")),
 ("And underneath even that, because of what is down there", "down", "tick", "answer card 3", E("ov:typewriter")),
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
