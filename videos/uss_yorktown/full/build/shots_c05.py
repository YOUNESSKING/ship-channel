"""c05 Seventeen Minutes (5:57-7:02). Torpedo planes (film + the real 80-G photos), two port-side hits (m15 plan, port view), the
Pensacola photo of the hit, darkness and the jammed rudder (ILLUSTRATIVE 1953 damage-control trainer), the list 6 -> 17 -> 20+ -> 26 (m16
yk-list), 2,000 men aboard, 17 minutes (m17 tele), abandon ship (real 4 June photos), the Hammann (remember that destroyer)."""
from shots_common import *

SHOTS = [
 ("This time it was torpedo planes", F(F81737, 233.0, "LOW-FLYING ATTACK PLANES PASS THE SMOKE, MIDWAY, JUNE 1942 · U.S. NAVY FILM (NARA)")),
 ("Ten of them, low", N(P(KATES1, "HIRYU'S TORPEDO PLANES IN HEAVY ANTI-AIRCRAFT FIRE, 4 JUNE 1942 · U.S. NAVY (NHHC, 80-G-11639)", "in", [0.5, 0.6]),
     "TORPEDO PLANES", "10", "@Ten", None, "LOW OVER THE WATER")),
 ("Two torpedoes hit her", L("yk-plan", draw=0.3, side="port", title="TWO TORPEDOES · PORT SIDE", kicker=SCH + " · PORT SIDE · 4 JUNE 1942, MID-AFTERNOON",
     hits=[{"id": "t1", "at": "@torpedoes", "hole": True, "text": ""}, {"id": "t2", "at": "@seconds", "hole": True, "text": "TWO TORPEDOES", "sub": "ABOUT 30 SECONDS APART", "dx": -25}])),
 ("A photographer on the cruiser", [P(TORPHIT, "A TORPEDO HITS YORKTOWN, 4 JUNE 1942, PHOTOGRAPHED FROM USS PENSACOLA · U.S. NAVY (NHHC, 80-G-414423)", "in", [0.85, 0.85]),
     P(KATES2, "TWO HIRYU TORPEDO PLANES PASS YORKTOWN AFTER DROPPING, 4 JUNE 1942 · U.S. NAVY (NHHC, 80-G-32242)", "in", [0.5, 0.5])]),
 ("Every light went out", K(F(DCT, 437.0, f"{ILL}U.S. NAVY DAMAGE-CONTROL TRAINING FILM, 1953 (NARA)"), [{"text": "EVERY LIGHT", "at": 0.05, "size": 100}, {"text": "WENT OUT", "at": "@out", "size": 120, "color": "#D9572B"}], dim=0.6)),
 ("Her rudder jammed", F(DCT, 198.0, f"{ILL}U.S. NAVY DAMAGE-CONTROL TRAINING FILM, 1953 · A DAMAGE PARTY DOGS A HATCH (NARA)")),
 ("Water poured into her side", L("yk-cut", zoom=1.3, zoom_at=-2, fx=445, title="WATER POURS IN · PORT SIDE", kicker=SCH, holes=[{"id": "t1", "at": 0.1, "text": ""}, {"id": "t2", "at": 0.3, "text": ""}],
     flood=[{"id": "boiler", "at": "@poured", "dur": 2.2}, {"id": "engine", "at": "@side", "dur": 2.2}], labels=[{"id": "boiler", "at": "@lean", "text": "SHE BEGINS TO LEAN TO PORT", "red": True}])),
 ("Six degrees", L("yk-list", title="SHE LEANS TO PORT", kicker="ANIMATION · SCHEMATIC · SEEN FROM ASTERN · 4 JUNE 1942, MID-AFTERNOON",
     steps=[{"at": "@Six", "deg": 6, "dur": 0.6}, {"at": "@seventeen", "deg": 17, "dur": 0.7}], num_at="@Six", flood={"at": 0.2})),
 ("Then more than twenty", L("yk-list", title="SHE LEANS TO PORT", kicker="ANIMATION · SCHEMATIC · SEEN FROM ASTERN · 4 JUNE 1942, MID-AFTERNOON",
     steps=[{"at": 0.0, "deg": 17, "dur": 0.01}, {"at": "@twenty", "deg": 22, "dur": 0.8}, {"at": "@six", "deg": 26, "dur": 0.8}], num_at=0.0, flood={"at": 0.0},
     labels=[{"text": "BY HER CAPTAIN'S OWN ACCOUNT", "at": "@six"}])),
 ("Buckmaster believed she was", N(P(LISTING2, "YORKTOWN LISTING HEAVILY TO PORT, 4 JUNE 1942 · U.S. NAVY (NHHC, 80-G-17062)", "in", [0.3, 0.6]),
     "WITH MORE THAN", "2,000", "@thousand", "MEN ABOARD")),
 ("Seventeen minutes after the torpedoes", L("yk-tele", title="", ph="ANIMATION · PHOTO: YORKTOWN LISTING AND ABANDONED, 4 JUNE 1942 (U.S. NAVY, 80-G-21666)", y0=0, y1=20, even=False, alt=False,
     items=[{"year": 0, "text": "0 MIN", "label": "TORPEDOES", "at": 0.2}, {"year": 17, "text": "17 MIN", "label": "ABANDON SHIP", "at": "@abandon", "red": True}],
     span={"from": 0, "to": 17, "at": "@minutes", "text": "17 MINUTES"}, assets={"bg.jpg": PH(ABANDONED)})),
 ("On her slanting flight deck", [P(ABANDON1, "YORKTOWN BEING ABANDONED, 4 JUNE 1942, OIL ON THE WATER · U.S. NAVY (NHHC, 80-G-17061)", "in", [0.75, 0.55]),
     P(ABANDONED, "YORKTOWN LISTING AND ABANDONED, AFTERNOON OF 4 JUNE 1942 · U.S. NAVY (NHHC, 80-G-21666)", "in", [0.5, 0.5])]),
 ("Destroyers moved in", P(FULTON, "YORKTOWN SURVIVORS PACK THE DECKS OF USS FULTON, PEARL HARBOR, JUNE 1942 · U.S. NAVY (NARA, 80-G-312058)", "in", [0.5, 0.45])),
 ("One of them, the Hammann", LT(P(HAMMANN39B, "USS HAMMANN (DD-412), NEWLY COMPLETED, 1939 · U.S. NAVY (NHHC)", "in", [0.5, 0.5]), "A DESTROYER", "USS HAMMANN (DD-412)", at=0.2)),
 ("Remember that destroyer", K(F(OPS, 641.0, FR("A DESTROYER'S TORPEDO TUBES")), [{"text": "REMEMBER", "at": 0.05, "size": 100}, {"text": "THAT DESTROYER", "at": "@destroyer", "size": 116, "color": "#D9572B"}], dim=0.55)),
 ("He went over the side last", P(BUCKMASTER, "ELLIOTT BUCKMASTER (RIGHT), LATER IN THE WAR AS A REAR ADMIRAL · U.S. NAVY (NHHC, 80-G-33174)", "in", [0.75, 0.35])),
]
