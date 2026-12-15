"""c07 The Court-Martial (8:50-10:33): Washington Navy Yard, Dec 1945; two charges; Hashimoto on the stand; convicted; the only captain;
mercy and remission; the Feb 1946 release; the verdict stays; retired 1949; 1968.
No photo or film of the court-martial exists: the evidence board (m18), the case file (m19), the chesapeake map and 1945 Navy film
(critic r1: McVay's Guam photo NARA 148728704 is used once here, at "never recovered", 6+ min after its c03 use) (ILLUSTRATIVE where not this ship).
His death: no picture that dramatises it, only the ship he commanded."""
from shots_common import *

RED_ = "#D9572B"
CROP_TC = "1008:567:136:0"      # archive.org NPC copies: burned timecode in the bottom ~12 %
PLANS_BG = {"bg.jpg": PH("nara_6919451")}
C1 = dict(tag="CHARGE 1", kind="text", lines=["FAILING TO ORDER", "ABANDON SHIP IN TIME"], small="SOURCE: NHHC", stamp="ACQUITTED", stamp_red=False)
C2 = dict(tag="CHARGE 2", kind="text", lines=["HAZARDING HIS SHIP", "BY FAILING TO ZIGZAG"], small="SOURCE: NHHC", stamp="CONVICTED")
C3 = dict(tag="WITNESS · CDR HASHIMOTO, I-58", kind="text", lines=["ZIGZAGGING WOULD", "NOT HAVE SAVED HER"], small="PARAPHRASED · CONGRESS (2000)")
BRD = dict(head="THE COURT-MARTIAL, ", head_red="DEC 1945", kicker="ANIMATION · WASHINGTON NAVY YARD, 3–19 DEC 1945 · THE COURT'S VERDICTS, NOT OURS", assets=PLANS_BG)
def card(c, at, stamp_at=99, **kw): return dict(c, at=at, stamp_at=stamp_at, **kw)

CASE7 = [dict(date="13 DEC 1945", tag="WITNESS · BROUGHT FROM JAPAN", lines=["CDR MOCHITSURA", "HASHIMOTO", "COMMANDER, I-58"], small="THE MAN WHO SANK HER TOOK THE STAND", red=True,
              cap="PHOTO: THE SHIP HE SANK, USS INDIANAPOLIS, c.1937 (NHHC NH 53230)"),
         dict(date="DEC 1945", tag="THE COURT ITSELF", lines=["RECOMMENDED", "MERCY"], small="SOURCE: NHHC", cap="PHOTO: HER GENERAL PLANS, 1933 (NARA)"),
         dict(date="1946", tag="THE SECRETARY OF THE NAVY", lines=["REMITTED THE", "SENTENCE", "IN FULL"], small="McVAY RESTORED TO DUTY · SOURCE: NHHC", red=True,
              cap="PHOTO: USS INDIANAPOLIS OFF MARE ISLAND, APRIL 1942 (NARA 19-N-29298)")]
CK7 = dict(title="THE COURT-MARTIAL OF CAPT. CHARLES B. McVAY III", kicker="ANIMATION · WASHINGTON NAVY YARD · SOURCES: NHHC, CONGRESS", strip=False, cards=CASE7,
           assets={"img0.jpg": PH("cm_NH_53230"), "img1.jpg": PH("nara_6919451"), "img2.jpg": PH("cm_USS_Indianapolis_CA_35_19_N_29298")})
TELE7 = dict(title="CHARLES B. McVAY III", ph="ANIMATION · PHOTO: HIS SHIP AT HIGH SPEED, 1930s (U.S. NAVY / NARA 19-N-14582)", even=True, alt=False, dim=0.55,
             assets={"bg.jpg": PH("nara_496082670_c")})   # parent review: not the 10 July 1945 photo

