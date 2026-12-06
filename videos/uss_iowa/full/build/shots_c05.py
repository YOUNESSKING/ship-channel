"""c05 The Blame: the Navy's first answer, framed as the Navy's claim (later withdrawn); no photo of Hartwig is used."""
from shots_common import *

SHOTS = [
 ("Now the Navy needed an answer", P("nara_6456622", "IOWA'S CREW AND 16-INCH GUNS, HOMECOMING, APRIL 1989 (U.S. NAVY)", "in", [0.5, 0.5])),
 ("Rear Admiral Richard Milligan", P("nara_6451674", "REAR ADM. RICHARD MILLIGAN AT THE PENTAGON, SEP 1989 (U.S. NAVY)", "in", [0.5, 0.35])),
 ("His report rejected an accident", P("nara_6451680", "MILLIGAN POINTS TO TWO POWDER BAGS, PENTAGON, SEP 1989 (U.S. NAVY)", "in", [0.5, 0.4])),
 ("And in September 1989", L("iowa-board", head="THE NAVY'S FIRST ANSWER ", head_red="", bg="bg.jpg", cards=[{"tag": "NAVY INVESTIGATION (MILLIGAN), SEP 1989", "at": "@wrongful", "kind": "quote",
     "lines": ["“a wrongful", "intentional act”"], "small": "AS QUOTED BY ADM. KELSO, 1991"},
     {"tag": "THE NAVY'S CLAIM, LATER WITHDRAWN", "at": "@probably", "kind": "quote", "lines": ["“most probably”", "GMG2 Clayton", "Hartwig"], "small": "AP, OCT 1991"}], verdict="", verdict_at=99,
     assets={"bg.jpg": PH("nara_6451679")})),
 ("Gunner's Mate Second Class", K(F("nara_636171244", 1070.0, "WHITE HOUSE VIDEO · MEMORIAL SERVICE, NORFOLK, 24 APR 1989"),
     [{"text": "GM2 CLAYTON HARTWIG, 24", "at": "@Hartwig", "size": 88}, {"text": "GUN CAPTAIN, CENTRE GUN", "at": "@captain", "size": 64, "color": "#D9572B"}], kicker="KILLED IN TURRET TWO", dim=.55)),
 ("The theory was that he had hidden", L("iowa-breech", theme="line", mode="normal", ram_at=-5, ram_dur=0.1, device_at="@detonator", device_text="THE NAVY'S THEORY: A DEVICE HERE",
     title="WHAT THE NAVY CLAIMED", kicker="ANIMATION · SCHEMATIC · NO SUCH DEVICE WAS EVER FOUND (GAO, 1991)")),
 ("The Navy pointed to traces", P("nara_6451679", "MILLIGAN POINTS TO A PHOTOGRAPH, PENTAGON, SEP 1989 (U.S. NAVY)", "in", [0.5, 0.4])),
 ("FBI analysts wrote", L("iowa-board", head="A PSYCHOLOGICAL ANALYSIS ", head_red="", bg="bg.jpg", cards=[{"tag": "GAO/NSIAD-91-4, JAN 1991", "at": "@FBI", "kind": "quote",
     "lines": ["the Navy “relied on a", "psychological analysis", "the FBI prepared”"], "small": "GAO ON THE NAVY'S REPORT"}], verdict="", verdict_at=99, assets={"bg.jpg": PH("nara_6440576")})),
 ("He could not answer", F("nara_636171244", 1245.0, "WHITE HOUSE VIDEO · IOWA'S SAILORS AT THE MEMORIAL SERVICE, 24 APR 1989")),
 ("Think about that", L("iowa-count", n=47, at=0.0, rate=200, big="47", big_at=0.1, sub="FAMILIES", hl=21, hl_at="@one", hl_text="ONE OF THEM WAS BLAMED", kicker="ANIMATION · ONE MARK PER MAN",
     assets={"bg.jpg": PH("nara_6440589")})),
 ("His family refused to accept it", P("nara_6442462", "PRESIDENT BUSH WITH A FAMILY MEMBER, NORFOLK, 24 APR 1989 (U.S. NAVY)", "in", [0.5, 0.45])),
 ("So did many of the surviving crew", P("nara_6444440", "IOWA'S SAILORS WITH BLACK ARMBANDS, 23 APR 1989 (U.S. NAVY)", "in", [0.5, 0.5])),
 ("And in Congress, senators", K(P("nara_6420277", "USS IOWA UNDERWAY, 1987 (U.S. NAVY)", "in", [0.5, 0.5]),
     [{"text": "WHAT IF IT WAS", "at": "@what", "size": 96}, {"text": "AN ACCIDENT?", "at": "@accident", "size": 120, "color": "#D9572B"}], dim=.5)),
 ("By March 1990", L("iowa-board", head="CONGRESS ON THE NAVY'S CASE ", head_red="", bg="bg.jpg", cards=[{"tag": "HOUSE ARMED SERVICES COMMITTEE, MARCH 1990", "at": "@report", "kind": "quote",
     "lines": ["“U.S.S. Iowa Tragedy:", "An Investigative", "Failure”"], "small": "REPORT TITLE"}], verdict="", verdict_at=99, assets={"bg.jpg": PH("nara_6451683")})),
]
