"""c05 Fifty-One Years: first nuclear carrier in combat (Dec 1965), Saigon 1975 myth (no evacuees), 9/11 turn-back, the records, the
2012 farewell and the name passed to CVN-80 (false happy ending at the start of c06)."""
from shots_common import *

NEWS65 = "UNIVERSAL NEWSREEL · ENTERPRISE OFF VIETNAM, DEC 1965"
INACT = f"{NAVY_V} · INACTIVATION CEREMONY, NORFOLK, 1 DEC 2012"

SHOTS = [
 ("She had already made history", F("ia_1965-12-09_Vietnam_Action", 0.3, NEWS65)),
 ("In December nineteen sixty-five", F("ia_1965-12-09_Vietnam_Action", 6.2, NEWS65)),
 ("The first time a nuclear-powered carrier", K(F("ia_1965-12-09_Vietnam_Action", 15.2, NEWS65), [{"text": "FIRST NUCLEAR CARRIER", "at": "@first", "size": 76}, {"text": "IN COMBAT", "at": "@combat", "size": 96, "color": "#D9572B"}], kicker="2 DECEMBER 1965", dim=.5)),
 ("A week later", N(F("nara_85148", 41.0, f"{NAVY_F} · A-4 SKYHAWKS FROM ENTERPRISE, OFF VIETNAM, 1966"), "STRIKE SORTIES IN ONE DAY", "165", "@hundred")),
 ("in a single day", F("nara_85148", 411.0, f"{NAVY_F} · JETS FROM ENTERPRISE OVER THE CLOUDS, 1966")),
 ("And in April nineteen seventy-five", mapshot("se_asia",
     [{"t": 0, "lon": 107.7, "lat": 7.6, "alt": 560, "look": [107.5, 10.0], "fov": 40}, {"t": 5.0, "lon": 107.6, "lat": 8.0, "alt": 470, "look": [107.5, 10.0], "fov": 38}],
     [banner("THE FALL OF SAIGON", "29 – 30 APRIL 1975 · ENTERPRISE ~90 MILES OFFSHORE"), pin("SAIGON"), pin("USS ENTERPRISE", True)],
     [{"fixed": [36, 78], "at": 0}, {"lon": 106.7, "lat": 10.8, "at": "@Saigon"}, {"lon": 108.4, "lat": 9.3, "at": "@Enterprise"}],
     rings=[{"lon": 108.4, "lat": 9.3, "color": 0xD9572B, "radius": 4, "at": "@Enterprise"}])),
 ("You may have heard", K(F("nara_87572", 121.0, f"{ILL}{NAVY_F} · ENTERPRISE'S FLIGHT DECK AT SUNSET, 1970"), [{"text": "REFUGEES ON HER DECK?", "at": "@refugees", "size": 84}, {"text": "NO.", "at": "@not", "size": 120, "color": "#D9572B"}], dim=.5)),
 ("Her jets flew cover", mapshot("se_asia",
     [{"t": 0, "lon": 107.6, "lat": 8.0, "alt": 470, "look": [107.5, 10.0], "fov": 38}, {"t": 5.0, "lon": 107.6, "lat": 8.2, "alt": 430, "look": [107.5, 10.0], "fov": 37}],
     [banner("OPERATION FREQUENT WIND", "AIR COVER FROM ~90 MILES OUT · ROUTES SCHEMATIC"), pin("SAIGON"), pin("USS ENTERPRISE", True)],
     [{"fixed": [36, 78], "at": 0}, {"lon": 106.7, "lat": 10.8, "at": 0}, {"lon": 108.4, "lat": 9.3, "at": 0}],
     rings=[{"lon": 108.4, "lat": 9.3, "color": 0xD9572B, "radius": 4, "at": 0}],
     dashed=[{"pts": [[108.4, 9.3], [107.6, 10.0], [106.75, 10.75]], "t0": 0.6, "dur": 2.2, "color": 0xCFE8F2, "dash": 10, "gap": 8, "width": 3}])),
 ("The people were carried", mapshot("se_asia",
     [{"t": 0, "lon": 107.6, "lat": 8.2, "alt": 430, "look": [107.5, 10.0], "fov": 37}, {"t": 3.0, "lon": 107.5, "lat": 8.4, "alt": 400, "look": [107.3, 10.1], "fov": 36}],
     [banner("OPERATION FREQUENT WIND", "HELICOPTER LIFT · ROUTES SCHEMATIC"), pin("SAIGON"), pin("OTHER U.S. SHIPS"), pin("USS ENTERPRISE", True)],
     [{"fixed": [36, 78], "at": 0}, {"lon": 106.7, "lat": 10.8, "at": 0}, {"lon": 107.45, "lat": 10.05, "at": 0.4}, {"lon": 108.4, "lat": 9.3, "at": 0}],
     dashed=[{"pts": [[106.7, 10.8], [107.1, 10.4], [107.45, 10.05]], "t0": 0.2, "dur": 1.4, "color": 0xD9572B, "dash": 12, "gap": 8, "width": 4}])),
 ("The Enterprise took on none", N(F("nara_87571", 9.0, f"{NAVY_F} · USS ENTERPRISE, 1970"), "EVACUEES TAKEN ABOARD (NAVY HISTORY)", "0", "@none")),
 ("Twenty-six years later", F("dvids_vid_120056", 1.0, f"{ILL}{NAVY_V} · SUPER HORNET FROM ENTERPRISE, 2011")),
 ("she was in the Indian Ocean", F("dvids_vid_120056", 208.0, f"{ILL}{NAVY_V} · SUPER HORNETS FROM ENTERPRISE, 2011")),
 ("When the news came", L("ent-orbit", view=[35, 32, 85, 0], t0=0.2, t1="@around", pts=[[57, 12], [60, 6], [61, 3], [63, 8], [62, 16]], count=None, banner="11 SEPTEMBER 2001", sub="HEADING HOME, SHE TURNED AROUND", end="",
     pins=[{"lon": 57.5, "lat": 15.5, "text": "ARABIAN SEA", "at": 0.3}, {"lon": 67, "lat": 31, "text": "AFGHANISTAN", "at": 0.5}])),
 ("She steamed through the night", F("dvids_vid_144450", 48.5, f"{ILL}{NAVY_V} · NIGHT LAUNCH FROM ENTERPRISE, 2012")),
 ("and her planes were among", F("dvids_vid_144450", 13.0, f"{ILL}{NAVY_V} · NIGHT LAUNCH FROM ENTERPRISE, 2012")),
 ("By two thousand and twelve", N(F("dvids_vid_144278", 40.0, f"{NAVY_V} · USS ENTERPRISE, MARCH 2012"), "DEPLOYMENTS", "25", "@twenty")),
 ("She had sailed more than a million", N(F("dvids_vid_108373", 61.0, f"{NAVY_V} · ENTERPRISE IN THE SUEZ CANAL, 2011"), "MILES ON NUCLEAR POWER", "1,000,000+", "@million")),
 ("More than a hundred thousand", N(P("dvids_img_429716", "SAILORS MAN THE RAILS ABOARD ENTERPRISE, JULY 2011", "in", grade="none"), "SAILORS AND MARINES SERVED", "100,000+", "@thousand")),
 ("She was the oldest", LT(F("dvids_vid_141444", 33.5, f"{NAVY_V} · ENTERPRISE, APRIL 2012"), "APART FROM THE SAILING SHIP CONSTITUTION", "OLDEST ACTIVE WARSHIP", "@oldest")),
 ("On the first of December", N(F("dvids_vid_192172", 31.0, INACT), "1 DECEMBER 2012 · NORFOLK", "≈12,000", "@twelve", sub="PEOPLE CAME TO SAY GOODBYE")),
 ("came to Norfolk", P("dvids_img_793664", "VETERANS, FAMILY AND FRIENDS AT THE INACTIVATION, NORFOLK, 1 DEC 2012", "in", grade="none")),
 ("Then the Navy Secretary", F("dvids_vid_192172", 3931.0, INACT)),
 ("The name would live on", F("dvids_vid_192172", 4561.0, INACT)),
 ("The crowd stood up", F("dvids_vid_192172", 4086.0, INACT)),
]
