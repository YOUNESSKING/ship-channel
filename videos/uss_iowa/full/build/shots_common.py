"""Shared labels, map looks and helpers for the Iowa shot lists (shots_c01..c08). Labels follow STYLE_LOCK_V6: what it is, when;
ILLUSTRATIVE when the picture is not this ship / this event. Map look = the r25 documentary look (DOCLOOK). Maps stay wide
(>= ~5 degrees across the frame) so the Blue Marble texture is >= 1080 px on its shown area (QUALITY_SYSTEM 5, picture quality)."""
from make_chapters import F, P, L, M, K, N, LT, DQ, T

NAVY_F = "U.S. NAVY FILM"
NAVY_V = "U.S. NAVY VIDEO"
NAVY_P = "U.S. NAVY PHOTO"
ILL = "ILLUSTRATIVE · "
MAPTAG = "MAP: NASA BLUE MARBLE / AWS TERRAIN TILES"
FILM = {"film": {"grain": 0.0, "vignette": 0.6}}
DOC = dict(exag=4, sea=0.6, seaColor=0x2f5f7a, exposure=1.45, sky="linear-gradient(180deg,#2a3640 0%,#55656f 70%,#7d8a90 100%)",
           fog=[0x55656f, 0.00025], sun={"az": 120, "el": 35}, css_filter="saturate(.8) contrast(1.08)", **FILM)

SANPEDRO = [-118.277, 33.738]; GOLDEN = [-122.478, 37.819]; SUISUN = [-122.06, 38.07]; NORFOLK = [-76.30, 36.95]; DOVER = [-75.466, 39.13]
DAHLGREN = [-77.03, 38.33]; BLAST = [-62.84, 21.54]; PR = [-66.45, 18.22]
TOW12 = [[-122.36, 37.92], [-122.478, 37.819], [-122.75, 37.70], [-122.3, 36.8], [-121.4, 35.6], [-120.5, 34.4], [-119.2, 33.9], [-118.277, 33.738]]

def banner(title, sub): return {"text": f"{title}<small>{sub}</small>", "cls": "banner"}
def pin(text, red=False): return {"text": ("<i></i>" if red else "") + text, "cls": "" if red else "place"}

def mapshot(m, keys, pins, pinpos, dashed=None, rings=None, **extra):
    o = dict(DOC, map=m, keys=keys, pins=pinpos, **extra)
    if dashed: o["dashed"] = dashed
    if rings: o["rings"] = rings
    return M(MAPTAG, pins, **o)

# photo shorthands (footage.json stems)
MUSEUM23 = "cm_USS_Iowa_forward_turrets_Mar_2023"; SEALBEACH = "cm_Flickr_Official_U_S_Navy_Imagery_The_former_USS"
SMOKE = "nara_6451361"; KELSO = "cm_DN_SC_92_03081_25206343183"; NORF89 = "nara_6444430"; SENATE = "doc_senate_hearing1990_p1"
BAGS86 = "nara_6464464"; HALFMAST = "cm_IowaHalfMast"; BLACKENED = "cm_IowaBlackenedTurret"
PH = lambda stem: f"footage/src/photos/{stem}.jpg"
