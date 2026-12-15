"""CREDITS.md (every file on screen + every sound + music + maps) and MANIFEST.md (every film clip: source window, label, what it
shows and what it does NOT show), generated from build/segs.json, footage/footage.json, the chapter JSONs and sfx_placed.json."""
import json, os, glob
HERE = os.path.dirname(os.path.abspath(__file__)); FULL = os.path.dirname(HERE); V = os.path.dirname(FULL); ROOT = os.path.abspath(os.path.join(V, "../.."))
FJ = json.load(open(os.path.join(V, "footage", "footage.json")))
BYFILE = {os.path.basename(x["file"]): x for x in FJ["photos"] + FJ["films"]}
for k in list(BYFILE):   # clean crops (footage/crop.py) carry their original's record
    if k.endswith(".jpg"): BYFILE.setdefault(k[:-4] + "_c.jpg", BYFILE[k])
segs = json.load(open(os.path.join(HERE, "segs.json")))
T = {}
for p in sorted(glob.glob(os.path.join(FULL, "chapter", "c0*.json"))):
    c = json.load(open(p))
    for s in c["shots"]:
        f = (s.get("clip") or {}).get("file")
        if f: T[f] = c["audio_offset"] + float(s["start"][1:])
mmss = lambda t: f"{int(t // 60)}:{t % 60:04.1f}"
used = {}
for j in segs: used.setdefault(j["src"], []).append(j)

C = ["# USS Yorktown (CV-5): credits", "",
     "Every file on screen and every recording heard. Rights read per item (footage/FOOTAGE_LIST.md quotes each rights field).",
     "Only public domain (U.S. government works: U.S. Navy, NARA, NHHC, U.S. Army Air Forces, NOAA, USFWS, U.S. Congress / Federal Register documents), CC BY and CC BY-SA (Wikimedia Commons; see the rights column). No wreck imagery of any kind (no Ballard / National Geographic / Nautilus / NOAA wreck footage or stills), no news footage, no photos of the dead.",
     "",
     "## Film and video", "", "| file | title | source | rights | used at |", "|---|---|---|---|---|"]
M = ["# USS Yorktown (CV-5): film manifest", "", "Every film/video clip on screen: source window, burned-in label, what it shows, what it does NOT show.", "",
     "| at | segment | source | window (s) | label | shows | does NOT show |", "|---|---|---|---|---|---|---|"]
for src, js in sorted(used.items()):
    m = BYFILE.get(src, {}); kind = js[0]["kind"]
    ts = ", ".join(mmss(T.get(j["file"], 0)) for j in sorted(js, key=lambda j: T.get(j["file"], 0)))
    row = f"| {src} | {(m.get('title') or '')[:90]} | {m.get('url', '')} | {(m.get('rights') or '')[:140]} | {ts} |"
    if kind == "film": C.append(row)
for j in sorted([j for j in segs if j["kind"] == "film"], key=lambda j: T.get(j["file"], 0)):
    m = BYFILE.get(j["src"], {})
    M.append(f"| {mmss(T.get(j['file'], 0))} | {j['file']} | {j['src']} | {j['ss']:.1f}-{j['ss'] + j['dur']:.1f} | {j.get('label', '')} | {(m.get('shows') or '')[:120]} | {(m.get('not_shows') or '')[:160]} |")
C += ["", "## Photographs and documents", "", "| file | title | source | rights | used at |", "|---|---|---|---|---|"]
for src, js in sorted(used.items()):
    if js[0]["kind"] != "photo": continue
    m = BYFILE.get(src, {}); ts = ", ".join(mmss(T.get(j["file"], 0)) for j in js)
    C.append(f"| {src} | {(m.get('title') or '')[:90]} | {m.get('url', '')} | {(m.get('rights') or '')[:140]} | {ts} |")
LJ = json.load(open(os.path.join(HERE, "lemo_jobs.json"))); AN = {}
for j in LJ:
    for v in (j.get("assets") or {}).values():
        b = os.path.basename(v)
        if b in BYFILE: AN.setdefault(b, []).append(j["file"][2:-4])
