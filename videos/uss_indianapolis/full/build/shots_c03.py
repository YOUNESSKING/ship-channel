"""c03 Alone (2:50-4:21): Tinian to Guam, ordered west to Leyte alone (m09), the escort question (Congress' findings, attributed),
the Underhill and the warning that never reached McVay (m10), zigzag (m11), LST-779, I-58 and Hashimoto, the moon (m12).
No film of I-58 exists: submarine film is ILLUSTRATIVE and labelled (I-400 / U.S. boats). Underhill and LST positions approximate."""
from shots_common import *

TCROP = "1120:630:80:0"
GUAMV = "nara_79722"; CHESTER = "nara_78469"; IWO_DECK = "nara_78623"; SAIPAN44 = "ia_NPC__5211"; USSUB = "ia_NPC_15514"; USSUB2 = "ia_NPC_2649"
I400 = "nara_79867"; ASR_AIR = "nara_78371"; DE_SIL = "nara_79345"; PORTLAND45 = "nara_79810"
UNDERWAY44 = "cm_USS_Indianapolis_CA_35_underway_in_1944_stbd"; SUBS45 = "cm_80_G_351895"; MCVAY = "nara_148728704"; SUPER45 = "nara_148727934"
MARE42 = "cm_USS_Indianapolis_CA_35_19_N_29298"; I53_58 = "cm_Japanese_submarines_I_53_and_I_58_in_1945"; I58_44 = "cm_IJN_SS_I_58_II_on_trial_run_in_1944"; HASHI = "cm_Mochitsura_Hashimoto_c"
LEYTE_G = [125.55, 10.75]; UNDERHILL = [125.5, 19.8]; NIGHT29 = [135.9, 12.15]; LST = [136.6, 12.55]
ROUTE = dict(title="GUAM TO LEYTE, ALONE", view0={"lon": 135, "lat": 12, "ppd": 68}, kicker="ANIMATION · ROUTE APPROXIMATE · MAP: NATURAL EARTH")
PIN_GUAM = dict(lon=GUAM[0], lat=GUAM[1], text="GUAM", sub="SAILED 28 JULY", align="right", dy=-56)
PIN_LEYTE = dict(lon=LEYTE_G[0], lat=LEYTE_G[1], text="LEYTE GULF", sub="THE PHILIPPINES", dx=140, dy=70)
CONG = "CONGRESS LATER FOUND (2000)"
BOARD = dict(head="WHAT CONGRESS LATER FOUND (2000)", head_red="", kicker="PUBLIC LAW 106-398 · NOT OUR VERDICT: THE FINDINGS OF CONGRESS", assets={"bg.jpg": PH(SUPER45)})
C1 = dict(tag="24 JULY 1945 · USS UNDERHILL", kind="text", lines=["SUNK BY A KAITEN", "SUICIDE TORPEDO", "FROM SUBMARINE I-53"], small="FOUR DAYS BEFORE SHE LEFT GUAM")
C2 = dict(tag=CONG, kind="text", lines=["CODE-BREAKERS KNEW", "I-58 WAS IN THE", "AREA OF HER COURSE"], small="PUBLIC LAW 106-398")
C3 = dict(tag=CONG, kind="text", lines=["McVAY WAS", "NOT TOLD"], small="PUBLIC LAW 106-398", red=True)
TOP = dict(kicker="ANIMATION · SCHEMATIC · NOT TO SCALE", spread=None, sub=None)
ERAS = dict(title="NIGHT OF 29–30 JULY 1945", kicker="ANIMATION · SCHEMATIC · THE VIEW FROM I-58")

