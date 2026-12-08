"""c04 Twelve Minutes (4:21-5:24): six torpedoes, two hits, fires and darkness, the call no one heard, the sinking (SCHEMATIC, m13 top
view + cutaway, m14 12-minute timeline), about 300 down with her, close to 900 in the water, Congress' words.
Respect: no film or photo of the sinking exists, so the sinking is drawn; no people drawn; red never marks the dead (rings stay cyan)."""
from shots_common import *

TOP = dict(title="30 JULY 1945 · JUST AFTER MIDNIGHT", kicker="ANIMATION · SCHEMATIC · NOT TO SCALE · POSITIONS APPROXIMATE")
CUT = dict(title="TWO HITS, FORWARD", kicker="ANIMATION · SCHEMATIC · VIEW FROM STARBOARD · POSITIONS APPROXIMATE", zoom=1.6, zoom_at=-2, fx=470)
SINKL = [{"min": 0, "text": "TWO TORPEDO HITS", "sub": "30 JULY 1945, JUST AFTER MIDNIGHT", "short": "HITS", "red": True},
         {"min": 4, "text": "LISTING, THEN ROLLING", "short": "LISTING"}, {"min": 5.9, "text": "BOW DOWN, STERN RISING", "short": "BOW DOWN"},
         {"min": 12, "text": "GONE", "sub": "ABOUT 12 MINUTES AFTER THE FIRST HIT", "short": "GONE", "red": True}]
# pose a little earlier than the library default so "bow down" sits on its spoken words (illustrative, kicker says TIMES APPROXIMATE)
POSE = [[0, 0, 0, 0], [3, 1, 0.3, 1], [5, 3, 0.7, 3], [5.9, 8, 1, 6], [9.5, 22, 1, 14], [11, 36, 1, 30], [11.5, 46, 1, 70], [11.85, 54, 1, 260], [12, 56, 1, 420]]
SINKP = dict(title="ABOUT TWELVE MINUTES", kicker="ANIMATION · SCHEMATIC · 30 JULY 1945 · TIMES APPROXIMATE", clock0="", labels=SINKL, pose=POSE)

