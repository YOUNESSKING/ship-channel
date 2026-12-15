"""Shared labels, map looks and helpers for the USS Indianapolis shot lists (shots_c01..c09). Labels follow STYLE_LOCK_V6: what it
is, when, source; ILLUSTRATIVE when the picture is not this ship / this event. Map look = the r25 documentary look (DOCLOOK), pre-rendered.
Honesty + respect (footage/FOOTAGE_LIST.md, research/FACT_SHEET.md never-say): no film or photo of the sinking or of the men in the water
exists: the sinking is a SCHEMATIC animation, the days in the water are shown with ILLUSTRATIVE 1945 rescue/sea film, never a photo of
the dead; no sharks on screen; no Jaws material; no 2017 Petrel wreck footage; Harold Bray only from official NHHC/DVIDS material
(never the "Courtesy of Sara Vladic" segments or family photos inside dvids_vid_1010719)."""
from make_chapters import F, P, L, M, K, N, LT, DQ, T

ILL = "ILLUSTRATIVE · "
MAPTAG = "MAP: NASA BLUE MARBLE / AWS TERRAIN TILES · POSITIONS APPROXIMATE"
FILM = {"film": {"grain": 0.0, "vignette": 0.6}}
DOC = dict(exag=4, sea=0.6, seaColor=0x2f5f7a, exposure=1.45, sky="linear-gradient(180deg,#2a3640 0%,#55656f 70%,#7d8a90 100%)",
           fog=[0x55656f, 0.00025], sun={"az": 120, "el": 35}, css_filter="saturate(.8) contrast(1.08)", **FILM)

# places (lon, lat). Maps baked: west_pacific [119.5..148.5 E, 6..21 N], california [-133..-111, 28..43], chesapeake [-78.6..-74.4, 36.2..39.8]
TINIAN = [145.63, 15.0]; SAIPAN = [145.75, 15.18]; GUAM = [144.79, 13.44]; LEYTE = [125.2, 10.9]; SINK = [134.8, 12.03]; PELELIU = [134.24, 7.0]
SAMAR = [125.0, 12.0]; HUNTERS = [-122.37, 37.73]; MARE = [-122.27, 38.09]; BENICIA = [-122.16, 38.05]; WNY = [-76.995, 38.873]
RED = 0xD9572B; CYAN = 0x9FDCF0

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
NAVY = "U.S. NAVY"; NA = "(NARA)"; DV = "(DVIDS)"; CM = "(WIKIMEDIA COMMONS)"; NHHC = "NHHC"
SCHEM = "ANIMATION · SCHEMATIC · POSITIONS APPROXIMATE"
