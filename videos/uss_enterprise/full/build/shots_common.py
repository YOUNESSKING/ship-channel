"""Shared labels, map looks and helpers for the Enterprise shot lists (shots_c01..c08). Labels follow STYLE_LOCK_V6: what it is,
when; ILLUSTRATIVE when the picture is not this ship / this event. Map look = the r25 documentary look (DOCLOOK)."""
from make_chapters import F, P, L, M, K, N, LT, DQ, T

NAVY_V = "U.S. NAVY VIDEO"
NAVY_F = "U.S. NAVY FILM"
ILL = "ILLUSTRATIVE · "
MAPTAG = "MAP: NASA BLUE MARBLE / AWS TERRAIN TILES"
FILM = {"film": {"grain": 0.0, "vignette": 0.6}}
DOC = dict(exag=4, sea=0.6, seaColor=0x2f5f7a, exposure=1.45, sky="linear-gradient(180deg,#2a3640 0%,#55656f 70%,#7d8a90 100%)",
           fog=[0x55656f, 0.00025], sun={"az": 120, "el": 35}, css_filter="saturate(.8) contrast(1.08)", **FILM)

MOBILE = [-88.04, 30.69]; NN = [-76.43, 36.98]; ANDREWS = [-102.55, 32.32]
TOW = [[-76.43, 36.98], [-76.0, 36.95], [-75.4, 36.2], [-75.2, 35.1], [-76.6, 33.8], [-79.2, 31.0], [-79.9, 27.0], [-79.9, 25.3], [-81.0, 24.2],
       [-82.6, 24.3], [-84.8, 26.3], [-86.6, 28.8], [-88.05, 30.15], [-88.04, 30.69]]
TEXAS = [[-88.04, 30.69], [-90.5, 30.5], [-94.0, 30.2], [-97.5, 30.6], [-100.5, 31.6], [-102.55, 32.32]]

def banner(title, sub): return {"text": f"{title}<small>{sub}</small>", "cls": "banner"}
def pin(text, red=False): return {"text": ("<i></i>" if red else "") + text, "cls": "" if red else "place"}

def mapshot(m, keys, pins, pinpos, dashed=None, rings=None, **extra):
    o = dict(DOC, map=m, keys=keys, pins=pinpos, **extra)
    if dashed: o["dashed"] = dashed
    if rings: o["rings"] = rings
    return M(MAPTAG, pins, **o)
