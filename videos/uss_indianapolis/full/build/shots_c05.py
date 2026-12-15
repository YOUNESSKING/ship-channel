"""c05 The Water (5:24-6:47): few rafts, kapok jackets, fuel oil, the first morning, groups spread by the current, what the men died of
(no shark imagery: the shark line is carried by real 1945 survivors and a source board), the life jackets (m15 bars), due at Leyte (m16
route), the garbled orders, Leyte, the inquiry, four officers disciplined.
Respect: the water is shown only with ILLUSTRATIVE 1945 sea / rescue-exercise film (labelled) and maps; real survivor film only where the
words say survivors."""
from shots_common import *

LEYTEG = [125.55, 10.75]   # Leyte Gulf (decision sheet m09/m16 dot)
M16 = dict(title="DUE AT LEYTE, 31 JULY", kicker="ANIMATION · POSITIONS APPROXIMATE · MAP: NATURAL EARTH", view0={"lon": 135, "lat": 12, "ppd": 68})
LEG1 = [[144.75, 13.45], [134.8, 12.03]]; LEG2 = [[134.8, 12.03], [125.55, 10.75]]
GROUPS = [[134.62, 12.14], [134.98, 12.17], [134.68, 11.88], [135.0, 11.92]]

SHOTS = [
 ("Very few of them had a raft", F("nara_79345", 186.5, ILL + "U.S. NAVY FILM, 1945 · A SMALL RAFT ADRIFT ON THE OPEN SEA")),
 ("Most had only a kapok", [F("dvids_vid_719008", 99.0, "A KAPOK LIFE JACKET OF THE KIND THEY WORE (MUSEUM) · U.S. NAVY ALL HANDS VIDEO, 2019 (DVIDS)"),
     F("ia_NPC_11032", 264.3, ILL + "U.S. NAVY FILM · MEN IN LIFE VESTS IN THE SEA, AIR-SEA RESCUE EXERCISE, FEB 1945")]),
 ("The sea was covered", K(F("nara_79345", 232.8, ILL + "U.S. NAVY FILM, 1945 · SMALL RAFTS ON A DARK SEA AT DUSK"),
     [{"text": "FUEL OIL", "at": "@fuel", "size": 120, "color": "#D9572B"}, {"text": "IT BURNED THEIR EYES AND THROATS", "at": "@burned", "size": 72}],
     kicker="THE SEA WAS COVERED IN", dim=0.5)),
 ("When the sun came up", F("nara_79321", 340.0, ILL + "U.S. NAVY FILM, 1945 · THE EMPTY OPEN SEA, SEEN FROM A PATROL PLANE", crop="704:396:8:60")),   # critic r1: horizon high, no white sky (v5: the sunrise swap failed the blank gate)   # critic r1: horizon high, no white sky
 ("they could not see their ship", K(F("nara_79321", 328.5, ILL + "U.S. NAVY FILM, 1945 · THE EMPTY OPEN SEA, SEEN FROM A PATROL PLANE"),
     [{"text": "NO SHIP", "at": "@ship", "size": 110}, {"text": "NO ONE IN SIGHT", "at": "@each-0.3", "size": 100, "color": "#D9572B"}], kicker="THE FIRST MORNING", dim=0.45)),
 ("The current had spread", L("indy-route", title="SPREAD BY THE CURRENT", kicker="ANIMATION · SCHEMATIC · GROUPS AND DRIFT ILLUSTRATIVE, NOT PLOTTED",
     view0={"lon": 134.8, "lat": 11.95, "ppd": 900},
     tracks=[{"pts": [SINK, g], "at": "@spread", "dur": 1.2, "ghost": True} for g in GROUPS] + [{"pts": [[134.2, 11.62], [134.3667, 11.62]], "at": 0.2, "dur": 0.4, "marker": False}],
     xs=[{"lon": SINK[0], "lat": SINK[1], "text": "WHERE SHE WENT DOWN", "sub": "POSITION APPROXIMATE", "at": 0.1, "align": "right", "dx": -30}],
     pins=[{"lon": g[0], "lat": g[1], "text": "A GROUP", "at": "@groups"} for g in GROUPS],
     notes=[{"text": "10 NAUTICAL MILES", "x": 420, "y": 895, "at": 0.3, "size": 32}, {"text": "SOME OF THEM MILES APART", "x": 1100, "y": 830, "at": "@miles", "red": True}])),
 ("And the next part", F("ia_NPC_11032", 224.8, ILL + "U.S. NAVY FILM · THE OPEN SEA OFF THE MARIANAS, FEB 1945")),
 ("Survivors described", F("nara_79722", 107.4, "INDIANAPOLIS SURVIVORS COME DOWN THE GANGWAY AT GUAM, AUG 1945 · U.S. NAVY FILM (NARA)")),
 ("But no one knows", L("indy-board", head="WHAT THE RECORD SHOWS ", head_red="", kicker="ANIMATION · SURVIVOR ACCOUNTS AND HISTORIANS",
     cards=[{"tag": "SURVIVORS' ACCOUNTS", "kind": "text", "lines": ["HOW MANY WERE TAKEN:", "NO ONE KNOWS"], "small": "NO RELIABLE COUNT EXISTS", "at": "@knows"},
            {"tag": "THE MEN WHO DIED IN THE WATER", "kind": "text", "lines": ["MOST DIED OF", "OTHER CAUSES"], "small": "SOURCE: NAT'L WWII MUSEUM · NAT GEO", "at": "@other", "red": True}],
     verdict="", verdict_at=99, assets={"bg.jpg": PH("nara_148728702")})),
 ("Thirst", K(F("nara_79321", 463.5, ILL + "U.S. NAVY FILM, 1945 · AN EMPTY RAFT ADRIFT"),
     [{"text": "THIRST", "at": "@Thirst", "size": 110}, {"text": "EXPOSURE", "at": "@Exposure", "size": 110}, {"text": "WOUNDS AND BURNS", "at": "@Wounds", "size": 100, "color": "#D9572B"}],
     kicker="CONGRESS' FINDINGS · PUBLIC LAW 106-398 (2000)", dim=0.55)),
 ("Some swallowed salt water", F("ia_NPC_11032", 238.0, ILL + "U.S. NAVY FILM · MEN SWIMMING IN THE OPEN SEA, RESCUE EXERCISE, FEB 1945")),
 # m15 (picked look A, indy-bars): the life jacket's rating against the days in the water
 ("Their life jackets", L("indy-bars", title="DAYS IN THE WATER", kicker="ANIMATION · TIMES APPROXIMATE · KAPOK RATING: UP TO 3 DAYS (ALL HANDS, U.S. NAVY)", sheet_h=640,
     items=[{"label": "IN THE WATER", "sub": "NEARLY FIVE DAYS", "from": 0, "to": 4.5, "at": 0.3},
            {"label": "KAPOK LIFE JACKET", "sub": "RATED FOR UP TO 3 DAYS", "from": 0, "to": 3.0, "soft": 2.0, "at": "@rated", "hero": True}],
     assets={"bg.jpg": PH("derived_sea_505631723")})),
 ("slowly soaked through", F("nara_79321", 84.0, ILL + "U.S. NAVY FILM, 1945 · A RESCUED AIRMAN IN A WET KAPOK LIFE JACKET")),
 ("Meanwhile, on land", F("ia_NPC_11036", 8.3, ILL + "U.S. NAVY FILM · A NAVY SEAPLANE BASE ASHORE, SAIPAN, FEB 1945")),
 # m16 (picked look A, indy-route): Guam -> sunk -> the ghost leg to Leyte, over two shots
 ("the Indianapolis was due", L("indy-route", tracks=[{"pts": LEG1, "at": 0.2, "dur": 1.2}, {"pts": LEG2, "at": 1.5, "dur": 1.0, "ghost": True}],
     pins=[{"lon": 144.75, "lat": 13.45, "text": "GUAM", "sub": "SAILED 28 JULY", "at": 0.1, "align": "right", "dy": -56},
           {"lon": 125.55, "lat": 10.75, "text": "DUE AT LEYTE 31 JULY", "at": "@thirty", "dx": 140, "dy": 70, "red": True}],
     xs=[{"lon": 134.8, "lat": 12.03, "text": "SUNK 30 JULY, JUST AFTER MIDNIGHT", "sub": "POSITION APPROXIMATE", "at": 1.3, "dy": 50, "dx": 6}], **M16)),
 ("She did not arrive", L("indy-route", tracks=[{"pts": LEG1, "at": -5, "dur": 1.2}, {"pts": LEG2, "at": -5, "dur": 1.0, "ghost": True}],
     pins=[{"lon": 144.75, "lat": 13.45, "text": "GUAM", "sub": "SAILED 28 JULY", "at": -5, "align": "right", "dy": -56},
           {"lon": 125.55, "lat": 10.75, "text": "DUE AT LEYTE 31 JULY", "at": -5, "dx": 140, "dy": 70}],
     xs=[{"lon": 134.8, "lat": 12.03, "text": "SUNK 30 JULY, JUST AFTER MIDNIGHT", "sub": "POSITION APPROXIMATE", "at": -5, "dy": 50, "dx": 6}],
     notes=[{"text": "SHE DID NOT ARRIVE", "x": 1100, "y": 800, "at": "@arrive"}, {"text": "NOBODY REPORTED IT", "x": 1100, "y": 860, "at": "@nobody", "red": True}], **M16)),
 ("Her orders to the training group", L("indy-board", head="THE MESSAGE ABOUT HER ", head_red="", kicker="ANIMATION · SOURCE: THE NAVY'S INQUIRY (NHHC)",
     cards=[{"tag": "HER ORDERS TO THE TRAINING GROUP", "kind": "text", "lines": ["ARRIVED", "GARBLED"], "small": "SOURCE: NAVY INQUIRY (NHHC)", "at": "@garbled"},
            {"tag": "THE GROUP'S STAFF", "kind": "text", "lines": ["NEVER", "DECODED THEM"], "small": "SOURCE: NAVY INQUIRY (NHHC)", "at": "@decoded", "red": True}],
     verdict="", verdict_at=99, assets={"bg.jpg": PH("cm_USS_Indianapolis_CA_35_at_anchor_in_1944")})),
 ("The officers at Leyte", mapshot("west_pacific",
     [{"t": 0, "lon": 125.9, "lat": 8.7, "alt": 520, "look": [125.4, 10.9], "fov": 40}, {"t": 4.1, "lon": 125.7, "lat": 9.3, "alt": 380, "look": [125.4, 10.95], "fov": 38}],
     [banner("LEYTE GULF, PHILIPPINES", "31 JULY 1945 · NO ALARM RAISED"), pin("LEYTE GULF", True), pin("TACLOBAN")],
     [{"fixed": [36, 78], "at": 0}, {"lon": LEYTEG[0], "lat": LEYTEG[1], "at": "@Leyte"}, {"lon": 125.0, "lat": 11.24, "at": 0.4}],
     rings=[{"lon": LEYTEG[0], "lat": LEYTEG[1], "color": RED, "radius": 5, "at": "@Leyte"}])),
 ("The Navy's own inquiry", K(F("nara_79722", 9.6, "APRA HARBOR, GUAM, AUG 1945 · U.S. NAVY FILM (NARA)"),
     [{"text": "THE NAVY'S OWN INQUIRY", "at": "@inquiry", "size": 86}, {"text": "BLAMED THE SYSTEM", "at": "@blame", "size": 104, "color": "#D9572B"}],
     kicker="FOR TRACKING SHIPS", dim=0.5)),
 ("Four officers were disciplined", N(F("nara_78623", 200.0, ILL + "U.S. NAVY FILM, 1945 · OFFICERS ON A WARSHIP'S DECK (NOT THE OFFICERS DISCIPLINED)"),
     "THE NAVY DISCIPLINED", "4", "@Four", "OFFICERS", "REPRIMAND OR ADMONITION (NHHC)", subline_at="@disciplined")),   # verify: subline lands with the number
 ("Think about that", mapshot("west_pacific",
     [{"t": 0, "lon": 128.2, "lat": 9.2, "alt": 1150, "look": [129.0, 11.6], "fov": 40}, {"t": 4.0, "lon": 132.0, "lat": 9.6, "alt": 1250, "look": [132.4, 11.9], "fov": 40}],
     [banner("THE PHILIPPINE SEA", "31 JULY – 2 AUGUST 1945"), pin("LEYTE: NO ALARM"), pin("≈900 IN THE WATER", True)],   # critic r1: camera inside the bake, pin label inside the frame
     [{"fixed": [36, 78], "at": 0}, {"lon": LEYTEG[0], "lat": LEYTEG[1], "at": 0.3}, {"lon": SINK[0], "lat": SINK[1], "at": "@nine"}],
     dashed=[{"pts": [LEYTEG, SINK], "color": CYAN, "at": 0.2, "dur": 2.2}],
     rings=[{"lon": SINK[0], "lat": SINK[1], "color": CYAN, "radius": 6, "at": "@nine"}])),
 ("and nobody on land knew", K(P("cm_USS_Indianapolis_CA_35_underway_in_1944_stbd", "USS INDIANAPOLIS UNDERWAY, 1944 (U.S. NAVY / NHHC VIA COMMONS)", "in", [0.62, 0.45]),
     [{"text": "NOBODY ON LAND", "at": "@nobody", "size": 100}, {"text": "KNEW SHE WAS GONE", "at": "@gone", "size": 100, "color": "#D9572B"}], dim=0.55)),
]
