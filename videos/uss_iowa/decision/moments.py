"""Animation decision sheet (QUALITY_SYSTEM 2a point 9): every animation moment, 2 candidate looks, one still each.
python3 moments.py -> stills/<id>_A.jpg, _B.jpg + moments.json. Looks: line = cyan line art on navy (cutaway), paper = ink on paper chart,
board = evidence board over dimmed photo, case = dated case file, tele = telestrator over a real photo, dawn = silhouettes on a dawn band,
light = archive light table, blocks = data-physical. Photos are this video's PD footage (footage/footage.json)."""
import json, os, shutil, subprocess, urllib.parse
H = os.path.dirname(os.path.abspath(__file__)); V = os.path.dirname(H); LEMO = os.path.join(V, "lemo"); PH = os.path.join(V, "footage/src/photos")
LIB = "/home/user/lemomo-ai/lemo-opuscar"; OUT = os.path.join(H, "stills"); os.makedirs(OUT, exist_ok=True)
MUSEUM = "cm_USS_Iowa_forward_turrets_Mar_2023.jpg"; ATSEA = "cm_Flickr_Official_U_S_Navy_Imagery_The_former_USS.jpg"; SMOKE = "nara_6451361.jpg"; BAGS = "nara_6464464.jpg"; KELSO = "cm_DN_SC_92_03081_25206343183.jpg"; NORFOLK = "nara_6444430.jpg"; SENATE = "doc_senate_hearing1990_p1.jpg"
def c(scene, look, t, p, assets=None): return dict(scene=scene, look=look, t=t, p=p, assets=assets or {})
M = [
 ("m01", "c01 hook", "one of her three turrets was never repaired",
  c("iowa-tele", "tele", 1.6, dict(items=[], span=None, circle=dict(cx=1000, cy=700, rx=260, ry=190, at=0.2), title="TURRET TWO: NEVER REPAIRED", ph="USS IOWA MUSEUM, SAN PEDRO, MARCH 2023 · PHOTO CC BY-SA (COMMONS)"), {"bg.jpg": MUSEUM}),
  c("iowa-plan", "line", 3.5, dict(hl=2, hl_at=1.0, callouts=[dict(text="TURRET TWO: NEVER REPAIRED", n=2, at=1.2, up=190)], title="USS IOWA (BB-61)", kicker="SCHEMATIC · SIDE VIEW"))),
 ("m02", "c01 hook / c03", "the cans carried a warning: do not use with 2,700-lb shells",
  c("iowa-board", "board", 3.0, dict(head="THE WARNING ON THE CANS ", head_red="", cards=[dict(tag="SENATE ARMED SERVICES HEARING, 1989", at=0.2, kind="quote", lines=["“Do not use these powder", "bags with 2,700 pound", "projectile.”"], small="READ INTO THE SENATE RECORD, 1989")], verdict="", verdict_at=9), {"bg.jpg": BAGS}),
  c("iowa-scale", "paper", 3.5, dict(items=[dict(kind="bag", label="D846 BAG", sub="WWII POWDER, ≈ 94 LB", at=0.2), dict(kind="shell", label="PRACTICE SHELL", sub="2,700 LB", at=0.6, red=True)], title="“DO NOT USE WITH 2,700 LB PROJECTILES”", kicker="ANIMATION · SCHEMATIC · WARNING READ INTO THE SENATE RECORD", ftpx=95))),
 ("m03", "c01 hook / c06", "on the eighteenth try, they blew up",
  c("iowa-tally", "paper", 4.6, dict(start=0.1, step=0.18, last_at=3.6)),
  c("iowa-rig", "line", 3.0, dict(from_=16, drops_at=[0.4, 1.4, 2.6]))),
 ("m04", "c01 hook / c07", "the official cause is still one word: undetermined",
  c("iowa-case", "case", 3.6, dict(focus=2, cards=[dict(date="SEP 1989", tag="NAVY (MILLIGAN REPORT)", lines=["A WRONGFUL", "INTENTIONAL ACT"]), dict(date="MAY 1990", tag="SANDIA / NAVY TEST", lines=["AN OVERRAM CAN", "IGNITE THE BAGS"]), dict(date="OCT 1991", tag="NAVY (ADM. KELSO)", lines=["NO CLEAR AND", "CONVINCING PROOF"], red=True)], title="THREE ANSWERS", kicker="SOURCES: NAVY, SENATE RECORD, GAO"), {"img0.jpg": NORFOLK, "img1.jpg": SENATE, "img2.jpg": KELSO}),
  c("iowa-board", "board", 4.8, dict(head="THE OFFICIAL CAUSE: ", head_red="", cards=[dict(tag="NAVY, SEP 1989", at=0.2, kind="quote", lines=["“a wrongful", "intentional act”"]), dict(tag="ADM. KELSO, OCT 1991", at=1.4, kind="quote", lines=["“neither... can be", "proven or dismissed”"])], verdict="UNDETERMINED", verdict_at=3.6), {"bg.jpg": KELSO})),
 ("m05", "c01 hook / c08", "Congress ordered the Navy to keep this ship ready for war, broken turret and all",
  c("iowa-eras", "dawn", 2.5, dict(eras=[dict(year="1999", text="CONGRESS PUTS HER BACK ON THE LIST", at=0.2, red=True)], kicker="SCHEMATIC · USS IOWA · TURRET TWO STILL INOPERABLE (GAO, 1999)")),
  c("iowa-tele", "tele", 3.6, dict(y0=1988, y1=2008, items=[dict(year=1990, label="DECOMMISSIONED", at=0.2), dict(year=1995, label="STRUCK", at=0.8), dict(year=1999, label="CONGRESS: KEEP HER", at=1.5, red=True), dict(year=2006, label="STRUCK AGAIN", at=2.2)], span=dict(**{"from": 1999, "to": 2006, "at": 2.8, "text": "READY, NOT REPAIRED"}), title="THE BROKEN SHIP CONGRESS KEPT", ph="SOURCES: GAO/NSIAD-99-62 · FY1999 AND FY2006 DEFENSE LAWS"), {"bg.jpg": ATSEA})),
 ("m06", "c02", "the Navy brought all four Iowa-class battleships back, about $1.7 billion",
  c("iowa-eras", "dawn", 2.5, dict(eras=[dict(year="1984", text="BACK FROM RESERVE · ≈ $1.7B FOR FOUR SHIPS (GAO)", at=0.2)], kicker="SCHEMATIC · USS IOWA (BB-61)")),
  c("iowa-bars", "paper", 3.5, dict(title="BRINGING FOUR BATTLESHIPS BACK, 1980s", kicker="GAO/NSIAD-99-62", items=[dict(label="ALL FOUR IOWA-CLASS", value=1700, at=0.2, hero=True, text="≈ $1.7B")], big="", big_at=9), {"bg.jpg": ATSEA})),
 ("m07", "c02", "a shell of 2,700 pounds, about the weight of a small car",
  c("iowa-scale", "paper", 3.0, dict()),
  c("iowa-scale", "line", 3.0, dict(theme="line"))),
 ("m08", "c02 / c04", "each turret goes down through the ship like a tower, five levels deep",
  c("iowa-section", "line", 3.5, dict(seq=[], hoist_at=-1)),
  c("iowa-section", "paper", 3.5, dict(theme="paper", seq=[], hoist_at=-1))),
 ("m09", "c03", "Turret One misfired; the captain had Turret Two load and fire",
  c("iowa-plan", "line", 3.5, dict(hl=1, hl_at=0.6, callouts=[dict(text="TURRET ONE: MISFIRE", n=1, at=0.6, up=120), dict(text="TURRET TWO: LOAD", n=2, at=1.6, up=260)], title="19 APRIL 1989, MORNING", kicker="SCHEMATIC · SIDE VIEW")),
  c("iowa-tele", "tele", 2.2, dict(items=[], span=None, circle=dict(cx=1000, cy=900, rx=330, ry=150, at=0.2), title="TURRET ONE MISFIRED", ph="ANIMATION OVER PHOTO · USS IOWA, MARCH 2023 (CC BY-SA)"), {"bg.jpg": MUSEUM})),
 ("m10", "c03 / c04", "five bags, not six, behind a 2,700-lb practice shell; breech open",
  c("iowa-breech", "line", 2.4, dict(mode="normal", label="FIVE BAGS, NOT SIX", label_at=1.6)),
  c("iowa-breech", "paper", 2.4, dict(theme="paper", mode="normal", label="FIVE BAGS, NOT SIX", label_at=1.6))),
 ("m11", "c03", "47 killed in the upper turret; about a dozen survived in the magazines below",
  c("iowa-section", "line", 3.6, dict(seq=[dict(id="house", at=0.3), dict(id="pan", at=0.5), dict(id="upper", at=0.7), dict(id="lower", at=0.9), dict(id="annular", at=1.1)], hoist_at=-1, lit_steel=True, counts=[dict(id="upper", text="47", sub="KILLED", at=1.4, red=True), dict(id="mag", text="≈12", sub="SURVIVED", at=2.4)], title="TURRET TWO, 19 APRIL 1989", kicker="ANIMATION · SCHEMATIC · LEVELS APPROX.")),
  c("iowa-count", "count", 3.8, dict(n2=12, n2_at=2.6), {"bg.jpg": "cm_IowaHalfMast.jpg"})),
 ("m12", "c04", "shell rammed fast; powder bags slowly, about 1.5 ft/s",
  c("iowa-bars", "paper", 3.5, dict(title="RAMMER SPEED", kicker="NAVY FIGURES (SECONDARY: NAVWEAPS / THOMPSON)", items=[dict(label="SHELL", value=14, at=0.2, text="≈ 14 FT/S"), dict(label="POWDER BAGS", value=1.5, at=0.8, hero=True, text="≈ 1.5 FT/S")]), {"bg.jpg": MUSEUM}),
  c("iowa-breech", "line", 1.5, dict(mode="normal", ram_at=0.2, ram_dur=2.0, label="POWDER: SLOW, ≈ 1.5 FT/S", label_at=0.4))),
 ("m13", "c04", "the rammer went about two feet farther than it should",
  c("iowa-breech", "line", 4.5, dict(ruler_text="ABOUT 2 FT TOO FAR")),
  c("iowa-breech", "paper", 4.5, dict(theme="paper", ruler_text="ABOUT 2 FT TOO FAR"))),
 ("m14", "c05", "the Navy's answer: a wrongful intentional act, most probably by Hartwig",
  c("iowa-board", "board", 2.2, dict(head="THE NAVY'S FIRST ANSWER ", head_red="", cards=[dict(tag="NAVY INVESTIGATION (MILLIGAN), 1989", at=0.2, kind="quote", lines=["“most probably committed", "by GMG2 Hartwig”"], small="THE NAVY'S CLAIM, LATER WITHDRAWN (1991)")]), {"bg.jpg": NORFOLK}),
  c("iowa-case", "case", 1.0, dict(focus=0, cards=[dict(date="SEP 1989", tag="NAVY (MILLIGAN REPORT)", lines=["“MOST PROBABLY", "COMMITTED BY", "GMG2 HARTWIG”"], red=True)], title="THE NAVY'S FIRST ANSWER (LATER WITHDRAWN)", kicker="SOURCE: NAVY INVESTIGATION, 1989"), {"img0.jpg": NORFOLK})),
 ("m15", "c06", "the Navy's earlier tests used wooden pellets, not real powder bags",
  c("iowa-scale", "paper", 3.0, dict(items=[dict(kind="bag", label="NAVY TEST BAG", sub="WOODEN PELLETS", at=0.2), dict(kind="bag", label="REAL BAG", sub="POWDER PELLETS", at=0.8, red=True)], title="WHAT THE NAVY TESTED", kicker="ANIMATION · SCHEMATIC · NHHC H-GRAM 029", ftpx=150)),
  c("iowa-board", "board", 2.4, dict(head="THE NAVY'S EARLIER TESTS ", head_red="", cards=[dict(tag="NAVY HISTORY (NHHC)", at=0.2, kind="quote", lines=["“bags of wooden pellets", "with powder at both ends”"], small="NAVY HISTORY (NHHC), H-GRAM 029")]), {"bg.jpg": SENATE})),
 ("m16", "c06 / c07", "three investigations: Navy 1989, Sandia 1990, Kelso 1991",
  c("iowa-case", "case", 1.4, dict(focus=1, cards=[dict(date="SEP 1989", tag="NAVY (MILLIGAN REPORT)", lines=["A WRONGFUL", "INTENTIONAL ACT"]), dict(date="MAY 1990", tag="SANDIA / NAVY DROP TEST", lines=["AN OVERRAM CAN", "IGNITE THE BAGS"], red=True), dict(date="OCT 1991", tag="NAVY (ADM. KELSO)", lines=["NO CLEAR AND", "CONVINCING PROOF"])], title="THREE ANSWERS", kicker="SOURCES: NAVY, SENATE RECORD, GAO"), {"img0.jpg": NORFOLK, "img1.jpg": SENATE, "img2.jpg": KELSO}),
  c("iowa-tele", "tele", 3.6, dict(y0=1989.35, y1=1992.1, items=[dict(year=1989.7, text="SEP 1989", label="NAVY: ON PURPOSE", at=0.2), dict(year=1990.4, text="MAY 1990", label="TEST: IGNITES", at=1.0, red=True), dict(year=1991.8, text="OCT 1991", label="KELSO: NOT PROVEN", at=1.8)], span=None, title="THREE ANSWERS IN TWO YEARS", ph="SOURCES: NAVY, SENATE RECORD, GAO"), {"bg.jpg": NORFOLK})),
 ("m17", "c08", "twice as long asleep as awake: 36 y 9 m inactive vs 18 y 11 m active",
  c("iowa-bars", "paper", 3.5, dict(title="THE IOWA'S LIFE, TO 1999", kicker="GAO/NSIAD-99-62", items=[dict(label="IN SERVICE", value=18.9, at=0.2, text="18 YRS 11 MOS"), dict(label="IN RESERVE", value=36.75, at=0.9, hero=True, text="36 YRS 9 MOS")], big="", big_at=9), {"bg.jpg": ATSEA}),
  c("iowa-eras", "dawn", 2.5, dict(gap={"from": "AWAKE 18 YRS 11 MOS", "to": "ASLEEP 36 YRS 9 MOS", "at": 0.3, "text": "TWICE AS LONG (GAO, 1999)"}, eras=[], kicker="SCHEMATIC · USS IOWA (BB-61)"))),
 ("m18", "c08", "why it was never fixed: retiring / cost / no cause (answer recap)",
  c("iowa-light", "light", 4.0, dict(ticks=[0.3, 1.0, 1.7, 2.4, 3.0], title="WHY TURRET TWO WAS NEVER FIXED", kicker="THE EVIDENCE, ONE MORE TIME", cards=[dict(label="NO CAUSE FOUND", cap="ADM. KELSO, OCT 1991 (NAVY)"), dict(label="RETIRED IN 1990", cap="NORFOLK, APR 1989 (NAVY)"), dict(label="REPAIR COST MORE", cap="TURRET TWO, 1989 · GAO, 1999"), dict(label="KEPT, NOT FIXED", cap="THE FORMER IOWA (U.S. NAVY)"), dict(label="NOW A MEMORIAL", cap="SAN PEDRO, 2023 (CC BY-SA)")]), {f"img{i}.jpg": f for i, f in enumerate([KELSO, NORFOLK, "cm_IowaBlackenedTurret.jpg", ATSEA, MUSEUM])}),
  c("iowa-board", "board", 4.8, dict(head="WHY IT WAS NEVER FIXED ", head_red="", cards=[dict(tag="1990", at=0.2, kind="number", lines=["RETIRED", "before the tests ended"]), dict(tag="GAO, 1999", at=1.4, kind="number", lines=["COST", "repair cost more than", "using the New Jersey"])], verdict="NO CAUSE FOUND", verdict_at=3.6), {"bg.jpg": MUSEUM})),
]
def render(cand, name):
    d = os.path.join(LEMO, cand["scene"])
    for k, v in cand["assets"].items(): shutil.copy(os.path.join(PH, v), os.path.join(d, k))
    p = dict(cand["p"]); 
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
    json.dump(rows, open(os.path.join(H, "moments.json"), "w"), indent=1); print(len(rows), "moments")
