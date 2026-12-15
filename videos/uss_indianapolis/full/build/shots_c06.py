"""c06 Found by Accident (6:47-8:50): Gwinn's routine patrol, the oil slick and the men, Marks' open-sea landing, men on the wings,
the Doyle and her searchlight (callback to the moon, m12 look), the first message, the PBY sunk, the last men out, the count (m17),
Harold Bray, Tinian -> Hiroshima, survivors in hospital, the loss announced the day Japan surrendered.
Respect: rescue / survivor film only where the words say rescue or survivors (Aug 1945 reels, Peleliu, Guam); stand-in flying-boat
film labelled ILLUSTRATIVE; no film of the bomb's cloud."""
from shots_common import *

FOUND = [134.65, 11.75]   # where Gwinn saw them: APPROXIMATE (kicker / map tag say so)
HIRO = [132.45, 34.39]
RESCUE_VIEW = {"lon": 134.6, "lat": 11.85, "ppd": 260}
CROP_TC = "1008:567:136:0"   # IA reels with a burned-in timecode at the bottom: keep the top 16:9 box
COUNT = dict(rate=1400, kicker="ANIMATION · ONE MARK PER MAN · NHHC FINAL ACCOUNTING (2018)", assets={"bg.jpg": PH("dvids_img_9064947")})
FOOT = "1,195 SAILED · 879 LOST · 316 CAME HOME"
TELE = dict(title="AUGUST 1945", ph="ANIMATION · PHOTO: USS TRANQUILLITY BRINGS SURVIVORS TO GUAM, 8 AUG 1945 (U.S. NAVY / NARA)",
            even=False, y0=1945.565, y1=1945.625, dim=0.5, assets={"bg.jpg": PH("nara_100311133")})
D = lambda m, d: 1945 + (181 + (m - 7) * 31 + d - 0.5) / 365   # July/August day -> fractional year (July = month 7)

