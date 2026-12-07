"""Shared labels, map looks and helpers for the USS Cole shot lists (shots_c01..c09). Labels follow STYLE_LOCK_V6: what it is, when,
source; ILLUSTRATIVE when the picture is not this ship / this event. Map look = the r25 documentary look (DOCLOOK), pre-rendered.
Honesty (footage/FOOTAGE_LIST.md): no photo or film of the explosion exists; the 2000 Navy video is 512x288 (labelled, used for the
real event only); Battle Stations 21 re-enactments are never used; the attackers are never shown; the dead only as official portraits."""
from make_chapters import F, P, L, M, K, N, LT, DQ, T

ILL = "ILLUSTRATIVE · "
MAPTAG = "MAP: NASA BLUE MARBLE / AWS TERRAIN TILES · POSITIONS APPROXIMATE"
FILM = {"film": {"grain": 0.0, "vignette": 0.6}}
DOC = dict(exag=4, sea=0.6, seaColor=0x2f5f7a, exposure=1.45, sky="linear-gradient(180deg,#2a3640 0%,#55656f 70%,#7d8a90 100%)",
           fog=[0x55656f, 0.00025], sun={"az": 120, "el": 35}, css_filter="saturate(.8) contrast(1.08)", **FILM)

ADEN = [44.98, 12.79]; GTMO = [-75.15, 19.92]; NORFOLK = [-76.33, 36.95]; PASCAGOULA = [-88.56, 30.35]; SUEZ = [32.55, 29.95]
DOVER = [-75.47, 39.13]; DUBAI = [55.27, 25.2]

def banner(title, sub): return {"text": f"{title}<small>{sub}</small>", "cls": "banner"}
def pin(text, red=False): return {"text": ("<i></i>" if red else "") + text, "cls": "" if red else "place"}

def mapshot(m, keys, pins, pinpos, dashed=None, rings=None, **extra):
    o = dict(DOC, map=m, keys=keys, pins=pinpos, **extra)
    if dashed: o["dashed"] = dashed
    if rings: o["rings"] = rings
    return M(MAPTAG, pins, **o)

PH = lambda stem: f"footage/src/photos/{stem}.jpg"
NAVY = "U.S. NAVY"; DOD = "DOD"; DV = "(DVIDS)"; NA = "(NARA)"; CM = "(WIKIMEDIA COMMONS)"

