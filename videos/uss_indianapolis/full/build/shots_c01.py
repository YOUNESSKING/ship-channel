"""c01 Hook (0:00-1:03). First frame = a map (the Philippine Sea, her last voyage), then the sharpest pictures: the ship herself in colour,
Harold Bray (DVIDS stills only), the cargo plan (m01), the hits (m02), the 900 (m03), the survivors' faces, the roadmap board (m04).
No picture of the sinking or the water exists: hits = schematic, the sea = ILLUSTRATIVE film. No Jaws material, no sharks."""
from shots_common import *

# footage stems used in this chapter
SAIPAN44 = "ia_NPC__5211"; TCROP = "1120:630:80:0"          # archive.org copy: burned timecode in the bottom 12 % -> crop
TORP = "nara_80214"; ASR45 = "ia_NPC_11032"; PBM = "nara_79321"; GUAMV = "nara_79722"
REUNION15 = "dvids_vid_420942"; SURV_V = "dvids_vid_420971"; ALLHANDS = "dvids_vid_719008"
UNDERWAY39 = "cm_USS_Indianapolis_CA_35_underway_in_1939"; NHHC_V = "dvids_vid_1010719"
BRAY23 = "dvids_img_8052293"; BRAY18 = "dvids_img_4576813"; MCVAY = "nara_148728704"; CHART = "cm_USS_Indianapolis_last_voyage_chart"
LEYTE_G = [125.55, 10.75]; ANCHOR44 = "cm_USS_Indianapolis_CA_35_at_anchor_in_1944"; UW39 = "cm_80_G_425615"; GUAM_ARR = "nara_148728740"

BOARD_CARDS = [dict(tag="THREAD 1", kind="text", lines=["A SECRET", "CARGO"]),
               dict(tag="THREAD 2", kind="text", lines=["A WARNING THAT", "NEVER REACHED", "HER CAPTAIN"], small="CONGRESS LATER FOUND (2000)", red=True),
               dict(tag="THREAD 3", kind="text", lines=["A SCHOOLBOY'S", "HISTORY PROJECT"])]
def cards(*ats): return [dict(c, at=a) for c, a in zip(BOARD_CARDS, ats)]

