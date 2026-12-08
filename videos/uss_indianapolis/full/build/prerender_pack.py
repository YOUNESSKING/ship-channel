"""Pre-render check pack (V8 brief step 6): per chapter, one contact sheet of every shot (a still from its source: the Lemo frame-check
middle frame, the film source frame at the cut's start, the photo itself, or a note for maps) captioned with start time, length, type and
the words spoken under it; plus SHOTS.md (narration words per shot, labels, card times vs word times). Out: ../prerender_check/"""
import glob, json, os, re, subprocess
from PIL import Image, ImageDraw, ImageFont
Image.MAX_IMAGE_PIXELS = None
HERE = os.path.dirname(os.path.abspath(__file__)); FULL = os.path.dirname(HERE); V = os.path.dirname(FULL); OUT = os.path.join(FULL, "prerender_check"); os.makedirs(OUT, exist_ok=True)
W = json.load(open(os.path.join(HERE, "words.json"))); segs = {j["file"]: j for j in json.load(open(os.path.join(HERE, "segs.json")))}
lem = {j["file"]: j for j in json.load(open(os.path.join(HERE, "lemo_jobs.json")))}
FT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 15)
def words(a, b): return " ".join(x["w"] for x in W if a - 0.05 <= x["start"] < b)
def still(f, s, ck=None):
    """prefer the cut / rendered segment (frame at 70 %: after cards and labels have landed); maps: p_<ck>_<sid>.mp4"""
    g = f or (f"p_{ck}_{s['id']}.mp4" if ck else "")
    p = os.path.join(FULL, "segments", g)
    if g and os.path.exists(p):
        r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p], capture_output=True, text=True)
        try: d = float(r.stdout.strip())
        except ValueError: d = None
    if g and os.path.exists(p) and d:
        tmp = os.path.join(OUT, "_s.jpg"); subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(d * 0.7), "-i", p, "-frames:v", "1", tmp])
        if os.path.exists(tmp): return Image.open(tmp)
    if f in lem:
        p = os.path.join(HERE, "framecheck", f.replace(".mp4", "") + "_1.jpg"); return Image.open(p) if os.path.exists(p) else None
    j = segs.get(f)
    if not j: return None
    if j["kind"] == "photo": return Image.open(os.path.join(V, "footage/src/photos", j["src"]))
    src = os.path.join(V, "footage/src/film", j["src"]); tmp = os.path.join(OUT, "_f.jpg")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(j["ss"] + 0.5), "-i", src, "-frames:v", "1", tmp]); return Image.open(tmp) if os.path.exists(tmp) else None
md = ["# Pre-render shot list (USS Indianapolis)", ""]
for p in sorted(glob.glob(os.path.join(FULL, "chapter", "c0*.json"))):
    ch = json.load(open(p)); sh = ch["shots"]; off = ch["audio_offset"]; st = [float(s["start"][1:]) for s in sh] + [ch["duration"]]
    tiles = []; md += [f"## {ch['key']} {ch['title']}", ""]
    for i, s in enumerate(sh):
        f = (s.get("clip") or {}).get("file") or ""; a = off + st[i]; b = off + st[i + 1]; t = s["template"]
        kind = "ANIM " + lem[f]["scene"] if f in lem else "MAP" if t == "three_scene" else (segs.get(f) or {}).get("kind", "?")
        if t in ("kinetic", "number_clip"): kind = "TEXT over " + kind
        lab = (segs.get(f) or {}).get("label", "") or s.get("tag", "")
        extra = ""
        if f in lem:
            pr = lem[f]["p"]; tm = {k: v for k, v in pr.items() if isinstance(v, (int, float)) and k.endswith("at")}
            items = [(c.get("text") or c.get("tag") or c.get("label") or c.get("year"), c.get("at")) for k in ("cards", "items", "mines", "callouts", "labels", "lit") for c in (pr.get(k) or []) if isinstance(c, dict)]
            extra = f" params: title={pr.get('title', '')!r} kicker={pr.get('kicker', '')!r} timed={tm} items={items}"[:600]
        if t in ("kinetic", "number_clip"): extra += " text: " + json.dumps(s.get("params"), ensure_ascii=False)[:300]
        if t == "three_scene": extra = " map: " + json.dumps([x.get("text") for x in s["params"]["pins"]], ensure_ascii=False) + " banner/pins times: " + json.dumps(s["params"]["opts"].get("pins"))[:300]
        wd = words(a, b)
        md.append(f"- **{s['id']}** {a:6.1f}-{b:6.1f} ({b - a:.1f}s) {kind} | label: {lab} | words: \"{wd}\"{extra}")
        im = still(f, s, ch['key'])
        tile = Image.new("RGB", (480, 330), "black")
        if im: im = im.convert("RGB"); im.thumbnail((480, 270)); tile.paste(im, ((480 - im.width) // 2, 0))
        else: ImageDraw.Draw(tile).text((10, 120), kind, fill="white", font=FT)
        d = ImageDraw.Draw(tile); d.text((4, 274), f"{s['id']} {a:.1f}s +{b - a:.1f} {kind[:28]}", fill="yellow", font=FT); d.text((4, 292), wd[:60], fill="white", font=FT); d.text((4, 310), wd[60:120], fill="white", font=FT)
        tiles.append(tile)
    for n in range(0, len(tiles), 16):
        sheet = Image.new("RGB", (4 * 480, 4 * 330)); [sheet.paste(t, ((k % 4) * 480, (k // 4) * 330)) for k, t in enumerate(tiles[n:n + 16])]
        sheet.save(os.path.join(OUT, f"{ch['key']}_{n // 16 + 1}.jpg"), quality=80)
    md.append("")
open(os.path.join(OUT, "SHOTS.md"), "w").write("\n".join(md) + "\n"); print("pack ok", len(md))
