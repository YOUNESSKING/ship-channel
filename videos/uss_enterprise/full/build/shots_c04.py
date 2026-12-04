"""c04 The Fire, 14 Jan 1969: the REAL Navy film of the fire (nara_86865 b/w, nara_87634 PLAT camera), the colour arrival at Pearl
Harbor (nara_86864), the deck log. Toll 'by the Navy's count' (FACTCHECK_B). Forrestal shown as text only (no Forrestal footage)."""
from shots_common import *

FIRE = f"{NAVY_F} · THE FIRE ON USS ENTERPRISE, 14 JAN 1969"
PLAT = f"{NAVY_F} · DECK CAMERA DURING THE FIRE, 14 JAN 1969"
PEARL = f"{NAVY_F} · ENTERPRISE ARRIVES AT PEARL HARBOR AFTER THE FIRE, JAN 1969"

SHOTS = [
 ("The atom made the Enterprise fearless", F("nara_86122", 501.0, f"{NAVY_F} · USS ENTERPRISE, 1960s")),
 ("It did not make her safe", P("cm_USS_Enterprise_CVN_65_burning_stern_view", "USS ENTERPRISE ON FIRE OFF HAWAII, 14 JAN 1969 (U.S. NAVY)", "in", [0.33, 0.62])),
 ("On the fourteenth of January", mapshot("hawaii",
     [{"t": 0, "lon": -158.8, "lat": 18.4, "alt": 260, "look": [-158.2, 21.0], "fov": 38}, {"t": 4.5, "lon": -158.5, "lat": 19.2, "alt": 150, "look": [-158.3, 20.9], "fov": 34}],
     [banner("OFF HAWAII", "14 JANUARY 1969"), pin("USS ENTERPRISE", True), pin("PEARL HARBOR"), pin("OAHU")],
     [{"fixed": [36, 78], "at": 0}, {"lon": -158.55, "lat": 20.55, "at": "@Hawaii"}, {"lon": -157.95, "lat": 21.36, "at": 0.4}, {"lon": -157.9, "lat": 21.65, "at": 0.3}],
     rings=[{"lon": -158.55, "lat": 20.55, "color": 0xD9572B, "radius": 4, "at": "@Hawaii"}])),
 ("Her deck was packed", F("nara_86077", 61.0, f"{ILL}{NAVY_F} · LOADING BOMBS ABOARD ENTERPRISE, JAN 1968")),
 ("Behind one parked Phantom", [F("nara_85148", 551.0, f"{ILL}{NAVY_F} · F-4 PHANTOMS FROM ENTERPRISE, 1966"), F("nara_86077", 246.0, f"{ILL}{NAVY_F} · A TRACTOR AND AN A-4 ON ENTERPRISE'S DECK, 1968")]),
 ("The rocket cooked off", P("cm_USS_Enterprise_CVAN_65_fire_1969_explosions3", "AN EXPLOSION ON ENTERPRISE'S FLIGHT DECK, 14 JAN 1969 (U.S. NAVY)", "in", [0.3, 0.45])),
 ("It exploded on the deck", {"_seg": F("nara_86865", 104.0, FIRE)["_seg"], "_tpl": ("action_clip", "hits", {"hits": [{"at": 0.25, "origin": "50% 45%", "punch": 1.10, "flash": True, "shake": 8}]})}),
 ("Fuel poured out", F("nara_86865", 73.0, FIRE)),
 ("Then the bombs began", [F("nara_87634", 201.0, PLAT), P("cm_USS_Enterprise_CVAN_65_fire_1969_explosions2", "A BOMB EXPLODES ON ENTERPRISE'S FLIGHT DECK, 14 JAN 1969 (U.S. NAVY)", "in", [0.45, 0.55])]),
 ("Burning fuel ran down", P("cm_USS_Enterprise_CVAN_65_fire_1969_burning_aircraf", "BURNING AIRCRAFT ON ENTERPRISE'S AFT DECK, 14 JAN 1969 (U.S. NAVY)", "out", [0.6, 0.75])),
 ("Her captain, Kent Lee", LT(F("nara_86865", 50.5, FIRE), "HER CAPTAIN", "CAPT. KENT LEE", "@Kent")),
 ("away from the rest of the ship", F("nara_87634", 71.0, PLAT)),
 ("The fire took hours", F("nara_87634", 131.0, PLAT)),
 ("By the Navy's count", K(F("nara_86865", 151.0, FIRE), [{"text": "28 KILLED", "at": "@twenty", "size": 110, "color": "#D9572B"}], kicker="BY THE NAVY'S COUNT", dim=.6)),
 ("More than three hundred", N(F("nara_86864", 31.0, PEARL), "HURT", "300+", "@hundred")),
 ("Fifteen aircraft", N(F("nara_86865", 191.0, FIRE), "AIRCRAFT DESTROYED", "15", "@Fifteen")),
 ("Think about that", P("nara_6034902_deck_log_jan1969_p30", "ENTERPRISE DECK LOG, 14 JAN 1969: \"0825 EXPLOSION ON FLIGHT DECK AFT\" (NARA)", "in", [0.5, 0.3])),
 ("A ship built to survive", [F("nara_86864", 81.0, PEARL), F("nara_86864", 111.0, PEARL)]),
 ("But here is what saved her", F("nara_87634", 271.0, PLAT)),
 ("Two years earlier", K(P("nara_6394964", f"{ILL}FIREFIGHTING DRILL ABOARD ENTERPRISE, 1983", "in"), [{"text": "USS FORRESTAL, 1967", "at": "@Forrestal", "size": 84}], dim=.6)),
 ("had killed more than", K(P("nara_6394973", f"{ILL}FIREFIGHTING DRILL ABOARD ENTERPRISE, 1983", "out"), [{"text": "MORE THAN 130 KILLED", "at": "@hundred", "size": 84, "color": "#D9572B"}], kicker="USS FORRESTAL, 1967", dim=.6)),
 ("The Navy learned from it", P("nara_6394971", f"{ILL}FIREFIGHTING DRILL ABOARD ENTERPRISE, 1983", "out")),
 ("By nineteen sixty-nine", N(F("dvids_vid_144257", 49.0, f"{ILL}{NAVY_V} · FIRE DRILL ABOARD ENTERPRISE, 2012"), "OF HER CREW TRAINED TO FIGHT FIRE (NHHC)", "96%", "@almost")),
 ("They held the ship", P("cm_USS_Enterprise_CVAN_65_fire_1969_forward_flight", "ENTERPRISE'S FLIGHT DECK DURING THE FIRE, 14 JAN 1969 (U.S. NAVY)", "out")),
 ("She was repaired at Pearl Harbor", [F("nara_86864", 19.0, PEARL), N(F("nara_86864", 156.0, PEARL), "BACK TO SEA", "51", "@fifty", unit="days")]),
]
