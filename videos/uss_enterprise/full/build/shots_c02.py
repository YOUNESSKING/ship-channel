"""c02 The Atom Ship: Newport News 1958, the atom, 1,100+ ft, eight reactors (set-up #1), outran her escort, JFK back to oil."""
from shots_common import *

SHOTS = [
 ("Start with what she was", mapshot("us_east_gulf",
     [{"t": 0, "lon": -75.6, "lat": 35.6, "alt": 260, "look": [-76.4, 36.9], "fov": 38}, {"t": 4.0, "lon": -76.1, "lat": 36.4, "alt": 90, "look": [-76.43, 36.97], "fov": 34}],
     [banner("NEWPORT NEWS, VIRGINIA", "1958"), pin("NEWPORT NEWS SHIPBUILDING", True), pin("CHESAPEAKE BAY")],
     [{"fixed": [36, 78], "at": 0}, {"lon": NN[0], "lat": NN[1], "at": "@Newport"}, {"lon": -76.1, "lat": 37.5, "at": 0.3}])),
 ("at Newport News Shipbuilding", F("nara_83225", 11.0, f"{NAVY_F} · NEWPORT NEWS SHIPBUILDING, SEP 1960")),
 ("workers laid the keel", [P("nara_24740493", "ENTERPRISE UNDER CONSTRUCTION, NEWPORT NEWS SHIPBUILDING, c. 1959", "in"),
                            P("nara_24740495", "ENTERPRISE UNDER CONSTRUCTION, NEWPORT NEWS SHIPBUILDING, c. 1959", "out")]),
 ("An aircraft carrier with no fuel", F("ia_gov_dod_dimoc_25082", 0.6, f"{NAVY_F} · ENTERPRISE ON THE SHIPWAY, c. 1960")),
 ("No oil, no smoke", F("nara_85617", 556.0, f"{NAVY_F} · ENTERPRISE AT SEA, 1967")),
 ("Just the atom", F("ia_gov_dod_dimoc_25027", 451.0, f"{NAVY_F} · HOW A NAVAL REACTOR WORKS (ANIMATION), 1967")),
 ("She was commissioned", N(P("nara_24740593", "ENTERPRISE ON BUILDER'S TRIALS, AUTUMN 1961", "in"), "COMMISSIONED", "25 NOV 1961", "@November")),
 ("And below her flight deck", L("ent-side", lit=0.05, step=0.08, big="@eight", kicker="SCHEMATIC · SIDE VIEW · REACTOR POSITIONS APPROX.")),
 ("Two for each", L("ent-side", lit=-1, step=0, big=-1, shafts="@four", zoom0=1.35, zoom1=1.45, fx=0.22, fy=0.62, kicker="SCHEMATIC · 2 REACTORS PER SHAFT · 4 SHAFTS")),
 ("Eight reactors, to do the work", [F("nara_85867", 361.0, f"{NAVY_F} · ENGINEERING WATCH ABOARD ENTERPRISE, 1960s"), K(F("nara_86437", 371.0, f"{NAVY_F} · ENTERPRISE'S ISLAND, 1968"), [{"text": "8 THEN · 2 LATER", "at": "@two", "size": 96}], dim=.55)]),
 ("Remember that number", K(F("nara_86437", 201.0, f"{NAVY_F} · ENTERPRISE'S ISLAND, GULF OF TONKIN, 1968"), [{"text": "8", "at": "@Remember", "size": 220, "color": "#D9572B"}], kicker="REMEMBER THAT NUMBER", dim=.4)),
 ("It will come back", F("nara_86122", 471.0, f"{NAVY_F} · ENTERPRISE WITH HER ORIGINAL 'BEEHIVE' ISLAND, 1960s")),
 ("On her first trials", K(P("nara_24740595", "ENTERPRISE ON BUILDER'S TRIALS, AUTUMN 1961", "in"), [{"text": "“SHE LITERALLY OUT-RAN", "at": "@outran", "size": 72}, {"text": "HER DESTROYER ESCORT”", "at": "@destroyer", "size": 72, "color": "#D9572B"}], kicker="NAVY SHIP HISTORY (DANFS) · TRIALS, 1961", dim=.5)),
 ("The Navy had hoped", F("nara_86077", 366.0, f"{NAVY_F} · USS ENTERPRISE, SEA OF JAPAN, JAN 1968")),
 ("But she cost so much", F("ia_gov_dod_dimoc_25082", 22.3, f"{NAVY_F} · ENTERPRISE LEAVES THE PIER, 1960s")),
 ("the John F. Kennedy", K(F("nara_86122", 261.0, f"{ILL}{NAVY_F} · USS ENTERPRISE, FEB 1968"), [{"text": "BACK TO OIL", "at": "@oil", "size": 100, "color": "#D9572B"}], kicker="USS JOHN F. KENNEDY · MADE CONVENTIONAL, OCT 1963", dim=.5)),
 ("The next nuclear carrier", F("ia_gov_dod_dimoc_25082", 1631.0, f"{NAVY_F} · USS ENTERPRISE, 1969")),
 ("would not join the fleet", K(F("nara_85617", 596.0, f"{ILL}{NAVY_F} · ENTERPRISE AT SEA, 1967"), [{"text": "NEXT NUCLEAR CARRIER:", "at": 0.1, "size": 64}, {"text": "NIMITZ, 1975", "at": "@seventy", "size": 110, "color": "#D9572B"}], dim=.5)),
]