SHOTS = [
 ("Nearly twelve hundred men", mapshot("west_pacific",
     [{"t": 0, "lon": 135.8, "lat": 11.8, "alt": 2050, "look": [135.8, 13.4], "fov": 40}, {"t": 3.3, "lon": 135.8, "lat": 11.95, "alt": 2000, "look": [135.8, 13.4], "fov": 40}],
     [banner("THE PHILIPPINE SEA", "HER LAST VOYAGE · JULY 1945"), pin("GUAM"), pin("LEYTE GULF · THE PHILIPPINES"), pin("USS INDIANAPOLIS · LOST HERE")],
     [{"fixed": [36, 78], "at": 0}, {"lon": GUAM[0], "lat": GUAM[1], "at": 0.1}, {"lon": LEYTE_G[0], "lat": LEYTE_G[1], "at": "@sailed"}, {"lon": SINK[0], "lat": SINK[1], "at": 0.1}],
     dashed=[{"pts": [GUAM, SINK], "color": CYAN, "at": 0.4, "dur": 2.0}, {"pts": [SINK, LEYTE_G], "color": 0x7FA6BA, "at": 2.3, "dur": 0.8}],
     rings=[{"lon": SINK[0], "lat": SINK[1], "color": CYAN, "radius": 6, "at": 0.1}])),   # critic r1: frame 1 already shows LOST HERE
 ("of the USS Indianapolis", P(UNDERWAY39, "USS INDIANAPOLIS UNDERWAY, 1939 · U.S. NAVY (NHHC VIA COMMONS)", "in", [0.72, 0.5])),   # critic r1: sharp still, not the soft colour film
 ("Today, one of them", P(BRAY18 + "_c", "HAROLD BRAY, INDIANAPOLIS SURVIVOR, AT THE 2018 REUNION (AGE 91) · U.S. NAVY (DVIDS)", "in", [0.6, 0.45])),
 ("His name is Harold Bray", N(P(BRAY23 + "_c", "HAROLD BRAY (SEATED) WITH CHIEF SELECTEES, BENICIA, 2023 (AGE 96) · U.S. NAVY (DVIDS)", "in", [0.5, 0.42]),
     "HAROLD BRAY · THE LAST LIVING SURVIVOR", "99", "@ninety", "YEARS OLD", side="left")),   # verify: text over the sailors, not the woman beside him
 ("Days earlier", L("indy-plan", draw=1.0, title="PARTS OF THE FIRST ATOMIC BOMB USED IN WAR", kicker="ANIMATION · SCHEMATIC · VIEW FROM STARBOARD · POSITIONS APPROXIMATE",
     callouts=[dict(cargo="crate", text="A WOODEN CRATE · HANGAR DECK", at="@carried", up=260),
               dict(cargo="canister", text="A CANISTER · OFFICER'S CABIN", at="@atomic", up=270, dx=460, elbow=0, red=True)])),
 ("Then, just after midnight", mapshot("west_pacific",
     [{"t": 0, "lon": 135.6, "lat": 10.2, "alt": 420, "look": [134.8, 12.03], "fov": 38}, {"t": 3.3, "lon": 135.2, "lat": 10.9, "alt": 280, "look": [134.8, 12.05], "fov": 36}],
     [banner("PHILIPPINE SEA", "30 JULY 1945 · JUST AFTER MIDNIGHT"), pin("USS INDIANAPOLIS")],
     [{"fixed": [36, 78], "at": 0}, {"lon": SINK[0], "lat": SINK[1], "at": "@midnight"}],
     rings=[{"lon": SINK[0], "lat": SINK[1], "color": CYAN, "radius": 5, "at": "@midnight"}])),
 ("two Japanese torpedoes", L("indy-plan", draw=0.4, title="TWO TORPEDOES · 30 JULY 1945", kicker="ANIMATION · SCHEMATIC · JUST AFTER MIDNIGHT · HIT POSITIONS APPROXIMATE",
     hits=[dict(id="t1", at="@Japanese", hole=True, text="TORPEDO 1"), dict(id="t2", at="@torpedoes", hole=True, text="TORPEDO 2")])),   # critic r1: both hits land before the cut
 ("and she sank in about", N(F(TORP, 107.5, f"{ILL}U.S. NAVY FILM · A TARGET HULK BREAKS UP AFTER A TORPEDO TEST, 1945"), "SHE SANK IN ABOUT", "12", "@twelve", "MINUTES")),
 ("Close to nine hundred", L("indy-bars", max=1200, ticks=[0, 300, 600, 900, 1200], tick_fmt="{v}", title="CLOSE TO 900 INTO THE SEA", kicker="ANIMATION · MEN · NHHC FINAL ACCOUNTING (2018)",
     sheet_h=760, items=[dict(label="1,195 SAILED", **{"from": 0}, to=1195, at=0.1), dict(label="CLOSE TO 900 WENT INTO THE SEA", **{"from": 0}, to=900, soft=800, at="@nine")],
     assets={"bg.jpg": PH(GUAM_ARR)})),
 ("For days, nobody came", F("nara_79345", 221.0, f"{ILL}U.S. NAVY FILM, 1945 · AN EMPTY SEA UNDER HEAVY CLOUD")),   # same-picture check: flat-horizon PBM shot used 3x
 ("Three hundred and sixteen", N(F(GUAMV, 117.95, "INDIANAPOLIS SURVIVORS COME ASHORE AT GUAM, AUG 1945 · U.S. NAVY FILM (NARA)"), "CAME HOME", "316", "@Three", "SURVIVORS")),
 ("In 1975", N(F(REUNION15, 18.05, "SAILORS GIVE ROSES TO INDIANAPOLIS SURVIVORS, 2015 REUNION · U.S. NAVY (DVIDS)"), "A HOLLYWOOD FILM", "1975", "@1975", None, "THE FILM JAWS MADE THIS STORY FAMOUS", side="left")),   # critic r1: number off the survivor's face
 ("and got parts of it wrong|-0.25", K(F(NHHC_V, 0.4, "THE USS INDIANAPOLIS MEMORIAL, INDIANAPOLIS · NHHC VIDEO, 2026 (DVIDS)"),   # critic r1: no survivor's face under WRONG
     [{"text": "AND GOT PARTS OF IT", "at": 0.1, "size": 92}, {"text": "WRONG", "at": "@wrong", "size": 120, "color": "#D9572B"}], dim=0.5)),
 ("Her captain was court", P(MCVAY, "CAPT. CHARLES B. McVAY III WITH WAR CORRESPONDENTS, AUG 1945 · U.S. NAVY (NARA)", "in", [0.43, 0.22])),
 ("It took more than half", L("indy-tele", title="COURT-MARTIAL TO EXONERATED", ph="ANIMATION · PHOTO: USS INDIANAPOLIS AT ANCHOR, 1944 (U.S. NAVY / COMMONS)", even=True, alt=False,
     items=[dict(year=1945, label="COURT-MARTIALED", at=0.1), dict(year=2001, label=["EXONERATED", "IN HIS RECORD"], at="@exonerated", red=True)],
     span={"from": 0, "to": 1, "at": "@more", "text": "MORE THAN HALF A CENTURY"}, assets={"bg.jpg": PH(ANCHOR44)})),
 ("So how did nearly", K(F(ALLHANDS, 1.1, "THE USS INDIANAPOLIS NATIONAL MEMORIAL, INDIANAPOLIS · U.S. NAVY ALL HANDS, 2019 (DVIDS)"),
     [{"text": "HOW DID NEARLY 1,200 MEN", "at": 0.1, "size": 86}, {"text": "COME DOWN TO ONE?", "at": "@one", "size": 116, "color": "#D9572B"}], dim=0.55)),
 ("Most people know about", F(ASR45, 264.5, f"{ILL}U.S. NAVY FILM · MEN IN KAPOK LIFE JACKETS, RESCUE EXERCISE, FEB 1945")),
 ("Almost nobody knows", K(P(CHART, "U.S. NAVY CHART OF HER LAST VOYAGE: GUAM TOWARD LEYTE (U.S. NAVY / COMMONS)", "in", [0.5, 0.43]),
     [{"text": "NO ONE EVEN REPORTED", "at": "@no", "size": 92}, {"text": "HER MISSING", "at": "@missing", "size": 120, "color": "#D9572B"}], kicker="WHY?", dim=0.55)),
 ("The answer runs through", L("indy-board", head="THE ANSWER RUNS THROUGH", head_red="", kicker="THREE THREADS", cards=cards("@secret", "@warning"), assets={"bg.jpg": PH(UW39)})),
 ("and a schoolboy's", L("indy-board", head="THE ANSWER RUNS THROUGH", head_red="", kicker="THREE THREADS", cards=cards(-2, -1, "@schoolboy's"), wide_at="@project",
     assets={"bg.jpg": PH(UW39)})),
]
