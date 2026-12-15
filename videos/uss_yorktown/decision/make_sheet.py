"""USS Yorktown: build the owner's decision page (QUALITY_SYSTEM 2a point 9) from moments.json + critic1.json + critic2.json.
Ties: the critic who scored "proves the words" higher wins; still tied -> look A (the existing / first look). Out: sheet.html + picks.json"""
import html, json, os
H = os.path.dirname(os.path.abspath(__file__))
M = json.load(open(os.path.join(H, "moments.json")))
C1 = {p["id"]: p for p in json.load(open(os.path.join(H, "critic1.json")))["picks"]}
C2 = {p["id"]: p for p in json.load(open(os.path.join(H, "critic2.json")))["picks"]}
LOOK = {"chart": "Paper chart (Natural Earth)", "depth": "Depth section to scale", "list": "Cross-section from astern (list)", "silhouettes": "Silhouettes on a dark horizon", "periscope": "Periscope view", "top": "Top view (line art)", "case": "Case file card", "line": "Line-art plan (cyan on navy)", "paper": "Paper chart / drafting sheet", "cut": "Line-art cutaway (cyan on navy)",
        "board": "Evidence board over photo", "case": "Case file (dated cards)", "tele": "Telestrator over a real photo", "light": "Archive light table",
        "count": "Memorial count over photo", "bars": "Paper bar chart over photo", "route": "Paper Pacific chart (route)",
        "top": "Night chart from above", "top-paper": "Paper chart from above",
        "sink": "Line-art sinking timeline", "sink-paper": "Paper sinking timeline",
        "night": "Night horizon (the view from I-58)", "night-scope": "Night horizon through a periscope",
        "depth": "Depth cutaway (to scale)", "scale": "Scale sheet (one scale)"}
picks, rows, dis = [], [], []
for m in M:
    a, b = C1.get(m["id"], {}), C2.get(m["id"], {})
    pa, pb = a.get("pick"), b.get("pick")
    if pa == pb: final, how = pa, "both critics"
    else:
        wa = a.get("scores", {}).get(pa, {}).get("words", 0); wb = b.get("scores", {}).get(pb, {}).get("words", 0)
        final = pa if wa > wb else pb if wb > wa else "A"; how = "critics split: tie rule (higher 'proves the words' score" + (")" if wa != wb else ", then look A)")
        dis.append(m["id"])
    picks.append(dict(id=m["id"], pick=final, look=m[final]["look"], scene=m[final]["scene"], how=how, c1=pa, c2=pb))
    def fig(s):
        lk = m[s]["look"]; sel = " sel" if s == final else ""
        badge = "".join(f'<span class="b">{n}</span>' for n, p in (("Critic 1", pa), ("Critic 2", pb)) if p == s)
        return f'<figure class="c{sel}"><img src="stills/{m["id"]}_{s}.jpg" alt="{html.escape(LOOK[lk])}" loading="lazy"><figcaption><strong>{s} · {html.escape(LOOK[lk])}</strong>{badge}</figcaption></figure>'
    notes = " ".join(html.escape(x) for x in (a.get("why", ""), b.get("why", "")) if x)
    rows.append(f'<section class="row{" split" if m["id"] in dis else ""}" id="{m["id"]}"><div class="meta"><span class="id">{m["id"].upper()}</span><span class="ch">{html.escape(m["ch"])}</span>'
                f'<p class="w">“{html.escape(m["words"])}”</p><p class="how">{"<b>Your call.</b> " if m["id"] in dis else ""}Pick: <b>{final}</b> ({html.escape(how)})</p>'
                f'<details><summary>Critics’ reasons</summary><p>{notes}</p></details></div><div class="pair">{fig("A")}{fig("B")}</div></section>')
