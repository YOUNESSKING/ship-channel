"""Shared labels, map looks and helpers for the USS Yorktown (CV-5) shot lists (shots_c01..c09). Labels follow STYLE_LOCK_V6: what it
is, when, source; ILLUSTRATIVE when the picture is not this ship / this event. Map look = the r25 documentary look (DOC), pre-rendered.
Honesty + respect (footage/FOOTAGE_LIST.md, research/FACT_SHEET.md never-say): NO wreck imagery of any kind (owner rule: the present day
is told with animation + official documents); Ford's carrier film is Hornet / Midway island, never called Yorktown; the burning carrier on
the horizon (nara_81737) is labelled "a U.S. carrier" only; Hammann's loss is told soberly (no explosion sound, no red on the dead)."""
from make_chapters import F, P, L, M, K, N, LT, DQ, T

ILL = "ILLUSTRATIVE · "
MAPTAG = "MAP: NASA BLUE MARBLE / AWS TERRAIN TILES · POSITIONS APPROXIMATE"
FILM = {"film": {"grain": 0.0, "vignette": 0.6}}
DOC = dict(exag=4, sea=0.6, seaColor=0x2f5f7a, exposure=1.45, sky="linear-gradient(180deg,#2a3640 0%,#55656f 70%,#7d8a90 100%)",
           fog=[0x55656f, 0.00025], sun={"az": 120, "el": 35}, css_filter="saturate(.8) contrast(1.08)", **FILM)

# places (lon, lat). Maps baked: central_pacific [-180..-154 E, 17.5..33 N], coral_sea [143..166 E, -20..-6], hawaii [-161.5..-154, 18..23]
MIDWAY = [-177.37, 28.21]; PEARL = [-157.95, 21.35]; WRECK = [-176.6, 30.6]   # wreck area only (approximate, never a coordinate on screen)
POINT_LUCK = [-173.0, 32.0]; CORAL = [155.5, -15.0]; FRENCH_FRIGATE = [-166.2, 23.8]; KURE = [-178.3, 28.4]
RED = 0xD9572B; CYAN = 0x9FDCF0; STEEL = 0x7FA6BA

def banner(title, sub): return {"text": f"{title}<small>{sub}</small>", "cls": "banner"}
def pin(text, red=False): return {"text": ("<i></i>" if red else "") + text, "cls": "" if red else "place"}

def mapshot(m, keys, pins, pinpos, dashed=None, rings=None, **extra):
    """pre-rendered documentary map flight. keys: camera keyframes [{t, lon, lat, alt(km), look:[lon,lat], fov}];
    pins: banner(...) first, then pin(...) labels; pinpos: one position per pin ({"fixed":[x%,y%]} for the banner, {lon,lat,at}).
    dashed: [{"pts": [[lon,lat],...], "color": 0xD9572B, "at": s, "dur": s}] ; rings: [{"lon","lat","color","radius","at"}]"""
    o = dict(DOC, map=m, keys=keys, pins=pinpos, **extra)
    if dashed: o["dashed"] = dashed
    if rings: o["rings"] = rings
    return M(MAPTAG, pins, **o)

PH = lambda stem: f"footage/src/photos/{stem}.jpg"
SCH = "ANIMATION · SCHEMATIC · POSITIONS APPROXIMATE"
NAVY = "U.S. NAVY"
DOCS = "../../footage/docs/"          # official document pages (public domain): Public Law 108-375 (2004), Proclamation 9478 (2016)

