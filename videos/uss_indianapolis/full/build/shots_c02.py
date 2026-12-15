"""c02 The Secret Cargo (1:03-2:50): the kamikaze (m05), Mare Island, Hunters Point, the crate and the canister (m06), Little Boy's
uranium (m07), the Trinity morning, the record run to Pearl Harbor and Tinian (m08). No photo of the crate or canister exists: the plan
shows where they were; Little Boy pictures are the bomb type / Tinian 1945, labelled as such."""
from shots_common import *

TCROP = "1120:630:80:0"
SWIM = "dvids_vid_895105"; SAIPAN44 = "ia_NPC__5211"; OKI_AIR = "ia_NPC_11755"; IWO45 = "ia_NPC_8708"; GUAM44 = "ia_NPC_4796a"
MARIANAS44 = "nara_77256"
LAST45 = "nara_148727930"; LAST45B = "nara_505631723"; PIER45 = "nara_148727932"; BRIDGE45 = "nara_148727936"
ALBERTA = "cm_Project_Alberta"; LB_TYPE = "cm_Little_Boy_bomb"; NFIELD = "nara_204976297"; NFIELD45 = "cm_Agnew_TinianNorthField"
SF = [-122.42, 37.8]; PEARL = [-157.95, 21.35]; TRINITY = [-106.48, 33.68]; GG = [-122.48, 37.81]
PLAN = dict(kicker="ANIMATION · SCHEMATIC · VIEW FROM STARBOARD · POSITIONS APPROXIMATE")
CRATE = dict(cargo="crate", text="A LARGE WOODEN CRATE", sub="LASHED DOWN ON THE HANGAR DECK", up=330)
CAN = dict(cargo="canister", text="A SMALLER, HEAVY CANISTER", sub="BOLTED TO THE FLOOR OF AN OFFICER'S CABIN", up=270, dx=460, elbow=0, red=True)
ROUTE = dict(view0={"lon": 178, "lat": 26, "ppd": 14.5}, kicker="ANIMATION · ROUTE APPROXIMATE · MAP: NATURAL EARTH")
PIN_SF = dict(lon=SF[0], lat=SF[1], text="SAN FRANCISCO", sub="SAILED 16 JULY, 08:00", align="right", dx=-40, dy=-70)
PIN_PH = dict(lon=PEARL[0], lat=PEARL[1], text="PEARL HARBOR", sub="74.5 HOURS · A RECORD", dy=60, red=True)

