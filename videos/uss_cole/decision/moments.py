"""USS Maine animation decision sheet (QUALITY_SYSTEM 2a point 9): every animation moment, 2 candidate looks, one still each.
python3 moments.py [mNN ...] -> stills/<id>_A.jpg, _B.jpg + moments.json. Looks: line = cyan line art on navy (cutaway / plan / depth),
paper = ink on a paper chart (cofferdam, bars), board = evidence board over a dimmed photo, case = dated case file, tele = telestrator
over a real photo / timeline rail, dawn = silhouette on a dawn band, count = memorial count, light = archive light table.
Photo assets come from footage/footage.json stems (PHOTOS below); a missing photo falls back to the navy sheet."""
import json, os, shutil, subprocess, urllib.parse
H = os.path.dirname(os.path.abspath(__file__)); V = os.path.dirname(H); LEMO = os.path.join(V, "lemo"); PH = os.path.join(V, "footage/src/photos")
LIB = "/home/user/lemomo-ai/lemo-opuscar"; OUT = os.path.join(H, "stills"); os.makedirs(OUT, exist_ok=True)
PHOTOS = json.load(open(os.path.join(H, "photos.json"))) if os.path.exists(os.path.join(H, "photos.json")) else {}
ph = lambda k: PHOTOS.get(k, k + ".jpg")
def c(scene, look, t, p, assets=None): return dict(scene=scene, look=look, t=t, p=p, assets=assets or {})
MINES2 = [dict(x=252, at=0.4, text="1898: FRAME 18", sub="SAMPSON COURT", dx=110), dict(x=206, at=1.4, text="1911: FRAMES 28-31", sub="VREELAND BOARD", dx=-110)]
FOUR = [dict(date="MAR 1898", tag="SAMPSON COURT (NAVY)", lines=["A MINE,", "AT FRAME 18"]), dict(date="DEC 1911", tag="VREELAND BOARD (NAVY)", lines=["A MINE,", "FRAMES 28-31"]),
        dict(date="1976", tag="RICKOVER (NAVY HISTORY DIV.)", lines=["NO EVIDENCE", "OF A MINE"], red=True), dict(date="1998", tag="NATIONAL GEOGRAPHIC", lines=["INCONCLUSIVE"])]
