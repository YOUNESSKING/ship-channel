"""USS Enterprise full video: shot lists c01-c08 in the locked r25 style (copied from the SBR test90 make_test90.py grammar,
extended to a whole film). Each chapter is a list of (anchor phrase, shot) in build/shots_cNN.py; the cut lands 0.12 s before the
anchor's first word. Shot helpers (below) also write the cut jobs:
  F(src, ss, label)          archive / Navy film window -> segs.json (film_shot, label burned in; grade none for colour DVIDS video)
  P(photo, label, move)      photo with a slow push at its subject (focus) -> segs.json
  L(scene, **params)         Lemo scene-library page (videos/uss_yorktown/lemo/<scene>) -> lemo_jobs.json; "@word" params resolved
  M(**opts)                  documentary map (three_scene map_flight), pre-rendered frame-exact by build/prerender.sh
  K(clip_shot, lines, kicker, dim)   kinetic type over a dimmed moving clip
  N(clip_shot, kicker, number, at, unit)  big number over a clip (number_clip right)
  DQ(image, boxes, kicker, ...)      document highlight
Out: chapter/cNN.json, build/segs.json, build/lemo_jobs.json, build/shotlist_report.md. A shot over 6 s or a clip shorter than
its shot is reported. PRERENDER=0 keeps live three_scene shots (needed once to write the map specs)."""
import json, os, re, subprocess, sys, importlib
HERE = os.path.dirname(os.path.abspath(__file__)); FULL = os.path.dirname(HERE); V = os.path.dirname(FULL)
W = json.load(open(os.path.join(HERE, "words.json"))); CHS = {c["key"]: c for c in json.load(open(os.path.join(FULL, "chapters.json")))["chapters"]}
norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())
NW = [norm(x["w"]) for x in W]
END_SCREEN = 12.0
SEGS, LEMO = [], []
_cur = {}

def find(phrase, after):
    toks = [norm(x) for x in phrase.replace("-", " ").split() if norm(x)]
    for i in range(len(W) - len(toks) + 1):
        if W[i]["start"] >= after - 0.05 and NW[i:i + len(toks)] == toks: return i
    near = " ".join(x["w"] for x in W if abs(x["start"] - after) < 6)
    raise SystemExit(f'anchor "{phrase}" not found after {after:.2f}: ...{near}...')

BAD = []
def word_t(spec, a, b=None):
    """'@word' or '@word+0.3' -> seconds after the shot start a (first match at/after a). Maine pre-render critic: the word must be
    spoken INSIDE the shot [a, b): a match after the shot's end used to resolve silently, so the card never appeared."""
    m = re.match(r"@([^+\-]+)([+\-][\d.]+)?$", spec); w = norm(m.group(1)); off = float(m.group(2) or 0)
    for x in W:
        if x["start"] >= a - 0.05 and norm(x["w"]) == w:
            if b is not None and x["start"] + off > b - 0.05: BAD.append(f"{spec} at {x['start']:.2f} is after the shot end {b:.2f} (shot from {a:.2f})")
            return round(x["start"] - a + off, 3)
    raise SystemExit(f"word {spec} not found after {a:.2f}")

# ---------------------------------------------------------------------------------------------- shot helpers
_FJ = json.load(open(os.path.join(V, "footage", "footage.json")))
STEM = {x["stem"]: os.path.basename(x["file"]) for x in _FJ["photos"] + _FJ["films"]}
def _f(stem):
    if stem.endswith("_c") and stem[:-2] in STEM: return stem + ".jpg"   # cropped copy (footage/crop.py): one stereo half, no mount
    if stem not in STEM:   # downloaded but not yet in the catalogue (footage list still being written): accept the file itself
        for ext, sub in ((".mov", "film"), (".mp4", "film"), (".jpg", "photos")):
            if os.path.exists(os.path.join(V, "footage", "src", sub, stem + ext)): return stem + ext
        raise SystemExit(f"unknown footage stem {stem}")
    return STEM[stem]
def F(src, ss, label, grade=None, crop=None, fit=None):
    src = _f(src)
    return {"_seg": dict(kind="film", src=src, ss=ss, label=label, grade=grade or ("none" if src.startswith("dvids") else "ship"), crop=crop, fit=fit)}
