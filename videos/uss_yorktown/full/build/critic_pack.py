"""Critic package (copied from the SBR test90 critic_pack.py): 1 fps frame sheets of [t0, t1] of a video + BRIEF.md (narration with
times, shot list with type and label, screen-time split, sound notes) into OUT.  usage: critic_pack.py VIDEO OUT [t0] [t1]"""
import json, glob, os, subprocess, sys
from collections import Counter
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__)); FULL = os.path.dirname(HERE)
VID, OUT = sys.argv[1], sys.argv[2]; T0 = float(sys.argv[3]) if len(sys.argv) > 3 else 0.0; T1 = float(sys.argv[4]) if len(sys.argv) > 4 else 120.0
os.makedirs(OUT + "/fr", exist_ok=True)
for f in glob.glob(OUT + "/fr/*") + glob.glob(OUT + "/sheet_*"): os.remove(f)
subprocess.run(["ffmpeg", "-loglevel", "error", "-ss", str(T0), "-t", str(T1 - T0), "-i", VID, "-vf", "fps=1,scale=480:270", OUT + "/fr/%04d.jpg"], check=True)
fs = sorted(glob.glob(OUT + "/fr/*.jpg")); per = 20
for s in range(0, len(fs), per):
    g = fs[s:s + per]; im = Image.new("RGB", (5 * 480, 4 * 270), "black"); d = ImageDraw.Draw(im)
    for i, f in enumerate(g):
        x, y = (i % 5) * 480, (i // 5) * 270; im.paste(Image.open(f), (x, y)); t = int(T0) + s + i
        d.rectangle([x, y, x + 70, y + 18], fill="black"); d.text((x + 3, y + 3), f"{t // 60}:{t % 60:02d}", fill="yellow")
    im.save(f"{OUT}/sheet_{s // per + 1:02d}_{int(T0) + s}s-{int(T0) + s + len(g) - 1}s.jpg", quality=80)
W = json.load(open(os.path.join(HERE, "words.json"))); segs = {j["file"]: j for j in json.load(open(os.path.join(HERE, "segs.json")))}
lemo = {j["file"]: j for j in json.load(open(os.path.join(HERE, "lemo_jobs.json")))}
L = [f"# Material for review: {T0:.0f}-{T1:.0f} s of a YouTube documentary (draft)", "",
     "Channel: Fleet's End, faceless naval-history documentaries (14-24 min), AI narration, public-domain imagery only. Video: USS Yorktown (CV-5), title \"Nobody Is Allowed to Touch This Aircraft Carrier. Here's Why\" (14:06). Story: one bomb at the Coral Sea (8 May 1942), patched at Pearl Harbor in about 72 hours, three bombs and two torpedoes at Midway (4 June), abandoned, a salvage party went back, I-168 torpedoed her and the destroyer Hammann alongside (6 June; 81 of Hammann's 241 men died), she sank 7 June; found 1998 more than three miles down; 2025 NOAA robot looked into her hangar; protected by the Sunken Military Craft Act (2004), a site of extraordinary character, inside Papahanaumokuakea. Rules: NO wreck imagery of any kind (the present day is animation + official documents); stand-in film labelled ILLUSTRATIVE / NOT IDENTIFIED; Ford's film shows Midway island / Hornet, never claimed as Yorktown; no photos of the dead; no explosion or sinking sound; the Hammann loss and the sinking get music silences; red never marks the dead.",
     "House style (owner-locked, do not critique the style itself, only how well it is executed): Oswald type, navy/cyan line art with one red accent, documentary 3D maps pre-rendered, labels on every film/photo (ILLUSTRATIVE when not this ship/event), neutral B&W grade on archive film. Sound rules (owner): NO sound effect on every cut (that is short-form style), effects only on moments that earn one; no drone or waves bed; projector bed under archive film only; one quiet music bed under the whole film with 2-3 planned silences.",
     "", "## Narration (start s, sentence)", ""]
line = ""; t0 = None
for x in W:
    if x["start"] < T0 - 0.5 or x["start"] > T1: continue
    if t0 is None: t0 = x["start"]
    line += x["w"] + " "
    if x["w"].endswith((".", "?")): L.append(f"- {t0:6.1f}  {line.strip()}"); line = ""; t0 = None
L += ["", "## Shot list (start s, length s, type, label / what it is)", ""]
cnt = Counter()
for p in sorted(glob.glob(os.path.join(FULL, "chapter", "c0*.json"))):
    ch = json.load(open(p)); sh = ch["shots"]; off = ch["audio_offset"]; st = [float(s["start"][1:]) for s in sh] + [ch["duration"]]
    for i, s in enumerate(sh):
        a = off + st[i]; d = st[i + 1] - st[i]
        if a + d < T0 or a > T1: continue
        f = (s.get("clip") or {}).get("file") or ""; tp = s["template"]; j = segs.get(f); pr = s.get("params") or {}
        if f.startswith("p_"): kind, cat = "3D documentary map flight (NASA satellite terrain, banner, pins, dashed track)", "map"
        elif f.startswith("l_"): kind, cat = f"ANIMATION/SCHEMATIC line-art scene '{lemo[f]['scene']}' " + json.dumps({k: v for k, v in lemo[f]['p'].items() if k in ('title', 'label', 'kicker', 'banner', 'head', 'big', 'block_text', 'end', 'items', 'cards')}, ensure_ascii=False)[:300], "animation"
        elif j and j["kind"] == "photo": kind, cat = "still photo, slow push", "still photo"
        else: kind, cat = "archive/Navy film (moving)", "film"
        extra = {"kinetic": " + kinetic type: " + " / ".join(l["text"] for l in pr.get("lines", [])), "number_clip": f" + big number {pr.get('number')} ({pr.get('kicker')}) landing on its word",
                 "lower_third": f" + lower third {pr.get('kicker')} / {pr.get('text')}", "action_clip": " + punch-in, shake and flash on the explosion"}.get(tp, "")
        what = (j or {}).get("label") or s.get("tag") or ""
        cnt[cat] += d; L.append(f"- {a:6.1f}  {d:4.1f}s  {kind}{extra} | {what}")
tot = sum(cnt.values()) or 1
L += ["", "Screen time by type: " + ", ".join(f"{k} {v / tot * 100:.0f}%" for k, v in cnt.most_common())]
sp = os.path.join(HERE, "sfx_placed.json")
if os.path.exists(sp):
    L += ["", "## Sound effects placed (time s, role, note)", ""] + [f"- {c['event']:6.1f}  {c['role']}  {c['note']}" for c in json.load(open(sp))["cues"] if T0 <= c["event"] <= T1]
L += ["", "Frame sheets: sheet_NN_*.jpg, one frame per second, time stamped top-left (m:ss). The video file itself is " + os.path.basename(VID) + "."]
open(OUT + "/BRIEF.md", "w").write("\n".join(L) + "\n"); print(OUT, len(fs), "frames")
