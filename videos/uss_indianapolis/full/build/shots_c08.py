"""c08 Fifty-Five Years (10:33-12:16): Jaws (1975) NAMED ONLY - no film material, Quint's errors as cards vs the record (m20 board);
Hunter Scott (no photo exists: a chart pin, cards, survivors' official 2015 interviews); Washington, Sept 1999 (chesapeake map);
Hashimoto's letter (route chart); Public Law 106-398 and the 2001 file (m21 telestrator; background = survivors with the new ship's
crew, 2019, because McVay's Guam photo is already used twice in c01/c03); the Gold Medal."""
from shots_common import *

RED_ = "#D9572B"
SEA_P = "derived_sea_505631723"
QB = dict(head="THE SPEECH VS ", head_red="THE RECORD", kicker="ANIMATION · JAWS (1975), A FICTIONAL CHARACTER'S SPEECH · NAMED ONLY", assets={"bg.jpg": PH("nara_496082668")})
Q_REC = "THE RECORD · NHHC FINAL ACCOUNTING"
TELE8 = dict(title="THE WORD 'EXONERATED'", ph="ANIMATION · PHOTO: INDIANAPOLIS SURVIVORS MEET THE NEW SHIP'S CREW, 2019 (U.S. NAVY)", even=True, alt=False, dim=0.5, lfs=32,
             assets={"bg.jpg": PH("dvids_img_5024694")})
I99 = dict(year=1999, text="SEPT 1999", label="SENATE HEARING", at=-1)
I00 = dict(year=2000, text="OCT 2000", label="A LAW SAYS HIS RECORD", quote=["“should now reflect that", "he is exonerated”"], sub="PUBLIC LAW 106-398, 2000")
I01 = dict(year=2001, text="JULY 2001", label=["THE NAVY PUT", "THOSE WORDS IN HIS FILE"])
NOTE = dict(text="THE VERDICT WAS NEVER FORMALLY OVERTURNED", red=True, size=50, y=925)
TOKYO, CAPITOL, PENSACOLA = [139.7, 35.7], [-77.009, 38.89], [-87.22, 30.42]

