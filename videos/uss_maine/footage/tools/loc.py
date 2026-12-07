#!/usr/bin/env python3
"""loc.py - Library of Congress JSON API (loc.gov answers 403 to plain curl; a browser UA + 'Accept: application/json' works).
  loc.py search "query" [--film|--photo] [--n 50] [--page 1] [--fa "partof:..."]  -> id | date | title | formats
  loc.py item URL_OR_ID [...]                       -> one JSON line per item to scratch/loc_items.jsonl (title, date, rights, notes, resources/files)
  loc.py files URL_OR_ID                            -> lists every downloadable file (url, mimetype, w, h, size)
Media live on tile.loc.gov (no auth). Rights: each item's rights_advisory / rights statement is stored verbatim."""
import sys, json, time, urllib.request, urllib.parse, os
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"
HERE = os.path.dirname(os.path.abspath(__file__)); SCR = os.path.join(HERE, "..", "scratch"); os.makedirs(SCR, exist_ok=True)
def get(u):
    for i in range(4):
        try:
            time.sleep(0.6)
            return json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": UA, "Accept": "application/json"}), timeout=90))
        except Exception as e: err = e; time.sleep(5 * (i + 1))
    raise err
def item(x):
    if not x.startswith("http"): x = "https://www.loc.gov/item/" + x.strip("/") + "/"
    u = x.split("?")[0].rstrip("/") + "/?fo=json"
    return get(u)
def files(d):
    out = []
    for r in d.get("resources", []):
        for grp in r.get("files", []):
            for f in grp:
                out.append(dict(url=f.get("url"), mime=f.get("mimetype"), w=f.get("width"), h=f.get("height"), size=f.get("size")))
    return out
if __name__ == "__main__":
    c = sys.argv[1]; a = sys.argv[2:]
    if c == "search":
        q = a[0]; n = a[a.index("--n") + 1] if "--n" in a else "50"; pg = a[a.index("--page") + 1] if "--page" in a else "1"
        base = "https://www.loc.gov/film-and-videos/" if "--film" in a else ("https://www.loc.gov/photos/" if "--photo" in a else "https://www.loc.gov/search/")
        p = [("q", q), ("fo", "json"), ("c", n), ("sp", pg)]
        if "--fa" in a: p.append(("fa", a[a.index("--fa") + 1]))
        d = get(base + "?" + urllib.parse.urlencode(p))
        print("total", d.get("pagination", {}).get("of"), file=sys.stderr)
        for r in d.get("results", []):
            print(r.get("id"), "|", r.get("date"), "|", (r.get("title") or "")[:110], "|", ",".join(r.get("online_format") or []), "|", ",".join((r.get("partof") or [])[:2])[:60])
    elif c == "item":
        o = open(os.path.join(SCR, "loc_items.jsonl"), "a")
        for x in a:
            try: d = item(x)
            except Exception as e: print("ERR", x, e); continue
            it = d.get("item", {})
            r = dict(id=d.get("id") or x, title=it.get("title"), date=it.get("date"), rights=it.get("rights_advisory") or it.get("rights"),
                     notes=it.get("notes"), summary=it.get("summary"), contributors=it.get("contributor_names"), call=it.get("call_number"),
                     medium=it.get("medium"), files=files(d))
            o.write(json.dumps(r) + "\n")
            big = max([f for f in r["files"] if (f["mime"] or "").startswith("image")] or [{}], key=lambda f: (f.get("w") or 0))
            print(json.dumps(dict(id=r["id"], title=r["title"], date=r["date"], rights=r["rights"], maxw=big.get("w"), maxh=big.get("h"), mimes=sorted(set(f["mime"] or "" for f in r["files"])))))
    elif c == "files":
        for f in files(item(a[0])): print(f["mime"], f["w"], f["h"], f["size"], f["url"])