SHOTS = [
 ("On the fourth day", mapshot("west_pacific",
     [{"t": 0, "lon": 134.3, "lat": 6.6, "alt": 1000, "look": [134.5, 10.0], "fov": 40}, {"t": 4.0, "lon": 134.4, "lat": 7.4, "alt": 820, "look": [134.5, 10.3], "fov": 38}],
     [banner("THE PHILIPPINE SEA", "2 AUGUST 1945 · DAY 4 · LATE MORNING"), pin("THE SURVIVORS", True)],   # critic r1: cut-off PELELIU label dropped (not spoken)
     [{"fixed": [36, 78], "at": 0}, {"lon": FOUND[0], "lat": FOUND[1], "at": "@fourth"}],
     rings=[{"lon": FOUND[0], "lat": FOUND[1], "color": RED, "radius": 5, "at": "@fourth"}])),
 ("a Navy patrol bomber", P("cm_NH_94917", ILL + "A PV-1 VENTURA, THE PATROL BOMBER TYPE GWINN FLEW, c.1943 (U.S. NAVY / NHHC)", "in", [0.55, 0.45])),
 ("The pilot, Lieutenant", LT(F("nara_78371", 21.0, ILL + "U.S. NAVY FILM, 1945 · A SHIP'S WAKE FAR BELOW A FLYING BOAT"), "THE PILOT", "LT (JG) WILBUR C. GWINN", at=0.2)),
 ("happened to look down", L("indy-route", title="2 AUGUST: A ROUTINE PATROL", kicker="ANIMATION · TRACK AND POSITIONS APPROXIMATE · MAP: NATURAL EARTH",
     view0={"lon": 134.5, "lat": 10.2, "ppd": 95}, tracks=[{"pts": [[134.24, 7.1], [134.45, 9.4], [134.6, 11.4]], "at": 0.1, "dur": 1.8}],
     pins=[{"lon": PELELIU[0], "lat": PELELIU[1], "text": "PELELIU", "at": 0.1, "align": "right"},
           {"lon": FOUND[0], "lat": FOUND[1], "text": "AN OIL SLICK", "sub": "THEN MEN IN THE WATER", "at": "@oil", "red": True, "dy": 50}],
     xs=[{"lon": SINK[0], "lat": SINK[1], "text": "SUNK 30 JULY", "sub": "POSITION APPROXIMATE", "at": 0.2, "dy": -60}])),
 ("Then he saw men", F("nara_79321", 360.5, ILL + "U.S. NAVY FILM, 1945 · A MAN IN A RAFT, SEEN FROM A PATROL PLANE")),
 ("He had found them", K(F("nara_79321", 386.0, ILL + "U.S. NAVY FILM, 1945 · A MAN IN A RAFT BELOW A FLYING BOAT"),   # same-picture check: not the flat-horizon shot of c05
     [{"text": "FOUND", "at": "@found", "size": 110}, {"text": "BY ACCIDENT", "at": "@accident", "size": 120, "color": "#D9572B"}], dim=0.5)),
 ("Help came in the order", F("ia_NPC_2649", 72.5, ILL + "U.S. NAVY FILM · A PBY CATALINA TAKES OFF, 1944", crop=CROP_TC)),
 ("A seaplane", [P("nara_520976", ILL + "A PBY-5A CATALINA, THE TYPE MARKS FLEW, ALEUTIANS, MAR 1943 (U.S. NAVY / NARA)", "in", [0.58, 0.5]),
     P("nara_404794473_c", "LT R. ADRIAN MARKS IN FRONT OF HIS PLANE, 6 AUG 1945 · U.S. NAVY (NARA 80-G-346866)", "infocus", [0.42, 0.2])]),
 ("reached them that afternoon", F("ia_NPC_16244", 310.0, ILL + "U.S. NAVY FILM · A PBY CATALINA TAXIS AND TAKES OFF, 1942")),
 ("Marks saw men", F("nara_79321", 373.0, ILL + "U.S. NAVY FILM, 1945 · A MAN ALONE IN A RAFT ON THE OPEN SEA")),
 ("and he made a choice", K(F("ia_NPC_1940", 13.5, ILL + "U.S. NAVY FILM · A PBY'S WING FLOAT ON THE WATER, 1943", crop=CROP_TC),
     [{"text": "AGAINST", "at": "@against", "size": 110}, {"text": "STANDING ORDERS", "at": "@standing", "size": 110, "color": "#D9572B"}], dim=0.5)),
 ("He landed his plane", F("nara_79321", 250.0, ILL + "U.S. NAVY FILM · A PBM FLYING BOAT (NOT A PBY) COMES IN TO LAND ON THE SEA, 1945")),
 ("His crew pulled in", N(F("nara_79321", 405.0, ILL + "U.S. NAVY FILM, 1945 · A MAN HAULED TO A FLYING BOAT"),
     "MARKS' CREW PULLED IN", "50+", "@fifty", "MEN")),
 ("When the cabin was full", F("ia_NPC_16244", 217.0, ILL + "U.S. NAVY FILM · THE HULL OF A PBY CATALINA, 1942")),
 ("onto the wings", F("nara_78371", 46.0, ILL + "U.S. NAVY FILM, 1945 · A FLYING BOAT'S WING OVER THE OPEN SEA")),
 ("until a ship could", F("ia_NPC_1940", 225.0, ILL + "U.S. NAVY FILM · A FLYING BOAT ON THE WATER AT SUNSET, 1943", crop=CROP_TC)),
 ("That night, the destroyer", L("indy-route", title="NIGHT OF 2–3 AUGUST", kicker="ANIMATION · POSITIONS AND TRACK APPROXIMATE · MAP: NATURAL EARTH",
     view0={"lon": 131.0, "lat": 10.2, "ppd": 52}, view1={"lon": 132.0, "lat": 10.6, "ppd": 64}, v_at=0, v_dur=4.0,   # critic r1: wide enough to show land
     tracks=[{"pts": [[133.6, 8.4], [134.3, 11.6]], "at": 0.3, "dur": 2.0, "ghost": True}],
     pins=[{"lon": FOUND[0], "lat": FOUND[1], "text": "THE SURVIVORS", "at": 0.1, "dy": 50},
           {"lon": PELELIU[0], "lat": PELELIU[1], "text": "PELELIU", "at": 0.2, "align": "right", "dx": -20},
           {"lon": 134.3, "lat": 11.6, "text": "USS CECIL J. DOYLE", "sub": "FIRST SHIP ON SCENE, ≈MIDNIGHT", "at": "@Doyle", "red": True, "align": "right", "dy": 70}],
     xs=[{"lon": SINK[0], "lat": SINK[1], "text": "SUNK 30 JULY", "at": 0.1, "dy": -60}])),
 ("Her captain, Graham", LT(F("nara_79345", 257.1, ILL + "U.S. NAVY FILM · A DESTROYER ESCORT AT SEA, AUG 1945"),
     "HER CAPTAIN", "LT CDR W. GRAHAM CLAYTOR JR.", at=0.2)),
 ("He pointed her big searchlight", K(F("nara_79810", 344.2, ILL + "U.S. NAVY FILM · A DESTROYER AT SEA, SEP 1945"),
     [{"text": "HER SEARCHLIGHT", "at": "@searchlight", "size": 100}, {"text": "STRAIGHT UP", "at": "@straight", "size": 120, "color": "#D9572B"}], dim=0.45)),
 ("so that every man", F("nara_79345", 292.3, "SURVIVORS ON A RAFT ALONGSIDE A RESCUE SHIP · AUG 1945 RESCUE REEL, U.S. NAVY (NARA)")),
 # callback to the m12 look (c03): the moon that showed her to I-58
 ("Four nights earlier", L("indy-eras", title="NIGHT OF 29–30 JULY 1945", kicker="ANIMATION · SCHEMATIC · THE VIEW FROM I-58",
     moon={"at": "@moon", "dur": 1.2, "x": 1380, "y": 300}, labels=[{"text": "FOUR NIGHTS EARLIER", "sub": "THE MOON SHOWED HER TO A SUBMARINE", "at": 0.2, "x": 120, "y": 330}])),
 ("Now a light in the sky", F("nara_79442", 553.7, "THE HOSPITAL SHIP CARRYING INDIANAPOLIS SURVIVORS, PELELIU, AUG 1945 · U.S. NAVY FILM (NARA)")),
 ("The Doyle sent the first message", L("indy-board", head="USS CECIL J. DOYLE, 2–3 AUG 1945 ", head_red="", kicker="ANIMATION · SOURCE: NHHC (H-GRAM 051)",
     cards=[{"tag": "HER FIRST MESSAGE", "kind": "text", "lines": ["THEY ARE", "INDIANAPOLIS SURVIVORS"], "small": "SOURCE: NHHC", "at": "@message", "red": True}],
     verdict="", verdict_at=99, assets={"bg.jpg": PH("cm_USS_Cecil_J_Doyle_DE_368_war_diary_1_5_August_19")})),
 ("She took aboard", N(F("nara_79442", 134.7, "INDIANAPOLIS SURVIVORS REACH PELELIU, AUG 1945 · U.S. NAVY FILM (NARA)"),
     "USS CECIL J. DOYLE TOOK ABOARD", "90+", "@ninety", "SURVIVORS")),
 ("The plane itself", F("ia_NPC_16244", 137.0, ILL + "U.S. NAVY FILM · A PBY CATALINA'S ENGINE AND HULL, 1942")),
 ("so the Doyle sank it", F("nara_78469", 184.2, ILL + "U.S. NAVY FILM, 1945 · A SHIP'S GUN FIRES (NOT THE DOYLE)")),
 ("Through the next day", L("indy-route", title="THROUGH 3 AUGUST", kicker="ANIMATION · SCHEMATIC · SHIPS' TRACKS ILLUSTRATIVE · MAP: NATURAL EARTH",
     view0={"lon": 132.0, "lat": 10.6, "ppd": 64}, tracks=[{"pts": [[128.5, 9.6], [134.2, 11.6]], "at": 0.2, "dur": 2.0}, {"pts": [[133.6, 7.6], [134.5, 11.5]], "at": 0.5, "dur": 2.0},
                                {"pts": [[138.6, 14.4], [134.9, 12.0]], "at": 0.8, "dur": 2.0}],   # critic r1: wide view with land (Philippines, Palau)
     pins=[{"lon": FOUND[0], "lat": FOUND[1], "text": "THE LAST LIVING MEN", "sub": "PULLED FROM THE SEA", "at": "@last", "red": True, "dy": 60}],
     notes=[{"text": "RESCUE SHIPS CONVERGE", "x": 1180, "y": 880, "at": 0.6, "size": 40}])),
 # m17 (picked look A, indy-count), over three shots on the spoken numbers
 ("Of the one thousand", L("indy-count", phases=[{"at": "@thousand", "show": "all", "big": "1,195", "sub": "SAILED"}], **COUNT)),
 ("eight hundred and seventy nine", L("indy-count", at=-5, phases=[{"at": -3, "show": "all", "big": "1,195", "sub": "SAILED"},
     {"at": "@eight", "show": "saved", "big": "879", "sub": "LOST"}], **COUNT)),
 ("Three hundred and sixteen", L("indy-count", at=-8, phases=[{"at": -6, "show": "all", "big": "1,195", "sub": "SAILED"}, {"at": -3, "show": "saved", "big": "879", "sub": "LOST"},
     {"at": "@Three", "show": "saved", "big": "316", "sub": "CAME HOME", "foot": FOOT}], **COUNT)),
 ("Harold Bray was one", P("dvids_img_8052293", "SURVIVOR HAROLD BRAY WITH NAVY CHIEF SELECTEES, BENICIA, SEP 2023 · U.S. NAVY (DVIDS)", "in", [0.46, 0.4])),
 ("Four days after they were found", mapshot("west_pacific",
     [{"t": 0, "lon": 145.4, "lat": 13.6, "alt": 420, "look": [145.63, 15.0], "fov": 40}, {"t": 3.6, "lon": 145.5, "lat": 14.1, "alt": 300, "look": [145.63, 15.02], "fov": 37}],
     [banner("TINIAN, MARIANA ISLANDS", "6 AUGUST 1945 · FOUR DAYS AFTER THE SURVIVORS WERE FOUND"), pin("TINIAN", True), pin("SAIPAN")],
     [{"fixed": [36, 78], "at": 0}, {"lon": TINIAN[0], "lat": TINIAN[1], "at": 0.4}, {"lon": SAIPAN[0], "lat": SAIPAN[1], "at": 0.7}],
     rings=[{"lon": TINIAN[0], "lat": TINIAN[1], "color": RED, "radius": 5, "at": "@sixth"}])),
 ("a B 29 took off", F("ia_InsideEnolaGay", 73.0, "A B-29 OF THE 509TH GROUP IN FLIGHT, 1945 · U.S. GOVERNMENT FILM (DOE / NARA)")),
 ("and dropped the bomb", L("indy-route", title="6 AUGUST 1945", kicker="ANIMATION · ROUTE APPROXIMATE · MAP: NATURAL EARTH",
     view0={"lon": 139.5, "lat": 25.5, "ppd": 32},
     tracks=[{"pts": [TINIAN, HIRO], "at": "@dropped", "dur": 1.2, "red": True}, {"pts": [[157.0, 17.0], TINIAN], "at": "@uranium", "dur": 1.0, "ghost": True}],
     pins=[{"lon": TINIAN[0], "lat": TINIAN[1], "text": "TINIAN", "at": 0.1, "dy": 20}, {"lon": HIRO[0], "lat": HIRO[1], "text": "HIROSHIMA", "sub": "6 AUGUST 1945", "at": "@Hiroshima", "red": True, "align": "right", "dx": -10, "dy": 0}],
     notes=[{"text": "INSIDE: URANIUM SHE HAD CARRIED", "sub": "DELIVERED TO TINIAN, 26 JULY 1945", "x": 1180, "y": 680, "at": "@uranium"}])),
 ("Her survivors were in hospital", P("nara_148728696", "INDIANAPOLIS SURVIVORS IN THE HOSPITAL ON PELELIU, AUG 1945 · U.S. NAVY (NARA)", "in", [0.62, 0.42])),
 ("And when the Navy finally", L("indy-tele", items=[{"year": D(7, 30), "text": "30 JUL", "label": "SUNK", "at": 0.1}, {"year": D(8, 2), "text": "2 AUG", "label": "FOUND", "at": 0.3},
     {"year": D(8, 6), "text": "6 AUG", "label": "HIROSHIMA", "at": 0.5}, {"year": D(8, 14), "text": "14 AUG", "label": "LOSS ANNOUNCED", "at": "@fourteenth", "red": True}], **TELE)),
 ("it was the same day", F("nara_79804", 77.0, ILL + "U.S. NAVY FILM · JAPAN SIGNS A SURRENDER ON USS PORTLAND, 2 SEP 1945")),
 ("Her story was buried", K(F("nara_79810", 270.0, ILL + "U.S. NAVY FILM · THE CREW OF HER SISTER SHIP USS PORTLAND, 2 SEP 1945"),
     [{"text": "HER STORY", "at": "@story", "size": 100}, {"text": "BURIED", "at": "@buried", "size": 120, "color": "#D9572B"},
      {"text": "UNDER THE BIGGEST NEWS OF THE WAR", "at": "@biggest", "size": 60}], dim=0.55)),
]
