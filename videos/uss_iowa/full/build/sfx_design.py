"""USS Iowa sound design (STYLE_LOCK_V6 "Sound"): effects only on moments that earn one, never on every cut; each big reveal
its own recording; no recording more than 3 times; no drone, no waves (beds: projector under B&W archive film only, chosen in sfx.py).
Iowa: NO sound over the 1989 photos of the explosion and its dead (brief: let it be quiet); 16-inch guns only on film that shows a gun
firing, synced to the measured muzzle flash of the cut segment (flash()).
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
CUES = [
 # c01 hook
 ("Right now, in Los Angeles", "Right", "whoosh", "first map: down to Los Angeles", {"at_shot": 0.25}),
 ("The cans it came in carried a warning", "warning", "tick", "the warning card typed", E("ov:typewriter")),
 ("The shell in the gun weighed", "hundred", "hit", "2,700 LB lands", {}),
 ("and on the eighteenth try", "blew", "boom", "drop 18: they blew up", E("boom_b__240e5b47.wav")),
 ("the official cause is still one word", "undetermined", "hit", "UNDETERMINED stamp", E("ov:stamp")),
 ("Congress ordered the Navy to keep", "Congress", "tick", "pen: Congress keeps her", E("ov:pen")),
 # c02
 ("an American destroyer fired a torpedo", "torpedo", "impact", "torpedo launch (compressed air)", E("ov:airblast") | {"gain": -3}),
 # c03 (the explosion and the dead: no sound)
 ("the Iowa was some two hundred", "Iowa", "whoosh", "map: northeast of Puerto Rico", {"at_shot": 0.25, "file": "whoosh_b__8d9712d2.wav"}),
 ("in a fleet exercise", "fleet", "boom", "turret fires (film)", G("c03_s03.mp4", "ov:gun_mid", "16-inch turret fires on film", at=0.07)),
 ("do not use these powder bags", "use", "tick", "typewriter: the warning", E("ov:typewriter")),
 ("to make the old guns shoot farther", "farther", "boom", "broadside (film)", G("c03_s20.mp4", "ov:gun_distant", "broadside on film", pan=0.2)),
 ("The government's auditors later called it", "improperly", "tick", "page turn: GAO", E("ov:page_turn")),
 # c04
 ("about fourteen feet a second", "fourteen", "pop", "14 FT/S", {}),
 ("it had gone in about two feet", "two", "impact", "ABOUT 2 FT TOO FAR", E("charges_b__0ecb5c38.wav")),
 ("Within weeks, the Washington Post", "Post", "tick", "page turn: the headline", E("ov:page_turn")),
 # c05
 ("A wrongful, intentional act", "wrongful", "tick", "typewriter: the Navy's finding", E("ov:typewriter")),
 ("It said that act was most probably", "probably", "tick", "shutter: the claim card", E("ov:shutter")),
 ("FBI analysts wrote", "FBI", "tick", "page turn: GAO on the FBI", E("ov:page_turn")),
 ("Its title", "investigative", "hit", "AN INVESTIGATIVE FAILURE stamp", E("ov:stamp")),
 # c06
 ("Sandia National Laboratories", "Sandia", "whoosh", "map: New Mexico", {"at_shot": 0.25}),
 ("But according to the Navy's own history", "wooden", "tick", "pen: wooden pellets", E("ov:pen")),
 ("The danger was in what happened", "danger", "boom", "turrets fire (film)", G("c06_s12.mp4", "ov:gun_big", "16-inch turrets fire on film", at=0.17)),
 ("Real bags. A heavy weight dropped", "dropped", "impact", "drop: thud", E("splash_a__1d6949d6.wav") | {"lowpass": 300}),
 ("On the eighteenth", "exploded", "explosion", "drop 18: the bags ignite (test rig)", E("charges_c__f6f10ea4.wav")),
 ("and stopped all firing", "stopped", "hit", "STOPPED stamp", E("ov:stamp")),
 # c07
 ("neither an intentional act", "neither", "tick", "shutter: Kelso's words", E("ov:shutter")),
 ("There was no clear and convincing proof", "proof", "tick", "shutter: no clear proof", E("ov:shutter")),
 ("Nobody ever did", "Nobody", "boom", "NOBODY EVER DID", E("ov:sub_thunder") | {"lowpass": 140}),
 # c08
 ("A law said the Navy had to keep", "two", "tick", "pen: 2 battleships", E("ov:pen")),
 ("Then, in the defence law for 1999", "name", "hit", "CONGRESS: KEEP HER", {}),
 ("The Navy kept twenty-six spare", "twenty", "pop", "26 barrels", {}),
 ("and about fifteen thousand rounds", "fifteen", "pop", "15,000 rounds", {}),
 ("In 2012, tugs towed her", "tugs", "horn", "tug horn: the last tow", {}),
 ("So why was Turret Two never fixed", "So", "riser", "into the answer", {"at_shot": 0.0, "lead": True}),
 ("Because by the time", "retiring", "tick", "tick 1", {}),
 ("Because when she was needed again", "cost", "tick", "tick 2", {}),
 ("And because, underneath even that", "certain", "tick", "tick 3", {}),
 ("is still one word: undetermined", "undetermined", "boom", "last word: UNDETERMINED", E("ov:sub_thunder") | {"lowpass": 140}),
]

if __name__ == "__main__":
    import glob
    chs = {}
    for p in sorted(glob.glob(os.path.join(FULL, "chapter", "c0*.json"))):
        c = json.load(open(p)); chs[c["key"]] = c
    out = {k: [] for k in chs}
    for phrase, word, role, note, ex in CUES:
        t = t_of(phrase, word) if phrase else ex["abs"]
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
