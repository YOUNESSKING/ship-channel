"""USS Yorktown (CV-5) animation decision sheet (QUALITY_SYSTEM 2a point 9): every animation moment, 2 candidate looks, one still each.
python3 moments.py [ids...] -> stills/<id>_A.jpg, _B.jpg + moments.json. A = the planned look, B = the alternative (scenes in ../lemo, yk-*).
Card wording follows script/NARRATION_v2.txt and research/FACT_SHEET.md (safe wordings). Photos: footage/src/photos (public domain, U.S. Navy /
NARA / NHHC via Commons). No wreck imagery of any kind (owner rule): the present day is animation + official documents. No drawn people.
Red only for the one point; red never marks the dead (the Hammann and the sinking are steel/ice)."""
import json, os, shutil, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); V = os.path.dirname(H); LEMO = os.path.join(V, "lemo"); OUT = os.path.join(H, "stills")
def PH(s):
    f = os.path.join(V, "footage/src/photos", s + ".jpg")
    if not os.path.exists(f): sys.exit("missing photo " + s)
    return f
def c(scene, look, t, p, assets=None): return dict(scene=scene, look=look, t=t, p=p, assets=assets or {})
BG = lambda s: {"bg.jpg": PH(s)}
IMGS = lambda *s: {f"img{i}.jpg": PH(x) for i, x in enumerate(s)}
# photos (all PD, U.S. Navy): trials 1937 broadside, bow-on 1937, Pearl Harbor 27 May 1942, dry dock 29 May 1942, smoke 4 June, listing 4 June,
# Hammann 1939, plans booklet 1937, Midway atoll 2008 (USFWS), monument map (NOAA), track chart (NARA)
TRIALS, BOW37, PEARL, DOCK, SMOKE, LISTING, HAMMANN, PLANS, ATOLL, PMNM, TRACK, CORAL1, JUL37, ROY = (
    "nara_496079765", "nara_496079779", "cm_USS_Yorktown_CV_5_entering_Pearl_Harbor_May_1942", "cm_80_G_13065", "cm_80_G_32221",
    "cm_USS_Yorktown_CV_5_listing_and_abandoned_on_4_Jun", "nara_496084531", "nara_158704916", "cm_Midway_Atoll_aerial_photo_2008", "cm_Map_PMNM_2016",
    "nara_152914619", "cm_Yorktown_Coral_Sea_Bomb_damage", "cm_USS_Yorktown_CV_5_Jul1937", "cm_Battle_of_Midway_June_1942_23902373581")
MIDWAY, PEARLH, CORAL, WRECK = [-177.37, 28.21], [-157.95, 21.35], [155.5, -15.5], [-176.6, 30.6]
SCH = "ANIMATION · SCHEMATIC · POSITIONS APPROXIMATE"
BOMB1 = dict(id="c1", at=0.6, dur=1.6, text="ONE BOMB · DOWN THROUGH FOUR DECKS", sub="CORAL SEA · 8 MAY 1942", dx=-40, dy=110)
MIDBOMBS = [dict(id="b1", at=0.5, dur=0.9, text="BOMB 1", dy=90, dx=-40), dict(id="b2", at=1.3, dur=0.9, text="BOMB 2 · FUNNEL", dy=150),
            dict(id="b3", at=2.1, dur=0.9, text="BOMB 3 · FORWARD ELEVATOR", dy=90, dx=80)]
LIST4 = dict(title="SHE BEGAN TO LEAN TO PORT", kicker="ANIMATION · SCHEMATIC · SEEN FROM ASTERN · 4 JUNE 1942, MID-AFTERNOON",
             steps=[dict(at=0.4, deg=6, dur=0.8), dict(at=1.4, deg=17, dur=0.8), dict(at=2.4, deg=26, dur=1.0)], num_at=0.4, flood=dict(at=0.5))