def P(photo, label, move="in", focus=None, grade=None, label_top=False):
    photo = _f(photo)
    return {"_seg": dict(kind="photo", src=photo, label=label, move=move, focus=focus, grade=grade or "ship", **({"label_top": True} if label_top else {}))}
def L(scene, assets=None, **p): return {"_lemo": dict(scene=scene, p=p, assets=assets)}
def M(tag="MAP: NASA BLUE MARBLE / AWS TERRAIN TILES", hpins=None, **opts): return {"_map": dict(tag=tag, pins=hpins or [], opts=opts)}
def K(clip, lines, kicker=None, dim=.55, top=None):
    d = dict(clip, _tpl=("kinetic", "lines", dict(lines=lines, dim=dim, **({"kicker": kicker} if kicker else {}), **({"top": top} if top else {}))))
    return d
def N(clip, kicker, number, at, unit=None, sub=None, y=285, **extra):
    p = {"kicker": kicker, "number": number, "number_at": at, "y": y, **extra}   # critic r1/verify: y 440 -> 285 so the subline clears the burned-in source label
    if unit: p["unit"] = unit
    if sub: p["subline"] = sub
    return dict(clip, _tpl=("number_clip", "right", p))
def DQ(image, boxes, kicker, **p): return {"_tpl": ("doc_quote", "page", dict(image=image, boxes=boxes, kicker=kicker, **p))}
def LT(clip, kicker, text, at=0.3, y=465): return dict(clip, _tpl=("lower_third", "kicker_line", dict(kicker=kicker, text=text, at=at, y=y)))   # critic r1: y 540 -> 465 clears the source label
def T(clip, tag): return dict(clip, _tag=tag)          # an extra source tag drawn on top (e.g. map credit)

def expand(ck, shots):
    """a beat whose spec is a LIST of sources is split into one shot per source, cut on the word start nearest the even split
    (pieces >= 1.5 s); the extra pieces get synthetic anchors '#<abs time>'"""
    ch = CHS[ck]; c0 = ch["start"]; cend = ch["end"] + (END_SCREEN if ck == max(CHS) else 0.0)
    after = c0; t0s = []
    for n, (anchor, _) in enumerate(shots):
        anc, off = (anchor.split("|") + ["0"])[:2]   # 'phrase|+1.5' = cut 1.5 s after the phrase's usual cut
        i = find(anc, after); t0s.append(c0 if n == 0 else W[i]["start"] - 0.12 + float(off)); after = W[i]["start"] + 0.05
    out = []
    for n, (anchor, sp) in enumerate(shots):
        a = t0s[n]; b = t0s[n + 1] if n + 1 < len(shots) else cend
        if not isinstance(sp, list): out.append((a, sp)); continue
        k = len(sp); cuts = [a]
        for q in range(1, k):
            tgt = a + (b - a) * q / k; ws = [x["start"] - 0.08 for x in W if cuts[-1] + 1.5 < x["start"] - 0.08 < b - 1.5]
            if ws: cuts.append(min(ws, key=lambda s_: abs(s_ - tgt)))
            elif tgt - cuts[-1] >= 1.5 and b - tgt >= 1.5: cuts.append(round(tgt, 3))   # end screen: no words, even split
        for q, c in enumerate(cuts): out.append((c, sp[q]))
    return out

