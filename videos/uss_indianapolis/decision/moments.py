"""USS Indianapolis animation decision sheet (QUALITY_SYSTEM 2a point 9): every animation moment, 2 candidate looks, one still each.
python3 moments.py [ids...] -> stills/<id>_A.jpg, _B.jpg + moments.json. A = the look in the brief (lemo scenes in ../lemo), B = the alternative.
Card wording follows script/NARRATION_v2.txt and research/FACT_SHEET.md (safe wordings). Photos: footage/src/photos (public domain, U.S. Navy /
NARA / DVIDS); a missing photo falls back to the framecheck stand-ins. No drawn people, no shark imagery, no film stills for Jaws."""
import json, os, shutil, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); V = os.path.dirname(H); LEMO = os.path.join(V, "lemo"); OUT = os.path.join(H, "stills")
STAND = "/tmp/claude-0/s/198270657931/scratchpad/st/p1.jpg"
def PH(s):
    f = os.path.join(V, "footage/src/photos", s + ".jpg")
    if not os.path.exists(f): print("WARNING: missing photo", s, "-> stand-in", file=sys.stderr); return STAND   # (was silent: the DVIDS stems were misspelled 'dvids_ima_')
    return f
def c(scene, look, t, p, assets=None): return dict(scene=scene, look=look, t=t, p=p, assets=assets or {})
BG = lambda s: {"bg.jpg": PH(s)}
# photos (all PD): ship at Mare Island 1945, the ship at sea, sea/smoke, Little Boy unit on Tinian, survivors at Guam, McVay at Guam,
# the Indianapolis memorial, Harold Bray 2023, the general plans booklet, survivors with the new ship's crew 2019
SHIP, SEA_SHIP, SEA, LB, SURV, MCVAY, MEMO, BRAY, PLANS, REUN = ("nara_505631723", "nara_148727930", "nara_148728514", "nara_519394", "nara_148728740",
    "nara_148728704", "dvids_img_9064947", "dvids_img_8052293", "nara_6919451", "dvids_img_5024694")
# critics 2026-12-08: rotate the ship photos (no single CA-35 or McVay photo behind more than 2 cards); never the Saipan 1944 combat photo (SEA)
# as 'sea', never the McVay-at-Guam (Aug 1945) photo for another event, never the assembled Little Boy behind the cargo.
# MARE1/2/3 = the ship at Mare Island, 12 July 1945 (NARA 148727932/34/36); PEARL37 = the ship at Pearl Harbor c.1937 (NHHC NH 53230);
# OPEN_SEA = plain sea cropped from the 10 July 1945 photo (NARA 505631723), made below if missing.
MARE1, MARE2, MARE3, PEARL37, OPEN_SEA = "nara_148727932", "nara_148727934", "nara_148727936", "cm_NH_53230", "derived_sea_505631723"
_sea = os.path.join(V, "footage/src/photos", OPEN_SEA + ".jpg"); _src = os.path.join(V, "footage/src/photos", SHIP + ".jpg")
if not os.path.exists(_sea) and os.path.exists(_src): subprocess.run(["convert", _src, "-crop", "2900x700+520+1990", "+repage", _sea])
GUAM, LEYTE, X30 = [144.75, 13.45], [125.55, 10.75], [134.8, 12.03]   # LEYTE = Leyte Gulf (water), not the island
SINK_LABELS = [dict(min=0, text="TWO TORPEDO HITS", sub="30 JULY 1945, JUST AFTER MIDNIGHT", short="HITS", red=True), dict(min=4, text="LISTING, THEN ROLLING", short="LISTING"),
               dict(min=9, text="BOW DOWN, STERN RISING", short="BOW DOWN"), dict(min=12, text="GONE", sub="ABOUT 12 MINUTES AFTER THE FIRST HIT", short="GONE", red=True)]
SINK = dict(t0=0.4, t1=5.4, clock0="", labels=SINK_LABELS, title="ABOUT TWELVE MINUTES", kicker="ANIMATION · SCHEMATIC · 30 JULY 1945 · TIMES APPROXIMATE")
CRATE = dict(cargo="crate", text="A LARGE WOODEN CRATE", sub="LASHED DOWN ON THE HANGAR DECK", up=330)
CAN = dict(cargo="canister", text="A SMALLER, HEAVY CANISTER", sub="BOLTED TO THE FLOOR OF AN OFFICER'S CABIN", up=270, dx=460, elbow=0, red=True)
THRU = dict(x=80, at=0.4, text="ITS BOMB WENT STRAIGHT THROUGH HER", sub="A SUICIDE PLANE · PORT QUARTER, AFT (THE HIDDEN SIDE) · 9 KILLED", dx=40, dy=380)
MEN = dict(max=1200, ticks=[0, 300, 600, 900, 1200], tick_fmt="{v}")
ZZ = dict(title="ZIGZAG: A STEERING PATTERN", kicker="ANIMATION · SCHEMATIC · NOT TO SCALE", spread=None, sub=None, ship=dict(x0=1500, x1=1200, at=0, dur=5),
          zigzag=dict(at=0.6, y=800), labels=[dict(text="USS INDIANAPOLIS", sub="THAT NIGHT: A STRAIGHT COURSE", x=1350, y=560, at=0.3)])
