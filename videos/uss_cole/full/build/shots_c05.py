"""c05 Who Did This (5:53-7:45): the Navy investigation (both halves), the commission, The Sullivans, al-Qaeda per the 9/11 Commission,
the 2003 indictment, al-Badawi."""
from shots_common import *
JAG = dict(head="NAVY INQUIRY, 2001 ", head_red="")
C1 = dict(tag="REQUIRED IN PORT", kind="number", lines=["62 SECURITY", "MEASURES"])
C2 = dict(tag="NAVY INVESTIGATING OFFICER", kind="number", lines=["ABOUT HALF:", "NOT IN PLACE"])
C3 = dict(tag="ADMIRALS WHO REVIEWED IT", kind="number", lines=["CAPTAIN ACTED", "REASONABLY"])
C4 = dict(tag="ADMIRALS WHO REVIEWED IT", kind="number", lines=["FULL SECURITY WOULD", "NOT HAVE STOPPED IT"])
SULL = dict(title="ADEN HARBOUR, 3 JAN 2000 · USS THE SULLIVANS", kicker="ANIMATION · SCHEMATIC · NOT TO SCALE · 9/11 COMMISSION REPORT")
SHOTS = [
 ("Because back in Washington", P(COHEN, "DEFENSE SECRETARY WILLIAM COHEN ON THE USS COLE COMMISSION REPORT, JAN 2001 (DOD)", "in", [0.5, 0.08])),
 ("It was who had done this", K(F(TOUR, 269.0, "THE HALL OF HEROES PLAQUES ABOARD USS COLE · U.S. NAVY (DVIDS)"), [{"text": "WHO DID THIS?", "at": "@who", "size": 100}, {"text": "HOW WAS IT ALLOWED?", "at": "@how", "size": 90, "color": "#D9572B"}], dim=0.5)),
 ("The Navy investigated first", F(CEREMONY14, 6.0, "USS COLE'S CREW IN RANKS, 2014 · U.S. NAVY (DVIDS)")),
 ("Its investigating officer found", L("cole-board", cards=[dict(C1, at=0.1), dict(C2, at="@half")], verdict="", verdict_at=99, assets={"bg.jpg": PH(COLE_HOME)}, **JAG)),
 ("the Cole was supposed to take", K(P(COLE_HOME, "USS COLE, NORFOLK, 1990s (U.S. NAVY / NARA)", "in", [0.5, 0.5]), [{"text": "ABOUT HALF", "at": 0.1, "size": 100}, {"text": "NOT IN PLACE", "at": "@not", "size": 110, "color": "#D9572B"}], kicker="THE NAVY'S INVESTIGATING OFFICER", dim=0.55)),
 ("But the admirals who reviewed", K(F(CEREMONY14, 245.0, "A SAILOR WITH THE FLAG, USS COLE MEMORIAL CEREMONY, 2014 · U.S. NAVY (DVIDS)"), [{"text": "CAPTAIN ACTED", "at": "@reasonably", "size": 100}, {"text": "REASONABLY", "at": "@reasonably", "size": 110, "color": "#D9572B"}], kicker="THE ADMIRALS WHO REVIEWED IT", dim=0.55)),
 ("and that even full security", L("cole-board", cards=[dict(C2, at=-1), dict(C3, at=-1), dict(C4, at="@stopped")], verdict="", verdict_at=99, assets={"bg.jpg": PH(COLE_HOME)}, **JAG)),
 ("The Navy's top admiral", F(CEREMONY14, 117.0, "USS COLE'S OFFICERS AND CHIEFS IN RANKS, 2014 · U.S. NAVY (DVIDS)")),
 ("the system, all of us", L("cole-board", head="THE NAVY'S TOP ADMIRAL ", head_red="", cards=[dict(tag="ADM. VERN CLARK, CHIEF OF NAVAL OPERATIONS, JAN 2001", at="@system", kind="quote",
     lines=["“the system – all of us –", "did not equip this", "Skipper for success”"])], verdict="", verdict_at=99, assets={"bg.jpg": PH(COLE_HOME)})),
 ("No one was punished", K(F(CEREMONY14, 33.0, "USS COLE'S COLOUR GUARD, 2014 · U.S. NAVY (DVIDS)"), [{"text": "NO ONE PUNISHED", "at": "@punished", "size": 110}], dim=0.5)),
 ("A separate Pentagon commission", [P(COMMISSION, "GEN. WILLIAM CROUCH AND ADM. HAROLD GEHMAN, CO-CHAIRS OF THE USS COLE COMMISSION (DOD)", "in", [0.5, 0.45]),
     mapshot("gulf_of_aden", [{"t": 0, "lon": 43.0, "lat": 11.6, "alt": 850, "look": [44.2, 13.6], "fov": 40}, {"t": 4.0, "lon": 43.4, "lat": 11.8, "alt": 780, "look": [44.6, 13.5], "fov": 40}],
       [banner("SHIPS IN TRANSIT", "THE COMMISSION'S CONCERN"), pin("RED SEA"), pin("ADEN", True)],
       [{"fixed": [36, 78], "at": 0}, {"lon": 41.6, "lat": 15.5, "at": 0.3}, {"lon": ADEN[0], "lat": ADEN[1], "at": 0.6}],
       dashed=[{"pts": [[41.2, 16.5], [43.2, 12.7], [44.98, 12.79], [48, 12.5], [50.5, 12.2]], "color": 0xD9572B, "at": 0.2, "dur": 2.5}])]),
 ("It made fifty-three", N(P("dvids_img_6387513", "THE USS COLE COLOUR GUARD, 20TH ANNIVERSARY, NORFOLK, 2020 (U.S. NAVY / DVIDS)", "in", [0.5, 0.5]), "THE USS COLE COMMISSION, 9 JAN 2001", "53", "@fifty", "RECOMMENDATIONS")),
 ("It had been told not to look", K(F(TOUR, 275.5, "MEMORIAL STARS SET IN COLE'S DECK · U.S. NAVY (DVIDS)"), [{"text": "NO INDIVIDUAL BLAME", "at": "@blame", "size": 100}], kicker="ITS ORDERS FROM THE DEFENSE SECRETARY", dim=0.5)),
 ("And then investigators found", P(ADEN_LIGHT + "_c", "THE HARBOUR ENTRANCE LIGHT, ADEN · PHOTO T3N60, CC BY-SA 3.0 (COMMONS)", "in", [0.4, 0.5])),
 ("Nine months before the Cole", L("cole-tele", y0=1999.6, y1=2001.2, items=[dict(year=2000.0, text="JAN 2000", label="THE SULLIVANS", at="@January", red=True), dict(year=2000.78, text="OCT 2000", label="COLE", at=0.2)],
     span=None, title="TWO ATTEMPTS, ONE HARBOUR", ph="9/11 COMMISSION REPORT, 2004", assets={"bg.jpg": PH(ADEN_AIR)})),
 ("the same plotters had tried", L("cole-top", moor_at=-2, boat=dict(at=0.3, dur=3.0, stop=0.55, text="THE SAME PLAN", sub="9/11 COMMISSION REPORT"), **SULL)),
 ("the USS The Sullivans", L("cole-top", moor_at=-2, boat=dict(at=-6, dur=0.1, stop=0.55), labels=[dict(text="USS THE SULLIVANS (DDG-68)", sub="ANOTHER ARLEIGH BURKE-CLASS DESTROYER", x=960, y=900, at="@Sullivans", red=True)], **SULL)),
 ("Their boat was so overloaded", L("cole-tele", y0=1999.6, y1=2001.2, items=[dict(year=2000.0, text="FOUNDERED", label="JAN 2000 · THE SULLIVANS PLOT", at=-1, red=True), dict(year=2000.78, text="OCT 2000", label="COLE", at=-1)],
     span=None, title="TWO ATTEMPTS, ONE HARBOUR", ph="9/11 COMMISSION REPORT, 2004", assets={"bg.jpg": PH(ADEN_AIR)})),
 ("The plotters saved the explosives", K(P(ADEN_TANKS, "STEAMER POINT, ADEN, 2013 · PHOTO BRIAN HARRINGTON SPIER, CC BY-SA 2.0 (COMMONS)", "in", [0.5, 0.5]), [{"text": "THEY WAITED", "at": "@waited", "size": 90}, {"text": "FOR THE NEXT SHIP", "at": "@next", "size": 100, "color": "#D9572B"}], dim=0.55)),
 ("Nobody in America knew", K(F(PHOTOEX25, 3.2, "USS COLE'S OFFICERS ON THE BRIDGE WING AT SEA, 2025 · U.S. NAVY (DVIDS)"), [{"text": "NOBODY IN AMERICA KNEW", "at": "@Nobody", "size": 90}], dim=0.5)),
 ("the Cole attack a full", L("cole-board", head="WHO WAS BEHIND IT ", head_red="", cards=[dict(tag="9/11 COMMISSION REPORT, 2004", at="@operation", kind="quote", lines=["“a full-fledged", "al Qaeda operation”"])],
     verdict="", verdict_at=99, assets={"bg.jpg": PH(MEM00)})),
 ("supervised by Osama", L("cole-board", head="WHO WAS BEHIND IT ", head_red="", cards=[dict(tag="9/11 COMMISSION REPORT, 2004", at=-1, kind="quote", lines=["“a full-fledged", "al Qaeda operation”"]),
     dict(tag="9/11 COMMISSION REPORT, 2004", at="@supervised", kind="quote", lines=["“supervised directly", "by Bin Ladin”"])], verdict="", verdict_at=99, assets={"bg.jpg": PH(MEM00)})),
 ("Less than a year after it", K(F(CEREMONY14, 250.0, "THE FLAG ABOARD USS COLE, 2014 · U.S. NAVY (DVIDS)"), [{"text": "LESS THAN A YEAR LATER:", "at": "@year", "size": 86}, {"text": "SEPTEMBER 11, 2001", "at": "@September", "size": 100, "color": "#D9572B"}], dim=0.5)),
 ("In 2003, American prosecutors", N(F(ARLINGTONV, 78.8, "YOUNG SAILORS AT A COLE REMEMBRANCE, ARLINGTON · U.S. NAVY (DVIDS)"), "INDICTED IN NEW YORK, MAY 2003", "2", "@two", "YEMENI MEN")),
 ("for their alleged part", K(P(COLE_TURN, "USS COLE AT SEA, 2000 (U.S. NAVY / NARA)", "in", [0.5, 0.5]), [{"text": "AN ALLEGED PART", "at": "@alleged", "size": 100}, {"text": "IN THE PLOT", "at": "@plot", "size": 100, "color": "#D9572B"}], kicker="AN INDICTMENT IS AN ACCUSATION", dim=0.55)),
 ("Neither ever faced", K(F(COURTV, 45.0, "EMPTY MEMBERS' CHAIRS, COMMISSIONS COURTROOM, GUANTÁNAMO, 2012 · DOD (DVIDS)"), [{"text": "NEITHER FACED", "at": "@Neither", "size": 96}, {"text": "A U.S. JURY", "at": "@jury", "size": 110, "color": "#D9572B"}], dim=0.5)),
 ("One of them, Jamal", L("cole-board", head="NEW YORK, MAY 2003 ", head_red="", cards=[dict(tag="INDICTED 2003, NEVER TRIED", at=0.05, kind="number", lines=["JAMAL AL-BADAWI"])],
     verdict="", verdict_at=99, assets={"bg.jpg": PH(COLE_AIR)})),
 ("was killed in an American", mapshot("gulf_of_aden",
     [{"t": 0, "lon": 44.9, "lat": 13.3, "alt": 750, "look": [45.3, 15.0], "fov": 40}, {"t": 6.0, "lon": 45.0, "lat": 13.8, "alt": 600, "look": [45.32, 15.2], "fov": 38}],
     [banner("MARIB, YEMEN", "1 JAN 2019 · U.S. STRIKE (CENTCOM)"), pin("JAMAL AL-BADAWI KILLED", True)],
     [{"fixed": [36, 78], "at": 0}, {"lon": 45.32, "lat": 15.46, "at": "@killed"}],
     rings=[{"lon": 45.32, "lat": 15.46, "color": 0xD9572B, "radius": 5, "at": "@killed"}])),
 ("And one name kept coming up", K(P(COURT_TERM, "THE MILITARY COMMISSIONS COURTHOUSE, GUANTÁNAMO BAY (DOD)", "in", [0.5, 0.5]), [{"text": "ONE NAME", "at": "@name", "size": 120}], dim=0.55)),
]
