"""USS Cole animation decision sheet (QUALITY_SYSTEM 2a point 9): every animation moment, 2 candidate looks, one still each.
python3 moments.py -> stills/<id>_A.jpg, _B.jpg + moments.json. A = the look in the shot list (lemo scenes in ../lemo), B = an alternative."""
import json, os, shutil, subprocess
H = os.path.dirname(os.path.abspath(__file__)); V = os.path.dirname(H); LEMO = os.path.join(V, "lemo"); OUT = os.path.join(H, "stills")
PH = lambda s: os.path.join(V, "footage/src/photos", s + ".jpg")
def c(scene, look, t, p, assets=None): return dict(scene=scene, look=look, t=t, p=p, assets=assets or {})
CASE = [dict(date="JUNE 2008", tag="FIRST CHARGES", lines=["DEATH PENALTY", "SOUGHT"]), dict(date="FEB 2009", tag="A NEW PRESIDENT HALTS THE COMMISSIONS", lines=["CHARGES", "WITHDRAWN"]),
        dict(date="2011", tag="CHARGED AGAIN", lines=["DEATH PENALTY", "SOUGHT AGAIN"], red=True), dict(date="9 NOV 2011", tag="GUANTÁNAMO", lines=["ARRAIGNED"])]
CIMG = {"img0.jpg": PH("dvids_img_64536"), "img1.jpg": PH("cm_Former_air_terminal_repurposed_as_the_site_of_th"), "img2.jpg": PH("cm_US_Navy_111109_N_RF645_192_Brig_Gen_Mark_S_Marti"), "img3.jpg": PH("cm_Accused_USS_Cole_mastermind_al_Nashiri_press_con")}
CAPE = [[44.98, 12.79], [50.5, 11.6], [51.5, 5], [44, -6], [41.5, -15], [36.5, -26], [31, -32], [20, -36.2], [12, -30], [0, -15], [-20, 0], [-45, 10], [-60, 14.5], [-75, 15.5], [-85, 20.5], [-86.5, 25], [-88.56, 30.35]]
WHY = [dict(label="A HARBOUR", cap="ADEN, 12 OCT 2000"), dict(label="SECRET PRISONS", cap="CIA, 2002-2006"), dict(label="NEW RULES", cap="THE COMMISSIONS, 2008-2026"), dict(label="JUSTICE OR SECRECY", cap="BOTH, NOT EASILY")]
LIMG = {f"img{i}.jpg": PH(k) for i, k in enumerate(["cm_Defense_gov_News_Photo_001012_N_0000N_002", "dvids_img_64538", "cm_Former_air_terminal_repurposed_as_the_site_of_th", "dvids_img_2231535"])}
BG = lambda s: {"bg.jpg": PH(s)}
M = [
 ("m01", "c01 hook / c02", "a small boat, two men, came alongside her port side",
  c("cole-top", "paper", 2.0, dict(moor_at=-2, boat=dict(at=0, dur=2.2, text="A SMALL BOAT", sub="TWO MEN ABOARD"), title="ADEN HARBOUR, 12 OCT 2000", kicker="ANIMATION · SCHEMATIC · NOT TO SCALE")),
  c("cole-top", "line", 2.0, dict(theme="line", moor_at=-2, boat=dict(at=0, dur=2.2, text="A SMALL BOAT", sub="TWO MEN ABOARD"), title="ADEN HARBOUR, 12 OCT 2000", kicker="ANIMATION · SCHEMATIC · NOT TO SCALE"))),
 ("m02", "c01 hook / c02", "the blast tore a hole about forty feet wide, near the waterline, amidships",
  c("cole-plan", "line", 3.0, dict(hole=dict(at=0.5, text="NEAR THE WATERLINE", sub="AMIDSHIPS, PORT SIDE"), title="USS COLE · THE BLAST", kicker="ANIMATION · SCHEMATIC")),
  c("cole-cut", "line", 3.0, dict(zoom_at=-2, hole=dict(at=0.5, text="40 × 60 FT · NHHC"), title="THE HOLE", kicker="ANIMATION · SCHEMATIC"))),
 ("m03", "c01 hook", "seventeen sailors were killed",
  c("cole-count", "count", 2.5, dict(n=17, at=0.05, rate=12, big="17", big_at=1.5, sub="SAILORS KILLED · 12 OCT 2000", kicker="ANIMATION · ONE MARK PER SAILOR · U.S. NAVY"), BG("cm_USS_Cole_Memorial_at_Naval_Station_Norfolk_DVIDS")),
  c("cole-eras", "dawn", 2.0, dict(eras=[dict(year="17", text="SAILORS KILLED, 12 OCT 2000", at=0.2, red=True)], kicker="SCHEMATIC · USS COLE (DDG-67)"))),
 ("m04", "c01 hook", "captured in 2002; twenty-four years, never faced a verdict",
  c("cole-tele", "tele", 3.5, dict(y0=2000, y1=2028, items=[dict(year=2002, label="CAPTURED", at=0.1), dict(year=2026, label="NO VERDICT", at=1.2, red=True)], span={"from": 2002, "to": 2026, "at": 2.0, "text": "24 YEARS"}, title="IN AMERICAN HANDS", ph=""), BG("cm_Former_air_terminal_repurposed_as_the_site_of_th")),
  c("cole-eras", "dawn", 3.0, dict(mode="gap", eras=[], gap={"from": "2002", "to": "2026", "at": 0.2, "text": "NO VERDICT"}, kicker="SCHEMATIC · USS COLE (DDG-67)"))),
 ("m05", "c01 hook", "a refuelling stop, a secret prison, and a courtroom that kept starting over",
  c("cole-board", "board", 3.5, dict(head="THE ANSWER RUNS THROUGH ", head_red="", cards=[dict(tag="ADEN, 2000", at=-1, kind="number", lines=["A REFUELLING", "STOP"]), dict(tag="CIA, 2002-06", at=0.5, kind="number", lines=["A SECRET", "PRISON"]), dict(tag="GUANTÁNAMO, 2008-26", at=1.5, kind="number", lines=["A COURT THAT", "KEPT STARTING OVER"])], verdict="", verdict_at=99), BG("cm_Defense_gov_News_Photo_001015_N_0000X_003")),
  c("cole-light", "light", 3.0, dict(ticks=[99, 99, 99, 99], focus=-1, title="THE ANSWER RUNS THROUGH", kicker="THREE PLACES", cards=WHY), LIMG)),
 ("m06", "c02", "left Norfolk on a deployment to the Mediterranean and the Middle East",
  c("cole-route", "paper", 3.6, dict(route=[[-76.3, 36.9], [-30, 37], [-6, 35.9], [15, 35], [32.3, 31.3], [32.55, 29.9], [38, 21.5], [44.98, 12.79]], draw=[0.1, 3.4], view0={"lon": -15, "lat": 28, "ppd": 13}, title="NORFOLK TO THE MIDDLE EAST, 2000", kicker="ANIMATION · ROUTE APPROXIMATE · MAP: NATURAL EARTH", pins=[dict(lon=-76.3, lat=36.9, text="NORFOLK", at=0.1), dict(lon=50, lat=26, text="MIDDLE EAST", at=1, red=True)])),
  c("cole-eras", "dawn", 2.0, dict(eras=[dict(year="AUG 2000", text="NORFOLK TO THE MIDDLE EAST", at=0.2)], kicker="SCHEMATIC · USS COLE (DDG-67)"))),
 ("m07", "c02", "a guided-missile destroyer, about five hundred feet long",
  c("cole-plan", "line", 3.0, dict(draw=1.4, scale=dict(at=1.5, text="ABOUT 500 FEET (505 FT)"), title="USS COLE (DDG-67)", kicker="SCHEMATIC · ARLEIGH BURKE CLASS · PORT SIDE")),
  c("cole-plan", "paper", 3.0, dict(theme="paper", draw=1.4, scale=dict(at=1.5, text="ABOUT 500 FEET (505 FT)"), title="USS COLE (DDG-67)", kicker="SCHEMATIC · ARLEIGH BURKE CLASS · PORT SIDE"))),
 ("m08", "c02", "she moored at a refuelling dolphin; by about ten-thirty the fuel was flowing",
  c("cole-top", "paper", 2.0, dict(moor_at=0.1, labels=[dict(text="REFUELLING DOLPHIN", sub="A PLATFORM OUT IN THE HARBOUR", x=420, y=860, at=0.5)], clock=dict(text="10:30", sub="FUEL FLOWING", at=0.5), title="ADEN HARBOUR, 12 OCT 2000", kicker="ANIMATION · SCHEMATIC · NOT TO SCALE")),
  c("cole-top", "line", 2.0, dict(theme="line", moor_at=0.1, labels=[dict(text="REFUELLING DOLPHIN", sub="A PLATFORM OUT IN THE HARBOUR", x=420, y=860, at=0.5)], clock=dict(text="10:30", sub="FUEL FLOWING", at=0.5), title="ADEN HARBOUR, 12 OCT 2000", kicker="ANIMATION · SCHEMATIC · NOT TO SCALE"))),
 ("m09", "c02", "the Navy first said the attackers hid among the mooring boats. That was wrong.",
  c("cole-board", "board", 3.5, dict(head="THE FIRST ACCOUNT ", head_red="", cards=[dict(tag="U.S. NAVY, OCT 2000", at=0.2, kind="number", lines=["HIDDEN AMONG", "THE MOORING BOATS"])], verdict="WITHDRAWN", verdict_at=2.0), BG("cm_Defense_gov_News_Photo_001015_N_0000X_003")),
  c("cole-case", "case", 2.5, dict(focus=0, at=0.1, stamp="WITHDRAWN", stamp_at=1.5, title="THE FIRST ACCOUNT", kicker="U.S. NAVY, OCT 2000", cards=[dict(date="OCT 2000", tag="U.S. NAVY", lines=["HIDDEN AMONG", "THE MOORING BOATS"])]), {"img0.jpg": PH("cm_Defense_gov_News_Photo_001015_N_0000X_003")})),
 ("m10", "c02 / c03", "water poured into the spaces behind the hole; the Cole was flooding",
  c("cole-cut", "line", 2.5, dict(zoom_at=-2, hole=dict(at=-1, dur=0.1), flood=[dict(id="mer1", at=0.1, dur=2.2), dict(id="amr2", at=0.4, dur=2.2)], labels=[dict(id="mer1", at=0.6, text="WATER POURS IN")], title="BEHIND THE HOLE", kicker="ANIMATION · SCHEMATIC · POSITIONS APPROXIMATE")),
  c("cole-cut", "paper", 2.5, dict(theme="paper", zoom_at=-2, hole=dict(at=-1, dur=0.1), flood=[dict(id="mer1", at=0.1, dur=2.2), dict(id="amr2", at=0.4, dur=2.2)], labels=[dict(id="mer1", at=0.6, text="WATER POURS IN")], title="BEHIND THE HOLE", kicker="ANIMATION · SCHEMATIC · POSITIONS APPROXIMATE"))),
 ("m11", "c04", "Blue Marlin flooded her tanks, the Cole was pulled in over the deck, then she rose",
  c("cole-lift", "line", 2.5, dict(sink=[-9, 0.1], float=[-7, 0.1], rise=[0.2, 2.6], labels=[dict(text="TANKS PUMPED DRY: SHE RISES", x=150, y=930, at=0.3)], title="HOW YOU CARRY A DESTROYER", kicker="ANIMATION · SCHEMATIC · TO ONE SCALE")),
  c("cole-lift", "paper", 2.5, dict(theme="paper", sink=[-9, 0.1], float=[-7, 0.1], rise=[0.2, 2.6], labels=[dict(text="TANKS PUMPED DRY: SHE RISES", x=150, y=930, at=0.3)], title="HOW YOU CARRY A DESTROYER", kicker="ANIMATION · SCHEMATIC · TO ONE SCALE"))),
 ("m12", "c04", "she took the long way, around the Cape of Good Hope",
  c("cole-route", "paper", 4.4, dict(route=CAPE, draw=[0.1, 4.2], view0={"lon": -18, "lat": -2, "ppd": 11}, title="THE LONG WAY HOME", kicker="ANIMATION · ROUTE AS REPORTED, NOV 2000 · MAP: NATURAL EARTH", pins=[dict(lon=44.98, lat=12.79, text="ADEN", at=0.1, red=True), dict(lon=19, lat=-35, text="CAPE OF GOOD HOPE", at=2, dy=40)])),
  c("cole-eras", "dawn", 2.0, dict(eras=[dict(year="6 WEEKS", text="AROUND THE CAPE OF GOOD HOPE", at=0.2)], kicker="SCHEMATIC · USS COLE (DDG-67)"))),
 ("m13", "c05", "about half of 62 measures not in place; the admirals ruled she acted reasonably",
  c("cole-board", "board", 3.5, dict(head="THE NAVY'S INVESTIGATION, JAN 2001 ", head_red="", cards=[dict(tag="NAVY INVESTIGATING OFFICER", at=-1, kind="number", lines=["ABOUT HALF:", "NOT IN PLACE"]), dict(tag="ADMIRALS WHO REVIEWED IT", at=0.5, kind="number", lines=["CAPTAIN ACTED", "REASONABLY"])], verdict="", verdict_at=99), BG("nara_6517391")),
  c("cole-case", "case", 2.5, dict(focus=1, at=0.1, title="THE NAVY'S INVESTIGATION", kicker="JAN 2001", cards=[dict(date="JAN 2001", tag="INVESTIGATING OFFICER", lines=["ABOUT HALF:", "NOT IN PLACE"]), dict(date="JAN 2001", tag="ADMIRALS WHO REVIEWED IT", lines=["CAPTAIN ACTED", "REASONABLY"])]), {"img0.jpg": PH("nara_6517391"), "img1.jpg": PH("nara_6510391")})),
 ("m14", "c05", "nine months before, the same plotters tried against USS The Sullivans; the boat foundered",
  c("cole-top", "paper", 3.0, dict(moor_at=-2, boat=dict(at=0.3, dur=2.0, stop=0.55), labels=[dict(text="OVERLOADED: IT FOUNDERED", x=1250, y=260, at=1.5, red=True)], title="ADEN HARBOUR, 3 JAN 2000 · USS THE SULLIVANS", kicker="ANIMATION · SCHEMATIC · 9/11 COMMISSION REPORT")),
  c("cole-tele", "tele", 2.5, dict(y0=1999.6, y1=2001.2, items=[dict(year=2000.0, text="JAN 2000", label="THE SULLIVANS: FAILED", at=0.5, red=True), dict(year=2000.78, text="OCT 2000", label="COLE", at=0.2)], span=None, title="TWO ATTEMPTS, ONE HARBOUR", ph=""), BG("cm_Defense_gov_News_Photo_001015_N_0000X_003"))),
 ("m15", "c06", "the Senate committee: waterboarded at least three times; a gun and a power drill",
  c("cole-board", "board", 3.0, dict(head="THE SENATE INTELLIGENCE COMMITTEE, 2014 ", head_red="", cards=[dict(tag="SSCI REPORT, 2014 · NOV 2002", at=-1, kind="quote", lines=["“subjected to the", "waterboard at least", "three times”"]), dict(tag="SSCI, CITING THE CIA INSPECTOR GENERAL", at=0.5, kind="number", lines=["THREATENED WITH", "A GUN AND", "A POWER DRILL"])], verdict="", verdict_at=99), BG("dvids_img_64538")),
  c("cole-case", "case", 2.5, dict(focus=1, at=0.1, title="THE SENATE REPORT", kicker="SSCI, 2014", cards=[dict(date="NOV 2002", tag="SSCI REPORT", lines=["WATERBOARDED", "3+ TIMES"]), dict(date="2002-03", tag="SSCI, CITING THE CIA IG", lines=["A GUN AND", "A POWER DRILL"])]), {"img0.jpg": PH("dvids_img_64538"), "img1.jpg": PH("dvids_img_64536")})),
 ("m16", "c07", "charges 2008, withdrawn 2009, filed again 2011, arraigned November 2011",
  c("cole-case", "case", 2.5, dict(focus=2, at=0.1, title="THE CASE, 2008-2011", kicker="SOURCES: DOD · PRESS", cards=CASE), CIMG),
  c("cole-tele", "tele", 3.5, dict(y0=2007.5, y1=2012.5, items=[dict(year=2008.4, text="2008", label="CHARGED", at=0.1), dict(year=2009.1, text="2009", label="WITHDRAWN", at=0.6), dict(year=2011.3, text="2011", label="CHARGED AGAIN", at=1.2, red=True)], span=None, title="THE CASE, 2008-2011", ph=""), BG("dvids_img_64536"))),
 ("m17", "c07", "five presidential administrations have handled this case",
  c("cole-tele", "tele", 4.0, dict(y0=2000.5, y1=2027.5, items=[dict(year=2002, label="BUSH", at=0.1), dict(year=2009, label="OBAMA", at=0.9), dict(year=2017, label="TRUMP", at=1.7), dict(year=2021, label="BIDEN", at=2.5), dict(year=2025, label="TRUMP", at=3.3, red=True)], span=None, title="FIVE ADMINISTRATIONS", ph=""), BG("nara_6640521")),
  c("cole-eras", "dawn", 2.0, dict(eras=[dict(year="5", text="ADMINISTRATIONS SINCE 2002", at=0.2, red=True)], kicker="SCHEMATIC · USS COLE (DDG-67)"))),
 ("m18", "c08", "families won $300M+; the Supreme Court threw it out; Sudan settled without admitting wrongdoing",
  c("cole-case", "case", 2.5, dict(focus=2, at=0.1, title="THE FAMILIES v. SUDAN", kicker="SOURCES: SUPREME COURT · STATE DEPT · AP", cards=[dict(date="2012", tag="U.S. FEDERAL COURT", lines=["FAMILIES WIN", "$300M+"]), dict(date="MAR 2019", tag="U.S. SUPREME COURT, 8-1", lines=["JUDGMENT", "THROWN OUT"]), dict(date="FEB 2020", tag="SUDAN SETTLES", lines=["NO ADMISSION", "OF WRONGDOING"], red=True)]),
    {"img0.jpg": PH("nara_6612078"), "img1.jpg": PH("dvids_img_6883774"), "img2.jpg": PH("cm_US_Navy_111012_N_NW885_024_A_wreath_is_placed_at")}),
  c("cole-board", "board", 3.0, dict(head="THE FAMILIES v. SUDAN ", head_red="", cards=[dict(tag="SUPREME COURT, 2019", at=-1, kind="number", lines=["JUDGMENT", "THROWN OUT"]), dict(tag="FEB 2020", at=0.5, kind="number", lines=["SETTLED, NO", "ADMISSION"])], verdict="", verdict_at=99), BG("nara_6612078"))),
 ("m19", "c09", "twenty are needed; by mid-November, eight had been chosen",
  c("cole-count", "count", 2.5, dict(n=8, at=-1, rate=40, big="8", big_at=0.2, sub="CHOSEN BY 18 NOV 2026", n2=12, n2_at=0.4, n2_text="STILL TO BE CHOSEN (LAST PRESS REPORT)", kicker="ANIMATION · ONE MARK PER OFFICER · JUST SECURITY"), BG("cm_Former_air_terminal_repurposed_as_the_site_of_th")),
  c("cole-bars", "paper", 3.0, dict(title="THE JURY: 8 OF 20 CHOSEN", kicker="JUST SECURITY, 18 NOV 2026", items=[dict(label="CHOSEN", value=8, at=0.2, hero=True, text="8"), dict(label="NEEDED", value=20, at=0.8, text="20")], big="", big_at=99))),
 ("m20", "c09", "Because... because... because... and underneath even that (the answer recap)",
  c("cole-light", "light", 3.0, dict(ticks=[-1, -1, 0.5, 99], focus=2, title="WHY IT TOOK 26 YEARS", kicker="THE EVIDENCE, ONE MORE TIME", cards=WHY), LIMG),
  c("cole-case", "case", 2.5, dict(focus=3, at=0.1, title="WHY IT TOOK 26 YEARS", kicker="THE ANSWER", cards=[dict(date="2000", tag="ADEN", lines=["A HARBOUR"]), dict(date="2002-06", tag="CIA", lines=["SECRET PRISONS"]), dict(date="2008-26", tag="GUANTÁNAMO", lines=["NEW RULES"]), dict(date="TODAY", tag="THE COUNTRY", lines=["JUSTICE OR", "SECRECY"], red=True)]),
    {f"img{i}.jpg": v for i, v in enumerate(LIMG.values())})),
]
out = []
for mid, ch, words, A, B in M:
    for side, cfg in (("A", A), ("B", B)):
        d = os.path.join(LEMO, cfg["scene"])
        for k, v in cfg["assets"].items(): shutil.copy(v, os.path.join(d, k))
        p = dict(cfg["p"], dur=max(cfg["t"] + 1.5, 4.0))
        f = os.path.join(OUT, f"{mid}_{side}.jpg")
        r = subprocess.run(["node", os.path.join(LEMO, "still.mjs"), cfg["scene"], json.dumps(p), str(cfg["t"]), f], capture_output=True, text=True, cwd=LEMO)
        if r.returncode: print("FAIL", mid, side, r.stderr[-300:])
    out.append(dict(id=mid, ch=ch, words=words, A=dict(scene=A["scene"], look=A["look"]), B=dict(scene=B["scene"], look=B["look"])))
json.dump(out, open(os.path.join(H, "moments.json"), "w"), indent=1, ensure_ascii=False)
print(len(out), "moments")
