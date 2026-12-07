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