SHOTS = [
 ("From Tinian she sailed", mapshot("west_pacific",
     [{"t": 0, "lon": 144.9, "lat": 12.3, "alt": 560, "look": [145.0, 14.3], "fov": 38}, {"t": 2.9, "lon": 144.85, "lat": 12.8, "alt": 470, "look": [145.0, 14.3], "fov": 36}],   # critic r1: camera west, inside the tiles (no seam)
     [banner("TINIAN TO GUAM", "JULY 1945"), pin("TINIAN"), pin("GUAM", True)],
     [{"fixed": [36, 78], "at": 0}, {"lon": TINIAN[0], "lat": TINIAN[1], "at": 0.1}, {"lon": GUAM[0], "lat": GUAM[1], "at": "@Guam"}],
     dashed=[{"pts": [TINIAN, GUAM], "color": RED, "at": 0.3, "dur": 1.6}])),
 ("and from Guam", L("indy-route", tracks=[{"pts": [GUAM, LEYTE_G], "at": 0.5, "dur": 2.4}], pins=[dict(PIN_GUAM, at=0.1), dict(PIN_LEYTE, at="@Leyte")], **ROUTE)),
 ("to finish her crew's", F(CHESTER, 25.0, f"{ILL}U.S. NAVY FILM · A HEAVY CRUISER'S 5-INCH MOUNT AT SEA (USS CHESTER), FEB 1945")),
 ("She would go alone", N(F(ASR_AIR, 64.0, ILL + "U.S. NAVY FILM, 1945 · A LONE SHIP'S WAKE ON THE OPEN SEA, FROM THE AIR"), "DESTROYER ESCORT", "NONE", "@No", None, "SHE WOULD GO ALONE")),   # critic r1: in-point with the ship and her wake
 ("Officers at Guam judged", K(F(GUAMV, 9.6, "APRA HARBOR, GUAM, AUG 1945 · U.S. NAVY FILM (NARA)"),
     [{"text": "AN ESCORT?", "at": 0.1, "size": 96}, {"text": "NOT NECESSARY", "at": "@necessary", "size": 116, "color": "#D9572B"}], kicker="OFFICERS AT GUAM, JULY 1945 · NAVY INQUIRY (NHHC)", dim=0.55)),
 ("Congress would later find", K(P(UNDERWAY44, "USS INDIANAPOLIS UNDERWAY, 1944 (U.S. NAVY / NHHC VIA COMMONS)", "in", [0.62, 0.45]),
     [{"text": "HIS REQUEST FOR AN ESCORT", "at": "@request", "size": 84}, {"text": "WAS TURNED DOWN", "at": "@turned", "size": 112, "color": "#D9572B"}], kicker=CONG, dim=0.55)),
 ("At the Navy's court", F(IWO_DECK, 200.0, f"{ILL}U.S. NAVY FILM · SENIOR NAVY OFFICERS CONFER ON A WARSHIP'S DECK, FEB 1945")),
 ("McVay said only", K(P(MARE42, "USS INDIANAPOLIS AT MARE ISLAND, APRIL 1942 (U.S. NAVY / NHHC VIA COMMONS)", "in", [0.5, 0.33]),   # critic r1: no other officers under McVay's words
     [{"text": "UNDER HIS ORDERS", "at": "@under", "size": 92}, {"text": "HE WAS GIVEN NONE", "at": "@none", "size": 112, "color": "#D9572B"}], kicker="McVAY TO THE NAVY COURT OF INQUIRY, 1945", dim=0.55)),
 ("The route was not safe", L("indy-route", tracks=[{"pts": [GUAM, LEYTE_G], "at": -1, "dur": 0.1}], pins=[dict(PIN_GUAM, at=-1), dict(PIN_LEYTE, at=-1)],   # critic r1: a map, not a U.S. sub
     notes=[dict(text="THE ROUTE WAS NOT SAFE", x=1150, y=300, at="@safe", align="center", red=True)], **ROUTE)),
 ("Four days before she left", P(I53_58, "JAPANESE SUBMARINES I-53 (LEFT) AND I-58, KURE, 1945 (JAPANESE NAVY PHOTO / COMMONS)", "in", [0.45, 0.55])),   # critic r1: the real boats
 ("a Japanese suicide torpedo", L("indy-board", cards=[dict(C1, at="@suicide")], **dict(BOARD, head="24 JULY 1945 · NORTH-EAST OF LUZON"))),
 ("the Underhill", mapshot("west_pacific",
     [{"t": 0, "lon": 127.6, "lat": 15.4, "alt": 720, "look": [125.5, 19.6], "fov": 40}, {"t": 3.0, "lon": 126.7, "lat": 16.4, "alt": 560, "look": [125.1, 19.5], "fov": 38}],
     [banner("USS UNDERHILL (DE-682)", "SUNK 24 JULY 1945 · NORTH-EAST OF THE PHILIPPINES"), pin("UNDERHILL LOST HERE"), pin("LUZON, PHILIPPINES")],
     [{"fixed": [36, 78], "at": 0}, {"lon": UNDERHILL[0], "lat": UNDERHILL[1], "at": 0.3}, {"lon": 122.2, "lat": 17.4, "at": "@north"}],   # critic r1: Luzon label inside the frame
     rings=[{"lon": UNDERHILL[0], "lat": UNDERHILL[1], "color": CYAN, "radius": 6, "at": 0.3}])),
 ("Congress later found that Navy", L("indy-board", cards=[dict(C1, at=-2), dict(C2, at="@code")], **BOARD)),
 ("I 58, was operating", P(SUBS45, "JAPANESE SUBMARINES I-58 AND I-53 AFTER THE SURRENDER, 1945 (U.S. NAVY 80-G-351895 / COMMONS)", "in", [0.33, 0.64])),
 ("and that McVay was not told", L("indy-board", cards=[dict(C1, at=-2), dict(C2, at=-1), dict(C3, at="@McVay")], **BOARD)),
 ("His orders left zigzagging", L("indy-top", title="ZIGZAG: A STEERING PATTERN", ship={"x0": 1500, "x1": 1200, "at": 0, "dur": 5.6},
     zigzag={"at": "@zigzagging", "y": 800, "text": "ZIGZAG: HARDER TO HIT"},
     labels=[dict(text="USS INDIANAPOLIS", sub="HER ORDERS: ZIGZAG LEFT UP TO HER CAPTAIN", x=1350, y=560, at=0.3)], **TOP)),
 ("On the night of the twenty", mapshot("west_pacific",
     [{"t": 0, "lon": 137.4, "lat": 9.4, "alt": 620, "look": [136.0, 12.1], "fov": 40}, {"t": 4.1, "lon": 136.6, "lat": 10.3, "alt": 460, "look": [135.9, 12.15], "fov": 38}],
     [banner("PHILIPPINE SEA", "NIGHT OF 29 JULY 1945 · DARK, OVERCAST"), pin("GUAM"), pin("USS INDIANAPOLIS", True)],
     [{"fixed": [36, 78], "at": 0}, {"lon": GUAM[0], "lat": GUAM[1], "at": 0.1}, {"lon": NIGHT29[0], "lat": NIGHT29[1], "at": "@twenty"}],
     dashed=[{"pts": [GUAM, NIGHT29], "color": CYAN, "at": 0.1, "dur": 2.2}])),
 ("and the Indianapolis was sailing", L("indy-top", title="NIGHT OF 29 JULY 1945", ship={"x0": 1300, "x1": 1050, "at": 0, "dur": 3.4},
     zigzag={"at": -1, "y": 800}, labels=[dict(text="THAT NIGHT", sub="A STRAIGHT COURSE", x=1180, y=560, at="@straight", red=True)], **TOP)),
 ("Remember that word", K(F(ASR_AIR, 121.5, f"{ILL}U.S. NAVY FILM · A SHIP'S LONG WAKE ON THE OPEN SEA, FROM THE AIR, 1945"),
     [{"text": "REMEMBER THAT WORD", "at": 0.1, "size": 88}, {"text": "ZIGZAG", "at": "@Zigzag", "size": 140, "color": "#D9572B"}], dim=0.55)),
 ("It would follow her captain", P(MCVAY, "CAPT. CHARLES B. McVAY III, AUG 1945 (U.S. NAVY / NARA)", "in", [0.43, 0.22])),
 ("That day, she passed", mapshot("west_pacific",
     [{"t": 0, "lon": 138.0, "lat": 10.0, "alt": 520, "look": [136.7, 12.4], "fov": 40}, {"t": 3.0, "lon": 137.4, "lat": 10.8, "alt": 400, "look": [136.6, 12.45], "fov": 38}],
     [banner("29 JULY 1945", "THE LAST CONTACT"), pin("USS INDIANAPOLIS"), pin("LST-779", True)],
     [{"fixed": [36, 78], "at": 0}, {"lon": NIGHT29[0] + 0.9, "lat": 12.2, "at": 0.2}, {"lon": LST[0], "lat": LST[1] + 0.35, "at": "@small"}])),
 ("LST seven hundred", N(F(DE_SIL, 257.3, f"{ILL}U.S. NAVY FILM · A SMALL WARSHIP AT SEA UNDER BIG CLOUDS, AUG 1945"), "A SMALL LANDING SHIP", "LST-779", "@seven", None, "ONE OF THE LAST SHIPS TO SEE HER")),
 ("Somewhere ahead of her", P(I58_44, "I-58 ON HER TRIAL RUN, TOKYO BAY, SEPT 1944 (JAPANESE NAVY PHOTO / COMMONS)", "in", [0.45, 0.47])),   # critic r1: I-58 herself
 ("Her commander, Mochitsura", LT(P(HASHI, "CMDR. MOCHITSURA HASHIMOTO, WARTIME PORTRAIT (JAPANESE PHOTO, PD / COMMONS) · LOW-RES", "in_s", [0.5, 0.35]),   # critic r1: his own face
     "I-58'S COMMANDER", "CMDR. MOCHITSURA HASHIMOTO", at="@Mochitsura")),
 ("had been hunting in these", F(USSUB2, 6.0, ILL + "U.S. NAVY FILM · A SUBMARINE'S BOW CUTS THE SWELL (U.S. BOAT), 1942", crop="1008:567:136:0")),
 ("Just before midnight", L("indy-eras", moon={"at": "@moon", "dur": 1.6, "x": 1380, "y": 300}, labels=[], **ERAS)),
 ("and his lookouts saw", L("indy-eras", moon={"at": -3, "dur": 0.1, "x": 1380, "y": 300}, labels=[dict(text="A DARK SHAPE ON THE HORIZON", at="@dark", x=120, y=330)], **ERAS)),
]