CUT13 = dict(zoom=1.6, zoom_at=-2, fx=470, title="TWO HITS, STARBOARD SIDE, FORWARD", kicker="ANIMATION · SCHEMATIC · 30 JULY 1945, JUST AFTER MIDNIGHT · POSITIONS APPROXIMATE",
             holes=[dict(id="t1", at=0.6, text="TORPEDO 1", dy=-60), dict(id="t2", at=1.4, text="TORPEDO 2", dy=-60)], lit=[dict(id="bow", at=0.7), dict(id="fuel2", at=1.5), dict(id="mag", at=1.6)],
             flood=[dict(id="bow", at=1.0, dur=2.5), dict(id="fuel2", at=1.8, dur=2.5), dict(id="mag", at=2.0, dur=2.5)],
             labels=[dict(id="bow", at=1.0, text="BOW TORN AWAY"), dict(id="mag", at=2.2, text="MAGAZINE"), dict(id="fuel2", at=2.4, text="FUEL TANK")])
CASE21 = [dict(date="SEPT 1999", tag="SENATE ARMED SERVICES COMMITTEE", lines=["A HEARING:", "THE SURVIVORS", "AND A SCHOOLBOY"]),
          dict(date="OCT 2000", tag="CONGRESS · PUBLIC LAW 106-398", lines=["HIS RECORD SHOULD", "NOW REFLECT THAT", "HE IS EXONERATED"]),
          dict(date="JULY 2001", tag="SECRETARY OF THE NAVY", lines=["THOSE WORDS", "PLACED IN", "HIS FILE"], red=True, cap="PHOTO: CAPT. McVAY AT GUAM, AUG 1945 (NARA)")]