M = [
 ("m01", "c01 hook", "Three miles under the Pacific, north of Midway, lies an American aircraft carrier that no one is allowed to touch.",
  c("yk-depth", "depth", 3.4, dict(title="THREE MILES DOWN", kicker="ANIMATION · DEPTHS TO SCALE · SHIP ENLARGED · SCHEMATIC, NOT THE WRECK", depth_ft=16650, axis_ft=20000,
    depth_text="MORE THAN 3 MILES", depth_sub="≈16,600 FT · NORTH OF MIDWAY", comps=[], found=dict(at=2.2, text="NO ONE ALLOWED TO TOUCH HER", sub="PROTECTED BY U.S. LAW"),
    floor_text="FLOOR OF THE PACIFIC, NORTH OF MIDWAY")),
  c("yk-route", "chart", 2.6, dict(title="NORTH OF MIDWAY", kicker="ANIMATION · POSITION APPROXIMATE · MAP: NATURAL EARTH", view0=dict(lon=-177, lat=29, ppd=60),
    pins=[dict(lon=MIDWAY[0], lat=MIDWAY[1], text="MIDWAY", at=0.2, dy=60)], xs=[dict(lon=WRECK[0], lat=WRECK[1], text="USS YORKTOWN", sub="MORE THAN 3 MILES DOWN", at=0.8, dy=-60)]))),
 ("m02", "c01 hook", "Not salvage crews. Not souvenir hunters. Not even scientists, unless the Navy signs a permit.",
  c("yk-board", "board", 3.2, dict(head="NO ONE ALLOWED TO TOUCH HER", head_red="", kicker="WHO MAY NOT", cards=[
    dict(tag="NOT", kind="text", lines=["SALVAGE", "CREWS"], at=0.2), dict(tag="NOT", kind="text", lines=["SOUVENIR", "HUNTERS"], at=1.0),
    dict(tag="NOT EVEN", kind="text", lines=["SCIENTISTS"], small="UNLESS THE NAVY SIGNS A PERMIT", at=1.8, red=True)]), BG(TRIALS)),
  c("yk-light", "light", 2.6, dict(ticks=[0.3, 1.1, 1.9], title="NO ONE ALLOWED TO TOUCH HER", kicker="WHO MAY NOT",
    cards=[dict(label="NOT SALVAGE CREWS", cap="USS YORKTOWN, 1937 (U.S. NAVY)"), dict(label="NOT SOUVENIR HUNTERS", cap="PEARL HARBOR, MAY 1942 (U.S. NAVY)"),
           dict(label="NOT EVEN SCIENTISTS", cap="UNLESS THE NAVY SIGNS A PERMIT")]), IMGS(TRIALS, PEARL, PLANS))),
 ("m03", "c01 hook", "In May 1942, one bomb punched down through four of her decks",
  c("yk-plan", "line", 2.4, dict(draw=0.4, bombs=[BOMB1], title="ONE BOMB · MAY 1942", kicker=SCH + " · STARBOARD SIDE")),
  c("yk-cut", "cut", 2.6, dict(zoom=1.5, zoom_at=-2, fx=505, title="DOWN THROUGH FOUR DECKS", kicker=SCH, through=dict(id="c1", at=0.4, dur=1.6),
    lit=[dict(id="hangar", at=1.2, v=0.5), dict(id="berth", at=1.8)], labels=[dict(id="berth", at=2.0, text="IT WENT OFF FOUR DECKS DOWN", red=True)]))),
 ("m04", "c01 hook", "experts said she needed at least three months in a shipyard. Pearl Harbor patched her in about three days.",
  c("yk-bars", "bars", 3.0, dict(title="THREE MONTHS, OR THREE DAYS", kicker="ANIMATION · DAYS · DANFS AND PEARL HARBOR NAVAL SHIPYARD", max=90, ticks=[0, 30, 60, 90], tick_fmt="{v} D",
    sheet_h=640, items=[dict(label="EXPERTS: AT LEAST THREE MONTHS", from_=0, to=90, at=0.3), dict(label="PEARL HARBOR: ABOUT THREE DAYS", from_=0, to=3, at=1.4, hero=True)]), BG(DOCK)),
  c("yk-tele", "tele", 3.0, dict(title="THREE MONTHS, OR THREE DAYS", ph="ANIMATION · PHOTO: YORKTOWN IN DRY DOCK, 29 MAY 1942 (U.S. NAVY)", y0=0, y1=100, even=False, alt=False,
    items=[dict(year=3, label="ABOUT 3 DAYS", at=1.2, red=True), dict(year=90, label="AT LEAST 3 MONTHS", at=0.3)], span=None), BG(DOCK))),
 ("m05", "c01 hook", "Days later, at Midway, three bombs and two torpedoes hit her.",
  c("yk-plan", "line", 2.8, dict(draw=0.4, bombs=MIDBOMBS, title="THREE BOMBS · TWO TORPEDOES", kicker=SCH + " · 4 JUNE 1942 · STARBOARD SIDE")),
  c("yk-board", "board", 2.6, dict(head="MIDWAY, 4 JUNE 1942", head_red="", kicker="ONE AFTERNOON", cards=[
    dict(tag="JUST AFTER NOON", kind="number", lines=["3", "BOMBS"], at=0.3), dict(tag="MID-AFTERNOON", kind="number", lines=["2", "TORPEDOES"], at=1.2, red=True)]), BG(SMOKE))),
 ("m06", "c02 roadmap", "seventy-two hours in Pearl Harbor, a destroyer tied alongside her, and a law that says finders are not keepers",
  c("yk-light", "light", 2.6, dict(ticks=[0.3, 1.1, 1.9], title="THE ANSWER RUNS THROUGH", kicker="THREE THREADS",
    cards=[dict(label="72 HOURS IN PEARL HARBOR", cap="DRY DOCK NO. 1, MAY 1942 (U.S. NAVY)"), dict(label="A DESTROYER ALONGSIDE", cap="USS HAMMANN, 1939 (U.S. NAVY)"),
           dict(label="FINDERS ARE NOT KEEPERS", cap="SUNKEN MILITARY CRAFT ACT, 2004")]), IMGS(DOCK, HAMMANN, PLANS)),
  c("yk-board", "board", 2.6, dict(head="THE ANSWER RUNS THROUGH", head_red="", kicker="THREE THREADS", cards=[
    dict(tag="THREAD 1", kind="text", lines=["72 HOURS IN", "PEARL HARBOR"], at=0.2), dict(tag="THREAD 2", kind="text", lines=["A DESTROYER", "ALONGSIDE HER"], at=1.0),
    dict(tag="THREAD 3", kind="text", lines=["FINDERS ARE", "NOT KEEPERS"], at=1.8, red=True)]), BG(TRIALS))),
 ("m07", "c02 Coral Sea", "the first battle in history in which the two fleets never saw each other",
  c("yk-route", "chart", 3.0, dict(title="CORAL SEA · 8 MAY 1942", kicker="ANIMATION · POSITIONS APPROXIMATE · MAP: NATURAL EARTH", view0=dict(lon=156, lat=-14, ppd=40),
    tracks=[dict(pts=[[157.5, -15.0], [155.6, -13.2]], at=0.5, dur=1.4), dict(pts=[[155.0, -11.8], [156.8, -13.6]], at=0.9, dur=1.4, red=True)],
    pins=[dict(lon=157.6, lat=-15.2, text="U.S. CARRIERS", at=0.2, dy=60), dict(lon=155.0, lat=-11.6, text="JAPANESE CARRIERS", at=0.2, dy=-60)],
    notes=[dict(text="THE FLEETS NEVER SAW EACH OTHER", sub="ONLY THE PLANES MET", x=120, y=860, at=1.6, align="left")])),
  c("yk-top", "top", 2.4, dict(title="CORAL SEA · 8 MAY 1942", kicker="ANIMATION · SCHEMATIC · NOT TO SCALE", sub=None, spread=None, screen=False, names=True,
    labels=[dict(text="THE FLEETS NEVER SAW EACH OTHER", sub="ONLY THE PLANES MET", x=960, y=200, at=0.3)]))),
 ("m08", "c02 Coral Sea", "About forty men were killed. Twenty-six more were badly wounded.",
  c("yk-count", "count", 2.4, dict(n=66, down=40, saved=26, rate=200, title="CORAL SEA, 8 MAY 1942", kicker="ANIMATION · ONE MARK PER MAN · WAR DAMAGE REPORT · NUMBERS APPROXIMATE",
    phases=[dict(at=0.2, show="all", big="≈40", sub="KILLED"), dict(at=1.6, show="saved", big="26", sub="BADLY WOUNDED")]), BG(CORAL1)),
  c("yk-bars", "bars", 2.4, dict(title="ONE BOMB", kicker="ANIMATION · MEN · WAR DAMAGE REPORT 25 · NUMBERS APPROXIMATE", max=50, ticks=[0, 10, 20, 30, 40, 50], tick_fmt="{v}",
    sheet_h=600, items=[dict(label="ABOUT 40 KILLED", from_=0, to=40, at=0.3), dict(label="26 BADLY WOUNDED", from_=0, to=26, at=1.1)]), BG(CORAL1))),
 ("m09", "c02 odds", "Japan was going for Midway, with four big carriers. Against that, two undamaged carriers. And one damaged one.",
  c("yk-eras", "silhouettes", 2.6, dict(title="FOUR AGAINST TWO, PLUS ONE", kicker="ANIMATION · SCHEMATIC · CARRIER SILHOUETTES NOT TO SCALE",
    labels=[dict(text="JAPAN: 4 BIG CARRIERS", at=0.3, x=120, y=300), dict(text="U.S.: 2 UNDAMAGED + 1 DAMAGED", at=1.4, x=120, y=380)])),
  c("yk-board", "board", 2.6, dict(head="MIDWAY, EARLY JUNE 1942", head_red="", kicker="THE ODDS", cards=[
    dict(tag="JAPAN", kind="number", lines=["4", "BIG CARRIERS"], at=0.2), dict(tag="UNDAMAGED", kind="number", lines=["2", "ENTERPRISE · HORNET"], at=1.0),
    dict(tag="DAMAGED", kind="number", lines=["1", "YORKTOWN"], at=1.8, red=True)]), BG(PEARL))),
 ("m10", "c03 dry dock", "more than fourteen hundred workers went at her, around the clock",
  c("yk-count", "count", 2.8, dict(n=1400, down=0, saved=1400, rate=900, title="AROUND THE CLOCK", kicker="ANIMATION · ONE MARK PER WORKER · PEARL HARBOR NAVAL SHIPYARD · APPROXIMATE",
    phases=[dict(at=0.2, show="all", big="1,400+", sub="WORKERS")]), BG(DOCK)),
  c("yk-cut", "cut", 2.6, dict(zoom=1.3, zoom_at=-2, fx=480, title="WHAT THE YARD DID", kicker=SCH, ghost=0.7,
    lit=[dict(id="hangar", at=0.4, v=0.5), dict(id="berth", at=0.9)], labels=[dict(id="berth", at=1.0, text="DECKS SHORED UP"), dict(id="hangar", at=1.5, text="PLATES WELDED OVER HOLES", dy=-140)]))),
 ("m11", "c03 patched", "They did not repair her. They patched her.",
  c("yk-case", "case", 2.0, dict(focus=0, title="REPAIRED, OR PATCHED?", kicker="SOURCES: DANFS · PEARL HARBOR NAVAL SHIPYARD", stamp="PATCHED", stamp_at=1.0,
    cards=[dict(date="27-30 MAY 1942", tag="PEARL HARBOR NAVY YARD", lines=["ENOUGH TO FIGHT.", "NOT ENOUGH TO", "CALL FIXED."], cap="PHOTO: DRY DOCK NO. 1, 29 MAY 1942 (U.S. NAVY)")]), IMGS(DOCK)),
  c("yk-plan", "line", 2.4, dict(draw=0.4, title="PATCHED, NOT REPAIRED", kicker=SCH, callouts=[dict(x=505, y=110, text="BOMB DAMAGE · PATCHED", at=0.6, up=300, red=True),
    dict(x=300, y=0, text="HULL PLATES · WELDED OVER", at=1.2, up=380, dx=-120, elbow=60)]))),
 ("m12", "c03 sailed", "the Yorktown sailed for Midway. The yard's own count: about seventy-two hours.",
  c("yk-route", "chart", 2.8, dict(title="PEARL HARBOR TO MIDWAY", kicker="ANIMATION · ROUTE APPROXIMATE · MAP: NATURAL EARTH", view0=dict(lon=-167, lat=26, ppd=46),
    tracks=[dict(pts=[PEARLH, [-165, 27.5], [-173, 31.5]], at=0.4, dur=2.0)], pins=[dict(lon=PEARLH[0], lat=PEARLH[1], text="PEARL HARBOR", sub="SAILED 30 MAY", at=0.2, dy=60),
    dict(lon=MIDWAY[0], lat=MIDWAY[1], text="MIDWAY", at=0.3, dy=60)], notes=[dict(text="72 HOURS", sub="THE YARD'S COUNT", x=1500, y=300, at=1.2, red=True, size=90)])),
  c("yk-tele", "tele", 2.6, dict(title="ABOUT 72 HOURS", ph="ANIMATION · PHOTO: YORKTOWN ENTERS PEARL HARBOR, 27 MAY 1942 (U.S. NAVY)", y0=26, y1=31, even=True, alt=False,
    items=[dict(year=27, label="ARRIVES", at=0.2), dict(year=30, label="SAILS FOR MIDWAY", at=0.9, red=True)], span={"from": 0, "to": 1, "at": 1.4, "text": "ABOUT 72 HOURS"}), BG(PEARL))),
 ("m13", "c04 noon", "Three bombs hit.",
  c("yk-cut", "cut", 3.0, dict(zoom=1.1, zoom_at=-2, fx=500, title="THREE BOMBS · JUST AFTER NOON", kicker=SCH + " · 4 JUNE 1942", ghost=0.6,
    holes=[dict(id="b1", at=0.4, text="1 · FLIGHT DECK", dx=-200, dy=-120), dict(id="b2", at=1.1, text="2 · FUNNEL", dx=0, dy=-260), dict(id="b3", at=1.8, text="3 · FORWARD ELEVATOR", dx=220, dy=-120)],
    lit=[dict(id="uptake", at=1.2), dict(id="fwdmag", at=2.0)])),
  c("yk-plan", "line", 2.8, dict(draw=0.4, bombs=MIDBOMBS, title="THREE BOMBS · JUST AFTER NOON", kicker=SCH + " · 4 JUNE 1942"))),
 ("m14", "c04 funnel", "The second went down her funnel and put out the fires in most of her boilers. Within about half an hour, a dead stop.",
  c("yk-cut", "cut", 2.6, dict(zoom=1.6, zoom_at=-2, fx=470, title="DOWN HER FUNNEL", kicker=SCH, through=dict(id="b2", at=0.3, dur=1.2),
    lit=[dict(id="uptake", at=0.8), dict(id="boiler", at=1.4)], labels=[dict(id="boiler", at=1.6, text="MOST BOILER FIRES OUT", red=True)])),
  c("yk-plan", "line", 2.6, dict(draw=0.4, hl="funnel", hl_at=0.3, title="DEAD IN THE WATER", kicker=SCH, callouts=[dict(x=476, y=150, text="BOMB 2 · DOWN THE FUNNEL", sub="DEAD STOP IN ABOUT HALF AN HOUR", at=0.8, up=130, red=True)]))),
 ("m15", "c05 torpedoes", "Two torpedoes hit her on the port side, about thirty seconds apart.",
  c("yk-plan", "line", 2.6, dict(draw=0.4, side="port", hits=[dict(id="t1", at=0.6, hole=True, text=""), dict(id="t2", at=1.2, hole=True, text="TWO TORPEDOES", sub="ABOUT 30 SECONDS APART", dx=-25)], title="TWO TORPEDOES · PORT SIDE",
    kicker=SCH + " · PORT SIDE · 4 JUNE 1942, MID-AFTERNOON")),
  c("yk-cut", "cut", 2.6, dict(zoom=1.3, zoom_at=-2, fx=445, title="TWO TORPEDOES · PORT SIDE", kicker=SCH, holes=[dict(id="t1", at=0.4, text="1"), dict(id="t2", at=1.0, text="2")],
    flood=[dict(id="boiler", at=0.8, dur=2), dict(id="engine", at=1.2, dur=2)]))),
 ("m16", "c05 list", "Six degrees. Then seventeen. Then more than twenty. By her captain's own account, twenty-six.",
  c("yk-list", "list", 3.4, dict(LIST4)),
  c("yk-sink", "sink", 2.6, dict(title="LEANING TO PORT", kicker="ANIMATION · SCHEMATIC · TIMES APPROXIMATE", side="port", hole_ids=["t1", "t2"], minutes=17, clock0="",
    labels=[dict(min=0, text="TWO TORPEDO HITS", red=True), dict(min=8, text="6°, THEN 17°"), dict(min=17, text="26° · ABANDON SHIP", red=True)],
    pose=[[0, 0, 0, 0], [17, 0, 0.35, 4]]))),
 ("m17", "c05 abandon", "Seventeen minutes after the torpedoes hit, he gave the order to abandon ship.",
  c("yk-sink", "sink", 3.0, dict(title="SEVENTEEN MINUTES", kicker="ANIMATION · SCHEMATIC · TIMES APPROXIMATE", side="port", hole_ids=["t1", "t2"], minutes=17, clock0="",
    labels=[dict(min=0, text="TWO TORPEDO HITS", red=True), dict(min=17, text="ABANDON SHIP", red=True)], pose=[[0, 0, 0, 0], [17, 0, 0.35, 4]])),
  c("yk-tele", "tele", 2.6, dict(title="SEVENTEEN MINUTES", ph="ANIMATION · PHOTO: YORKTOWN LISTING, 4 JUNE 1942 (U.S. NAVY)", y0=0, y1=20, even=True, alt=False,
    items=[dict(year=0, label="TORPEDOES", at=0.2), dict(year=17, label="ABANDON SHIP", at=0.9, red=True)], span={"from": 0, "to": 1, "at": 1.2, "text": "17 MINUTES"}), BG(LISTING))),
 ("m18", "c06 Hiryu", "All four carriers of the Japanese strike force were lost.",
  c("yk-board", "board", 2.6, dict(head="4 JUNE 1942", head_red="", kicker="THE JAPANESE STRIKE FORCE", cards=[
    dict(tag="WRECKED IN A DAY", kind="number", lines=["4", "OF 4 CARRIERS"], at=0.2, red=True), dict(tag="OF THE PEARL HARBOR RAIDERS", kind="number", lines=["4", "OF 6 CARRIERS"], at=1.0)]),
    BG("cm_NH_73064")),
  c("yk-eras", "silhouettes", 2.6, dict(title="ALL FOUR LOST", kicker="ANIMATION · SCHEMATIC · CARRIER SILHOUETTES NOT TO SCALE",
    labels=[dict(text="AKAGI · KAGA · SORYU · HIRYU", at=0.3, x=120, y=300), dict(text="ALL FOUR WRECKED IN A SINGLE DAY", at=1.2, x=120, y=380)]))),
 ("m19", "c06 salvage", "a salvage party went back aboard: twenty-nine officers and a hundred and forty-one men",
  c("yk-count", "count", 2.6, dict(n=170, down=0, saved=170, rate=300, title="THE SALVAGE PARTY · 6 JUNE 1942", kicker="ANIMATION · ONE MARK PER MAN · DANFS",
    phases=[dict(at=0.2, show="all", big="170", sub="29 OFFICERS · 141 MEN")]), BG(LISTING)),
  c("yk-top", "top", 2.6, dict(title="6 JUNE 1942 · BACK ABOARD", kicker="ANIMATION · SCHEMATIC · NOT TO SCALE", sub=None, spread=None, tow=dict(at=0.3),
    labels=[dict(text="VIREO · TOW AT ABOUT 2 KNOTS", x=960, y=200, at=0.4)]))),
 ("m20", "c06 Hammann alongside", "a destroyer came and tied up alongside her starboard side ... It was the Hammann",
  c("yk-top", "top", 2.4, dict(title="6 JUNE 1942 · ALONGSIDE", kicker="ANIMATION · SCHEMATIC · NOT TO SCALE", sub=None, spread=None,
    labels=[dict(text="USS HAMMANN · POWER, PUMPS, WATER", x=960, y=200, at=0.4)])),
  c("yk-list", "list", 2.6, dict(title="THE LIST COMING BACK", kicker="ANIMATION · SCHEMATIC · SEEN FROM ASTERN · 6 JUNE 1942", steps=[dict(at=0.0, deg=24, dur=0.01), dict(at=0.6, deg=22, dur=1.4)],
    num_at=0.0, labels=[dict(text="BACK BY 2 DEGREES", at=1.2, red=True)]))),
 ("m21", "c07 I-168", "lookouts saw four torpedoes coming in from the starboard side. One hit the Hammann. Two more hit the Yorktown. The fourth missed.",
  c("yk-top", "top", 3.6, dict(title="6 JUNE 1942 · I-168", kicker="ANIMATION · SCHEMATIC · NOT TO SCALE", spread=dict(at=0.4, dur=2.4, hits={"hm": [0], "yk": [1, 2]}, text=""),
    hit_text=[dict(who="hm", i=0, text="1 HIT HAMMANN", at=2.6, dx=-60, dy=70), dict(who="yk", i=1, text="2 HIT YORKTOWN", at=2.9, dx=420, dy=-30)])),
  c("yk-eras", "periscope", 2.6, dict(title="I-168 · 6 JUNE 1942", kicker="ANIMATION · SCHEMATIC · THE VIEW FROM I-168", periscope=True, moon=dict(at=99, dur=1, x=1380, y=300),
    labels=[dict(text="INSIDE THE RING OF DESTROYERS", at=1.0, x=120, y=330)]))),
 ("m22", "c07 Hammann dead", "Of the Hammann's two hundred and forty-one men, eighty-one died.",
  c("yk-count", "count", 2.6, dict(n=241, down=81, saved=160, rate=400, title="USS HAMMANN · 6 JUNE 1942", kicker="ANIMATION · ONE MARK PER MAN · NHHC",
    phases=[dict(at=0.2, show="all", big="241", sub="ABOARD"), dict(at=1.4, show="down", big="81", sub="DIED")]), BG(HAMMANN)),
  c("yk-bars", "bars", 2.6, dict(title="USS HAMMANN · 6 JUNE 1942", kicker="ANIMATION · MEN · NHHC", max=250, ticks=[0, 50, 100, 150, 200, 250], tick_fmt="{v}", sheet_h=600,
    items=[dict(label="241 ABOARD", from_=0, to=241, at=0.3), dict(label="81 DIED", from_=0, to=81, at=1.1)]), BG(HAMMANN))),
 ("m23", "c07 last night", "Just after dawn on the seventh of June, she rolled over onto her port side and went down",
  c("yk-sink", "sink", 3.2, dict(title="ONE MORE NIGHT", kicker="ANIMATION · SCHEMATIC · TIMES APPROXIMATE · NOT THE WRECK", side="port", hole_ids=["t1", "t2"], unit="HRS", minutes=16, clock0="",
    labels=[dict(min=0, text="6 JUNE · EARLY AFTERNOON", sub="TWO MORE TORPEDOES"), dict(min=16, text="7 JUNE · JUST AFTER DAWN", sub="ROLLED OVER TO PORT")],
    pose=[[0, 0, 0.2, 2], [12, 0, 0.6, 8], [15, 4, 1.4, 30], [16, 8, 1.9, 120]])),
  c("yk-list", "list", 2.6, dict(title="ROLLED OVER TO PORT", kicker="ANIMATION · SCHEMATIC · SEEN FROM ASTERN · 7 JUNE 1942", steps=[dict(at=0.2, deg=90, dur=2.0)], num_at=99,
    labels=[dict(text="7 JUNE 1942 · JUST AFTER DAWN", at=0.4)]))),
 ("m24", "c08 hangar", "a hand-painted mural ... a 1941 Ford station wagon ... three Dauntless dive bombers",
  c("yk-cut", "cut", 2.8, dict(zoom=1.3, zoom_at=-2, fx=430, title="INSIDE HER HANGAR · APRIL 2025", kicker="ANIMATION · SCHEMATIC · FINDS FROM NOAA OCEAN EXPLORATION (EX2503) · POSITIONS APPROXIMATE",
    only=["hangar"], lit=[dict(id="hangar", at=0.3, v=0.5)], labels=[dict(id="hangar", at=0.6, text="A MURAL · A 1941 FORD? · 3+ DAUNTLESSES", red=True)])),
  c("yk-board", "board", 2.6, dict(head="INSIDE HER HANGAR, ", head_red="APRIL 2025", kicker="NOAA OCEAN EXPLORATION", cards=[
    dict(tag="FOUND", kind="text", lines=["A HAND-PAINTED", "MURAL"], at=0.2), dict(tag="FOUND", kind="text", lines=["WHAT LOOKS LIKE", "A 1941 FORD"], at=0.8),
    dict(tag="FOUND", kind="number", lines=["3+", "DAUNTLESS DIVE BOMBERS"], at=1.4, red=True)]), BG(PLANS))),
 ("m25", "c09 law", "In 2004, Congress passed the Sunken Military Craft Act ... Finders are not keepers.",
  c("yk-case", "case", 2.0, dict(focus=0, title="THE SUNKEN MILITARY CRAFT ACT", kicker="SOURCE: PUBLIC LAW 108-375, TITLE XIV (2004)", stamp="FINDERS ARE NOT KEEPERS", stamp_at=1.0,
    cards=[dict(date="28 OCT 2004", tag="U.S. CONGRESS", lines=["STILL U.S. PROPERTY,", "WHEREVER THEY LIE,", "WHENEVER THEY SANK"], cap="PHOTO: USS YORKTOWN, 1937 (U.S. NAVY)")]), IMGS(TRIALS)),
  c("yk-board", "board", 2.6, dict(head="SUNKEN MILITARY CRAFT ACT, ", head_red="2004", kicker="WHAT THE LAW SAYS", cards=[
    dict(tag="§1401", kind="text", lines=["STILL U.S.", "PROPERTY"], at=0.2), dict(tag="§1406", kind="text", lines=["NO SALVAGE", "RIGHTS"], at=0.8),
    dict(tag="§1402", kind="text", lines=["NO TOUCHING", "WITHOUT A PERMIT"], at=1.4, red=True)]), BG(TRIALS))),
 ("m26", "c09 Java Sea", "In the Java Sea, the wrecks of Allied warships sunk in 1942 have been torn apart by illegal salvagers",
  c("yk-route", "chart", 2.6, dict(title="THE JAVA SEA", kicker="ANIMATION · POSITIONS APPROXIMATE · MAP: NATURAL EARTH", view0=dict(lon=112, lat=-5.5, ppd=60),
    xs=[dict(lon=112.0, lat=-5.0, text="ALLIED WARSHIPS SUNK IN 1942", sub="TORN APART FOR SCRAP", at=0.6, dy=-60)])),
  c("yk-board", "board", 2.6, dict(head="THE JAVA SEA", head_red="", kicker="WHAT THE LAW IS BUILT TO STOP", cards=[
    dict(tag="SUNK IN 1942", kind="text", lines=["ALLIED", "WARSHIPS"], at=0.2), dict(tag="SINCE THEN", kind="text", lines=["TORN APART", "FOR SCRAP"], at=0.9, red=True)]), BG(SMOKE))),
 ("m27", "c09 monument", "first declared in 2006, expanded over her in 2016, and made a national marine sanctuary in 2025",
  c("yk-tele", "tele", 2.8, dict(title="PAPAHĀNAUMOKUĀKEA", ph="ANIMATION · PHOTO: MIDWAY ATOLL, 2008 (USFWS)", y0=2004, y1=2027, even=True, alt=False,
    items=[dict(year=2006, label="MONUMENT", at=0.2), dict(year=2016, label="EXPANDED OVER HER", at=0.8, red=True), dict(year=2025, label="SANCTUARY", at=1.4)]), BG(ATOLL)),
  c("yk-route", "chart", 2.8, dict(title="PAPAHĀNAUMOKUĀKEA", kicker="ANIMATION · BOUNDARIES SIMPLIFIED · MAP: NATURAL EARTH", view0=dict(lon=-170, lat=26, ppd=26),
    pins=[dict(lon=MIDWAY[0], lat=MIDWAY[1], text="MIDWAY", at=0.2, dy=60)], xs=[dict(lon=WRECK[0], lat=WRECK[1], text="USS YORKTOWN", sub="INSIDE THE 2016 EXPANSION", at=0.8, dy=-60)]))),
 ("m28", "c09 answer", "Because American law never lets the sea keep an American warship ... largest protected areas ... what is down there",
  c("yk-light", "light", 2.6, dict(ticks=[0.3, 1.1, 1.9], title="WHY NO ONE MAY TOUCH HER", kicker="THE ANSWER",
    cards=[dict(label="SHE STILL BELONGS TO THE NAVY", cap="SUNKEN MILITARY CRAFT ACT, 2004"), dict(label="INSIDE A VAST PROTECTED OCEAN", cap="PAPAHĀNAUMOKUĀKEA"),
           dict(label="A WAR GRAVE", cap="USS YORKTOWN, 1937 (U.S. NAVY)")]), IMGS(PLANS, ATOLL, TRIALS)),
  c("yk-board", "board", 2.6, dict(head="WHY NO ONE MAY TOUCH HER", head_red="", kicker="THE ANSWER", cards=[
    dict(tag="THE LAW", kind="text", lines=["SHE STILL BELONGS", "TO THE NAVY"], at=0.2), dict(tag="THE PLACE", kind="text", lines=["A VAST PROTECTED", "OCEAN"], at=0.9),
    dict(tag="THE MEN", kind="text", lines=["A WAR GRAVE"], at=1.6, red=True)]), BG(TRIALS))),
]
def fix(p):   # 'from' is a Python keyword: items use from_
    if isinstance(p, dict): return {("from" if k == "from_" else k): fix(v) for k, v in p.items()}
    if isinstance(p, list): return [fix(v) for v in p]
    return p
if __name__ == "__main__":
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
    if not only: json.dump(out, open(os.path.join(H, "moments.json"), "w"), indent=1, ensure_ascii=False)
    print(len(out), "moments")