SHOTS = [
 ("Seven years later came the film", N(F("dvids_vid_640884", 34.3, ILL + "U.S. NAVY VIDEO · SHIPS ON THE OPEN PHILIPPINE SEA, 2018 (DVIDS)"),
     "SEVEN YEARS LATER: A MOVIE, JAWS", "1975", "@1975")),
 ("a shark hunter named Quint", K(F("dvids_vid_640884", 49.0, ILL + "U.S. NAVY VIDEO · SHIPS ON THE PHILIPPINE SEA FROM ABOVE, 2018 (DVIDS)"),
     [{"text": "QUINT,", "at": "@Quint", "size": 110}, {"text": "A FICTIONAL CHARACTER", "at": "@tells", "size": 84}], kicker="JAWS (1975) · NAMED ONLY", dim=0.5)),
 ("For millions of people, that speech", F("dvids_vid_420971", 52.0, "THE SHIP'S BELL, U.S.S. INDIANAPOLIS 1932 · U.S. NAVY VIDEO, 2015 (DVIDS)")),
 ("the name Indianapolis", F("dvids_vid_420971", 37.3, "A SURVIVOR'S NAMEPLATE: USS INDIANAPOLIS (CA-35) · U.S. NAVY VIDEO, 2015 (DVIDS)")),
 ("But he dates the sinking to June", K(P(SEA_P, "THE OPEN SEA (CROPPED FROM A U.S. NAVY PHOTO, 10 JULY 1945, NARA)", "right", [0.5, 0.5]),
     [{"text": "QUINT: JUNE", "at": "@June", "size": 96}, {"text": "THE RECORD: 30 JULY 1945", "at": 1.6, "size": 90, "color": RED_}], kicker="THE SPEECH VS THE RECORD", dim=0.5)),
 ("He puts eleven hundred men|+0.3", L("indy-board", cards=[dict(tag="QUINT, IN JAWS (1975)", kind="text", lines=["1,100 MEN", "IN THE WATER"], small="A FICTIONAL CHARACTER", at="@eleven"),
     dict(tag=Q_REC, kind="text", lines=["CLOSE TO 900", "IN THE WATER"], small="1,195 ABOARD", at="@real", red=True)], **QB)),
 ("And he leaves the impression", L("indy-board", cards=[dict(tag="THE IMPRESSION THE SPEECH LEAVES", kind="text", lines=["THE SHARKS TOOK", "ALMOST EVERYONE ELSE"], at="@impression"),
     dict(tag="THE RECORD", kind="text", lines=["MOST DIED OF THIRST,", "EXPOSURE AND WOUNDS"], small="NO ONE KNOWS HOW MANY THE SHARKS TOOK", at="@everyone")],
     verdict="THEY DID NOT", verdict_at="@They", **QB)),
 ("Still, the speech did something", P("dvids_img_6673183", "A SAILOR AT THE USS INDIANAPOLIS MEMORIAL, INDIANAPOLIS, MAY 2021 · U.S. NAVY (DVIDS)", "in", [0.5, 0.45])),
 ("Years later, a sixth grader", L("indy-route", title="PENSACOLA, FLORIDA", kicker="ANIMATION · MAP: NATURAL EARTH · NO PHOTO SHOWN", view0={"lon": -84, "lat": 33.5, "ppd": 42},
     pins=[dict(lon=PENSACOLA[0], lat=PENSACOLA[1], text="PENSACOLA", sub="A SIXTH GRADER, HUNTER SCOTT", at="@Pensacola", red=True, dy=40)])),
 ("named Hunter Scott saw the film", K(P("cm_USS_Cecil_J_Doyle_DE_368_war_diary_1_5_August_19", "A PAGE OF THE WAR DIARY OF USS CECIL J. DOYLE, AUGUST 1945 (U.S. NAVY / NARA)", "in", [0.5, 0.35]),
     [{"text": "HUNTER SCOTT", "at": "@Hunter", "size": 100}, {"text": "A SCHOOL HISTORY PROJECT", "at": "@school", "size": 90, "color": RED_}],
     kicker="SPARKED BY THE MOVIE · NO PHOTO SHOWN", dim=0.5)),
 ("He sent questions to the survivors", F("dvids_vid_719008", 22.0, "A USS INDIANAPOLIS SURVIVOR, INTERVIEWED 2015 · U.S. NAVY (DVIDS)")),
 ("Their answers kept saying", F("dvids_vid_719008", 67.1, "SURVIVOR EDGAR HARRELL, INTERVIEWED 2015 · U.S. NAVY (DVIDS)")),
 ("Their captain had been made", K(F("dvids_vid_719008", 90.8, "SURVIVOR CLEATUS LEBOW, INTERVIEWED 2015 · U.S. NAVY (DVIDS)"),
     [{"text": "THEIR CAPTAIN", "at": "@captain", "size": 96}, {"text": "MADE TO CARRY THE BLAME", "at": "@carry", "size": 92, "color": RED_}], kicker="WHAT THE SURVIVORS SAID", dim=0.5)),
 ("The project went further", F("dvids_vid_420942", 18.5, "SAILORS GIVE ROSES TO USS INDIANAPOLIS SURVIVORS, 70TH REUNION, 2015 · U.S. NAVY (DVIDS)")),
 ("It reached Congress", [
   mapshot("chesapeake",
     [{"t": 0, "lon": -76.5, "lat": 37.6, "alt": 190, "look": [-76.95, 38.5], "fov": 36}, {"t": 5.0, "lon": -76.65, "lat": 37.85, "alt": 155, "look": [-77.0, 38.65], "fov": 35}],   # critic r1: inside the bake
     [banner("SEPTEMBER 1999", "THE SURVIVORS AND A SCHOOLBOY GO TO WASHINGTON")], [{"fixed": [36, 78], "at": 0}]),
   mapshot("chesapeake",
     [{"t": 0, "lon": -76.9, "lat": 38.2, "alt": 140, "look": CAPITOL, "fov": 36}, {"t": 5.0, "lon": -76.95, "lat": 38.42, "alt": 100, "look": CAPITOL, "fov": 34}],
     [banner("U.S. SENATE ARMED SERVICES COMMITTEE", "14 SEPTEMBER 1999 · A HEARING"), pin("U.S. CAPITOL", True)],
     [{"fixed": [36, 78], "at": 0}, {"lon": CAPITOL[0], "lat": CAPITOL[1], "at": "@Senate"}],
     rings=[{"lon": CAPITOL[0], "lat": CAPITOL[1], "color": RED, "radius": 4, "at": "@Senate"}])]),
 ("Two months later came a letter", L("indy-route", title="A LETTER FROM JAPAN, NOVEMBER 1999", kicker="ANIMATION · ROUTE SCHEMATIC · MAP: NATURAL EARTH · SOURCE: CONGRESS (2000)",
     view0={"lon": -150, "lat": 33, "ppd": 7.2}, tracks=[dict(pts=[TOKYO, [-160, 46], [-110, 47], CAPITOL], at="@letter", dur=2.4)],
     pins=[dict(lon=TOKYO[0], lat=TOKYO[1], text="JAPAN", sub="FROM HASHIMOTO", at="@Japan", align="right", dy=-40),
           dict(lon=CAPITOL[0], lat=CAPITOL[1], text="WASHINGTON", sub="TO THE SENATE COMMITTEE", at=2.8, red=True, dy=40)])),
 ("wrote to the committee that he could", K(F("ia_NPC_15446", 161.0, ILL + "U.S. NAVY FILM · JAPANESE SUBMARINES MOORED AT KURE, 1945 (NOT I-58)", crop="1008:567:136:0"),
     [{"text": "HE COULD HAVE SUNK HER", "at": "@could", "size": 92}, {"text": "ZIGZAG OR NOT", "at": "@whether", "size": 110, "color": RED_}],
     kicker="HASHIMOTO'S LETTER, 24 NOV 1999, PARAPHRASED · CONGRESS (2000)", dim=0.5)),
 ("In October 2000, Congress put", N(F("dvids_vid_761118", 20.0, "SAILORS ABOARD USS INDIANAPOLIS (LCS 17), JULY 2020 (DVIDS)"),
     "OCT 2000 · A SECTION IN A DEFENSE LAW", "SEC. 545", "@section", None, "PUBLIC LAW 106-398")),
 ("It said McVay's record should", K(P("dvids_img_5864104", "THE COLOURS AT USS INDIANAPOLIS (LCS 17)'S COMMISSIONING, OCT 2019 (U.S. NAVY / DVIDS)", "in", [0.45, 0.4]),
     [{"text": "“SHOULD NOW REFLECT THAT", "at": "@should", "size": 88}, {"text": "HE IS EXONERATED”", "at": "@exonerated", "size": 116, "color": RED_}],
     kicker="SEC. 545 · PUBLIC LAW 106-398 · 30 OCT 2000", dim=0.6)),   # critic r1: the key quote big, not 18 px on the timeline
 ("In July 2001, the Secretary", L("indy-tele", items=[dict(I99, at=0.05), dict(I00, at=0.15), dict(I01, at="@July")], **TELE8)),
 ("words in his official file", L("indy-tele", items=[I99, dict(I00, at=-1), dict(I01, at=-1)], **TELE8)),
 ("The guilty verdict was never", K(P("dvids_img_6673182", "THE USS INDIANAPOLIS MEMORIAL, INDIANAPOLIS, MAY 2021 · U.S. NAVY (DVIDS)", "in", [0.3, 0.4]),
     [{"text": "THE GUILTY VERDICT", "at": 0.1, "size": 96}, {"text": "WAS NEVER FORMALLY OVERTURNED", "at": "@never", "size": 88, "color": RED_}], dim=0.6)),
 ("But fifty six years after", N(F("ia_NPC__5211", 85.0, "USS INDIANAPOLIS AT ANCHOR OFF SAIPAN, JULY 1944 · U.S. NAVY COLOUR FILM (NARA)", crop="1008:567:136:0"),
     "YEARS AFTER THE SINKING: 'EXONERATED' IN HIS RECORD", "56", "@fifty")),
 ("Congress asked the Navy to honour", [F("dvids_vid_761118", 76.0, "THE COLOUR GUARD ABOARD USS INDIANAPOLIS (LCS 17), JULY 2020 · U.S. NAVY (DVIDS)"),
     K(F("dvids_vid_618346", 214.0, "SURVIVOR EDGAR HARRELL HONOURED, KENTUCKY, 2018 (NOT THE MEDAL CEREMONY) · USMC (DVIDS)"),
       [{"text": "THE CONGRESSIONAL", "at": "@Congressional", "size": 92}, {"text": "GOLD MEDAL", "at": "@Gold", "size": 120, "color": RED_}], kicker="VOTED 2018 · PRESENTED 2020", dim=0.5)]),
]