SHOTS = [
 ("Minutes later", N(F("nara_79867", 26.9, ILL + "U.S. NAVY FILM · A JAPANESE SUBMARINE (I-400, NOT I-58), AUG 1945"),
     "HASHIMOTO FIRED", "6", "@six", "TORPEDOES")),
 ("Just after midnight", mapshot("west_pacific",
     [{"t": 0, "lon": 134.6, "lat": 9.4, "alt": 760, "look": [134.8, 12.1], "fov": 40}, {"t": 3.8, "lon": 134.7, "lat": 10.2, "alt": 520, "look": [134.8, 12.05], "fov": 38}],
     [banner("THE PHILIPPINE SEA", "30 JULY 1945 · JUST AFTER MIDNIGHT"), pin("USS INDIANAPOLIS · TORPEDOED", True)],
     [{"fixed": [36, 78], "at": 0}, {"lon": SINK[0], "lat": SINK[1], "at": 0.4}],
     rings=[{"lon": SINK[0], "lat": SINK[1], "color": CYAN, "radius": 5, "at": 0.4}])),
 # m13 (picked look A, indy-top): six fired, two hit her starboard side forward; hit 1 = the bow on its word
 ("the Indianapolis on her starboard", L("indy-top", ship={"x0": 1580, "x1": 1140, "at": 0, "dur": 5.5},
     spread={"at": 0.05, "dur": 0.9, "fan": [1010, 880, 750, 570, 398, -140], "hits": [3, 4], "text": "",
             "hit_text": [{"text": "1: TORE AWAY HER BOW", "at": 3.9, "dx": -30, "dy": 50, "align": "right"}, {"text": "", "at": 99}]},
     labels=[{"text": "USS INDIANAPOLIS", "sub": "STARBOARD SIDE TO I-58", "x": 1580, "y": 540, "at": 0.3},
             {"text": "SIX FIRED · TWO HIT", "x": 1250, "y": 330, "at": "@starboard"}], **TOP)),
 # m13 follow-on (cutaway): the second hit, near a fuel tank and a magazine
 ("The second struck", L("indy-cut", holes=[{"id": "t1", "at": -2, "text": "TORPEDO 1"}, {"id": "t2", "at": "@struck", "text": "TORPEDO 2"}],
     lit=[{"id": "bow", "at": -2}, {"id": "fuel2", "at": "@fuel"}, {"id": "mag", "at": "@magazine"}],
     flood=[{"id": "bow", "at": -2, "dur": 0.5}, {"id": "fuel2", "at": "@fuel", "dur": 2}, {"id": "mag", "at": "@magazine", "dur": 2}],
     labels=[{"id": "bow", "at": 0.2, "text": "BOW TORN AWAY"}, {"id": "fuel2", "at": "@fuel", "text": "FUEL TANK"}, {"id": "mag", "at": "@magazine", "text": "MAGAZINE", "red": True}], **CUT)),
 ("Fires broke out", K(P("cm_USS_Indianapolis_CA_35_19_N_29301_c", "HER BRIDGE AND FORWARD FUNNEL, MARE ISLAND, APR 1942 · U.S. NAVY (NHHC VIA COMMONS)", "in", [0.45, 0.35]),
     [{"text": "FIRES", "at": "@Fires", "size": 110}, {"text": "POWER FAILED", "at": "@Power", "size": 110, "color": "#D9572B"}], dim=0.55)),
 ("In the dark", K(F("nara_78469", 254.2, ILL + "U.S. NAVY FILM · OVER A HEAVY CRUISER'S BOW (USS CHESTER), 1945"), [{"text": "IN THE DARK", "at": "@dark", "size": 110}], dim=0.7)),
 # critic r1: the sunny Portland ladder film contradicted "in the dark" -> the dark cutaway, below decks (no people drawn)
 ("and many could not find", L("indy-cut", holes=[{"id": "t1", "at": -5, "text": ""}, {"id": "t2", "at": -5, "text": ""}],
     flood=[{"id": "bow", "at": -5, "dur": 0.5}, {"id": "fuel2", "at": -5, "dur": 0.5}],
     labels=[{"id": "berth", "at": 0.3, "text": "BELOW DECKS · NO LIGHTS"}, {"id": "boiler", "at": "@below", "text": "NO POWER"}],
     title="BELOW DECKS, IN THE DARK", kicker="ANIMATION · SCHEMATIC · VIEW FROM STARBOARD · POSITIONS APPROXIMATE")),
 ("In the radio rooms", K(P("cm_USS_Indianapolis_CA_35_inboard_and_outboard_prof", "USS INDIANAPOLIS INBOARD PROFILE, c.1944 · U.S. NAVY (WIKIMEDIA COMMONS)", "in", [0.5, 0.35]),
     [{"text": "RADIO ROOMS", "at": "@radio", "size": 96}, {"text": "A CALL FOR HELP", "at": "@call", "size": 110, "color": "#D9572B"}], dim=0.6)),
 ("could find no station", L("indy-board", head="NAVY COURT OF INQUIRY, 1945 ", head_red="", kicker="ANIMATION · THE NAVY'S OWN FINDING",
     cards=[{"tag": "HER CALL FOR HELP", "kind": "text", "lines": ["NO STATION ON RECORD", "RECEIVED IT"], "small": "SOURCE: NAVY COURT OF INQUIRY (NHHC)", "at": "@station", "red": True}],
     verdict="", verdict_at=99, assets={"bg.jpg": PH("nara_148727926")})),
 # m14 (picked look A, indy-sink): the 12 minutes, split over two shots; minute 12 (GONE) lands on "gone"
 ("She began to list", L("indy-sink", t0=-3.03, t1=8.22, **SINKP)),
 ("About twelve minutes after", L("indy-sink", t0=-8.53, t1=2.72, **SINKP)),
 ("About three hundred men", N(F("dvids_vid_761118", 54.0, "SAILORS OF USS INDIANAPOLIS (LCS 17) HONOR THE CA-35 CREW AT SEA, 2020 · U.S. NAVY (DVIDS)"),
     "WENT DOWN WITH HER", "≈300", "@three", "MEN")),
 ("Close to nine hundred were", mapshot("west_pacific",
     [{"t": 0, "lon": 134.8, "lat": 9.6, "alt": 800, "look": [134.8, 12.0], "fov": 40}, {"t": 5.9, "lon": 134.6, "lat": 8.4, "alt": 1900, "look": [134.2, 12.4], "fov": 40}],
     [banner("THE PHILIPPINE SEA", "30 JULY 1945 · CLOSE TO 900 MEN IN THE WATER"), pin("≈900 IN THE WATER", True), pin("GUAM"), pin("LEYTE GULF"), pin("PELELIU")],
     [{"fixed": [36, 78], "at": 0}, {"lon": SINK[0], "lat": SINK[1], "at": "@nine"}, {"lon": GUAM[0], "lat": GUAM[1], "at": "@middle"},
      {"lon": 125.55, "lat": 10.75, "at": "@middle"}, {"lon": PELELIU[0], "lat": PELELIU[1], "at": "@Philippine"}],
     rings=[{"lon": SINK[0], "lat": SINK[1], "color": CYAN, "radius": 6, "at": "@nine"}])),
 ("Twelve minutes, and a heavy cruiser", N(F("ia_NPC__5211", 97.0, "USS INDIANAPOLIS OFF SAIPAN, JULY 1944 · U.S. NAVY COLOUR FILM (NARA / ARCHIVE.ORG)", crop="1120:630:80:0"),
     "A HEAVY CRUISER ≈600 FT LONG, GONE IN", "12", "@Twelve", "MINUTES")),
 ("Congress would later call", P("cm_NH_124466", "USS INDIANAPOLIS UNDERWAY, 1943-44 (U.S. NAVY / NHHC VIA COMMONS)", "in", [0.68, 0.42])),   # critic r1: one LCS 17 clip less
 ("worst sea disaster", K(F("dvids_vid_761118", 20.0, "THE CREW OF USS INDIANAPOLIS (LCS 17) AT A MEMORIAL AT SEA, 2020 · U.S. NAVY (DVIDS)"),
     [{"text": "THE WORST SEA DISASTER", "at": "@worst", "size": 92}, {"text": "IN THE HISTORY OF THE UNITED STATES NAVY", "at": "@history", "size": 66, "color": "#D9572B"}],
     kicker="CONGRESS' WORDS · PUBLIC LAW 106-398 (2000)", dim=0.55)),
]
