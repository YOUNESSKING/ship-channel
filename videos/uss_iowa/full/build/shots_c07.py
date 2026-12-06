"""c07 Undetermined: decommissioned unrepaired while still testing; Kelso's words (verbatim on screen); the promise unkept."""
from shots_common import *

SHOTS = [
 ("And while the Navy was still testing", P("nara_6456574", "TUGS MOVE IOWA TOWARD NORFOLK FOR DECOMMISSIONING, APRIL 1990 (U.S. NAVY)", "in", [0.5, 0.5])),
 ("The Cold War was ending", L("iowa-eras", eras=[{"year": "1990", "text": "THE BATTLESHIPS GO", "at": 0.1}], drift=80, kicker="SCHEMATIC · USS IOWA (BB-61)")),
 ("On the twenty-sixth of October 1990", P("nara_6466932", "IOWA AT THE PIER FOR HER DECOMMISSIONING, NORFOLK, 26 OCT 1990 (U.S. NAVY)", "in", [0.5, 0.5])),
 ("The Navy's own ship history", L("iowa-board", head="26 OCTOBER 1990 ", head_red="", bg="bg.jpg", cards=[{"tag": "NAVY SHIP HISTORY (DANFS)", "at": "@plainly", "kind": "quote",
     "lines": ["“Turret Two remained", "unrepaired when she", "decommissioned”"]}], verdict="", verdict_at=99, assets={"bg.jpg": PH("nara_6466947")})),
 ("A year later, on the seventeenth", P(KELSO, "ADM. FRANK KELSO AT THE PENTAGON, OCTOBER 1991 (U.S. NAVY)", "in", [0.45, 0.4])),
 ("And he said this", L("iowa-board", head="THE NAVY'S FINAL WORD ", head_red="", bg="bg.jpg", cards=[{"tag": "ADM. FRANK KELSO, 17 OCT 1991", "at": "@neither", "kind": "quote",
     "lines": ["“Neither an intentional act", "nor an accidental cause", "can be proven or dismissed.”"]}], verdict="", verdict_at=99, assets={"bg.jpg": PH("nara_6451687")})),
 ("Despite all efforts", K(P("nara_6444375", "IOWA AT ANCHOR AT SUNSET, NORFOLK, APRIL 1989 (U.S. NAVY)", "in", [0.5, 0.5]),
     [{"text": "“NO CERTAIN ANSWER", "at": "@certain", "size": 80}, {"text": "... CAN BE FOUND”", "at": "@found", "size": 96, "color": "#D9572B"}], kicker="ADM. KELSO, 17 OCT 1991 (TIME)", dim=.5)),
 ("There was no clear and convincing proof", L("iowa-tele", y0=1989.35, y1=1992.1, items=[{"year": 1989.7, "text": "SEP 1989", "label": "NAVY: ON PURPOSE", "at": 0.1},
     {"year": 1990.4, "text": "MAY 1990", "label": "TEST: IGNITES", "at": 0.3}, {"year": 1991.8, "text": "OCT 1991", "label": "NOT PROVEN", "at": "@proof", "red": True}], span=None,
     title="THREE ANSWERS IN TWO YEARS", ph="SOURCES: NAVY, SENATE RECORD, GAO", assets={"bg.jpg": PH("nara_6444433")})),
 ("So the Navy withdrew the accusation", P("nara_6442464", "THE PRESIDENT AND MRS BUSH IN A MOMENT OF SILENCE, NORFOLK, 24 APR 1989 (U.S. NAVY)", "in", [0.5, 0.45])),
 ("Kelso extended his sincere regrets", K(F("nara_636171244", 740.0, "WHITE HOUSE VIDEO · FAMILIES AT THE MEMORIAL SERVICE, 24 APR 1989"),
     [{"text": "“I EXTEND MY", "at": "@regrets", "size": 84}, {"text": "SINCERE REGRETS”", "at": "@regrets+0.4", "size": 96, "color": "#D9572B"}], kicker="ADM. KELSO TO THE HARTWIG FAMILY, 1991", dim=.5)),
 ("and said he was apologizing", F("nara_636171244", 1090.0, "WHITE HOUSE VIDEO · FAMILIES AT THE MEMORIAL SERVICE, 24 APR 1989")),
 ("But look at what that answer leaves", L("iowa-plan", hl=2, hl_at=0.1, callouts=[{"text": "NOT SABOTAGE", "x": 620, "y": 45, "at": "@sabotage", "up": 330, "red": False},
     {"text": "NOT AN ACCIDENT", "x": 560, "y": 45, "at": "@accident", "up": 230, "red": False}], zoom=1.25, zoom_at=0, title="TURRET TWO", kicker="SCHEMATIC · SIDE VIEW")),
 ("The cause of the deaths", K(P("nara_6444443", "TURRET TWO LOOMS OVER THE PIER, NORFOLK, APRIL 1989 (U.S. NAVY)", "in", [0.5, 0.4]),
     [{"text": "CAUSE:", "at": "@cause", "size": 90}, {"text": "NEVER DETERMINED", "at": "@determined", "size": 120, "color": "#D9572B"}], dim=.5)),
 ("The President had promised", K(F("nara_636171244", 579.22, "WHITE HOUSE VIDEO · PRESIDENT BUSH, NORFOLK, 24 APR 1989"),
     [{"text": "“WE WILL FIND OUT WHY”", "at": "@promised", "size": 92}, {"text": "NOBODY EVER DID", "at": "@Nobody", "size": 110, "color": "#D9572B"}], dim=.5)),
]
