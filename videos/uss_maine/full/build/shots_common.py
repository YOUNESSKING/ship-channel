"""Shared labels, map looks and helpers for the USS Maine shot lists (shots_c01..c08). Labels follow STYLE_LOCK_V6: what it is, when;
ILLUSTRATIVE when the picture is not this ship / this event. Map look = the r25 documentary look (DOCLOOK). Maps stay wide
(>= ~5 degrees across the frame) so the Blue Marble texture is >= 1080 px on its shown area (QUALITY_SYSTEM 5, picture quality).
Map points are estimates (no published coordinates for the 1898 mooring or the wreck: FACT_SHEET never-say)."""
from make_chapters import F, P, L, M, K, N, LT, DQ, T

LOC_P = "LIBRARY OF CONGRESS"
ILL = "ILLUSTRATIVE · "
MAPTAG = "MAP: NASA BLUE MARBLE / AWS TERRAIN TILES · POSITIONS APPROXIMATE"
FILM = {"film": {"grain": 0.0, "vignette": 0.6}}
DOC = dict(exag=4, sea=0.6, seaColor=0x2f5f7a, exposure=1.45, sky="linear-gradient(180deg,#2a3640 0%,#55656f 70%,#7d8a90 100%)",
           fog=[0x55656f, 0.00025], sun={"az": 120, "el": 35}, css_filter="saturate(.8) contrast(1.08)", **FILM)

HAVANA = [-82.355, 23.145]; KEYWEST = [-81.78, 24.555]; GUANTANAMO = [-75.15, 19.90]; SANJUAN = [-66.10, 18.47]
SCUTTLE = [-82.36, 23.21]; ARLINGTON = [-77.07, 38.876]; ANNAPOLIS = [-76.48, 38.98]; WASHINGTON = [-77.036, 38.897]; NEWYORK = [-73.98, 40.77]

def banner(title, sub): return {"text": f"{title}<small>{sub}</small>", "cls": "banner"}
def pin(text, red=False): return {"text": ("<i></i>" if red else "") + text, "cls": "" if red else "place"}

def mapshot(m, keys, pins, pinpos, dashed=None, rings=None, **extra):
    o = dict(DOC, map=m, keys=keys, pins=pinpos, **extra)
    if dashed: o["dashed"] = dashed
    if rings: o["rings"] = rings
    return M(MAPTAG, pins, **o)

PH = lambda stem: f"footage/src/photos/{stem}.jpg"

# ---- photo / film stems (footage/footage.json; "_c" = clean crop by footage/crop.py)
MONUMENT = "cm_Monumento_a_las_v_ctimas_del_Maine_La_Habana_c"   # Havana, Commons CC BY-SA 3.0 (Escla); top crop: the two columns with nothing on top
TELEGRAM = "nara_300266"; NEWS_SUN = "news_sn83030272_1898-02-17_p1"
ENTER = "nara_531001"; ENTER2 = "nara_405228537"; WRECK98 = "nara_512929"; WRECK98B = "nara_512947"; SUNRISE = "nara_405228070_c"
WRECK1910 = "nara_405228078_c"; LEVEL22 = "nara_405228094_c"; LEVEL15 = "nara_405228092_c"; CYL = "nara_405228082_c"; BOWWRECK = "nara_405228084_c"
INCOFFER = "nara_405223295_c"; RAISED11 = "nara_405227743_c"; AFLOAT = "nara_405227745_c"; LASTVIEW = "nara_405228086_c"; CROWD12 = "nara_405228090_c"
SIGSBEE = "loc_2018697187"; DIVERS1 = "loc_2001699983_c"; DIVERS2 = "loc_2001699987_c"; DIVERS3 = "loc_2001699985_c"; AIRPUMP = "loc_2001699988_c"
FWDDECK = "loc_2001699984_c"; WRECKST = "loc_91482396_c"; WRECKST2 = "loc_2005683187_c"; AFTFWD = "loc_2019634950_c"; WRECK1898N = "nara_496080593_c"
ARL1899 = "nara_329587585_c"; ARLMAST = "loc_va1847"; PRINT98 = "loc_98508281"; LITHO98 = "loc_2003673011_c"; SHIP95 = "nara_496080585_c"
PROFILE = "nara_6039420"; BUNKERPLAN = "nara_76605518"; MAGPLAN = "nara_86752212"; BROOKLYN = "loc_2016798838"; LAUNCH = "loc_2016807872"
# films (Library of Congress paper prints; ~12-13 s of LoC titles at the head of each file)
FW = "loc_98500970"; FBURIAL = "loc_98500963"; FMORRO = "loc_00694250"; FSIGS = "loc_98500972"; FOREGON = "loc_00694001"; FINDIANA = "loc_98500971"
FCORR = "loc_98500967"; FBUCC = "loc_98500969"; FDAIQ = "loc_98501058"; FCUBANS = "loc_98501054"; FFLAG = "loc_98501089"; FFLEET = "loc_98501107"
FTEXAS = "loc_98501110"; FBROOK = "loc_98501112"; FLEE = "loc_00694214"; FEVAC = "loc_00694322"; FRR = "loc_98501035"; FVIZ = "loc_98500519"
ED = "EDISON FILM"; AMB = "AMERICAN MUTOSCOPE & BIOGRAPH FILM"; LOCS = "(LIBRARY OF CONGRESS)"
FMCK = "loc_98500677"; FMARINES = "loc_00694279"; FCOLORS = "loc_98501217"; FRALEIGH = "loc_98501222"; FOLYMPIA = "loc_98501276"; FMULES = "loc_98501077"