SHOTS = [
 ("Then came the question of blame", F("ia_NPC_8708", 174.2, "ADM. NIMITZ CLIMBS ABOARD USS INDIANAPOLIS, IWO JIMA, 1945 · U.S. NAVY FILM (NARA)")),
 ("In December 1945, Charles McVay", [
   mapshot("chesapeake",
     [{"t": 0, "lon": -76.5, "lat": 37.6, "alt": 190, "look": [-76.9, 38.5], "fov": 36}, {"t": 4.0, "lon": -76.6, "lat": 37.8, "alt": 160, "look": [-76.95, 38.6], "fov": 35}],   # critic r1: camera kept inside the bake (no tile edge)
     [banner("DECEMBER 1945", "THE COURT-MARTIAL OF CAPT. CHARLES B. McVAY III")], [{"fixed": [36, 78], "at": 0}]),
   mapshot("chesapeake",
     [{"t": 0, "lon": -76.85, "lat": 38.2, "alt": 140, "look": WNY, "fov": 36}, {"t": 4.0, "lon": -76.9, "lat": 38.4, "alt": 100, "look": WNY, "fov": 34}],
     [banner("WASHINGTON NAVY YARD", "3–19 DECEMBER 1945 · THE COURT-MARTIAL"), pin("WASHINGTON NAVY YARD", True)],
     [{"fixed": [36, 78], "at": 0}, {"lon": WNY[0], "lat": WNY[1], "at": "@Washington"}],
     rings=[{"lon": WNY[0], "lat": WNY[1], "color": RED, "radius": 4, "at": "@Washington"}])]),
 ("Congress later found that the Navy's top", F("ia_NPC_8708", 160.5, "OFFICERS AT USS INDIANAPOLIS' RAIL OFF IWO JIMA, FEB 1945 · U.S. NAVY FILM (NARA)")),
 ("Nimitz and Spruance, had opposed", K(P("cm_80_G_287121", "ADMIRALS NIMITZ, KING AND SPRUANCE ABOARD USS INDIANAPOLIS, JULY 1944 (U.S. NAVY / NHHC)", "in", [0.55, 0.32]),
     [{"text": "NIMITZ AND SPRUANCE", "at": 0.1, "size": 90}, {"text": "OPPOSED A TRIAL", "at": "@opposed", "size": 100, "color": RED_}], kicker="CONGRESS LATER FOUND (2000)", dim=0.5)),
 ("It went ahead anyway", N(F("nara_79804", 57.0, ILL + "U.S. NAVY FILM · SAILORS AND MARINES IN RANKS ON USS PORTLAND, SEP 1945"),
     "THE COURT-MARTIAL WENT AHEAD", "2", "@two", "CHARGES")),
 ("Failing to order abandon ship", L("indy-board", cards=[card(C1, 0.05)], **BRD)),
 ("And hazarding his ship by failing", L("indy-board", cards=[card(C1, -1), card(C2, "@hazarding")], **BRD)),
 ("He was cleared of the first", L("indy-board", cards=[card(C1, -1, "@cleared"), card(C2, -1)], **BRD)),
 ("The second was harder to answer", F("ia_NPC_4796a", 5.8, ILL + "U.S. NAVY FILM · A HEAVY CRUISER'S TURRETS AND BRIDGE, 1944", crop=CROP_TC)),
 ("even though his orders had left", K(F("ia_NPC_4796a", 116.5, ILL + "U.S. NAVY FILM · OFFICERS ON A HEAVY CRUISER'S BRIDGE WING, 1944", crop=CROP_TC),
     [{"text": "HIS ORDERS LEFT ZIGZAGGING", "at": "@orders", "size": 84}, {"text": "UP TO HIM", "at": "@up", "size": 110, "color": RED_}], kicker="CONGRESS LATER FOUND (2000)", dim=0.5)),
 ("For that charge, the Navy brought", F("ia_NPC_15446", 228.5, ILL + "U.S. NAVY FILM · SURRENDERED JAPANESE SUBMARINES AT KURE, 1945 (NOT I-58)", crop=CROP_TC)),
 ("On the thirteenth of December", L("indy-case", focus=0, at="@thirteenth", **CK7)),
 ("Mochitsura Hashimoto, brought from Japan", F("ia_NPC_15446", 97.6, ILL + "U.S. NAVY FILM · CONNING TOWER OF I-402 AT KURE, 1945 (NOT HIS I-58)", crop=CROP_TC)),
 ("told the court that zigzagging", L("indy-board", cards=[card(C1, -1, -1), card(C2, -1), card(C3, "@zigzagging", red=True)], **BRD)),
 ("An American submarine commander", F("ia_NPC_15514", 2.0, ILL + "U.S. NAVY FILM · A U.S. FLEET SUBMARINE ON THE SURFACE, 1945")),
 ("The court convicted McVay anyway", L("indy-board", cards=[card(C1, -1, -1), card(C2, -1, "@convicted"), card(C3, -1)], wide_at=-1, **BRD)),
 ("Congress later found that, out of hundreds", F("ia_NPC_11755", 201.6, ILL + "U.S. NAVY FILM · A TASK GROUP UNDER AIR ATTACK OFF OKINAWA, APR 1945")),
 ("hundreds of American warships", K(F("ia_NPC_11755", 211.0, ILL + "U.S. NAVY FILM · FLAK OVER A TASK GROUP OFF OKINAWA, APR 1945"),
     [{"text": "HUNDREDS OF U.S. WARSHIPS", "at": 0.1, "size": 92}, {"text": "LOST IN COMBAT", "at": "@lost", "size": 100}], kicker="CONGRESS LATER FOUND (2000)", dim=0.5)),
 ("he was the only captain", N(P("nara_496082655_c", "USS INDIANAPOLIS, HIS SHIP, AT SEA, 1930s · U.S. NAVY (NARA 19-N-14574)", "in", [0.35, 0.55]),   # parent review: 10 July 1945 photo kept to 2 uses (c02 + end screen)
     "CAPTAIN COURT-MARTIALED FOR LOSING HIS SHIP TO THE ENEMY", "ONLY 1", "@only", None, "CONGRESS LATER FOUND (2000)")),
 ("It looked like the end of the matter", F("nara_79810", 397.0, ILL + "U.S. NAVY FILM · THE ISLANDS OF TRUK AT THE WAR'S END, SEP 1945")),
 ("The court itself recommended mercy", L("indy-case", focus=1, **{"from": 0}, slide=0.5, at="@recommended", **CK7)),
 ("and the Navy Secretary remitted", L("indy-case", focus=2, **{"from": 1}, slide=0.5, at="@remitted", **CK7)),
 ("In February 1946, the Navy even said", F("nara_79804", 130.6, ILL + "U.S. NAVY FILM · OFFICERS READ A DOCUMENT ABOARD USS PORTLAND, SEP 1945")),
 ("that he had been neither charged", K(F("ia_NPC__5211", 3.0, "ADMIRALS WALK USS INDIANAPOLIS' DECK, JULY 1944 · U.S. NAVY FILM (NARA)", crop=CROP_TC),
     [{"text": "“NEITHER CHARGED WITH,", "at": "@neither", "size": 86}, {"text": "NOR TRIED, FOR LOSING”", "at": "@tried", "size": 90, "color": RED_}],
     kicker="U.S. NAVY PUBLIC RELEASE, 23 FEB 1946", dim=0.5)),
 ("But the guilty verdict stayed", L("indy-board", cards=[card(C1, -1, -1), card(C2, -1, -1)], verdict="STAYED ON HIS RECORD", verdict_at="@stayed", **BRD)),
 ("He retired in 1949", L("indy-tele", items=[dict(year=1945, text="DEC 1945", label="COURT-MARTIAL", at=0.1), dict(year=1946, text="1946", label="BACK TO DUTY", at=0.5),
     dict(year=1949, text="1949", label=["RETIRED,", "REAR ADMIRAL"], at="@1949")], **TELE7)),
 ("Congress would later find that he never", K(P("nara_148728704", "CAPT. CHARLES B. McVAY III, GUAM, AUG 1945 · U.S. NAVY (NARA)", "infocus", [0.31, 0.22]),
     [{"text": "HE NEVER RECOVERED", "at": "@never", "size": 80}, {"text": "FROM THE STIGMA", "at": "@stigma", "size": 84, "color": RED_}], kicker="CONGRESS LATER FOUND (2000)", dim=0.45, top=440)),
 ("In 1968, Charles McVay took", N(P("nara_496082657_c", "USS INDIANAPOLIS AT SPEED, 1930s · U.S. NAVY (NARA 19-N-14575)", "in", [0.45, 0.6]),   # same-picture check: the 1939 photo stays at 0:04 + 14:17 only
     "CHARLES B. McVAY III", "1968", "@1968")),
]
