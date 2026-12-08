"""c09 The Last Man (12:16-14:28 + 12 s end screen): LST-779's log and the 2017 find (m22 route chart, the west_pacific map, indy-depth
line art; never the Petrel footage); a war grave; Harold Bray (official NHHC/DVIDS material only: the 2018 reunion and 2023 Navy photos;
nothing from the 'Courtesy of Sara Vladic' segments or family photos in dvids_vid_1010719); 14 left in 2018; 13 re-classed 2022; the
last eight (press, attributed); Benicia (california map); the answer (m24 board); the closing question; the hook line again over the
memorial count (1,195 marks, one stays lit); end screen = the ship off Mare Island, July 1945."""
from shots_common import *

RED_ = "#D9572B"
GUAM_ = [144.75, 13.45]; X30 = [134.8, 12.03]; LST = [138.6, 12.6]
RT = dict(title="THE SEARCH FOR THE WRECK", kicker="ANIMATION · POSITIONS APPROXIMATE · THE WRECK'S POSITION IS NOT PUBLISHED · MAP: NATURAL EARTH",
          view0={"lon": 138.5, "lat": 12, "ppd": 68})
TR = dict(pts=[GUAM_, X30], dur=1.2)
PIN_G = dict(lon=GUAM_[0], lat=GUAM_[1], text="GUAM", align="right", dy=-56)
PIN_L = dict(lon=LST[0], lat=LST[1], text="LST-779", sub="PASSED HER ON HER LAST DAY", dy=-70)
XS = dict(lon=X30[0], lat=X30[1], text="THE 1945 POSITION", sub="WHERE THE NAVY HAD PLACED HER", dy=40)
N1 = dict(text="LST-779'S LOGBOOK", x=1040, y=700); N2 = dict(text="ITS POSITION MOVED THE SEARCH", x=1040, y=775)
N3 = dict(text="FOUND DOZENS OF MILES AWAY", sub="MORE THAN THREE MILES DOWN · A WAR GRAVE", x=1040, y=865, red=True)
WHY = dict(head="NEARLY 1,200 MEN, DOWN TO ONE", head_red="", kicker="ANIMATION · THE ANSWER", assets={"bg.jpg": PH("cm_USS_Indianapolis_CA_35_underway_in_1944_stbd")})
W1 = dict(tag="BECAUSE · CONGRESS LATER FOUND (2000)", kind="text", lines=["SHE SAILED ALONE;", "A WARNING NEVER", "REACHED HER CAPTAIN"])
W2 = dict(tag="BECAUSE · NAVY COURT OF INQUIRY (NHHC)", kind="text", lines=["NOBODY REPORTED", "HER MISSING"])
W3 = dict(tag="BECAUSE · AS THE SURVIVORS SAID", kind="text", lines=["THE NAVY NEEDED", "SOMEONE TO BLAME"])

