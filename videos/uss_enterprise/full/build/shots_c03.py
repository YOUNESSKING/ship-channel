"""c03 Proving It: Cuba 1962 (Guantanamo cover, TF 135), E=mc2 (summer 1964), Sea Orbit, the Long Beach set-up."""
from shots_common import *

ORBIT = [[-5.6, 36.0], [-12, 28], [-18, 15], [-12, 2], [2, -12], [10, -28], [18.5, -36.5], [32, -32], [45, -18], [55, -5], [62, 15], [66.9, 24.0],
         [70, 15], [80, 2], [95, -10], [110, -25], [115.5, -34.5], [130, -38], [145, -40], [160, -45], [175, -48], [-160, -52], [-120, -56],
         [-80, -58], [-67.3, -56.8], [-60, -50], [-48, -33], [-43.2, -23.6], [-35, -8], [-38, 5], [-55, 20], [-70, 32], [-75.6, 36.8]]

SHOTS = [
 ("She was barely a year old", F("nara_83452", 19.0, f"{NAVY_F} · ABOARD ENTERPRISE, APRIL 1962")),
 ("In October nineteen sixty-two", F("nara_83452", 131.0, f"{ILL}{NAVY_F} · PILOTS BOARD A JET ON ENTERPRISE, APRIL 1962")),
 ("she was sent south of Cuba", mapshot("caribbean",
     [{"t": 0, "lon": -76.5, "lat": 17.4, "alt": 520, "look": [-77.5, 21.5], "fov": 38}, {"t": 4.5, "lon": -75.6, "lat": 18.3, "alt": 300, "look": [-75.4, 20.2], "fov": 34}],
     [banner("CUBAN MISSILE CRISIS", "OCTOBER 1962"), pin("CUBA"), pin("GUANTANAMO BAY", True)],
     [{"fixed": [36, 40], "at": 0}, {"lon": -79.5, "lat": 22.0, "at": "@Cuban"}, {"lon": -75.15, "lat": 19.95, "at": "@Guantanamo"}],
     rings=[{"lon": -75.15, "lat": 19.95, "color": 0xD9572B, "radius": 5, "at": "@Guantanamo"}])),
 ("Her air wing flew", N(F("nara_83452", 71.0, f"{NAVY_F} · ENTERPRISE'S AIR WING, APRIL 1962"), "SORTIES A DAY", "≈120", "@hundred")),
 ("So the Enterprise set out", F("ia_gov_dod_dimoc_25082", 65.0, f"{NAVY_F} · USS ENTERPRISE AT SEA, 1960s")),
 ("In the summer of nineteen sixty-four", F("nara_87853", 141.0, f"{NAVY_F} · ENTERPRISE'S CREW ON THE FLIGHT DECK, 1965")),
 ("and spelled out an equation", F("ia_gov_dod_dimoc_25027", 1166.0, f"{NAVY_F} · ENTERPRISE'S CREW SPELLS AN EQUATION ON DECK, 1964")),
 ("E equals m c squared", P("nara_558526", "E = MC² ON ENTERPRISE'S FLIGHT DECK, WITH LONG BEACH AND BAINBRIDGE, SUMMER 1964 (NARA)", "in", [0.45, 0.45])),
 ("Einstein's formula", K(F("ia_gov_dod_dimoc_25027", 1172.0, f"{NAVY_F} · E = MC² ON THE FLIGHT DECK, 1964"), [{"text": "E = mc²", "at": "@Einstein's", "size": 150}, {"text": "THE THING THAT DROVE THE SHIP", "at": "@drove", "size": 52}], dim=.5)),
 ("That same summer", [F("ia_gov_dod_dimoc_25027", 991.0, f"{NAVY_F} · NUCLEAR CRUISER USS LONG BEACH, 1960s"), F("ia_1965-08-30_Enterprise_in_War", 33.5, f"UNIVERSAL NEWSREEL · NUCLEAR FRIGATE USS BAINBRIDGE, 1965")]),
 ("Sixty-five days", N(F("ia_gov_dod_dimoc_25027", 1201.0, f"{NAVY_F} · USS ENTERPRISE, 1964"), "AROUND THE WORLD", "65", "@Sixty", unit="days")),
 ("More than thirty thousand miles", L("ent-orbit", t0=0.1, t1=4.3, pts=ORBIT, count={"to": 30216, "unit": "NAUTICAL MILES (NAVY HISTORY)"}, banner="OPERATION SEA ORBIT · 1964",
     sub="ENTERPRISE · LONG BEACH · BAINBRIDGE · 65 DAYS", end="NO REFUELING", end_at="@drop")),
 ("They called it Operation Sea Orbit", F("ia_gov_dod_dimoc_25027", 1126.0, f"{NAVY_F} · THE SEA ORBIT ROUTE (ANIMATED MAP), 1967")),
 ("Keep the Long Beach in mind", LT(F("ia_gov_dod_dimoc_25027", 1051.0, f"{NAVY_F} · USS LONG BEACH (CGN-9), 1960s"), "SEA ORBIT PARTNER", "USS LONG BEACH", "@Long")),
]
