"""c02 The Atom Ship: Newport News 1958, the atom, 1,100+ ft, eight reactors (set-up #1), outran her escort, JFK back to oil."""
from shots_common import *

SHOTS = [
 ("Start with what she was", mapshot("us_east_gulf",
     [{"t": 0, "lon": -75.6, "lat": 35.6, "alt": 260, "look": [-76.4, 36.9], "fov": 38}, {"t": 4.0, "lon": -76.1, "lat": 36.4, "alt": 90, "look": [-76.43, 36.97], "fov": 34}],
     [banner("NEWPORT NEWS, VIRGINIA", "1958"), pin("NEWPORT NEWS SHIPBUILDING", True), pin("CHESAPEAKE BAY")],
     [{"fixed": [36, 40], "at": 0}, {"lon": NN[0], "lat": NN[1], "at": "@Newport"}, {"lon": -76.1, "lat": 37.5, "at": 0.3}])),
 ("at Newport News Shipbuilding", F("nara_83225", 11.0, f"{NAVY_F} · NEWPORT NEWS SHIPBUILDING, SEP 1960")),
 ("workers laid the keel", [P("nara_24740493", "ENTERPRISE UNDER CONSTRUCTION, NEWPORT NEWS SHIPBUILDING, c. 1959", "in"),
                            P("nara_24740495", "ENTERPRISE UNDER CONSTRUCTION, NEWPORT NEWS SHIPBUILDING, c. 1959", "out")]),
 ("An aircraft carrier with no fuel", F("ia_gov_dod_dimoc_25082", 0.6, f"{NAVY_F} · ENTERPRISE ON THE SHIPWAY, c. 1960")),
 ("No oil, no smoke", F("ia_gov_dod_dimoc_25027", 76.0, f"{NAVY_F} · ENTERPRISE AT SEA, 1960s")),
 ("Just the atom", F("ia_gov_dod_dimoc_25027", 451.0, f"{NAVY_F} · HOW A NAVAL REACTOR WORKS (ANIMATION), 1967")),
 ("She was commissioned", N(P("nara_24740593", "ENTERPRISE ON BUILDER'S TRIALS, 3 NOV 1961", "in"), "COMMISSIONED", "25 NOV 1961", "@November")),
 ("More than eleven hundred feet", L("ent-scale", stand=0.1, esb="@Empire", dims="@tall", ship_ft="1,100+ FT")),
 ("And below her flight deck", L("ent-reactors", lit=0.2, step=0.12, big="@eight", kicker="SCHEMATIC · 2 REACTORS PER SHAFT · 4 SHAFTS")),
 ("Two for each", F("nara_85867", 196.0, f"{NAVY_F} · ENGINEERING WATCH ABOARD ENTERPRISE, GULF OF TONKIN, 1960s")),
 ("Eight was not elegance", [F("nara_85867", 262.0, f"{NAVY_F} · ENGINEERING GAUGES ABOARD ENTERPRISE, 1960s"), F("nara_85867", 361.0, f"{NAVY_F} · ENGINEERING WATCH ABOARD ENTERPRISE, 1960s")]),
 ("Each reactor was small", F("ia_gov_dod_dimoc_25027", 1651.0, f"{ILL}{NAVY_F} · A NUCLEAR PLANT CONTROL ROOM, 1967")),
 ("Remember that number", K(F("nara_87571", 106.0, f"{NAVY_F} · USS ENTERPRISE, 1970"), [{"text": "8", "at": "@number", "size": 220, "color": "#D9572B"}], kicker="REMEMBER THAT NUMBER", dim=.5)),
 ("It will come back", F("nara_86122", 471.0, f"{NAVY_F} · ENTERPRISE WITH HER ORIGINAL 'BEEHIVE' ISLAND, 1960s")),
 ("On her first trials", [P("nara_24740595", "ENTERPRISE ON BUILDER'S TRIALS, NOV 1961", "in"), P("nara_24740603", "ENTERPRISE ON BUILDER'S TRIALS, NOV 1961", "out")]),
 ("The Navy had hoped", P("nara_24740597", "ENTERPRISE ON BUILDER'S TRIALS, NOV 1961", "in")),
 ("But she cost so much", N(F("ia_gov_dod_dimoc_25082", 22.3, f"{NAVY_F} · ENTERPRISE LEAVES THE PIER, 1960s"), "HER PRICE, 1961", "≈$451M", "@much")),
 ("the John F. Kennedy", K(F("ia_gov_dod_dimoc_25027", 181.0, f"{ILL}{NAVY_F} · A CARRIER AND ESCORTS, 1960s"), [{"text": "OIL-FIRED AGAIN", "at": "@oil", "size": 92, "color": "#D9572B"}], kicker="THE NEXT CARRIER · USS JOHN F. KENNEDY", dim=.55)),
 ("It would be years", F("ia_gov_dod_dimoc_25082", 1631.0, f"{NAVY_F} · USS ENTERPRISE, 1969")),
]