SHOTS = [
 ("To understand those days", mapshot("west_pacific",   # critic r1: no modern swim call; a slow push toward where she went down
     [{"t": 0, "lon": 135.6, "lat": 9.6, "alt": 760, "look": [134.8, 12.03], "fov": 40}, {"t": 3.1, "lon": 135.3, "lat": 10.4, "alt": 520, "look": [134.8, 12.03], "fov": 38}],
     [banner("THE PHILIPPINE SEA", "30 JULY 1945"), pin("WHERE SHE WENT DOWN", True)],
     [{"fixed": [36, 78], "at": 0}, {"lon": SINK[0], "lat": SINK[1], "at": 0.2}],
     rings=[{"lon": SINK[0], "lat": SINK[1], "color": RED, "radius": 5, "at": 0.2}])),
 ("start with a crate", L("indy-plan", draw=1.0, zoom=1.25, zoom_at=0.2, fx=300, title="START WITH A CRATE",   # critic r1: the crate itself, no SPRING 1945 kicker
     callouts=[dict(CRATE, at="@crate", up=210)], **PLAN)),
 ("off Okinawa", F(OKI_AIR, 142.0, f"{ILL}U.S. NAVY FILM · A TASK GROUP UNDER ATTACK OFF OKINAWA, 16 APR 1945")),   # same-picture check: the flak moment stays for c07 only
 ("Its bomb went straight", L("indy-cut", zoom=1, ghost=0.7, title="OFF OKINAWA, 31 MARCH 1945", kicker="ANIMATION · SCHEMATIC · POSITION APPROXIMATE",
     through=dict(x=80, at="@bomb", text="ITS BOMB WENT STRAIGHT THROUGH HER", sub="A SUICIDE PLANE · PORT QUARTER, AFT (THE HIDDEN SIDE)", dx=40, dy=380),
     labels=[{"id": "magaft", "at": "@nine", "text": "9 KILLED"}])),
 ("She limped home", mapshot("california",
     [{"t": 0, "lon": -122.7, "lat": 37.0, "alt": 340, "look": [-122.27, 38.09], "fov": 38}, {"t": 4.0, "lon": -122.45, "lat": 37.45, "alt": 200, "look": [-122.27, 38.09], "fov": 36}],
     [banner("MARE ISLAND NAVY YARD, CALIFORNIA", "1945 · REPAIRS"), pin("MARE ISLAND", True), pin("SAN FRANCISCO BAY")],
     [{"fixed": [36, 78], "at": 0}, {"lon": MARE[0], "lat": MARE[1], "at": "@Mare"}, {"lon": -122.35, "lat": 37.7, "at": 0.4}],
     rings=[{"lon": MARE[0], "lat": MARE[1], "color": RED, "radius": 5, "at": "@Mare"}])),
 ("That is where a young sailor", LT(P(PIER45, "USS INDIANAPOLIS AT THE PIER, MARE ISLAND, 12 JULY 1945 (U.S. NAVY / NARA)", "in", [0.55, 0.6]),
     "HE JOINED HER HERE", "SEAMAN 2ND CLASS HAROLD BRAY · HIS FIRST SHIP", at="@Harold")),
 ("In July, the repairs", P(LAST45, "USS INDIANAPOLIS OFF MARE ISLAND, 10 JULY 1945, REPAIRS DONE · U.S. NAVY (NARA)", "in", [0.55, 0.5])),
 ("At Hunters Point", mapshot("california",
     [{"t": 0, "lon": -122.55, "lat": 37.3, "alt": 260, "look": [-122.37, 37.73], "fov": 38}, {"t": 3.0, "lon": -122.45, "lat": 37.48, "alt": 170, "look": [-122.37, 37.73], "fov": 36}],
     [banner("HUNTERS POINT, SAN FRANCISCO", "JULY 1945"), pin("HUNTERS POINT", True)],
     [{"fixed": [36, 78], "at": 0}, {"lon": HUNTERS[0], "lat": HUNTERS[1], "at": 0.3}],
     rings=[{"lon": HUNTERS[0], "lat": HUNTERS[1], "color": RED, "radius": 5, "at": 0.3}])),
 ("sailors watched a large", L("indy-plan", draw=0.8, zoom=1.25, zoom_at=0.2, fx=300, title="HUNTERS POINT, SAN FRANCISCO, JULY 1945", callouts=[dict(CRATE, at="@crate", up=210)], **PLAN)),
 ("A smaller, heavy canister", L("indy-plan", draw=0.2, zoom=1.6, zoom_at=0.1, fx=385, title="THE CANISTER", callouts=[dict(CAN, at="@canister", up=200)], **PLAN)),
 ("Two men rode with it", F(IWO45, 161.0, f"{ILL}OFFICERS ON INDIANAPOLIS' DECK, FEB 1945, NOT THE COURIERS · NAVY FILM (NARA)")),
 ("They were not artillery", LT(P(ALBERTA, "PROJECT ALBERTA, THE MANHATTAN PROJECT TEAM ON TINIAN, 1945 (U.S. GOVERNMENT / COMMONS)", "in", [0.5, 0.55]),
     "THEY WORKED FOR", "THE MANHATTAN PROJECT", at="@Manhattan")),
 ("Inside the canister", N(P(LB_TYPE, "A LITTLE BOY-TYPE BOMB, THE TYPE DROPPED ON HIROSHIMA (U.S. GOVERNMENT / COMMONS)", "in", [0.62, 0.45]),
     "INSIDE THE CANISTER", "U-235", "@uranium", None, "URANIUM FOR THE BOMB CALLED LITTLE BOY")),
 ("By the estimate", L("indy-bars", max=100, ticks=[0, 25, 50, 75, 100], tick_fmt="{v} %", title="ABOUT HALF", sheet_h=640,
     kicker="ANIMATION · BY THE ESTIMATE OF THE NAVY'S OWN HISTORIANS (NHHC) · JULY 1945",
     items=[dict(label="ALL THE BOMB-GRADE URANIUM AMERICA HAD", **{"from": 0}, to=100, at=0.3), dict(label="IN THE CANISTER: ABOUT HALF", **{"from": 0}, to=50, at="@half", hero=True)],
     assets={"bg.jpg": PH("nara_519394")})),
 ("America had", F(IWO45, 217.6, "SAILORS ON INDIANAPOLIS' DECK, IWO JIMA, 1945 · U.S. NAVY FILM (NARA / ARCHIVE.ORG)")),
 ("Her captain, Charles McVay", LT(P(BRIDGE45, "INDIANAPOLIS' BRIDGE AND FUNNELS, MARE ISLAND, 12 JULY 1945 (U.S. NAVY / NARA)", "in", [0.5, 0.3]),
     "HER BRIDGE · HER CAPTAIN WAS", "CAPT. CHARLES B. McVAY III", at="@Charles")),   # critic r1: the photo shows his bridge, not him
 ("every day he saved", F(GUAM44, 6.0, f"{ILL}U.S. NAVY FILM · A HEAVY CRUISER'S 8-INCH TURRETS AND BRIDGE, JULY 1944", crop="1008:567:136:0")),
 ("She sailed at eight", mapshot("california",
     [{"t": 0, "lon": -122.6, "lat": 37.35, "alt": 230, "look": [-122.4, 37.75], "fov": 38}, {"t": 3.8, "lon": -123.1, "lat": 37.05, "alt": 420, "look": [-123.6, 37.65], "fov": 38}],
     [banner("SAN FRANCISCO", "16 JULY 1945 · 08:00"), pin("HUNTERS POINT"), pin("GOLDEN GATE")],
     [{"fixed": [36, 78], "at": 0}, {"lon": HUNTERS[0], "lat": HUNTERS[1], "at": 0.2}, {"lon": GG[0], "lat": GG[1], "at": "@morning"}],
     dashed=[{"pts": [HUNTERS, [-122.4, 37.8], GG, [-123.3, 37.7], [-124.6, 37.4]], "color": RED, "at": "@eight", "dur": 2.4}])),
 ("About three and a half", L("indy-route", title="16 JULY 1945 · THE SAME MORNING", kicker="ANIMATION · POSITIONS APPROXIMATE · MAP: NATURAL EARTH",
     view0={"lon": -114, "lat": 35, "ppd": 70},
     pins=[dict(lon=SF[0], lat=SF[1], text="SAN FRANCISCO", sub="SAILED 08:00", at=0.1, dy=-60),
           dict(lon=TRINITY[0], lat=TRINITY[1], text="NEW MEXICO DESERT", at="@New", align="right", red=True, dy=60)],
     notes=[dict(text="≈3½ HOURS EARLIER", x=1460, y=250, at="@three", align="center", red=True), dict(text="THE FIRST ATOMIC TEST", sub="TRINITY · 16 JULY 1945", x=1460, y=330, at="@desert", align="center")])),
 ("the first atomic bomb", K(P("cm_NH_124466", "USS INDIANAPOLIS UNDERWAY, 1943-44 (U.S. NAVY / NHHC VIA COMMONS)", "in", [0.55, 0.45]),
     [{"text": "THE FIRST ATOMIC BOMB WAS TESTED", "at": 0.1, "size": 80}, {"text": "NOBODY ABOARD KNEW", "at": "@Nobody", "size": 112, "color": "#D9572B"}], dim=0.55)),
 ("She ran to Pearl Harbor", L("indy-route", title="THE RUN TO TINIAN, JULY 1945", route=[SF, PEARL], draw=[0.1, 1.6],
     pins=[dict(PIN_SF, at=0.1), dict(PIN_PH, at="@seventy")], **ROUTE)),
 ("She stopped there only", L("indy-route", title="THE RUN TO TINIAN, JULY 1945",
     tracks=[{"pts": [SF, PEARL], "at": -1, "dur": 0.1, "marker": False}, {"pts": [PEARL, TINIAN], "at": 0.3, "dur": 3.6}],
     pins=[dict(PIN_SF, at=-1), dict(PIN_PH, at=-1), dict(lon=TINIAN[0], lat=TINIAN[1], text="TINIAN", sub="IN THE MARIANAS", at="@Tinian", dy=60)], **ROUTE)),
 ("She arrived on the twenty", mapshot("west_pacific",
     [{"t": 0, "lon": 146.1, "lat": 13.6, "alt": 420, "look": [145.63, 15.0], "fov": 38}, {"t": 2.9, "lon": 145.85, "lat": 14.2, "alt": 260, "look": [145.63, 15.0], "fov": 36}],
     [banner("TINIAN, MARIANA ISLANDS", "26 JULY 1945"), pin("TINIAN", True), pin("SAIPAN")],
     [{"fixed": [36, 78], "at": 0}, {"lon": TINIAN[0], "lat": TINIAN[1], "at": "@twenty"}, {"lon": SAIPAN[0], "lat": SAIPAN[1], "at": 0.4}],
     rings=[{"lon": TINIAN[0], "lat": TINIAN[1], "color": RED, "radius": 5, "at": "@twenty"}])),
 ("The cargo was off", N(F(MARIANAS44, 360.9, f"{ILL}U.S. NAVY FILM · TINIAN'S FLAT COAST SEEN FROM THE SEA, JULY 1944"), "THE CARGO WAS OFF THE SHIP IN", "≈20", "@twenty", "MINUTES")),
 ("on its way to an airfield", P(NFIELD + "_c", "NORTH FIELD, TINIAN, THE B-29 BASE, 1945 (USAAF / NARA)", "in", [0.5, 0.58])),
 ("Remember that crate", K(P(NFIELD45, "NORTH FIELD, TINIAN, SUMMER 1945 (U.S. GOVERNMENT / COMMONS)", "in", [0.55, 0.6]),
     [{"text": "REMEMBER THAT CRATE", "at": 0.1, "size": 96}, {"text": "ITS STORY WAS NOT FINISHED", "at": "@story", "size": 92, "color": "#D9572B"}], dim=0.55)),
]