def build_chapter(ck, shots):
    ch = CHS[ck]; c0 = ch["start"]; cend = ch["end"] + (END_SCREEN if ck == max(CHS) else 0.0)
    ex = expand(ck, shots); starts = [t for t, _ in ex]; shots = [(None, sp) for _, sp in ex]
    out = []
    for n, (anchor, sp) in enumerate(shots):
        a = starts[n]; b = starts[n + 1] if n + 1 < len(shots) else cend; dur = round(b - a, 3); sid = f"s{n + 1:02d}"
        s = dict(id=sid, start=f"t{a - c0:.2f}", sfx=False)
        clipf = None
        if "_seg" in sp:
            j = dict(sp["_seg"]); clipf = f"{ck}_{sid}.mp4"; j.update(file=clipf, dur=round(dur + 0.35, 2))
            SEGS.append({k: v for k, v in j.items() if v is not None})
        elif "_lemo" in sp:
            p = dict(sp["_lemo"]["p"]); clipf = f"l_{ck}_{sid}.mp4"
            for k, v in list(p.items()):
                if isinstance(v, str) and v.startswith("@"): p[k] = word_t(v, a, b)
                if isinstance(v, list):
                    for i_, it in enumerate(v):
                        if isinstance(it, str) and it.startswith("@"): v[i_] = word_t(it, a, b)
                        if isinstance(it, dict):
                            for k2, v2 in list(it.items()):
                                if isinstance(v2, str) and v2.startswith("@"): it[k2] = word_t(v2, a, b)
                if isinstance(v, dict):
                    for k2, v2 in list(v.items()):
                        if isinstance(v2, str) and v2.startswith("@"): v[k2] = word_t(v2, a, b)
            p["dur"] = round(dur + 0.35, 2)
            LEMO.append(dict(file=clipf, scene=sp["_lemo"]["scene"], p=p, **({"assets": sp["_lemo"]["assets"]} if sp["_lemo"].get("assets") else {})))
        elif "_map" in sp:
            mp = sp["_map"]; s.update(template="three_scene", variant="scene", tag=mp["tag"], params=dict(scene="map_flight", pins=mp["pins"], opts=mp["opts"]))
            pf = os.path.join(FULL, "segments", f"p_{ck}_{sid}.mp4")
            if os.environ.get("PRERENDER", "1") != "0" and os.path.exists(pf):
                s = dict(id=sid, start=s["start"], sfx=False, template="clip_plain", variant="push", clip={"file": f"p_{ck}_{sid}.mp4", "push": None}, params={}, tag=mp["tag"])
            out.append(s); continue
        if clipf: s["clip"] = {"file": clipf, "push": None}
        if "_tpl" in sp:
            tpl, var, prm = sp["_tpl"]; s.update(template=tpl, variant=var, params=prm)
        else:
            s.update(template="clip_plain", variant="push", params={})
        if sp.get("_tag"): s["tag"] = sp["_tag"]
        out.append(s)
    chj = dict(key=ck, title=f"USS Yorktown · {ch['title']}", words="../build/words.json", audio_offset=round(c0, 3), clips_dir="../segments",
               duration=round(cend - c0, 3), fade_out=0.6 if ck == max(CHS) else 0.0, res=1080, anim_theme={"hue": 205, "sat": 0.85}, font="oswald", shots=out)
    json.dump(chj, open(os.path.join(FULL, "chapter", f"{ck}.json"), "w"), indent=1, ensure_ascii=False)
    return [(ck, s["id"], round(float(s["start"][1:]) + c0, 2), round((float(out[i + 1]["start"][1:]) if i + 1 < len(out) else cend - c0) - float(s["start"][1:]), 2),
             s["template"], (s.get("clip") or {}).get("file", "")) for i, s in enumerate(out)]

if __name__ == "__main__":
    sys.path.insert(0, HERE)
    keys = sorted(CHS); rep = []
    for ck in keys:
        mod = f"shots_{ck}"
        if not os.path.exists(os.path.join(HERE, mod + ".py")): print("no", mod); continue
        rep += build_chapter(ck, importlib.import_module(mod).SHOTS)
    json.dump(SEGS, open(os.path.join(HERE, "segs.json"), "w"), indent=1, ensure_ascii=False)
    json.dump(LEMO, open(os.path.join(HERE, "lemo_jobs.json"), "w"), indent=1, ensure_ascii=False)
    L_ = ["# Shot list report (make_chapters.py)", "", f"{len(rep)} shots; {len(SEGS)} film/photo segments; {len(LEMO)} Lemo scenes", "",
          "| ch | shot | start | dur | template | clip |", "|---|---|---|---|---|---|"] + [f"| {a} | {b} | {c} | {d} | {e} | {f} |" for a, b, c, d, e, f in rep]
    bad = [r for r in rep if (r[3] > 6.0 and not (r[0] == keys[-1] and r is rep[-1])) or r[3] < 1.2]
    L_ += ["", "## Pacing flags (> 6 s or < 1.2 s)", ""] + [f"- {r[0]} {r[1]} {r[3]} s {r[4]} {r[5]}" for r in bad]
    open(os.path.join(HERE, "shotlist_report.md"), "w").write("\n".join(L_) + "\n")
    print(L_[2]); print("\n".join(L_[-len(bad) - 1:]) if bad else "pacing OK")
    if BAD: print("TIMING: words after their shot end (Lemo params):\n  " + "\n  ".join(BAD))