SHOTS = [
 ("There was still one thing missing", P("cm_Indianapolis_Heavy_CA35_Aerial_Starboard_Bow_Und", "USS INDIANAPOLIS UNDER WAY, 27 SEPT 1939 (U.S. NAVY / NARA)", "in", [0.5, 0.5])),
 ("For seventy two years, nobody knew", mapshot("west_pacific",   # critic r1: replaces a 3rd use of the 2018 DVIDS sea clip
     [{"t": 0, "lon": 134.8, "lat": 8.4, "alt": 950, "look": X30, "fov": 40}, {"t": 3.8, "lon": 134.8, "lat": 8.9, "alt": 820, "look": X30, "fov": 39}],
     [banner("72 YEARS", "NOBODY KNEW EXACTLY WHERE SHE LAY · 1945–2017"), pin("THE 1945 POSITION")],
     [{"fixed": [36, 78], "at": 0}, {"lon": X30[0], "lat": X30[1], "at": "@nobody"}],
     rings=[{"lon": X30[0], "lat": X30[1], "color": CYAN, "radius": 10, "at": "@nobody"}])),
 ("Then a Navy historian, Richard Hulver", LT(P("cm_USS_Indianapolis_last_voyage_chart", "A U.S. NAVY CHART OF HER LAST VOYAGE (U.S. NAVY / NHHC)", "in", [0.5, 0.45]),
     "A NAVY HISTORIAN · NHHC", "RICHARD HULVER", at=0.4)),
 ("the logbook of that small landing ship", L("indy-route", tracks=[dict(TR, at=0.1)], pins=[dict(PIN_G, at=0.05), dict(PIN_L, at="@LST")], xs=[dict(XS, at=0.9)],
     notes=[dict(N1, at=0.3)], **RT)),
 ("which had passed her on her final day", L("indy-route", tracks=[dict(TR, at=-2)], pins=[dict(PIN_G, at=-1), dict(PIN_L, at=-1)], xs=[dict(XS, at=-1)],
     notes=[dict(N1, at=-1), dict(N2, at="@moved")], **RT)),
 ("In August 2017, a research team", mapshot("west_pacific",
     [{"t": 0, "lon": 136.2, "lat": 9.0, "alt": 700, "look": X30, "fov": 40}, {"t": 4.5, "lon": 135.8, "lat": 9.8, "alt": 560, "look": X30, "fov": 38}],
     [banner("AUGUST 2017", "A RESEARCH TEAM FINDS HER · THE WRECK'S POSITION IS NOT PUBLISHED"), pin("THE 1945 POSITION", True)],
     [{"fixed": [36, 78], "at": 0}, {"lon": X30[0], "lat": X30[1], "at": 0.4}],
     rings=[{"lon": X30[0], "lat": X30[1], "color": RED, "radius": 8, "at": 0.4}])),
 ("more than three miles down", L("indy-depth", title="MORE THAN THREE MILES DOWN", depth_text="MORE THAN 3 MILES", depth_sub="≈18,000 FT", draw_at=0.05, drop={"at": "@three", "dur": 1.2},
     comps=[], found={"at": "@Philippine", "text": "FOUND AUG 2017", "sub": "A WAR GRAVE · STILL NAVY PROPERTY"})),
 ("dozens of miles from where", L("indy-route", tracks=[dict(TR, at=-2)], pins=[dict(PIN_G, at=-1), dict(PIN_L, at=-1)], xs=[dict(XS, at=-1)],
     notes=[dict(N1, at=-1), dict(N2, at=-1), dict(N3, at="@dozens")], **RT)),
 ("The wreck is a war grave", K(P("dvids_img_6291005", "SAILORS READY A WREATH FOR THE SEA, 75TH ANNIVERSARY, JULY 2020 (U.S. NAVY / DVIDS)", "in", [0.5, 0.45]),
     [{"text": "A WAR GRAVE", "at": "@war", "size": 120}, {"text": "STILL NAVY PROPERTY", "at": "@belongs", "size": 90, "color": RED_}], dim=0.5)),
 ("Harold Bray told the Navy", P("dvids_img_4576813", "SURVIVOR HAROLD BRAY (LEFT) AT THE USS INDIANAPOLIS REUNION, 20 JULY 2018 (U.S. NAVY / DVIDS)", "in", [0.3, 0.3])),
 ("a day he had been looking", K(F("dvids_vid_761118", 100.0, "THE COLOURS PRESENTED ABOARD USS INDIANAPOLIS (LCS 17), JULY 2020 · U.S. NAVY (DVIDS)"),
     [{"text": "“A DAY I HAD BEEN LOOKING", "at": 0.1, "size": 80}, {"text": "FORWARD TO FOR 72 YEARS”", "at": "@seventy", "size": 84, "color": RED_}],
     kicker="HAROLD BRAY ON THE FIND · NHHC, 2018", dim=0.5)),
 ("A year later, only fourteen", N(P("dvids_img_6291003", "A RIFLE SALUTE FOR USS INDIANAPOLIS, 75TH ANNIVERSARY, JULY 2020 (U.S. NAVY / DVIDS)", "in", [0.4, 0.45]),
     "SURVIVORS STILL ALIVE, JULY 2018", "14", "@fourteen")),
 ("In 2022, the Navy changed", P("dvids_img_7342872", "A WREATH ON USS INDIANAPOLIS (LCS 17), REMEMBRANCE CEREMONY, 29 JULY 2022 (U.S. NAVY / DVIDS)", "in", [0.5, 0.5])),
 ("thirteen of her lost sailors", N(P("dvids_img_7342883", "SAILORS PREPARE A WREATH FOR USS INDIANAPOLIS, MAYPORT, 29 JULY 2022 (U.S. NAVY / DVIDS)", "in", [0.5, 0.4]),
     "SAILORS: 'UNACCOUNTED FOR' TO 'BURIED AT SEA', 2022", "13", "@thirteen")),
 ("And in November 2026, researchers", P("dvids_img_6673184", "A SAILOR AT THE USS INDIANAPOLIS MEMORIAL, INDIANAPOLIS, MAY 2021 · U.S. NAVY (DVIDS)", "in", [0.22, 0.62])),
 ("researchers working with the ship's", L("indy-board", head="NOVEMBER 2026", head_red="",
     kicker="ANIMATION · PRESS REPORT (NAVY TIMES, 9 NOV 2026) · NOT A NAVY ANNOUNCEMENT", assets={"bg.jpg": PH("dvids_img_9232828")},
     cards=[dict(tag="RESEARCHERS WITH THE LEGACY ORGANIZATION", kind="number", lines=["8", "THE LAST MEN BURIED AT SEA,", "TRACED FROM RECORDS"], at="@eight", red=True)])),
 ("buried at sea, whose families may never|+1.1", K(P("dvids_img_6673185", "SAILORS LAY A WREATH AT THE USS INDIANAPOLIS MEMORIAL, MAY 2021 (U.S. NAVY / DVIDS)", "in", [0.5, 0.5]),
     [{"text": "THEIR FAMILIES", "at": "@families", "size": 100}, {"text": "MAY NEVER HAVE BEEN TOLD", "at": "@never", "size": 90, "color": RED_}], kicker="AS REPORTED, NOV 2026", dim=0.5)),
 ("and were looking for those families", N(F("dvids_vid_761118", 5.8, "OFFICERS SALUTE ABOARD USS INDIANAPOLIS (LCS 17), JULY 2020 · U.S. NAVY (DVIDS)"),
     "LOOKING FOR THE FAMILIES", "81", "@eighty", "YEARS LATE")),
 ("The reunions grew smaller", P("dvids_img_5863327", "SURVIVOR DICK THELEN AT LCS 17'S COMMISSIONING, BURNS HARBOR, OCT 2019 · U.S. NAVY (DVIDS)", "in", [0.5, 0.4])),
 ("Since 2022, Harold Bray has been", L("indy-tele", title="316 CAME HOME", ph="ANIMATION · PHOTO: HAROLD BRAY WITH NAVY CHIEF SELECTEES, BENICIA, 2023 (U.S. NAVY)",
     even=True, alt=False, dim=0.6, assets={"bg.jpg": PH("dvids_img_8052293")},
     items=[dict(year=1945, label="316 CAME HOME", at=0.05), dict(year=2018, label="14 SURVIVORS LEFT", at=0.2), dict(year=2022, label="ONE: HAROLD BRAY", at="@2022", red=True)])),
 ("A Navy caption credits him", N(F("ia_NPC_11032", 246.0, ILL + "U.S. NAVY FILM · MEN IN LIFE JACKETS SWIM TO A RAFT, RESCUE DRILL, FEB 1945"),
     "A NAVY CAPTION (2023): HE HELPED SAVE", "18", "@eighteen", "SHIPMATES")),
 ("In June he turned ninety nine", mapshot("california",
     [{"t": 0, "lon": -120.6, "lat": 35.2, "alt": 650, "look": [-122.2, 37.9], "fov": 40}, {"t": 3.0, "lon": -120.9, "lat": 35.7, "alt": 560, "look": [-122.2, 37.95], "fov": 39}],
     [banner("JUNE 2026", "HAROLD BRAY TURNS 99 · NHHC")], [{"fixed": [36, 78], "at": 0}])),
 ("in the California town", mapshot("california",
     [{"t": 0, "lon": -121.7, "lat": 37.0, "alt": 280, "look": BENICIA, "fov": 37}, {"t": 4.0, "lon": -121.85, "lat": 37.3, "alt": 220, "look": BENICIA, "fov": 36}],
     [banner("BENICIA, CALIFORNIA", "HIS HOME FOR MORE THAN 70 YEARS"), pin("BENICIA", True)],
     [{"fixed": [36, 78], "at": 0}, {"lon": BENICIA[0], "lat": BENICIA[1], "at": "@town"}],
     rings=[{"lon": BENICIA[0], "lat": BENICIA[1], "color": RED, "radius": 4, "at": "@town"}])),
 ("and the town dedicated a monument", mapshot("california",
     [{"t": 0, "lon": -122.0, "lat": 37.55, "alt": 190, "look": BENICIA, "fov": 35}, {"t": 3.5, "lon": -122.05, "lat": 37.65, "alt": 160, "look": BENICIA, "fov": 34}],
     [banner("BENICIA, JUNE 2026", "A MONUMENT TO HIM · PRESS REPORT (MILITARY TIMES, 15 JUNE 2026)"), pin("BENICIA", True)],
     [{"fixed": [36, 78], "at": 0}, {"lon": BENICIA[0], "lat": BENICIA[1], "at": "@monument"}])),
 ("So how did nearly twelve hundred men", N(F("ia_NPC_8708", 342.0, "OFFICERS POSED ON USS INDIANAPOLIS' DECK, 1945 · U.S. NAVY FILM (NARA)"),
     "NEARLY 1,200 MEN, DOWN TO", "1", "@one")),
 ("Because the ship sailed alone|+0.5", L("indy-board", cards=[dict(W1, at="@sailed")], **WHY)),
 ("Because when she did not arrive", K(F("nara_77256", 277.6, ILL + "U.S. NAVY FILM · A FLEET ANCHORAGE, 1944"),
     [{"text": "SHE DID NOT ARRIVE.", "at": "@arrive", "size": 96}, {"text": "NOBODY REPORTED HER MISSING", "at": "@reported", "size": 84, "color": RED_}],
     kicker="BECAUSE · NAVY COURT OF INQUIRY", dim=0.5)),
 ("Because afterwards, as the survivors", L("indy-board", cards=[dict(W1, at=-1), dict(W2, at=-1), dict(W3, at="@survivors")], **WHY)),
 ("And underneath even that", L("indy-board", cards=[dict(W1, at=-1), dict(W2, at=-1), dict(W3, at=-1)], **WHY)),   # critic r1: the board carries on (no generic DE film)
 ("because for decades most people", L("indy-board", cards=[dict(W1, at=-1), dict(W2, at=-1), dict(W3, at=-1)], verdict="A MOVIE, NOT THE RECORD", verdict_at="@movie", **WHY)),
 ("What do you think", K(P("cm_USS_Indianapolis_CA_35_underway_in_1939", "USS INDIANAPOLIS UNDER WAY, 1939 (U.S. NAVY)", "in", [0.68, 0.45]),   # critic r1: no admirals that read as McVay
     [{"text": "SHOULD A CAPTAIN CARRY THE BLAME", "at": "@captain", "size": 76}, {"text": "FOR A WARNING THAT NEVER REACHED HIM?", "at": "@warning", "size": 72, "color": RED_}], dim=0.5)),
 ("Tell me in the comments", F("dvids_vid_717176", 1.5, "USS INDIANAPOLIS (LCS 17), TODAY'S SHIP OF THE NAME, 2019 · U.S. NAVY (DVIDS)")),
 ("Nearly twelve hundred men sailed", L("indy-count", rate=1400, kicker="ANIMATION · ONE MARK PER MAN · NHHC FINAL ACCOUNTING", assets={"bg.jpg": PH("derived_sea_505631723")},
     phases=[dict(at=0.2, show="all", big="1,195", sub="SAILED ON HER LAST VOYAGE"), dict(at="@One", show="saved", lit=1, big="1", sub="STILL ALIVE AS OF DEC 2026 · HAROLD BRAY, 99")])),
 ("One of them is still alive|+2.2", [P("cm_80_G_463063", "USS INDIANAPOLIS AT NEW YORK, 31 MAY 1934 (U.S. NAVY / NARA 80-G-463063)", "out", [0.45, 0.6]),
     P("cm_NH_53230", "USS INDIANAPOLIS AT PEARL HARBOR, c.1937 (U.S. NAVY / NHHC NH 53230)", "out", [0.5, 0.5]),
     P("nara_148727930", "USS INDIANAPOLIS OFF MARE ISLAND, 10 JULY 1945, SIX DAYS BEFORE SHE SAILED (U.S. NAVY / NARA)", "out", [0.5, 0.5])]),
]
