"""USS Indianapolis sound design (copied from the Cole) (STYLE_LOCK_V6 "Sound"): effects only on moments that earn one, never on every cut; each big reveal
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
 # Indianapolis (owner rules + V10 brief): effects only on moments that earn one; NO torpedo-hit, explosion, sinking, flood or shark
 # sound; the hits, "she was gone" and McVay's death get planned music silences instead; nothing over photos of the crew or survivors;
 # no recording more than 3 times. Torpedo LAUNCH (compressed air) only on the schematic chart where the words say he fired.
 # c01 hook
 ("So how did nearly twelve hundred men come down to one last man", "one", "hit", "ONE lands", E("boom_a__2f0a40ab.wav")),
 ("a warning that never reached her captain", "warning", "tick", "light table: card 2", E("pop_a__9da883ac.wav")),
 # c02
 ("sailors watched a large wooden crate", "crate", "tick", "pen: the crate callout on the plan", E("ov:pen")),
 ("They were not artillery officers", "Manhattan", "hit", "MANHATTAN PROJECT stamp", E("ov:stamp")),
 ("it was about half of all", "half", "hit", "HALF lands", E("boom_b__240e5b47.wav")),
 ("She ran to Pearl Harbor in seventy-four", "seventy", "tick", "pen: the record run on the route chart", E("ov:pen")),
 # c03
 ("Four days before she left Guam", "Underhill", "tick", "shutter: the Underhill card", E("ov:shutter")),
 ("Congress later found that Navy code-breakers", "code", "tick", "typewriter: CONGRESS LATER FOUND", E("ov:typewriter")),
 ("the moon came out from behind the clouds", "dark", "pop", "the shape on the horizon", E("pop_b__844f57e0.wav")),
 # c04 (the hits and the sinking: music silences, no effects)
 ("Minutes later, Hashimoto fired six torpedoes", "six", "whoosh", "compressed-air launch on the night chart", E("ov:airblast")),
 ("Navy investigators could find no station", "station", "tick", "typewriter: NO STATION RECEIVED IT", E("ov:typewriter")),
 # c05
 ("The Navy's own inquiry would later blame", "system", "tick", "page turn: the inquiry", E("ov:page_turn")),
 # c06
 ("The Doyle sent the first message", "first", "tick", "typewriter: the first message", E("ov:typewriter")),
 ("Three hundred and sixteen came home. Harold Bray", "Three", "hit", "316 lands", E("boom_a__2f0a40ab.wav")),
 # c07
 ("Failing to order abandon ship in time", "Failing", "tick", "shutter: charge 1 card", E("ov:shutter")),
 ("He was cleared of the first", "cleared", "hit", "NOT GUILTY stamp", E("ov:stamp")),
 ("The court convicted McVay anyway", "convicted", "hit", "GUILTY stamp", E("ov:stamp")),
 ("It looked like the end of the matter. It wasn't", "wasn't", "boom", "sub thud: IT WASN'T", E("ov:sub_thunder") | {"lowpass": 140}),
 # c08
 ("In October 2000, Congress put a section", "section", "tick", "page turn: the law", E("ov:page_turn")),
 ("In July 2001, the Secretary of the Navy placed", "placed", "tick", "pen: the words in his file", E("ov:pen")),
 # c09
 ("In August 2017, a research team found", "three", "tick", "sonar ping: the depth", E("ov:sonar")),
 ("So how did nearly twelve hundred men come down to one? Because", "So", "riser", "into the answer", {"at_shot": 0.0, "lead": True}),
 ("Because the ship sailed alone", "alone", "tick", "answer card 1", E("pop_a__9da883ac.wav")),
 ("Because when she did not arrive", "missing", "tick", "answer card 2", E("pop_a__9da883ac.wav")),
 ("And underneath even that", "movie", "tick", "shutter: answer card 4", E("ov:shutter")),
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