# ---- photos (footage/footage.json)
HOLE = "cm_Defense_gov_News_Photo_001012_N_0000N_002"; HOLE2 = "cm_Defense_gov_News_Photo_001012_N_0000N_001"
ADEN_AIR = "cm_Defense_gov_News_Photo_001015_N_0000X_003"; ADEN_X1 = "cm_Defense_gov_News_Photo_001015_N_0000X_001"
ADEN_ISS = "cm_ISS047_E_111687_View_of_Earth"; ADEN_LIGHT = "cm_Green_Lighthouse"; ADEN_TANKS = "cm_Aden_Steamer_Point_Aug_2013_9727320943"
LIPPOLD = "nara_6611612"; PARLIER = "nara_6611610"
TOW = "cm_USS_Cole_DDG_67_Departs"; TOW1 = "nara_6612201"; TOW2 = "nara_6612203"
BM_AIR = "nara_6610002"; BM_LIFT = "cm_Defense_gov_News_Photo_001030_M_0557M_012"; BM_LIFT2 = "cm_Defense_gov_News_Photo_001030_M_0557M_004"; BM_CREW = "nara_6610001"
BM_PASC = "cm_USS_Cole_DDG_67_MV_Blue_Marlin"; INGALLS = "cm_Defense_gov_News_Photo_001224_N_3580W_540"; REFLOAT = "cm_010914_N_0000X_002_USS_Cole_Refloat"
LEAVE02 = "cm_US_Navy_020419_N_0000B_001_USS_Cole_leaves_Pasca"; UNDER02 = "cm_US_Navy_020419_N_1110A_511_USS_Cole_gets_underwa"
HOME02 = "cm_US_Navy_020425_N_1110A_506_USS_Cole_returns_to_h"; FAMILY02 = "cm_US_Navy_020425_N_3692H_007_Family_members_greet"
COLE96 = "nara_6495417"; COLE_PORT = "nara_6510391"; COLE_HOME = "nara_6517391"; COLE_PG = "nara_6610460"; COLE_PG2 = "nara_6610461"
COLE_SEA = "nara_6610792"; COLE_TURN = "nara_6610793"; COLE_AIR = "nara_6640521"; COLE_BOW = "nara_6670922"
DOVER_C17 = "nara_6514883"; DOVER_SALUTE = "nara_6514889"; DOVER_GUARD = "nara_6514884"; RAMSTEIN = "nara_6514779"
WOUNDED_HOME = "nara_6611690"; WOUNDED_ARR = "nara_6612018"
MEM00 = "nara_6612074"; MEM00_CROWD = "nara_6612057"; MEM00_COMFORT = "nara_6612104"; MEM00_TAPS = "nara_6612115"; MEM00_FAM = "nara_6612078"
COMMISSION = "cm_Crouch_and_Gehman"; COHEN = "cm_William_Cohen_announces_release_of_unclassified"
DARRELL = "cm_Cole_DS_USMC"
MEMORIAL = "cm_USS_Cole_Memorial_at_Naval_Station_Norfolk_DVIDS"; MEMORIAL18 = "dvids_img_4814887"; MEMORIAL15 = "dvids_img_2231535"
WREATH11 = "cm_US_Navy_111012_N_NW885_024_A_wreath_is_placed_at"; MOSAIC = "dvids_img_3118310"; SURVIVORS21 = "dvids_img_6883774"
COURT_TERM = "cm_Former_air_terminal_repurposed_as_the_site_of_th"; CAMPJ = "dvids_img_64536"; CAMPJ2 = "dvids_img_64538"
KAMMEN12 = "cm_Accused_USS_Cole_mastermind_al_Nashiri_press_con"; KAMMEN14 = "cm_Defense_for_USS_Cole_bombing_no_death_penalty_14"; MARTINS = "cm_US_Navy_111109_N_RF645_192_Brig_Gen_Mark_S_Marti"
RED24 = "dvids_img_8761229"; RED24B = "dvids_img_8784734"; HOME24 = "dvids_img_8814397"; HOME24B = "dvids_img_8815038"; HOME24C = "dvids_img_8815040"
SSCI_COVER = "ssci_cover"; MED22 = "dvids_img_7389226"; GULF17 = "dvids_img_3268373"
FRANCIS = "grab_769201_lakeina_m_francis"; TRIPLETT = "grab_769201_andrew_triplett"
SEVENTEEN = ["kenneth_e_clodfelter", "richard_d_costelow", "lakeina_m_francis", "timothy_lee_gauna", "cherone_louis_gunn", "james_r_mcdaniels", "marc_ian_nieto",
             "ronald_scott_owens", "lakiba_nicole_palmer", "joshua_l_parlett", "patrick_howard_roy", "kevin_shawn_rux", "ronchester_m_santiago", "timothy_l_saunders",
             "gary_swenchonis_jr", "andrew_triplett", "craig_b_wibberley"]

# ---- films (DVIDS, public domain)
DAMAGE = "dvids_vid_365987"; BMV = "dvids_vid_365984"; FITZ = "dvids_vid_568223"; MCCAIN = "dvids_vid_556716"; DARRELLV = "dvids_vid_512226"
HEROES = "dvids_vid_578152"; ART = "dvids_vid_578155"; PINCKNEY = "dvids_vid_725546"; KIDD = "dvids_vid_729296"; CEREMONY14 = "dvids_vid_365981"
ARLINGTONV = "dvids_vid_428101"; TOUR = "dvids_vid_768849"; WREATH20 = "dvids_vid_768853"; ANNIV20 = "dvids_vid_769201"; HOME22 = "dvids_vid_856784"
MEMVID24 = "dvids_vid_939943"; PHOTOEX25 = "dvids_vid_971211"; COURTV = "dvids_vid_152596"; ELC11 = "dvids_vid_283025"; ELC14 = "dvids_vid_384521"
GTMO_IN = "dvids_vid_969811"; GTMO_OUT = "dvids_vid_970910"
V2000 = "U.S. NAVY VIDEO, OCT 2000 · LOW-RESOLUTION ORIGINAL (DVIDS)"
