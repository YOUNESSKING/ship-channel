"""c03 Ninety-Six Hours (3:15-4:24): the flooding, the damage-control fight, the NHHC director's view, the evidence afloat."""
from shots_common import *
CUT = dict(zoom_at=-2, hole=dict(at=-1, dur=0.1), kicker="ANIMATION · SCHEMATIC · POSITIONS APPROXIMATE")
SHOTS = [
 ("What happened next is the part", F(HEROES, 16.2, "SHORING TIMBERS BRACED INSIDE COLE, ADEN, OCT 2000 · U.S. NAVY (DVIDS)")),
 ("The Cole was flooding", L("cole-cut", flood=[dict(id="mer1", at=-1, dur=0.1, to=0.6), dict(id="amr2", at=0, dur=1.2, to=0.8), dict(id="mer2", at=0.3, dur=1.2, to=0.3)], title="FLOODING", **CUT)),
 ("The two men who led the Pentagon's", L("cole-board", head="THE PENTAGON'S REVIEW ", head_red="", cards=[dict(tag="COLE COMMISSION CO-CHAIRS, 2 NOV 2000", at="@danger", kind="number", lines=["SHE HAD BEEN", "IN DANGER", "OF SINKING"])],
     verdict="", verdict_at=99, assets={"bg.jpg": PH(COMMISSION)})),
 ("Fuel oil had burst", [F(DAMAGE, 66.0, f"WATER AND OIL ON A DECK INSIDE COLE · {V2000}"),
     L("cole-cut", lit=[dict(id="mer1", at=0.2, v=0.5), dict(id="amr2", at=0.2, v=0.5)], labels=[dict(id="mer1", at=0.3, text="FUEL AND WIRING", red=True)], title="THE KIND OF DAMAGE THAT STARTS FIRES", **CUT)]),
 ("There was no shipyard", mapshot("gulf_of_aden",
     [{"t": 0, "lon": 45.0, "lat": 10.6, "alt": 1500, "look": [45.5, 13.5], "fov": 42}, {"t": 4.5, "lon": 45.0, "lat": 10.9, "alt": 1300, "look": [45.3, 13.2], "fov": 42}],
     [banner("ADEN, OCTOBER 2000", "NO NAVY SHIPYARD OR DRY DOCK NEARBY"), pin("USS COLE", True), pin("YEMEN"), pin("GULF OF ADEN")],
     [{"fixed": [36, 78], "at": 0}, {"lon": ADEN[0], "lat": ADEN[1], "at": 0.3}, {"lon": 45.6, "lat": 15.2, "at": 0.6}, {"lon": 47.5, "lat": 12.3, "at": 0.8}],
     rings=[{"lon": ADEN[0], "lat": ADEN[1], "color": 0xD9572B, "radius": 8, "at": 0.3}])),
 ("There was the crew", F(HEROES, 20.3, "COLE'S CREW ASLEEP ON DECK BETWEEN SHIFTS, ADEN, OCT 2000 · U.S. NAVY (DVIDS)")),
 ("They cut the damaged electrical", F(KIDD, 21.0, f"{ILL}A DAMAGE-CONTROL DRILL ON ANOTHER DESTROYER, USS KIDD · U.S. NAVY (DVIDS)")),
 ("They contained the spilled fuel", F(DAMAGE, 30.5, f"HOSES AND A FIREFIGHTER'S HELMET ON A FLOODED DECK, COLE · {V2000}")),
 ("They pumped, and patched", [F(DAMAGE, 109.5, f"SHORING BRACED AGAINST A BULKHEAD, COLE · {V2000}"), F(PINCKNEY, 13.0, f"{ILL}A HOSE TEAM ON ANOTHER DESTROYER, USS PINCKNEY · U.S. NAVY (DVIDS)")]),
 ("For more than ninety-six hours", N(F(DAMAGE, 116.0, f"HOSES RUN DOWN INTO A SPACE INSIDE COLE · {V2000}"), "THE FIGHT TO KEEP HER AFLOAT", "96+", "@ninety", "HOURS")),
 ("in a foreign harbour, not knowing", K(P(ADEN_X1, "THE DAMAGED COLE IN ADEN HARBOUR, 15 OCT 2000 (DOD PHOTO)", "in", [0.5, 0.5]), [{"text": "WAS ANOTHER BOAT", "at": "@another", "size": 90}, {"text": "COMING?", "at": "@coming", "size": 110, "color": "#D9572B"}], dim=0.55)),
 ("The head of the Navy's history office", L("cole-board", head="THE NAVY'S HISTORIANS ", head_red="", cards=[dict(tag="DIRECTOR, NAVAL HISTORY AND HERITAGE COMMAND", at="@history", kind="number", lines=["IN HIS VIEW"])],
     verdict="", verdict_at=99, assets={"bg.jpg": PH(HOLE2)})),
 ("In his view", L("cole-board", head="THE NAVY'S HISTORIANS ", head_red="", cards=[dict(tag="NHHC DIRECTOR S. J. COX, H-GRAM 055", at="@sunk", kind="quote", lines=["“would have sunk any", "other warship of that", "size in any other navy”"])],
     verdict="", verdict_at=99, assets={"bg.jpg": PH(HOLE2)})),
 ("They saved her", F(WREATH20, 642.5, "USS COLE'S PORT SIDE AMIDSHIPS, WHERE SHE WAS HIT, 2020 · U.S. NAVY (DVIDS)")),
 ("Because the evidence of what happened", F(DAMAGE, 133.0, f"COLE'S PORT SIDE, THE HOLE COVERED, ADEN · {V2000}")),
 ("It was still afloat", P(TOW, "USS COLE UNDER TOW OUT OF ADEN, THE HOLE IN HER SIDE, 29 OCT 2000 (U.S. NAVY)", "in", [0.5, 0.55])),
]
