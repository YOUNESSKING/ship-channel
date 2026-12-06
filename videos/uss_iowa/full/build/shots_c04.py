"""c04 The Promise: Norfolk memorial (real White House video, the President's own voice), how the gun is loaded, the overram (set-up)."""
from shots_common import *

SHOTS = [
 ("Five days later", F("nara_636171244", 940.0, "WHITE HOUSE VIDEO · MEMORIAL SERVICE FOR THE 47, NAVAL STATION NORFOLK, 24 APR 1989")),
 ("stood in a hangar in Norfolk", mapshot("chesapeake",
     [{"t": 0, "lon": -76.0, "lat": 35.6, "alt": 520, "look": [-76.3, 36.9], "fov": 38}, {"t": 4.0, "lon": -76.2, "lat": 36.1, "alt": 400, "look": [-76.3, 36.95], "fov": 36}],
     [banner("NAVAL STATION NORFOLK", "24 APRIL 1989"), pin("NORFOLK", True), pin("CHESAPEAKE BAY")],
     [{"fixed": [36, 78], "at": 0}, {"lon": NORFOLK[0], "lat": NORFOLK[1], "at": "@Norfolk"}, {"lon": -76.1, "lat": 37.6, "at": 0.3}],
     rings=[{"lon": NORFOLK[0], "lat": NORFOLK[1], "color": 0xD9572B, "radius": 6, "at": "@Norfolk"}])),
 ("Five years earlier, as Vice President", P("nara_6393943", "IOWA'S CREW AT THE RAIL, RECOMMISSIONING, 28 APR 1984 (U.S. NAVY)", "in", [0.5, 0.5])),
 ("Now he made them a promise", F("nara_636171244", 472.0, "WHITE HOUSE VIDEO · PRESIDENT GEORGE H. W. BUSH, NORFOLK, 24 APR 1989")),
 ("I promise you today", F("nara_636171244", 579.22, "WHITE HOUSE VIDEO · PRESIDENT BUSH: “WE WILL FIND OUT WHY”, 24 APR 1989")),
 ("Keep that promise in mind", K(F("nara_636171244", 1250.0, "WHITE HOUSE VIDEO · IOWA'S CREW AT THE MEMORIAL SERVICE, 24 APR 1989"),
     [{"text": "“WE WILL FIND OUT WHY”", "at": 0.1, "size": 96, "color": "#D9572B"}], kicker="THE PRESIDENT'S PROMISE, 24 APRIL 1989", dim=.5)),
 ("Here is how that gun is loaded", F("ia_gov_dod_dimoc_800824", 116.0, f"{ILL}{NAVY_F} · A 16-INCH SHELL RAMMED INTO THE BREECH, IOWA-CLASS BATTLESHIP, 1952")),
 ("about fourteen feet a second", L("iowa-bars", bg="bg.jpg", title="RAMMER SPEED", kicker="GAO/NSIAD-91-4", items=[{"label": "SHELL", "value": 14, "at": "@fourteen", "text": "≈ 14 FT/S"},
     {"label": "POWDER BAGS", "value": 1.5, "at": "@slowly", "hero": True, "text": "1 TO 2 FT/S"}], assets={"bg.jpg": PH("nara_6464465")})),
 ("The rammer that pushes them", F("ia_gov_dod_dimoc_800824", 128.3, f"{ILL}{NAVY_F} · THE CHAIN RAMMER IN A 16-INCH BREECH, 1952")),
 ("And nothing on the rammer", L("iowa-breech", theme="line", mode="normal", ram_at=0.2, ram_dur=0.6, label="NOTHING STOPPED A FAST RAM", label_at="@physically", title="THE CHAIN RAMMER")),
 ("When investigators measured", P("nara_6451705", "CAPT. LARRY SEAQUIST BRIEFS THE PRESS WITH A TURRET DIAGRAM, PENTAGON, 20 APR 1989 (U.S. NAVY)", "in", [0.5, 0.45])),
 ("it had gone in about two feet", L("iowa-breech", theme="line", mode="overram", ram_at=0.1, ram_dur=0.9, over_dur=0.8, ruler_text="ABOUT 2 FT TOO FAR", title="THE CENTRE GUN, TURRET TWO",
     kicker="ANIMATION · SCHEMATIC · NOT TO SCALE · 21 IN (NAVY) TO 24 IN (SANDIA)")),
 ("Keep that number in mind too", K(F("ia_gov_dod_dimoc_800824", 142.0, f"{ILL}{NAVY_F} · POWDER BAGS RAMMED, IOWA-CLASS BATTLESHIP, 1952"),
     [{"text": "≈ 2 FT", "at": 0.1, "size": 180, "color": "#D9572B"}], kicker="HOW FAR THE RAMMER WENT TOO FAR", dim=.5)),
 ("Within weeks, the Washington Post", L("iowa-board", head="MAY 1989 ", head_red="", bg="bg.jpg", cards=[{"tag": "THE WASHINGTON POST, 3 MAY 1989 (HEADLINE)", "at": "@Post", "kind": "quote",
     "lines": ["“Experts find", "Iowa's turret", "can be fixed”"]}], verdict="", verdict_at=99, assets={"bg.jpg": PH("nara_6444443")})),
 ("It would be", P("nara_6444447", "TURRET TWO LOOMS OVER THE PIER, NORFOLK, APRIL 1989 (U.S. NAVY)", "in", [0.5, 0.4])),
]