C += ["", "## Photographs used inside animations (dimmed backgrounds, evidence cards)", "", "| file | title | source | rights | shots |", "|---|---|---|---|---|"]
for b, shots in sorted(AN.items()):
    m = BYFILE[b]; C.append(f"| {b} | {(m.get('title') or '')[:90]} | {m.get('url', '')} | {(m.get('rights') or '')[:140]} | {', '.join(sorted(set(shots)))} |")
C += ["", "## Maps and drawings", "",
      "- 3D documentary maps: NASA Blue Marble Next Generation with topography and bathymetry (public domain, via NASA GIBS); AWS Terrain Tiles (Mapzen; SRTM, GMTED, ETOPO1), open data. Bakes: `assets/maps3d/` (central_pacific, coral_sea, hawaii).",
      "- Paper-chart maps (Coral Sea, the Pacific in May 1942, Pearl Harbor to Midway, Hiryu's strike, the Java Sea): Natural Earth 1:50m land + 1:10m minor islands (public domain).",
      "- Official documents on screen: Public Law 108-375 (Sunken Military Craft Act, 2004), 118 Stat. 2094 and 2097, GPO govinfo (public domain); Presidential Proclamation 9478 (26 Aug 2016), Federal Register 2016-21138, GPO govinfo (public domain).",
      "- Line art of USS Yorktown (Yorktown-class carrier, 1942: starboard and port profiles, cutaway, cross-section from astern, top view with USS Hammann): original SCHEMATIC drawings for this video (`videos/uss_yorktown/lemo/common/cv5.js`), after published dimensions (809 ft, 83 ft beam); positions of hits approximate.",
      "", "## Music", "", "- Chris Zabriskie, *Music from Neptune Flux* (tracks 01, 02, 03), CC BY 4.0, https://chriszabriskie.com/ — credit in the description: \"Music: Chris Zabriskie, Neptune Flux, CC BY 4.0\".",
      "", "## Sound effects", "",
      "- Epidemic Sound (owner's subscription licence): files `assets/sfx/epidemic/*` (IDs in `assets/sfx/EPIDEMIC_SFX.md`).",
      "- Openverse / Freesound (CC0 / CC BY), see `assets/sfx/OPENVERSE_SFX.md`. CC BY credits for the description: shutter.wav (InspectorJ, CC BY 4.0); sonar.wav (marb7e, CC BY 4.0)."]
sp = os.path.join(HERE, "sfx_placed.json")
if os.path.exists(sp):
    from collections import Counter
    n = Counter(os.path.basename(c["file"]) for c in json.load(open(sp))["cues"])
    C += ["", "Recordings used (count): " + ", ".join(f"{k} x{v}" for k, v in sorted(n.items()))]
C += ["", "## Attribution for the description (CC BY / CC BY-SA)"]
for src, js in sorted(used.items()):
    m = BYFILE.get(src, {}); r = m.get("rights") or ""
    if "CC BY" in r or "CC-BY" in r: C.append(f"- \"{(m.get('title') or src)[:90]}\": {r[:160]} ({m.get('url', '')})")
for b, shots in sorted(AN.items()):
    m = BYFILE[b]; r = m.get("rights") or ""
    if "CC BY" in r or "CC-BY" in r: C.append(f"- \"{(m.get('title') or b)[:90]}\": {r[:160]} ({m.get('url', '')})")
C += ["- Music: Chris Zabriskie, Neptune Flux, CC BY 4.0. Sound: shutter.wav by InspectorJ (CC BY 4.0, Freesound); sonar.wav by marb7e (CC BY 4.0, Freesound). Pacific charts: Natural Earth (public domain)."]
C += ["", "## Voice", "", "AI narration (Kokoro, designed voice \"Archive\"). YouTube \"altered or synthetic content\": Yes."]
open(os.path.join(FULL, "CREDITS.md"), "w").write("\n".join(C) + "\n")
open(os.path.join(FULL, "MANIFEST.md"), "w").write("\n".join(M) + "\n")
print(len(used), "sources;", sum(1 for j in segs if j["kind"] == "film"), "film clips in MANIFEST")