json.dump(picks, open(os.path.join(H, "picks.json"), "w"), indent=1)
looks = sorted({p["look"] for p in picks})
page = f"""<title>Yorktown Animation Picks</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Oswald:wght@500;700&family=Inter:wght@400;600&display=swap" rel="stylesheet">
<style>
/* VOICE work: an editor's contact sheet for one video
   IDEA a film editor's light box: pairs of frames, the chosen frame marked in grease-pencil red
   PICTURE the stills themselves, large, A beside B
   COLOUR navy ground #0B1A2C, ice ink, steel, brand red #D9572B marks the pick
   TYPE Oswald (the channel's face) for heads, Inter for notes
   LAYOUT title + finding band, then one row per moment: words left, two stills right; phone: words, then stills stacked */
:root{{color-scheme:dark;--bg:#0B1A2C;--bg2:#12304A;--ink:#CFE8F2;--soft:#7FA6BA;--red:#D9572B;--line:#9FDCF0}}
*{{box-sizing:border-box;min-width:0}}
body{{background:var(--bg);color:var(--ink);font:16px/1.55 Inter,system-ui,sans-serif;overflow-x:clip;margin:0}}
.band{{padding-block:clamp(24px,4vw,56px);padding-left:max(5vw,16px,env(safe-area-inset-left,0px));padding-right:max(5vw,16px,env(safe-area-inset-right,0px))}}
.wrap{{max-width:1240px;margin:0 auto}}
h1{{font:700 clamp(32px,4.5vw,52px)/1.05 Oswald,Impact,sans-serif;letter-spacing:-.01em;margin:0 0 12px}}
.lead{{font-size:18px;max-width:62ch;margin:0 0 20px}}
.stats{{display:grid;grid-template-columns:repeat(auto-fit,minmax(10em,1fr));gap:12px;margin:0 0 8px}}
.stat{{background:var(--bg2);padding:14px 16px;border-left:4px solid var(--line)}}
.stat b{{display:block;font:700 34px/1 Oswald,sans-serif}}.stat.r{{border-color:var(--red)}}.stat.r b{{color:var(--red)}}
.stat span{{color:var(--soft);font-size:14px}}
.row{{display:grid;grid-template-columns:minmax(0,300px) minmax(0,1fr);gap:24px;padding-block:22px;border-top:1px solid #1d3d5a}}
.row.split{{background:linear-gradient(90deg,rgba(217,87,43,.10),transparent 60%)}}
.id{{font:700 28px Oswald,sans-serif;color:var(--line);margin-right:10px}}.ch{{color:var(--soft);font-size:14px}}
.w{{font:500 20px/1.3 Oswald,sans-serif;margin:8px 0}}.how{{color:var(--soft);font-size:15px;margin:0 0 6px}}.how b{{color:var(--ink)}}.split .how b:first-child{{color:var(--red)}}
details{{font-size:14px;color:var(--soft)}}summary{{cursor:pointer}}
.pair{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:14px}}
figure{{margin:0;border:3px solid transparent;background:#08131f}}figure.sel{{border-color:var(--red)}}
figure img{{display:block;width:100%;aspect-ratio:16/9;object-fit:cover}}
figcaption{{padding:8px 10px;font-size:14px;display:flex;flex-wrap:wrap;gap:6px;align-items:center}}
.b{{background:var(--red);color:#fff;font-size:12px;padding:2px 6px;border-radius:2px}}
@media(max-width:820px){{.row{{grid-template-columns:minmax(0,1fr)}}}}
@media(max-width:520px){{.pair{{grid-template-columns:minmax(0,1fr)}}}}
</style>
<header class="band"><div class="wrap">
<h1>USS Yorktown: animation looks, critics’ picks</h1>
<p class="lead">{len(M)} animation moments, two looks each. Red frame = the pick. The critics agreed on {len(M) - len(dis)} of {len(M)}; {"rows marked <b>Your call</b> are the only ones that need your answer" if dis else "nothing needs your answer unless you disagree"}.</p>
<div class="stats"><div class="stat"><b>{len(M)}</b><span>moments</span></div><div class="stat"><b>{len(looks)}</b><span>different looks picked (rule: 4+)</span></div>
<div class="stat r"><b>{len(dis)}</b><span>split rows ({", ".join(d.upper() for d in dis) or "none"})</span></div></div>
<p class="how">Looks picked: {html.escape(", ".join(LOOK[l] for l in looks))}. Blue Marble map flights are the locked style and are not on this sheet; the paper Pacific charts here are animation candidates.</p>
</div></header>
<main class="band" style="padding-top:0"><div class="wrap">{"".join(rows)}</div></main>
"""
open(os.path.join(H, "sheet.html"), "w").write(page)
print("looks:", looks, "split:", dis)
