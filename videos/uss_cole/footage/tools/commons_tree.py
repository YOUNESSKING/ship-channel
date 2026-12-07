#!/usr/bin/env python3
"""commons_tree.py "Category:X" [depth=2] -> pageid | WxH | licence | title  for every file in the category tree (Commons API)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from commons_fetch import api, info
root = sys.argv[1]; depth = int(sys.argv[2]) if len(sys.argv) > 2 else 2
seen = set(); files = []
def walk(c, d):
    if c in seen: return
    seen.add(c); cont = {}
    while True:
        r = api(action="query", list="categorymembers", cmtitle=c, cmlimit=500, cmtype="file|subcat", **cont)
        for m in r["query"]["categorymembers"]:
            if m["ns"] == 14 and d > 0: print("#CAT", m["title"], file=sys.stderr); walk(m["title"], d - 1)
            elif m["ns"] == 6 and m["pageid"] not in files: files.append(m["pageid"])
        if "continue" not in r: break
        cont = {"cmcontinue": r["continue"]["cmcontinue"]}
walk(root, depth)
for i in range(0, len(files), 40):
    for x in info(files[i:i + 40]):
        print(x["pageid"], "|", f'{x["w"]}x{x["h"]}', "|", x["em"].get("LicenseShortName", "?"), "|", x["title"][5:], "|", x["em"].get("DateTimeOriginal", "")[:20], "|", x["em"].get("Credit", "")[:60].replace("\n", " "), flush=True)
