"""USS Enterprise sound design (STYLE_LOCK_V6 "Sound"): effects only on moments that earn one, never on every cut; each big reveal
its own recording; no recording more than 3 times; no drone, no waves (beds: projector under B&W archive film only, chosen in sfx.py).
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
CUES = [
 # c01 hook
 ("Right now, on the Mobile River in Alabama", "Right", "whoosh", "first map: flight down to Mobile", {"at_shot": 0.25}),
 ("And getting rid of her", "billion", "hit", "$1.3B lands", {}),
 ("That is three times", "invoice", "boom", "3x the 1961 invoice", E("boom_b__240e5b47.wav")),
 ("She has eight nuclear reactors", "eight", "impact", "8 reactors light", E("charges_b__0ecb5c38.wav")),
 ("The answer is in eight reactors", "lawsuit", "hit", "A LAWSUIT stamp", E("ov:stamp")),
 # c02
 ("Start with what she was", "Start", "whoosh", "map: Newport News", {"at_shot": 0.25, "file": "whoosh_b__8d9712d2.wav"}),
 ("She was commissioned in November", "November", "tick", "commissioning date typed", E("ov:typewriter")),
 ("And below her flight deck, eight reactors", "reactors", "tick", "pen on the plan callout", E("ov:pen")),
 ("Remember that number", "number", "hit", "the 8 to remember", {}),
 ("But she cost so much", "much", "pop", "$451M", {}),
 # c03
 ("Her air wing flew around a hundred", "hundred", "pop", "120 sorties a day", {}),
 ("E equals m c squared", "E", "tick", "shutter on the E=mc2 photograph", E("ov:shutter")),
 ("More than thirty thousand miles. And not one drop", "drop", "boom", "NO REFUELING", E("boom_b__240e5b47.wav")),
 # c04 the fire (real film; no sound on the deaths)
 ("The rocket cooked off. It exploded on the deck", "exploded", "explosion", "real explosion on the 1969 fire film", {}),
 ("Then the bombs began to go off", "one", "explosion", "bombs going off (PLAT film)", E("charges_a__955e7371.wav")),
 ("Think about that. A ship built to survive", "Think", "tick", "deck log page typed", E("ov:typewriter")),
 ("By nineteen sixty-nine, almost all", "almost", "pop", "96% trained", {}),
 ("back on her way to war in fifty-one days", "fifty", "tick", "51 days", {}),
 # c05
 ("A week later, her air wing flew", "hundred", "tick", "165 sorties", {}),
 ("Her jets flew cover", "jets", "jet", "A-4 launch on film", {}),
 ("You may have heard that refugees", "not", "hit", "NO. stamp", E("ov:stamp")),
 ("She steamed through the night", "night", "jet", "night launch on film", E("jet_b__da6a1527.wav")),
 ("By two thousand and twelve, she had made twenty-five", "twenty", "tick", "25 deployments", {}),
 # c06
 ("It looked like a happy ending", "Dying", "boom", "DYING", E("ov:sub_thunder") | {"lowpass": 140}),
 ("To get the reactors out, a Navy spokesman", "cutting", "tick", "the spokesman's words typed", E("ov:typewriter")),
 ("A shipyard in Washington State cuts out", "cuts", "ship", "grinder: the compartment is cut out", E("ov:grinder")),
 ("Her eight reactors sat inside one block", "block", "impact", "the 28,000-ton block", E("charges_b__0ecb5c38.wav")),
 ("Its start date slipped", "thirty", "hit", "start slips to 2034", {}),
 ("Two years later, the estimate was up", "billion", "boom", "more than doubled", E("boom_b__240e5b47.wav")),
 ("It did not know how to bury eight", "eight", "hit", "EIGHT: NO stamp", E("ov:stamp")),
 # c07
 ("Then came the studies. A government audit", "audit", "tick", "pen on the audit figure", E("ov:pen")),
 ("An argument between the Navy's reactor office", "reactor", "tick", "shutter: card 1", E("ov:shutter")),
 ("and the civilian nuclear regulators over who", "regulators", "tick", "shutter: card 2", E("ov:shutter")),
 ("They would be cut up where she lay", "cut", "ship", "grinder: the plants cut into containers", E("ov:grinder")),
 ("incompatible with its vision", "incompatible", "tick", "page turn: the Chamber's letter", E("ov:page_turn")),
 ("The Navy said the website was working", "working", "boom", "DISPUTED", E("ov:sub_thunder") | {"lowpass": 140}),
 ("A federal judge ruled", "wrong", "tick", "page turn: the ruling", E("ov:page_turn")),
 ("The lawsuit had cut the bill", "hundred", "impact", "-$118M", E("charges_b__0ecb5c38.wav")),
 ("Eleven days later, they brought her up", "Eleven", "whoosh", "tow map", {"at_shot": 0.25, "file": "whoosh_b__8d9712d2.wav"}),
 # c08 the answer
 ("So here is the bill, in the Navy's own figures", "So", "riser", "into the answer", {"at_shot": 0.0, "lead": True}),
 ("Together, about one point three billion", "billion", "boom", "the $1.3 billion total", E("ov:sub_thunder") | {"lowpass": 140}),
 ("So yes, the bill to throw her away", "three", "tick", "pen: 3x bar", E("ov:pen")),
 ("Her funeral costs roughly a third", "third", "riser", "roughly a third", E("riser_b__dbd5c65b.wav")),
 ("It is cut into pieces in Mobile", "cut", "ship", "grinder: cut up in Mobile", E("ov:grinder")),
 ("The work is planned to finish around", "thirty", "tick", "2030 planned finish", E("ov:page_turn")),
]

if __name__ == "__main__":
    import glob
    chs = {}
    for p in sorted(glob.glob(os.path.join(FULL, "chapter", "c0*.json"))):
        c = json.load(open(p)); chs[c["key"]] = c
    out = {k: [] for k in chs}
    for phrase, word, role, note, ex in CUES:
        t = t_of(phrase, word)
        ck = max(k for k, c in chs.items() if c["audio_offset"] <= t + 1e-6); c = chs[ck]
        local = t - c["audio_offset"]; sh = [s for s in c["shots"] if float(s["start"][1:]) <= local + 1e-6][-1]
        st = float(sh["start"][1:]); ex = dict(ex); ex.pop("role_note", None)
        at = ex.pop("at_shot", None)
        cue = dict(shot=sh["id"], at=round(at if at is not None else local - st, 3), role=role, note=note, **ex)
        out[ck].append(cue)
    for ck, cues in out.items():
        json.dump({"chapter": ck, "cues": cues}, open(os.path.join(HERE, f"sfx_{ck}.json"), "w"), indent=1, ensure_ascii=False)
    from collections import Counter
    print(sum(len(v) for v in out.values()), "cues;", Counter(c.get("file", c["role"]) for v in out.values() for c in v).most_common(8))