M = [
 ("m01", "c01 hook", "two tall stone columns hold up nothing; an eagle stood on top until 1961",
  c("maine-tele", "tele", 1.6, dict(items=[], span=None, circle=dict(cx=960, cy=330, rx=230, ry=150, at=0.2), title="THE EAGLE, PULLED DOWN IN 1961", ph="USS MAINE MONUMENT, HAVANA"), {"bg.jpg": ph("monument")}),
  c("maine-tele", "tele", 3.0, dict(y0=1895, y1=1965, items=[dict(year=1898, label="SHE BLOWS UP", at=0.2), dict(year=1925, label="MONUMENT BUILT", at=0.9), dict(year=1961, label="EAGLE PULLED DOWN", at=1.6, red=True)], span=None, title="", ph=""), {"bg.jpg": ph("monument")})),
 ("m02", "c01 hook / c03", "two hundred and sixty-six men died; of about 350, only two officers",
  c("maine-count", "count", 4.0, dict(n=266, at=0.1, rate=120, big="266", big_at=2.4, sub="DEAD · USS MAINE, 1898", kicker="ANIMATION · ONE MARK PER MAN · U.S. NAVY FIGURES"), {"bg.jpg": ph("wreck1898")}),
  c("maine-bars", "paper", 3.5, dict(title="WHO DIED ON THE MAINE", kicker="U.S. NAVY FIGURES (RICKOVER, 1976)", items=[dict(label="SAILORS AND MARINES", value=264, at=0.2, hero=True, text="264"), dict(label="OFFICERS", value=2, at=1.0, text="2")], big="", big_at=9), {"bg.jpg": ph("wreck1898")})),
 ("m03", "c01 hook / c05", "a wall of steel around the wreck: twenty cylinders, fifty feet across",
  c("maine-coffer", "paper", 3.4, dict(mode="plan", drive_at=0.2, drive_dur=2.6, title="THE COFFERDAM, 1910-11", kicker="ANIMATION · SCHEMATIC · ARMY CORPS OF ENGINEERS")),
  c("maine-coffer", "line", 3.4, dict(mode="plan", theme="line", drive_at=0.2, drive_dur=2.6, title="THE COFFERDAM, 1910-11", kicker="ANIMATION · SCHEMATIC · ARMY CORPS OF ENGINEERS"))),
 ("m04", "c01 hook / c05", "two Navy boards blamed a mine, in two different places",
  c("maine-cut", "line", 2.6, dict(mines=MINES2, zoom=1, title="TWO BOARDS, TWO MINES", kicker="ANIMATION · SCHEMATIC · POSITIONS APPROXIMATE")),
  c("maine-board", "board", 3.0, dict(head="WHERE WAS THE MINE? ", head_red="", cards=[dict(tag="SAMPSON COURT, 1898", at=0.2, kind="quote", lines=["“at about", "frame 18”"]), dict(tag="VREELAND BOARD, 1911", at=1.4, kind="quote", lines=["“not in the vicinity", "of frame 18”"])], verdict="", verdict_at=9), {"bg.jpg": ph("cofferdam"),})),
 ("m05", "c01 hook / c08", "today she lies more than three thousand feet down",
  c("maine-depth", "line", 4.5, dict(sink_at=0.3, sink_dur=3, floor=3500, to=3500, unit2="≈ TWO-THIRDS OF A MILE (AP, 2000)", marks=[dict(ft=37, label="HAVANA HARBOUR, 1898: ~37 FT", at=0.2)], title="", kicker="ANIMATION · SCHEMATIC · DEPTH APPROXIMATE")),
  c("maine-eras", "dawn", 2.5, dict(eras=[dict(year="3,000+ FT", text="DOWN, A FEW MILES OFF HAVANA", at=0.2, red=True)], kicker="SCHEMATIC · USS MAINE"))),
 ("m06", "c02", "coal bunkers right against the magazines; a single steel wall",
  c("maine-cut", "line", 3.2, dict(zoom=1.9, zoom_at=0.6, fx=205, lit=[dict(id="a16", at=1.0, v=0.2), dict(id="mag6", at=1.4, v=0.2)], labels=[dict(id="a16", at=1.0, text="COAL", dx=-30), dict(id="mag6", at=1.4, text="POWDER", dx=30)], wall=dict(x=200, at=1.8, text="ONE STEEL WALL"), title="ONE STEEL WALL", kicker="ANIMATION · SCHEMATIC · POSITIONS APPROXIMATE")),
  c("maine-plan", "line", 3.0, dict(hl=0, callouts=[dict(text="COAL", x=205, y=-8, at=0.5, up=180), dict(text="POWDER", x=226, y=-12, at=1.0, up=260)], title="USS MAINE", kicker="SCHEMATIC · SIDE VIEW"))),
 ("m07", "c02", "four ten-inch guns in two turrets, set diagonally",
  c("maine-plan", "line", 3.0, dict(view="top", hl=3, hl_at=0.9, callouts=[dict(text="FORWARD TURRET, STARBOARD", x=196, y=22, at=1.0), dict(text="AFTER TURRET, PORT", x=118, y=-22, at=1.4)], title="FOUR 10-INCH GUNS, SET DIAGONALLY", kicker="SCHEMATIC · SEEN FROM ABOVE")),
  c("maine-eras", "dawn", 2.5, dict(eras=[dict(year="1895", text="FOUR 10-INCH GUNS, TWO TURRETS", at=0.2)], kicker="SCHEMATIC · USS MAINE"))),
 ("m08", "c03", "the forward magazines went up",
  c("maine-cut", "line", 2.4, dict(lit=[dict(id="mag10", at=0.3), dict(id="mag6", at=0.3)], labels=[dict(id="mag10", at=0.4, text="FORWARD MAGAZINES", dx=-20)], title="9:40 PM, 15 FEBRUARY 1898", kicker="ANIMATION · SCHEMATIC · POSITIONS APPROXIMATE")),
  c("maine-plan", "line", 2.4, dict(hl=0, callouts=[dict(text="THE BOW", x=280, y=5, at=0.3, up=200)], title="9:40 PM, 15 FEBRUARY 1898", kicker="SCHEMATIC · SIDE VIEW"))),
 ("m09", "c04", "the court: a mine under the bottom at about frame 18",
  c("maine-cut", "line", 2.0, dict(mines=[dict(x=252, at=0.3, text="“ABOUT FRAME 18”", sub="SAMPSON COURT, 21 MAR 1898")], title="THE NAVY COURT, 1898", kicker="ANIMATION · SCHEMATIC · POSITIONS APPROXIMATE")),
  c("maine-board", "board", 2.4, dict(head="THE NAVY COURT, 1898 ", head_red="", cards=[dict(tag="SAMPSON COURT, 21 MAR 1898", at=0.2, kind="quote", lines=["“a mine situated under", "the bottom of the ship", "at about frame 18”"])], verdict="", verdict_at=9), {"bg.jpg": ph("court")})),
 ("m10", "c04", "unable to obtain evidence fixing the responsibility",
  c("maine-board", "board", 2.4, dict(head="WHO DID IT? ", head_red="", cards=[dict(tag="SAMPSON COURT, 1898", at=0.2, kind="quote", lines=["“unable to obtain", "evidence fixing the", "responsibility”"])], verdict="NOBODY NAMED", verdict_at=1.8), {"bg.jpg": ph("court")}),
  c("maine-case", "case", 2.4, dict(focus=0, cards=[dict(date="21 MAR 1898", tag="SAMPSON COURT (NAVY)", lines=["A MINE.", "NOBODY NAMED."], red=True)], title="THE VERDICT", kicker="SOURCE: COURT OF INQUIRY REPORT, 1898"), {"img0.jpg": ph("court")})),
 ("m11", "c04", "Congress declared war; in under four months, an empire",
  c("maine-tele", "tele", 3.4, dict(y0=1898.0, y1=1899.2, items=[dict(year=1898.12, text="FEB", label="SHE BLOWS UP", at=0.2), dict(year=1898.31, text="APR", label="WAR", at=0.8, red=True), dict(year=1898.61, text="AUG", label="CEASE-FIRE", at=1.4), dict(year=1898.94, text="DEC", label="TREATY OF PARIS", at=2.0)], span=None, title="1898", ph=""), {"bg.jpg": ph("war")}),
  c("maine-eras", "dawn", 2.5, dict(eras=[dict(year="1898", text="WAR WITH SPAIN", at=0.2, red=True)], kicker="SCHEMATIC · USS MAINE"))),
 ("m12", "c05", "the pumps: about a foot every four hours",
  c("maine-coffer", "paper", 3.6, dict(mode="side", drive_at=-2, drive_dur=0.1, pump_at=0.3, pump_dur=3.0, low=4, title="PUMPING OUT, 1911", kicker="ANIMATION · SCHEMATIC · ABOUT 1 FT EVERY 4 HOURS")),
  c("maine-depth", "line", 3.5, dict(max=40, to=37, sink_at=0.2, sink_dur=3, unit2="", marks=[], title="PUMPING OUT, 1911", kicker="ANIMATION · SCHEMATIC"))),
 ("m13", "c05", "Vreeland: not in the vicinity of frame 18 ... between frames 28 and 31",
  c("maine-cut", "line", 2.8, dict(mines=MINES2, title="THE SECOND BOARD, 1911", kicker="ANIMATION · SCHEMATIC · POSITIONS APPROXIMATE")),
  c("maine-board", "board", 3.0, dict(head="THE SECOND BOARD, 1911 ", head_red="", cards=[dict(tag="VREELAND BOARD, DEC 1911", at=0.2, kind="quote", lines=["“not in the vicinity", "of frame 18”"]), dict(tag="VREELAND BOARD, DEC 1911", at=1.4, kind="quote", lines=["“between frames", "28 and 31”"])], verdict="", verdict_at=9), {"bg.jpg": ph("cofferdam")})),
 ("m14", "c06", "about four miles out, in about six hundred fathoms",
  c("maine-depth", "line", 4.0, dict(max=4000, to=3600, sink_at=0.2, sink_dur=3, unit2="600 FATHOMS (RICKOVER)", marks=[], title="16 MARCH 1912", kicker="ANIMATION · SCHEMATIC · ABOUT 4 MILES OFF HAVANA")),
  c("maine-eras", "dawn", 2.5, dict(eras=[dict(year="1912", text="SUNK AGAIN, ON PURPOSE", at=0.2, red=True)], kicker="SCHEMATIC · USS MAINE"))),
 ("m15", "c07", "bunker A-16 against the reserve magazine; a quarter-inch plate",
  c("maine-cut", "line", 4.6, dict(zoom=2.0, zoom_at=0.3, fx=205, labels=[dict(id="a16", at=0.6, text="COAL BUNKER A-16", dx=-40), dict(id="mag6", at=0.9, text="6-INCH RESERVE MAGAZINE", dx=40, dy=40)], fire=dict(at=1.4, dur=2.0, text="FIRE?"), wall=dict(x=200, at=1.0, text="≈ 1/4-INCH PLATE"), title="RICKOVER, 1976", kicker="ANIMATION · SCHEMATIC · AFTER HANSEN AND PRICE")),
  c("maine-board", "board", 3.0, dict(head="RICKOVER, 1976 ", head_red="", cards=[dict(tag="HOW THE BATTLESHIP MAINE WAS DESTROYED", at=0.2, kind="quote", lines=["“There is no evidence", "that a mine destroyed", "the Maine.”"])], verdict="", verdict_at=9), {"bg.jpg": ph("rickover")})),
 ("m16", "c07", "more than twenty coal bunker fires on US warships, 1894-1908",
  c("maine-tele", "tele", 3.4, dict(y0=1893, y1=1909, items=[dict(year=1894, label="", at=0.2), dict(year=1898, label="MAINE", at=0.8, red=True), dict(year=1908, label="", at=1.4)], span={"from": 1894, "to": 1908, "at": 2.0, "text": "20+ BUNKER FIRES"}, title="COAL BUNKER FIRES, U.S. WARSHIPS", ph="SOURCE: RICKOVER, 1976, APPENDIX A"), {"bg.jpg": ph("coal")}),
  c("maine-bars", "paper", 3.0, dict(title="COAL BUNKER FIRES, 1894-1908", kicker="U.S. WARSHIPS · RICKOVER, 1976", items=[dict(label="REPORTED FIRES", value=20, at=0.2, hero=True, text="20+")], big="", big_at=9), {"bg.jpg": ph("coal")})),
 ("m17", "c08", "Four investigations. Two said mine. One said fire. One said either.",
  c("maine-case", "case", 3.0, dict(focus=3, from_=2, cards=FOUR, title="FOUR INVESTIGATIONS", kicker="SOURCES: NAVY 1898, 1911, 1976 · NATIONAL GEOGRAPHIC 1998"), {"img0.jpg": ph("court"), "img1.jpg": ph("cofferdam"), "img2.jpg": ph("rickover"), "img3.jpg": ph("wreck1898")}),
  c("maine-board", "board", 4.0, dict(head="WHAT SANK HER? ", head_red="", cards=[dict(tag="NAVY, 1898 + 1911", at=0.2, kind="number", lines=["MINE", "two boards, two places"]), dict(tag="RICKOVER, 1976", at=1.2, kind="number", lines=["FIRE?", "coal bunker A-16"], red=True), dict(tag="NAT. GEOGRAPHIC, 1998", at=2.2, kind="number", lines=["EITHER", "inconclusive"])], verdict="", verdict_at=9), {"bg.jpg": ph("wreck1898")})),
 ("m18", "c08", "Because... because... and underneath even that (answer recap)",
  c("maine-light", "light", 3.6, dict(ticks=[0.3, 1.0, 1.7, 2.4, 3.0], title="WHY SHE IS STILL DOWN THERE", kicker="THE EVIDENCE, ONE MORE TIME", cards=[dict(label="SUNK ON PURPOSE", cap="16 MARCH 1912"), dict(label="EVIDENCE ABOARD", cap="THE COFFERDAM, 1911"), dict(label="FOUR ANSWERS", cap="1898 · 1911 · 1976 · 1998"), dict(label="CUBAN WATERS", cap="HAVANA HARBOUR"), dict(label="NO U.S. SURVEY", cap="AS FAR AS PUBLIC RECORDS SHOW")]), {f"img{i}.jpg": ph(k) for i, k in enumerate(["scuttle", "cofferdam", "court", "havana", "wreck1898"])}),
  c("maine-board", "board", 3.6, dict(head="WHY SHE IS STILL DOWN THERE ", head_red="", cards=[dict(tag="1912", at=0.2, kind="number", lines=["SUNK", "on purpose"]), dict(tag="1898-1998", at=1.2, kind="number", lines=["4", "different answers"]), dict(tag="TODAY", at=2.2, kind="number", lines=["CUBA", "her waters"], red=True)], verdict="", verdict_at=9), {"bg.jpg": ph("havana")})),
]
def render(cand, name):
    d = os.path.join(LEMO, cand["scene"])
    for k in ("bg.jpg", "img0.jpg", "img1.jpg", "img2.jpg", "img3.jpg", "img4.jpg"):
        if os.path.exists(os.path.join(d, k)): os.remove(os.path.join(d, k))
    for k, v in cand["assets"].items():
        if os.path.exists(os.path.join(PH, v)): shutil.copy(os.path.join(PH, v), os.path.join(d, k))
    p = dict(cand["p"])
    if "from_" in p: p["from"] = p.pop("from_")
    p.setdefault("dur", max(5, cand["t"] + 1))
    q = "p=" + urllib.parse.quote(json.dumps(p))
    r = subprocess.run(["node", "core/render/still.mjs", d, str(cand["t"]), "--q", q, "--prefix", name + "_", "--out", OUT], cwd=LIB, capture_output=True, text=True)
    src = [l.split()[0] for l in r.stdout.splitlines() if l.startswith(OUT)]
    if r.returncode or not src: print("FAIL", name, r.stderr[-400:]); return None
    os.replace(src[0], os.path.join(OUT, name + ".jpg")); return name + ".jpg"
if __name__ == "__main__":
    import sys; only = sys.argv[1:]; rows = []
    for mid, ch, words, a, b in M:
        if not only or mid in only: render(a, mid + "_A"); render(b, mid + "_B")
        rows.append(dict(id=mid, ch=ch, words=words, A=dict(look=a["look"], scene=a["scene"]), B=dict(look=b["look"], scene=b["scene"])))
    json.dump(rows, open(os.path.join(H, "moments.json"), "w"), indent=1)
    open(os.path.join(H, "MOMENTS.txt"), "w").write("\n".join(f"{r['id']} | {r['ch']} | {r['words']} | A: {r['A']['look']} {r['A']['scene']} | B: {r['B']['look']} {r['B']['scene']}" for r in rows) + "\n")
    print(len(rows), "moments")
