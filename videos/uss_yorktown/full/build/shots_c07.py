"""c07 Four Torpedoes (8:32-9:50). I-168 (map + the 1934 photo of I-68, renumbered I-168), the periscope approach (eras), four
torpedoes (m21 top view: 1 Hammann, 2 Yorktown, 1 missed), the Hammann gone in about four minutes (real photos from Yorktown's deck,
told soberly: no sound effect, no red on the dead), 81 of 241 (m22 count, ordered, steel), the last night, the capsize at dawn (m23 B
list, ice arc; the real NH 95575 photo). Music falls silent for the sinking (sfx_design)."""
from shots_common import *

I168 = [-175.6, 30.0]
TOP = dict(title="6 JUNE 1942 · I-168", kicker="ANIMATION · SCHEMATIC · NOT TO SCALE · POSITIONS APPROXIMATE", status="UNDER TOW · LISTING")
SHOTS = [
 ("They did not know that", [mapshot("central_pacific",
       [{"t": 0, "lon": -175.4, "lat": 30.02, "alt": 520, "look": [-175.9, 30.8], "fov": 33}, {"t": 5.0, "lon": -175.6, "lat": 30.27, "alt": 420, "look": [-175.9, 30.9], "fov": 33}],
       [banner("I-168", "DAWN, 6 JUNE 1942"), pin("USS YORKTOWN"), pin("I-168 · JAPANESE SUBMARINE", red=True)],
       [{"fixed": [36, 78], "at": 0}, {"lon": -175.9, "lat": 31.1, "at": 0.2}, {"lon": I168[0], "lat": I168[1], "at": 0.8}]),
     L("yk-top", title="I-168 · UNDER LT. CDR. YAHACHI TANABE", kicker="ANIMATION · SCHEMATIC · NOT TO SCALE · POSITIONS APPROXIMATE", status="UNDER TOW · LISTING", spread=None,
       sub={"x": 1520, "y": 930, "at": 0.3, "text": "I-168", "sub": "FOUND HER AT DAWN"})]),
 ("For hours he crept closer", L("yk-eras", title="I-168 · 6 JUNE 1942", kicker="ANIMATION · SCHEMATIC · NOT THE REAL VIEW", periscope=True, moon={"at": 99, "dur": 1, "x": 1380, "y": 300},
     labels=[{"text": "INSIDE THE RING OF DESTROYERS", "at": "@inside", "x": 120, "y": 330}])),
 ("In the early afternoon, lookouts", L("yk-top", **TOP, spread={"at": "@torpedoes", "dur": 2.6, "hits": {"hm": [0], "yk": [1, 2]}, "text": ""})),
 ("One hit the Hammann", L("yk-top", **TOP, spread={"at": -4.0, "dur": 2.6, "hits": {"hm": [0], "yk": [1, 2]}, "text": ""},
     hit_text=[{"who": "hm", "i": 0, "text": "1 HIT HAMMANN", "at": "@Hammann", "dx": -60, "dy": 70}])),
 ("Two more hit the Yorktown", L("yk-top", **TOP, spread={"at": -7.0, "dur": 2.6, "hits": {"hm": [0], "yk": [1, 2]}, "text": ""},
     hit_text=[{"who": "hm", "i": 0, "text": "1 HIT HAMMANN", "at": -1, "dx": -60, "dy": 70}, {"who": "yk", "i": 1, "text": "2 HIT YORKTOWN", "at": "@Yorktown", "dx": 300, "dy": -170}],
     labels=[{"text": "THE FOURTH MISSED", "x": 1500, "y": 300, "at": "@fourth"}])),
 ("The Hammann was gone", P(HAMMANN_SINKING, "USS HAMMANN GOING DOWN, 6 JUNE 1942, SEEN FROM YORKTOWN'S DECK · U.S. NAVY", "in", [0.5, 0.5])),
 ("About a minute after she went", [P(HAMMANN_SUNK, "WHERE HAMMANN WENT DOWN, 6 JUNE 1942, SEEN FROM YORKTOWN · U.S. NAVY", "in", [0.45, 0.5]),
     K(F(RAW79, 412.0, FR("A SHIP AT DUSK")), [{"text": "AN EXPLOSION BENEATH THE MEN IN THE WATER", "at": 0.05, "size": 70}, {"text": "MOST LIKELY HER OWN DEPTH CHARGES", "at": "@depth", "size": 80}], dim=0.6)]),
 ("Of the Hammann's two hundred", L("yk-count", n=241, down=81, saved=160, rate=600, at=0.05, title="USS HAMMANN · 6 JUNE 1942", kicker="ANIMATION · ONE MARK PER MAN · HAMMANN LOSS REPORT, 1942",
     phases=[{"at": 0.1, "show": "all", "big": "241", "sub": "ABOARD"}, {"at": "@eighty", "show": "down", "big": "81", "sub": "OF 241 · DIED"}], assets={"bg.jpg": PH(HAMMANN39B)})),
 ("Think about that", K(P(HAMMANN_FIT_C, "USS HAMMANN FITTING OUT, KEARNY, NEW JERSEY, 1939 · U.S. NAVY (NARA, 19-N-26592)", "in", [0.6, 0.45]), [{"text": "THE SHIP THAT CAME TO SAVE HER", "at": "@ship", "size": 84}, {"text": "DIED BEFORE HER", "at": "@died", "size": 110}], dim=0.6)),
 ("The submarine got away", F(YARD2, 529.0, FR("AN OFFICER WITH BINOCULARS ON A BRIDGE (NOT FROM THE HUNT)"))),
 ("And the Yorktown, with two more", L("yk-plan", draw=0.3, title="TWO MORE HOLES · STILL AFLOAT", kicker=SCH + " · STARBOARD SIDE · 6 JUNE 1942",
     hits=[{"id": "s1", "at": "@two", "hole": True, "text": ""}, {"id": "s2", "at": "@holes", "hole": True, "text": "TWO MORE HOLES", "sub": "STILL AFLOAT", "dx": -25}])),
 ("She lasted one more night", F(ENT, 312.0, FR("A LOOKOUT AT SUNSET"))),
 ("Just after dawn on the seventh", L("yk-list", title="ROLLED OVER TO PORT", kicker="ANIMATION · SCHEMATIC · SEEN FROM ASTERN · 7 JUNE 1942, JUST AFTER DAWN", arc_red=False,
       steps=[{"at": 0.0, "deg": 24, "dur": 0.01}, {"at": "@days", "deg": 90, "dur": 2.0}], num_at=99, labels=[{"text": "JUST AFTER DAWN · 7 JUNE 1942", "at": 0.2, "x": 1400, "y": 300}])),
 ("she rolled over onto her port", P(CAPSIZED, "YORKTOWN CAPSIZED TO PORT AND SINKING, JUST AFTER DAWN, 7 JUNE 1942, SEEN FROM A DESTROYER · U.S. NAVY (NHHC, NH 95575)", "in", [0.5, 0.5])),
 ("Many of her men had died", F(AWARDS, 97.0, FR("SAILORS IN RANKS SALUTE, PEARL HARBOR"))),
 ("Most of her crew survived", K(P(FULTON, "YORKTOWN SURVIVORS PACK THE DECKS OF USS FULTON, PEARL HARBOR, 8 JUNE 1942 · U.S. NAVY (NARA, 80-G-312058)", "in", [0.5, 0.45]), [{"text": "MOST OF HER CREW SURVIVED", "at": 0.05, "size": 92},
     {"text": "ORDERED OFF WHILE THERE WAS STILL TIME", "at": "@ordered", "size": 70}], dim=0.6)),
]