# ---- photos (all public domain, U.S. Navy / NARA / NHHC via Wikimedia Commons; one picture = one stem, other scans never used)
TRIALS30 = "nara_496079769_c"; BOW37 = "nara_496079779_c"; TRIALS_FAR = "nara_496079775_c"; STREAM37 = "nara_496079765_c"
JUL37 = "cm_USS_Yorktown_CV_5_Jul1937"; CHRISTEN = "cm_80_CF_80301_1_USS_Yorktown_CV_5"; LAUNCH = "cm_USS_Yorktown_CV_5_just_after_launching_4_April_1"
TBDS40 = "cm_TBDs_on_Yorktown_June_1940"; NORTHIS = "cm_USS_Yorktown_CV_5_loading_planes_at_Naval_Air_St"
NEOSHO = "cm_USS_Neosho_refuel_USS_Yorktown"; CORAL1 = "cm_Yorktown_Coral_Sea_Bomb_damage_c"; CORAL2 = "cm_Yorktown_Coral_Sea_Bomb_damage2_c"
LEX = "cm_80_G_16651"; PEARL27 = "cm_USS_Yorktown_CV_5_entering_Pearl_Harbor_May_1942"; DOCK = "cm_80_G_13065"
TBD = "cm_80_G_21668"; ISLANDSMOKE = "cm_80_G_23978"; AFIRE = "cm_80_G_32221"; KATES2 = "cm_80_G_32242"; KATES1 = "cm_B5Ns_attacking_USS_Yorktown_CV_5_at_Midway_1942"
ROY = "cm_Battle_of_Midway_June_1942_23902373581"; DCPARTY = "cm_Flight_deck_of_USS_Yorktown_CV_5_after_damage_at"
VALS = "cm_Japanese_dive_bombers_attack_USS_Yorktown_CV_5_a"; KATES3 = "cm_Japanese_torpedo_bombers_fly_past_USS_Yorktown_C"
SMOKE1 = "cm_USS_Yorktown_CV_5_burning_after_first_Japanese_a"; SMOKE2 = "cm_USS_Yorktown_CV_5_burning_after_the_first_attack"
TORPHIT = "cm_USS_Yorktown_CV_5_is_hit_by_a_torpedo_on_4_June_b"
ABANDON1 = "cm_Sinking_of_the_USS_Yorktown_CV_5_01"; LISTING2 = "cm_Sinking_of_the_USS_Yorktown_CV_5_02"
ABANDON2 = "cm_USS_Yorktown_CV_5_being_abandonded_4_June_1942"; ABANDONED = "cm_USS_Yorktown_CV_5_listing_and_abandoned_on_4_Jun"
HORIZON = "cm_USS_Yorktown_CV_5_burning_and_listing_on_4_June"; CAPSIZED = "cm_USS_Yorktown_CV_5_sinking_7_June_1942_c"
FULTON = "nara_404794435"; HAMMANN_SINKING = "cm_USS_Hammann_sinking_1942_06_06_seen_from_USS_Yor"; HAMMANN_SUNK = "cm_USS_Hammann_sunk_1942_06_06_seen_from_USS_Yorkto"
HAMMANN39 = "nara_496084531_c"; HAMMANN39B = "cm_USS_Hammann_DD_412_completed_1939"; HAMMANN_FIT = "nara_496084533"; HAMMANN_SURV = "cm_80_G_312064"
BUCKMASTER = "cm_80_G_33174"; FLETCHER = "nara_213259666_c"; I68 = "cm_I_68_2"; HIRYU_B17 = "cm_Japanese_aircraft_carrier_Hiryu_maneuvers_to_avo"
HIRYU_BURN = "cm_NH_73064"; HIRYU_ADRIFT = "cm_NH_73065"; MIKUMA = "cm_Battle_of_Midway_June_1942_23876676272"; TF16 = "cm_Task_Force_16_underway_May_1942"
ATLANTA = "nara_280957396"; PMNM16 = "cm_Map_PMNM_2016"; ATOLL = "cm_Midway_Atoll_aerial_photo_2008"; PMNM_OLD = "cm_PMNM_OverviewMap"
TRACK = "nara_152914619"; PLANS = "nara_158704916"

# ---- film (U.S. Navy, public domain; NARA / archive.org). Windows from footage/footage.json
F81737 = "nara_81737"; FORD1 = "nara_77484"; YARD = "ia_NPC_11587"; YARD2 = "nara_79080"; SALV = "nara_80313"; MN84 = "ia_NPC_11588"
ENT = "ia_NPC_11589"; COL14 = "nara_81714"; COL15 = "nara_81715"; OPS = "nara_79158"; RAW79 = "nara_79079"; RAW56 = "nara_79156"
TRAIN50 = "ia_gov_archives_arc_13196"; DCT = "nara_78767"; AWARDS = "ia_NPC_16148"
FR = lambda what: f"{ILL}U.S. NAVY FILM, 1942 · {what} (NARA)"
DOCSV = "footage/docs/"                # the same pages, as Lemo assets (paths relative to the video folder)
BOWVIEW = "nara_496079773_c"; HAMMANN_AT = "nara_496084529_c"; HAMMANN_FIT_C = "nara_496084533_c"; JAVAMAP = "derived_java_map"