M = [
 ("m01", "c01 hook", "Days earlier, that ship had carried parts of the first atomic bomb used in war.",
  c("indy-plan", "line", 3.2, dict(title="PARTS OF THE FIRST ATOMIC BOMB USED IN WAR", kicker="ANIMATION · SCHEMATIC · VIEW FROM STARBOARD · POSITIONS APPROXIMATE", draw=1.0,
    callouts=[dict(cargo="crate", text="A WOODEN CRATE · HANGAR DECK", at=1.3, up=260), dict(cargo="canister", text="A CANISTER · OFFICER'S CABIN", at=2.0, up=270, dx=460, elbow=0, red=True)])),
  c("indy-cut", "line", 2.6, dict(zoom=1.25, zoom_at=-2, fx=310, ghost=0.6, only=["hangar", "cabin"], title="PARTS OF THE FIRST ATOMIC BOMB USED IN WAR",
    kicker="ANIMATION · SCHEMATIC · POSITIONS APPROXIMATE", lit=[dict(id="hangar", at=0.8, v=0.5), dict(id="cabin", at=1.4)],
    labels=[dict(id="hangar", at=0.9, text="THE CRATE", dx=90, dy=-170), dict(id="cabin", at=1.5, text="THE CANISTER", red=True, dx=200, dy=-260)]))),
 ("m02", "c01 hook", "two Japanese torpedoes hit her, and she sank in about twelve minutes",
  c("indy-sink", "sink", 5.6, dict(SINK)),
  c("indy-plan", "line", 2.6, dict(draw=0.6, hits=[dict(id="t1", at=0.9, hole=True, text="TORPEDO 1"), dict(id="t2", at=1.5, hole=True, text="TORPEDO 2")],
    title="TWO TORPEDOES · SUNK IN ABOUT 12 MINUTES", kicker="ANIMATION · SCHEMATIC · 30 JULY 1945, JUST AFTER MIDNIGHT · HIT POSITIONS APPROXIMATE"))),
 ("m03", "c01 hook", "Close to nine hundred men went into the sea. For days, nobody came. Three hundred and sixteen came home.",
  c("indy-count", "count", 3.8, dict(rate=1400, kicker="ANIMATION · ONE MARK PER MAN · NHHC FINAL ACCOUNTING", phases=[
    dict(at=0.3, show="all", big="1,195", sub="SAILED"), dict(at=1.4, show="water", big="≈900", sub="WENT INTO THE SEA"), dict(at=2.9, show="saved", big="316", sub="CAME HOME")]), BG(SURV)),
  c("indy-bars", "bars", 3.0, dict(MEN, title="CLOSE TO 900 INTO THE SEA", kicker="ANIMATION · MEN · NHHC FINAL ACCOUNTING (2018)", sheet_h=760, items=[
    dict(label="1,195 SAILED", from_=0, to=1195, at=0.3), dict(label="CLOSE TO 900 WENT INTO THE SEA", from_=0, to=900, soft=800, at=1.0), dict(label="316 CAME HOME", from_=0, to=316, at=1.9, hero=True)]), BG(SURV))),
 ("m04", "c02 roadmap", "a secret cargo, a warning that never reached her captain, and a schoolboy's history project",
  c("indy-light", "light", 2.8, dict(ticks=[0.4, 1.2, 2.0], title="THE ANSWER RUNS THROUGH", kicker="THREE THREADS", cards=[
    dict(label="A SECRET CARGO", cap="LITTLE BOY, TINIAN, 1945"), dict(label="A WARNING", cap="THAT NEVER REACHED HER CAPTAIN"), dict(label="A SCHOOLBOY'S HISTORY PROJECT", cap="HIS QUESTIONS WENT TO THE SURVIVORS")]),
    {"img0.jpg": PH(LB), "img1.jpg": PH(MCVAY), "img2.jpg": PH(REUN)}),
  c("indy-board", "board", 3.8, dict(dur=3.8, head="THE ANSWER RUNS THROUGH", head_red="", kicker="THREE THREADS", cards=[
    dict(tag="THREAD 1", kind="text", lines=["A SECRET", "CARGO"], at=0.2), dict(tag="THREAD 2", kind="text", lines=["A WARNING THAT", "NEVER REACHED", "HER CAPTAIN"], at=1.0, red=True),
    dict(tag="THREAD 3", kind="text", lines=["A SCHOOLBOY'S", "HISTORY PROJECT"], at=1.8)]), BG(SEA_SHIP))),
 ("m05", "c02", "off Okinawa, a Japanese suicide plane hit the Indianapolis. Its bomb went straight through her and killed nine",
  c("indy-cut", "cut", 2.2, dict(zoom=1, ghost=0.7, title="OFF OKINAWA, 31 MARCH 1945", kicker="ANIMATION · SCHEMATIC · POSITION APPROXIMATE", through=THRU)),
  c("indy-plan", "line", 2.2, dict(draw=0.4, title="OFF OKINAWA, 31 MARCH 1945", kicker="ANIMATION · SCHEMATIC · VIEW FROM STARBOARD · HIT ON THE PORT QUARTER, AFT", through=THRU))),
 ("m06", "c02", "a large wooden crate ... lashed down on her hangar deck. A smaller, heavy canister was bolted to the floor of an officer's cabin",
  c("indy-plan", "line", 3.0, dict(draw=0.8, title="HUNTERS POINT, SAN FRANCISCO, JULY 1945", kicker="ANIMATION · SCHEMATIC · VIEW FROM STARBOARD · POSITIONS APPROXIMATE",
    callouts=[dict(CRATE, at=1.0), dict(CAN, at=2.0)])),
  c("indy-plan", "paper", 3.0, dict(theme="paper", draw=0.8, title="HUNTERS POINT, SAN FRANCISCO, JULY 1945", kicker="ANIMATION · SCHEMATIC · VIEW FROM STARBOARD · POSITIONS APPROXIMATE",
    callouts=[dict(CRATE, at=1.0), dict(CAN, at=2.0)]))),
 ("m07", "c02", "By the estimate of the Navy's own historians, it was about half of all the bomb-grade uranium America had.",
  c("indy-bars", "bars", 2.6, dict(max=100, ticks=[0, 25, 50, 75, 100], tick_fmt="{v} %", title="ABOUT HALF", kicker="ANIMATION · BY THE ESTIMATE OF THE NAVY'S OWN HISTORIANS (NHHC) · JULY 1945", sheet_h=640,
    items=[dict(label="ALL THE BOMB-GRADE URANIUM AMERICA HAD", from_=0, to=100, at=0.3), dict(label="IN THE CANISTER: ABOUT HALF", from_=0, to=50, at=1.2, hero=True)]), BG(MARE1)),
  c("indy-count", "count", 3.0, dict(n=100, down=0, saved=50, rate=200, kicker="ANIMATION · ONE MARK = 1 % · NAVY HISTORIANS' ESTIMATE", phases=[
    dict(at=0.2, show="all", big="100 %", sub="ALL THE BOMB-GRADE URANIUM"), dict(at=1.6, show="saved", big="≈ HALF", sub="IN ONE CANISTER ABOARD", big_red=True)]), BG(LB))),
 ("m08", "c02", "She ran to Pearl Harbor in seventy-four and a half hours, a record ... to Tinian ... arrived on the twenty-sixth of July",
  c("indy-route", "route", 5.6, dict(title="THE RUN TO TINIAN, JULY 1945", view0=dict(lon=178, lat=26, ppd=14.5), route=[[-122.42, 37.8], [-157.95, 21.35], [145.63, 15.0]], draw=[0.4, 5.0],
    pins=[dict(lon=-122.42, lat=37.8, text="SAN FRANCISCO", sub="SAILED 16 JULY, 08:00", at=0.3, align="right", dx=-40, dy=-70),
          dict(lon=-157.95, lat=21.35, text="PEARL HARBOR", sub="74.5 HOURS · A RECORD", at=2.0, dy=60, red=True),  # the one red point; track navy
          dict(lon=145.63, lat=15.0, text="TINIAN", sub="26 JULY · CARGO ASHORE", at=4.6, dy=60)])),
  c("indy-bars", "bars", 3.0, dict(title="SAN FRANCISCO TO TINIAN, JULY 1945", kicker="DAYS IN JULY 1945 · TIMES APPROXIMATE · NHHC",
    days=[dict(label=str(d), sub="JUL") for d in range(16, 27)],
    items=[dict(label="TO PEARL HARBOR", sub="74.5 HOURS · A RECORD", from_=0.33, to=3.44, at=0.3, hero=True), dict(label="ON TO TINIAN", sub="REFUELLED AT PEARL", from_=3.5, to=10.3, at=1.2),
           dict(label="TINIAN, 26 JULY · CARGO ASHORE", from_=10.3, marker=True, at=2.2)]), BG(SHIP))),
 ("m09", "c03", "from Guam she was ordered west, to Leyte ... She would go alone. No destroyer would escort her.",
  c("indy-route", "route", 3.4, dict(title="GUAM TO LEYTE, ALONE", view0=dict(lon=135, lat=12, ppd=68), tracks=[dict(pts=[GUAM, LEYTE], at=0.5, dur=2.4)],
    pins=[dict(lon=GUAM[0], lat=GUAM[1], text="GUAM", sub="SAILED 28 JULY", at=0.2, align="right", dy=-56), dict(lon=LEYTE[0], lat=LEYTE[1], text="LEYTE GULF", sub="THE PHILIPPINES", at=2.6, dx=140, dy=70)],
    notes=[dict(text="NO ESCORT", sub="THE ROUTE WAS JUDGED LOW-RISK · SOURCE: NAVY COURT OF INQUIRY", x=960, y=420, at=1.4, red=True, align="center")])),
  c("indy-top", "top", 2.5, dict(title="28 JULY 1945 · GUAM TO LEYTE", kicker="ANIMATION · SCHEMATIC · NOT TO SCALE", spread=None, sub=None, ship=dict(x0=1500, x1=1100, at=0, dur=5),
    labels=[dict(text="USS INDIANAPOLIS", sub="SAILING ALONE", x=1300, y=800, at=0.3), dict(text="NO ESCORT", x=960, y=380, at=1.0, red=True, size=64)]))),
 ("m10", "c03", "the Underhill sunk four days before; Congress later found code-breakers knew I-58 was operating in the area of her course, and that McVay was not told",
  c("indy-board", "board", 4.7, dict(dur=5.2, head="WHAT CONGRESS LATER FOUND (2000)", head_red="", kicker="PUBLIC LAW 106-398 · NOT OUR VERDICT: THE FINDINGS OF CONGRESS", wide_at=3.8, cards=[
    dict(tag="24 JULY 1945 · USS UNDERHILL", kind="text", lines=["SUNK BY A KAITEN", "SUICIDE TORPEDO", "FROM SUBMARINE I-53"], small="FOUR DAYS BEFORE SHE LEFT GUAM", at=0.2),
    dict(tag="CONGRESS LATER FOUND (2000)", kind="text", lines=["CODE-BREAKERS KNEW", "I-58 WAS IN THE", "AREA OF HER COURSE"], small="PUBLIC LAW 106-398", at=1.4),
    dict(tag="CONGRESS LATER FOUND (2000)", kind="text", lines=["McVAY WAS", "NOT TOLD"], small="PUBLIC LAW 106-398", at=2.6, red=True)]), BG(MARE2)),
  c("indy-case", "case", 2.2, dict(focus=2, at=0.15, title="A WARNING THAT NEVER REACHED HER CAPTAIN", kicker="SOURCES: U.S. NAVY · CONGRESS (PUBLIC LAW 106-398)", cards=[
    dict(date="24 JUL 1945", tag="USS UNDERHILL", lines=["SUNK BY A KAITEN", "FROM I-53"]), dict(date="2000", tag="CONGRESS LATER FOUND (2000)", lines=["CODE-BREAKERS", "KNEW OF I-58"]),
    dict(date="2000", tag="CONGRESS LATER FOUND (2000)", lines=["McVAY WAS", "NOT TOLD"], red=True, cap="PHOTO: THE SHIP AT MARE ISLAND, JULY 1945 (NARA)")]), {"img0.jpg": PH(OPEN_SEA), "img1.jpg": PH(MARE2), "img2.jpg": PH(MARE3)})),
 ("m11", "c03", "zigzagging, the steering pattern that makes a ship harder to hit ... the Indianapolis was sailing a straight course",
  c("indy-top", "top", 2.5, dict(ZZ)), c("indy-top", "top-paper", 2.5, dict(ZZ, theme="paper"))),
 ("m12", "c03", "the moon came out from behind the clouds, and his lookouts saw a dark shape on the horizon",
  c("indy-eras", "night", 3.6, dict(title="NIGHT OF 29–30 JULY 1945", labels=[dict(text="A DARK SHAPE ON THE HORIZON", at=2.8, x=120, y=330)])),
  c("indy-eras", "night-scope", 2.6, dict(periscope=True, ship=dict(x=700, s=0.85, drift=30, at=0), moon=dict(at=0.4, dur=1.2, x=1200, y=330),
    labels=[dict(text="A DARK SHAPE", sub="ON THE HORIZON", at=1.6, x=120, y=330)]))),
 ("m13", "c04", "Hashimoto fired six torpedoes ... two of them hit her starboard side, forward. The first tore away her bow.",
  c("indy-top", "top", 4.6, dict(kicker="ANIMATION · SCHEMATIC · NOT TO SCALE · POSITIONS APPROXIMATE",
    spread=dict(at=1.6, dur=2.4, fan=[1010, 880, 750, 570, 398, -140], hits=[3, 4], text="", hit_text=[dict(text="1: TORE AWAY HER BOW", at=4.1, dx=-30, dy=50, align="right"),
      dict(text="2: FURTHER AFT", sub="NEAR A FUEL TANK AND A MAGAZINE", at=4.4, dx=-10, dy=140, align="left")]),
    labels=[dict(text="USS INDIANAPOLIS", sub="STARBOARD SIDE TO I-58", x=1580, y=540, at=0.4), dict(text="SIX FIRED · TWO HIT", x=1250, y=330, at=3.0)])),
  c("indy-cut", "line", 3.6, dict(CUT13))),
 ("m14", "c04", "Her bow went down and her stern rose out of the water. About twelve minutes after the first hit, she was gone.",
  c("indy-sink", "sink", 4.6, dict(SINK)), c("indy-sink", "sink-paper", 4.6, dict(SINK, theme="paper"))),
 ("m15", "c05", "Their life jackets, rated to keep a man afloat for only a few days, slowly soaked through. (days in the water)",
  c("indy-bars", "bars", 2.6, dict(title="DAYS IN THE WATER", kicker="ANIMATION · TIMES APPROXIMATE · LIFE-JACKET RATING: 'ONLY A FEW DAYS'", sheet_h=640, items=[
    dict(label="IN THE WATER", sub="NEARLY FIVE DAYS", from_=0, to=4.5, at=0.3), dict(label="KAPOK LIFE JACKET", sub="RATED FOR ONLY A FEW DAYS", from_=0, to=3.0, soft=2.0, at=1.2, hero=True)]), BG(OPEN_SEA)),
  c("indy-tele", "tele", 3.0, dict(title="DAYS IN THE WATER", ph="ANIMATION · PHOTO: OPEN SEA, FROM A U.S. NAVY PHOTO OF 10 JULY 1945 (NARA) · ILLUSTRATIVE", even=True, alt=False, items=[
    dict(year=1, text="30 JUL", label="DAY 1", at=0.2), dict(year=2, text="31 JUL", label="DAY 2", at=0.5), dict(year=3, text="1 AUG", label="DAY 3", at=0.8), dict(year=4, text="2 AUG", label="DAY 4", at=1.1)],
    span={"from": 0, "to": 2, "at": 1.6, "text": "LIFE JACKETS: A FEW DAYS"}), BG(OPEN_SEA))),
 ("m16", "c05", "the Indianapolis was due at Leyte on the thirty-first of July. She did not arrive. And nobody reported it.",
  c("indy-route", "route", 5.2, dict(title="DUE AT LEYTE, 31 JULY", kicker="ANIMATION · POSITIONS APPROXIMATE · MAP: NATURAL EARTH", view0=dict(lon=135, lat=12, ppd=68), tracks=[dict(pts=[GUAM, X30], at=0.5, dur=2.4), dict(pts=[X30, LEYTE], at=3.4, dur=1.2, ghost=True)],
    pins=[dict(lon=GUAM[0], lat=GUAM[1], text="GUAM", sub="SAILED 28 JULY", at=0.2, align="right", dy=-56), dict(lon=LEYTE[0], lat=LEYTE[1], text="DUE AT LEYTE 31 JULY", sub="NOBODY REPORTED HER MISSING", at=3.9, dx=140, dy=70, red=True)],
    xs=[dict(lon=X30[0], lat=X30[1], text="SUNK 30 JULY, JUST AFTER MIDNIGHT", sub="POSITION APPROXIMATE", at=2.9, dy=50, dx=6)])),
  c("indy-board", "board", 4.6, dict(dur=5.2, head="DUE AT LEYTE, ", head_red="31 JULY", verdict="NOBODY REPORTED IT", verdict_at=4.0, cards=[
    dict(tag="THE MESSAGE ABOUT HER", kind="text", lines=["GARBLED,", "NEVER DECODED"], small="SOURCE: NAVY COURT OF INQUIRY", at=0.2),
    dict(tag="LEYTE, 31 JULY", kind="text", lines=["SHE DID", "NOT ARRIVE"], small="SOURCE: NHHC", at=1.4),
    dict(tag="THE OFFICERS AT LEYTE", kind="text", lines=["NO ALARM", "RAISED"], small="SOURCE: NAVY COURT OF INQUIRY", at=2.6)]), BG(MARE1))),
 ("m17", "c06", "Of the 1,195 men who sailed, 879 were lost. 316 came home.",
  c("indy-count", "count", 3.8, dict(rate=1400, kicker="ANIMATION · ONE MARK PER MAN · NHHC FINAL ACCOUNTING (2018)", phases=[
    dict(at=0.3, show="all", big="1,195", sub="SAILED"), dict(at=1.5, show="saved", big="879", sub="LOST"),
    dict(at=2.9, show="saved", big="316", sub="CAME HOME", foot="1,195 ABOARD · 879 LOST · 316 CAME HOME")]), BG(MEMO)),
  c("indy-bars", "bars", 3.0, dict(MEN, title="1,195 ABOARD · 879 LOST · 316 CAME HOME", kicker="MEN · NHHC FINAL ACCOUNTING (2018)", items=[
    dict(label="1,195 SAILED", from_=0, to=1195, at=0.3), dict(label="879 LOST", from_=0, to=879, at=1.0), dict(label="316 CAME HOME", from_=0, to=316, at=1.9, hero=True)]), BG(MEMO))),
 ("m18", "c07", "a court-martial, December 1945: two charges. Cleared of the first ... convicted of the second",
  c("indy-board", "board", 3.9, dict(dur=5, head="THE COURT-MARTIAL, ", head_red="DEC 1945", kicker="COURT-MARTIAL, WASHINGTON NAVY YARD, 3–19 DEC 1945 · THE COURT'S VERDICTS, NOT OURS", cards=[
    dict(tag="CHARGE 1", kind="text", lines=["FAILING TO ORDER", "ABANDON SHIP IN TIME"], small="SOURCE: NHHC", stamp="ACQUITTED", stamp_red=False, at=0.3, stamp_at=1.2),
    dict(tag="CHARGE 2", kind="text", lines=["HAZARDING HIS SHIP", "BY FAILING TO ZIGZAG"], small="SOURCE: NHHC", stamp="CONVICTED", at=2.0, stamp_at=3.0)]), BG(PLANS)),
  c("indy-case", "case", 2.2, dict(focus=1, at=0.15, stamp="CONVICTED", stamp_at=1.4, title="THE COURT-MARTIAL OF CAPT. CHARLES B. McVAY III", kicker="WASHINGTON NAVY YARD · SOURCE: NHHC", cards=[
    dict(date="DEC 1945", tag="CHARGE 1 · ACQUITTED", lines=["FAILING TO ORDER", "ABANDON SHIP", "IN TIME"]), dict(date="DEC 1945", tag="CHARGE 2", lines=["HAZARDING HIS SHIP", "BY FAILING", "TO ZIGZAG"], red=True, cap="PHOTO: CAPT. McVAY AT GUAM, AUG 1945 (NARA)")]),
    {"img0.jpg": PH(SHIP), "img1.jpg": PH(MCVAY)})),
 ("m19", "c07", "On the thirteenth of December, the man who had sunk the Indianapolis took the stand.",
  c("indy-board", "board", 2.8, dict(dur=4.5, head="THE COURT-MARTIAL, ", head_red="13 DEC 1945", kicker="WASHINGTON NAVY YARD", cards=[
    dict(tag="WITNESS · BROUGHT FROM JAPAN", kind="text", lines=["CDR MOCHITSURA", "HASHIMOTO, I-58"], small="THE MAN WHO SANK HER", at=0.2),
    dict(tag="HIS TESTIMONY (PARAPHRASE)", kind="text", lines=["ZIGZAGGING WOULD", "NOT HAVE SAVED HER"], small="SOURCE: CONGRESS, PUBLIC LAW 106-398", at=1.6, red=True)]), BG(PEARL37)),
  c("indy-case", "case", 1.8, dict(focus=0, at=0.15, strip=False, title="THE COURT-MARTIAL, 13 DEC 1945", kicker="WASHINGTON NAVY YARD · SOURCES: NHHC, CONGRESS", cards=[
    dict(date="13 DEC 1945", tag="WITNESS · BROUGHT FROM JAPAN", lines=["CDR MOCHITSURA", "HASHIMOTO", "COMMANDER, I-58"], small="THE MAN WHO SANK HER TOOK THE STAND", red=True, cap="PHOTO: THE SHIP HE SANK, USS INDIANAPOLIS, c.1937 (NHHC NH 53230)")]),
    {"img0.jpg": PH(PEARL37)})),
 ("m20", "c08", "Jaws: he dates the sinking to June, puts eleven hundred men in the water, when the real number was close to nine hundred",
  c("indy-board", "board", 2.6, dict(dur=4.5, head="THE SPEECH VS ", head_red="THE RECORD", cards=[
    dict(tag="JAWS (1975) · QUINT'S SPEECH", kind="text", lines=["JUNE 1945", "1,100 MEN", "IN THE WATER"], small="SPOKEN BY A FICTIONAL CHARACTER", at=0.2),
    dict(tag="THE RECORD · NHHC", kind="text", lines=["30 JULY 1945", "CLOSE TO 900", "IN THE WATER"], small="NHHC FINAL ACCOUNTING", at=1.6, red=True)]), BG(OPEN_SEA)),
  c("indy-bars", "bars", 2.4, dict(MEN, title="THE SPEECH VS THE RECORD", kicker="JAWS SAYS JUNE · SHE SANK ON 30 JULY 1945", items=[
    dict(label="JAWS: 1,100 IN THE WATER", from_=0, to=1100, at=0.3), dict(label="THE RECORD: CLOSE TO 900", from_=0, to=900, soft=800, at=1.1, hero=True)]), BG(OPEN_SEA))),
 ("m21", "c08", "September 1999 hearing; October 2000 law: 'exonerated'; July 2001 the words placed in his official file",
  c("indy-tele", "tele", 3.0, dict(title="THE WORD 'EXONERATED'", ph="ANIMATION · PHOTO: CAPT. McVAY AT GUAM, AUGUST 1945 (U.S. NAVY / NARA)", even=True, alt=False, dim=0.5, lfs=32,
    note=dict(text="THE VERDICT WAS NEVER FORMALLY OVERTURNED", at=2.3, red=True, size=50, y=925), items=[
    dict(year=1999, text="SEPT 1999", label="SENATE HEARING", at=0.2), dict(year=2000, text="OCT 2000", label="A LAW SAYS HIS RECORD", quote=["\u201cshould now reflect that", "he is exonerated\u201d"], sub="PUBLIC LAW 106-398, 2000", at=0.9),
    dict(year=2001, text="JULY 2001", label=["THE NAVY PUT", "THOSE WORDS IN HIS FILE"], at=1.6)]), BG(MCVAY)),
  c("indy-case", "case", 2.2, dict(focus=2, at=0.15, title="THE RECORD OF CAPT. CHARLES B. McVAY III", kicker="SOURCES: CONGRESS (PUBLIC LAW 106-398), U.S. NAVY · THE VERDICT WAS NEVER FORMALLY OVERTURNED", cards=CASE21),
    {"img0.jpg": PH(REUN), "img1.jpg": PH(PLANS), "img2.jpg": PH(MCVAY)})),
 ("m22", "c09", "LST-779's logbook moved the search. August 2017: found more than three miles down, dozens of miles from where the Navy had placed her",
  c("indy-depth", "depth", 4.4, dict(title="MORE THAN THREE MILES DOWN", depth_text="MORE THAN 3 MILES", depth_sub="≈18,000 FT",
    found=dict(at=3.6, text="FOUND AUG 2017", sub="A WAR GRAVE · STILL NAVY PROPERTY"))),
  c("indy-route", "route", 3.6, dict(title="FOUND, AUGUST 2017", kicker="ANIMATION · POSITIONS APPROXIMATE · THE WRECK'S POSITION IS NOT PUBLISHED", view0=dict(lon=135, lat=12, ppd=68),
    tracks=[dict(pts=[GUAM, X30], at=0.3, dur=1.6)], pins=[dict(lon=GUAM[0], lat=GUAM[1], text="GUAM", at=0.2, align="right", dy=-56)],
    xs=[dict(lon=X30[0], lat=X30[1], text="THE 1945 POSITION", sub="WHERE THE NAVY HAD PLACED HER", at=1.6, dy=40)],
    notes=[dict(text="LST-779'S LOGBOOK MOVED THE SEARCH", x=1040, y=775, at=2.2), dict(text="FOUND DOZENS OF MILES AWAY", sub="MORE THAN THREE MILES DOWN · A WAR GRAVE", x=1040, y=865, at=2.8, red=True)]))),
 ("m23", "c09", "A year later [2018], only fourteen survivors were left ... Since 2022, Harold Bray has been the last.",
  c("indy-tele", "tele", 2.4, dict(title="316 CAME HOME", ph="ANIMATION · PHOTO: HAROLD BRAY WITH NAVY CHIEF SELECTEES, 2023 (U.S. NAVY)", even=True, alt=False, dim=0.6, items=[
    dict(year=1945, label="316 CAME HOME", at=0.2), dict(year=2018, label="14 SURVIVORS LEFT", at=0.9), dict(year=2022, label="ONE: HAROLD BRAY", at=1.6, red=True)]), BG(BRAY)),
  c("indy-count", "count", 3.6, dict(n=316, down=0, saved=316, rate=600, kicker="ANIMATION · ONE MARK PER SURVIVOR · U.S. NAVY", phases=[
    dict(at=0.2, show="all", big="316", sub="CAME HOME, 1945"), dict(at=1.3, show="saved", lit=14, big="14", sub="LEFT IN 2018"), dict(at=2.6, show="saved", lit=1, big="1", sub="SINCE 2022: HAROLD BRAY")]), BG(BRAY))),
 ("m24", "ending", "Because she sailed alone ... Because nobody reported her missing. Because ... someone to blame. And underneath even that ... a movie, not the record.",
  c("indy-light", "light", 2.8, dict(ticks=[0.4, 1.0, 1.6, 2.2], title="NEARLY 1,200 MEN, DOWN TO ONE", kicker="THE ANSWER", cards=[
    dict(label="SHE SAILED ALONE", cap="NO ESCORT, NO WARNING"), dict(label="NOBODY REPORTED HER MISSING", cap="SHE WAS DUE AT LEYTE, 31 JULY"),
    dict(label="SOMEONE TO BLAME", cap="AS THE SURVIVORS ALWAYS SAID"), dict(label="A MOVIE, NOT THE RECORD", cap="FOR DECADES")]),
    {"img0.jpg": PH(SEA_SHIP), "img1.jpg": PH("cm_NH_53230"), "img2.jpg": PH(MCVAY), "img3.jpg": PH(PLANS)}),
  c("indy-board", "board", 3.7, dict(dur=4.5, head="NEARLY 1,200 MEN, DOWN TO ONE", head_red="", verdict="A MOVIE, NOT THE RECORD", verdict_at=3.1, cards=[
    dict(tag="BECAUSE · CONGRESS LATER FOUND (2000)", kind="text", lines=["SHE SAILED ALONE;", "A WARNING NEVER", "REACHED HER CAPTAIN"], at=0.2),
    dict(tag="BECAUSE", kind="text", lines=["NOBODY REPORTED", "HER MISSING"], at=1.1),
    dict(tag="BECAUSE · AS THE SURVIVORS SAID", kind="text", lines=["THE NAVY NEEDED", "SOMEONE TO BLAME"], at=2.0)]), BG(SEA_SHIP))),
]
def fix(p):   # 'from' is a Python keyword: items use from_
    if isinstance(p, dict): return {("from" if k == "from_" else k): fix(v) for k, v in p.items()}
    if isinstance(p, list): return [fix(v) for v in p]
    return p
only = set(sys.argv[1:]); os.makedirs(OUT, exist_ok=True); out = []
for mid, ch, words, A, B in M:
    for side, cfg in (("A", A), ("B", B)):
        if only and mid not in only and f"{mid}_{side}" not in only: continue
        d = os.path.join(LEMO, cfg["scene"])
        for k, v in cfg["assets"].items(): shutil.copy(v, os.path.join(d, k))
        p = fix(dict(cfg["p"])); p.setdefault("dur", max(cfg["t"] + 1.5, 4.0))
        f = os.path.join(OUT, f"{mid}_{side}.jpg")
        r = subprocess.run(["node", os.path.join(LEMO, "still.mjs"), cfg["scene"], json.dumps(p), str(cfg["t"]), f], capture_output=True, text=True, cwd=LEMO)
        print("FAIL" if r.returncode else "ok", mid, side, r.stderr[-300:] if r.returncode else "", flush=True)
    out.append(dict(id=mid, ch=ch, words=words, A=dict(scene=A["scene"], look=A["look"], t=A["t"]), B=dict(scene=B["scene"], look=B["look"], t=B["t"])))
json.dump(out, open(os.path.join(H, "moments.json"), "w"), indent=1, ensure_ascii=False)
print(len(out), "moments")
