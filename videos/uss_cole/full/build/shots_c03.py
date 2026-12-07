"""c03 Ninety-Six Hours (3:15-4:24): the flooding, the damage-control fight, the NHHC director's view, the evidence afloat."""
from shots_common import *
CUT = dict(zoom_at=-2, hole=dict(at=-1, dur=0.1), kicker="ANIMATION · SCHEMATIC · POSITIONS APPROXIMATE")
SHOTS = [
 ("What happened next is the part", F(DAMAGE, 2.0, f"FIRE HOSES IN A PASSAGEWAY OF THE DAMAGED COLE, ADEN · {V2000}")),
 ("The Cole was flooding", L("cole-cut", flood=[dict(id="mer1", at=-1, dur=0.1, to=0.6), dict(id="amr2", at=0, dur=1.2, to=0.8), dict(id="mer2", at=0.3, dur=1.2, to=0.3)], title="FLOODING", **CUT)),
 ("The two men who led the Pentagon's", K(P(COMMISSION, "GEN. WILLIAM CROUCH AND ADM. HAROLD GEHMAN, WHO LED THE PENTAGON'S USS COLE REVIEW (DOD)", "in", [0.5, 0.45]), [{"text": "IN DANGER", "at": "@danger", "size": 100}, {"text": "OF SINKING", "at": "@sinking", "size": 110, "color": "#D9572B"}], kicker="THE CO-CHAIRS, 2 NOV 2000", dim=0.55)),
 ("Fuel oil had burst", [F(DAMAGE, 67.45, f"WATER AND OIL ON A DECK INSIDE COLE · {V2000}"),
     L("cole-cut", lit=[dict(id="mer1", at=0.2, v=0.5), dict(id="amr2", at=0.2, v=0.5)], labels=[dict(id="mer1", at=0.3, text="FUEL AND WIRING", red=True)], title="THE KIND OF DAMAGE THAT STARTS FIRES", **CUT)]),
 ("There was no shipyard", mapshot("gulf_of_aden",
     [{"t": 0, "lon": 45.0, "lat": 10.6, "alt": 1500, "look": [45.5, 13.5], "fov": 42}, {"t": 4.5, "lon": 45.0, "lat": 10.9, "alt": 1300, "look": [45.3, 13.2], "fov": 42}],
     [banner("ADEN, OCTOBER 2000", "NO NAVY SHIPYARD OR DRY DOCK NEARBY"), pin("USS COLE", True), pin("YEMEN"), pin("GULF OF ADEN")],
     [{"fixed": [36, 78], "at": 0}, {"lon": ADEN[0], "lat": ADEN[1], "at": 0.3}, {"lon": 45.6, "lat": 15.2, "at": 0.6}, {"lon": 47.5, "lat": 12.3, "at": 0.8}],
     rings=[{"lon": ADEN[0], "lat": ADEN[1], "color": 0xD9572B, "radius": 8, "at": 0.3}])),
 ("There was the crew", F(TOUR, 63.8, "COLE'S CREW ASLEEP ON DECK BETWEEN SHIFTS, ADEN, OCT 2000 · ARCHIVE FOOTAGE IN A U.S. NAVY VIDEO (DVIDS)", crop="1632:918:0:162")),
 ("They cut the damaged electrical", L("cole-cut", lit=[dict(id="mer1", at=-1, v=0.3), dict(id="amr2", at=-1, v=0.3)], labels=[dict(id="amr2", at=0.3, text="DAMAGED WIRING ISOLATED")], title="BEFORE IT COULD SPARK", **CUT)),
 ("They contained the spilled fuel", L("cole-cut", lit=[dict(id="mer1", at=-1, v=0.3)], flood=[dict(id="mer1", at=-1, dur=0.1, to=0.5)], labels=[dict(id="mer1", at="@fuel", text="SPILLED FUEL CONTAINED"), dict(id="galley", at="@fire", text="NO FIRE", red=True)], title="NO FIRE BROKE OUT", **CUT)),
 ("They pumped, and patched", [F(DAMAGE, 109.5, f"SHORING BRACED AGAINST A BULKHEAD, COLE · {V2000}"), F(PINCKNEY, 21.6, f"{ILL}A HOSE TEAM ON ANOTHER DESTROYER, USS PINCKNEY · U.S. NAVY (DVIDS)")]),
 ("For more than ninety-six hours", N(F(ART, 30.8, f"{ILL}COLE SAILORS IN FIREFIGHTING GEAR, 2017 · U.S. NAVY (DVIDS)"), "THE FIGHT TO KEEP HER AFLOAT", "96+", "@ninety", "HOURS")),
 ("in a foreign harbour, not knowing", K(P(ADEN_X1, "THE DAMAGED COLE IN ADEN HARBOUR, 15 OCT 2000 (DOD PHOTO)", "in", [0.5, 0.5]), [{"text": "WAS ANOTHER BOAT", "at": "@another", "size": 90}, {"text": "COMING?", "at": "@coming", "size": 110, "color": "#D9572B"}], dim=0.55)),
 ("The head of the Navy's history office", P(HOLE, "THE DAMAGED COLE IN ADEN HARBOUR, 12 OCT 2000 (DOD PHOTO)", "in", [0.45, 0.6])),
 ("In his view", K(P(HOLE2, "THE DAMAGED COLE, ADEN, 12 OCT 2000 (DOD PHOTO)", "in", [0.5, 0.5]), [{"text": "“WOULD HAVE SUNK ANY OTHER", "at": "@sunk", "size": 72}, {"text": "WARSHIP OF THAT SIZE”", "at": "@size", "size": 80, "color": "#D9572B"}], kicker="NHHC DIRECTOR S. J. COX, IN HIS VIEW", dim=0.55)),
 ("They saved her", F(WREATH20, 642.5, "USS COLE'S PORT SIDE AMIDSHIPS, WHERE SHE WAS HIT, 2020 · U.S. NAVY (DVIDS)")),
 ("Because the evidence of what happened", F(DAMAGE, 136.0, f"COLE'S PORT SIDE, THE HOLE COVERED, ADEN · {V2000}")),
 ("It was still afloat", P(TOW, "USS COLE UNDER TOW OUT OF ADEN, THE HOLE IN HER SIDE, 29 OCT 2000 (U.S. NAVY)", "in", [0.5, 0.55])),
]
