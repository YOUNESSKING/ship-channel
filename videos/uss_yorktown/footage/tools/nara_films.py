#!/usr/bin/env python3
"""nara_films.py QUERY [pages] : NARA catalog search, keeps only items with an MP4/video object (the type filter param is ignored by the proxy)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nara_search import get, summarize
q = sys.argv[1]; pages = int(sys.argv[2]) if len(sys.argv) > 2 else 5
for p in range(1, pages + 1):
    hs = get({"q": q, "page": p})["body"]["hits"]["hits"]
    for h in hs:
        s = summarize(h["_source"]["record"])
        v = [o for o in s["dos"] if "MP4" in (o[0] or "") or "Video" in (o[0] or "")]
        if v: print(s["naId"], "|", s["local"], "|", s["date"], "|", (s["use"] or {}).get("status"), "|", round((v[0][2] or 0) / 1e6), "MB |", (s["title"] or "")[:100])
    if len(hs) < 20: break
