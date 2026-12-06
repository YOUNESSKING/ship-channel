#!/usr/bin/env python3
"""build_catalog.py - footage.json + FOOTAGE_LIST.md for the USS Iowa (BB-61) / Turret Two video.
Adapted from videos/uss_enterprise/footage/tools/build_catalog.py (same schema: photos[], films[] with windows).
Inputs (footage/): dvids_meta.jsonl, nara_photos_meta.jsonl, nara_films_meta.jsonl, commons_meta.jsonl, overrides.json,
tools/film_notes.jsonl (windows read from the contact sheets), tools/list_head.md (hand-written head), tools/list_tail.md (optional)."""
import json, os, re, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); os.chdir(ROOT)
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
J = lambda f: [json.loads(l) for l in open(f) if l.strip()] if os.path.exists(f) else []
OV = json.load(open('overrides.json')) if os.path.exists('overrides.json') else {}
esc = lambda s: (s or '').replace('|', '/').replace('\n', ' ').replace('\r', ' ')
rel = lambda f: os.path.relpath(os.path.abspath(f), ROOT)
GROUPS = {'A': 'WWII and Korea era 1942-1958 (Iowa and sisters)', 'B': 'Mothballs and reactivation 1982-84 (incl. 28 Apr 1984 recommissioning)',
          'C': '1984-89 service: 16-inch firing, missiles, underway', 'D': 'Inside the turrets: projectiles, powder bags, breech, crews',
          'E': '19 April 1989: the Turret Two explosion and the fire fight (LT Thomas Jarrell, from the bridge)',
          'F': 'Aftermath April 1989: return to Norfolk 23 Apr, Dover 20 Apr, memorial service 24 Apr',
          'G': 'Investigations 1989-91: press conferences, GAO/Sandia report, Senate hearing',
          'H': 'One year on and decommissioning (19 Apr 1990, 26 Oct 1990)', 'I': 'Reserve fleet, tow and museum ship 2012-2023, remembrance 2018'}
FG = {'A': 'THE APRIL 1989 MEMORIAL SERVICE (real 1989 video)', 'B': 'Inside a 16-inch turret / firing (ILLUSTRATIVE: Missouri 1950, New Jersey 1953, 1952 Navy film)',
      'C': 'WWII Iowa 1943-45 and the four sisters 1954', 'D': 'Museum ship today (2014 Army b-roll) and the 2020 HRNM piece'}
NOTS = {'A': '', 'B': 'Iowa in reserve/yard, not at sea', 'C': 'Peacetime exercise firing, not 19 April 1989 (check the date before using it near the explosion)',
        'D': 'Drill/exercise or posed picture of normal operations; NOT Turret Two on 19 April 1989 unless the caption says so',
        'E': 'Still photos only: no film or video of the explosion exists in the public domain', 'F': 'After the event; no turret interior',
        'G': 'Press/briefing pictures; diagrams are the Navy/Sandia models, not photos of the real event', 'H': 'After the event', 'I': 'Ship as a museum/hulk; not her service years'}

PG = {}   # naId -> group
for g, ids in {'A': '520626 266695413 266695419 5957443 404794572 178141272 175539429',
               'B': '6350819 6353152 6353372 6370325 6396151 6382079 6393943 6417189 6417202 6396196',
               'C': '6404899 6404906 6404905 6417153 6417158 6405596 6405598 6396501 6429485 6382080 6416868 6429588 6464467 6418536 6405349 6405351 6452773 6405393 6392218 6409063 6452206 6420277 6406808 6404900 6455011 6416889 6464469',
               'D': '6464455 6464458 6464460 6464462 6464463 6464464 6464465 6464466 6464457 6406456 6466900 6466903 6404897',
               'E': '6451357 6451358 6451359 6451360 6451361 6451362 6451363',
               'F': '6444430 6444431 6444432 6444433 6444429 6444427 6444440 6444441 6444443 6444447 6444448 6444449 6444375 6456625 6456622 6444374 6444450 6440581 6440583 6440586 6440589 6440594 6442457 6442463 6442464 6456621 6456620 6442462 6440573 6442456 493197360 493197362 493197364 493197366',
               'G': '6451705 6451706 6451680 6451679 6451674 6442453 6440576',
               'H': '6451683 6451687 6466943 6456574 6456578 6466932 6466933 6466947 6466944'}.items():
    for i in ids.split(): PG[i] = g

P = []
def addphoto(**k):
    f = k['file']
    if not os.path.exists(f): return
    im = Image.open(f); k['w'], k['h'] = im.size; k['file'] = rel(f)
    k['res_flag'] = '' if max(im.size) >= 1920 else f'UNDER 1920 px (long side {max(im.size)})'
    P.append(k)

seen = set()
for m in J('dvids_meta.jsonl'):
    if m['type'] != 'image' or m['id'] in seen: continue
    seen.add(m['id'])
    addphoto(stem=f"dvids_img_{m['id']}", group='I', file=m['file'], title=m['title'], url=m['url'],
             rights=f"DVIDS page licence: \"{m['licence']}\" (US federal work). {esc(m['copyright_line'])[:170]}", date=m['date'],
             shows='DVIDS caption: ' + esc(m['desc'])[:420], not_shows=NOTS['I'], source='DVIDS (US Navy)',
             res_note=f"original {m['resolution_page']}, DVIDS CDN copy 2000 px wide (no login)")
for m in J('nara_photos_meta.jsonl'):
    nid = str(m['naId']); loc = str(m.get('local') or ''); d = (m.get('date') or [''])[0] if isinstance(m.get('date'), list) else (m.get('date') or '')
    g = PG.get(nid, 'C'); t = m['title'] or ''
    if not d:
        mm = re.search(r'DN-S[CNT]-(\d\d)-', loc); d = f"(file year 19{mm.group(1)})" if mm else ''
    src = 'NARA RG 330 (DoD/DVIC still)' if loc.startswith('330') else ('NARA, George Bush Library, White House Photo Office (WHPO)' if 'WHPO' in t else 'NARA')
    addphoto(stem=m['stem'], group=g, file=m['file'], title=f"{loc or t}: {t}"[:300], url='https://catalog.archives.gov/id/' + nid,
             rights='NARA useRestriction: ' + json.dumps(m['use']), date=d or '', shows='NARA caption: ' + esc(m.get('note') if len(t) < 40 and m.get('note') else t)[:420],
             not_shows=NOTS.get(g, ''), source=src)
AUTH = json.load(open(os.path.join(HERE, 'cc_authors.json'))) if os.path.exists(os.path.join(HERE, 'cc_authors.json')) else {}
for m in J('commons_meta.jsonl'):
    t = m['title'][5:]
    lic = ', '.join(m['pdcats'][:3]); g = 'I'
    if re.search(r'Explosion|Blackened|HalfMast|Bush', t): g = 'E' if 'Explosion' in t else 'F'
    if 'mothballed' in t: g = 'B'
    if '80-G-446189' in t: g = 'A'
    au = AUTH.get(m['stem'], '')
    addphoto(stem=m['stem'], group=g, file=m['file'], title=t, url=m['url'],
             rights=f"Commons licence: {lic}." + (f" Author: {au} (credit required)." if au else '') + f" Page {m['url']}. Source field: {esc(m.get('source'))[:120]}",
             date=esc(m.get('date', ''))[:40], shows='Commons: ' + t + ('. ' + esc(m.get('desc'))[:260] if m.get('desc') else ''),
             not_shows=NOTS[g] if g in NOTS else '', source='Wikimedia Commons' + (' (CC BY/BY-SA: attribution required, credit the author named on the page)' if 'CC-BY' in lic else ' (US Navy, PD)'),
             res_note=f"Commons original {m.get('w')}x{m.get('h')}; downloaded the {m.get('thumb_w')} px rendition")
DOCS = [('doc_sandia_gao1991_p1', 'GAO/NSIAD-91-4S cover: "U.S.S. IOWA EXPLOSION - Sandia National Laboratories\' Final Technical Report", August 1991 (GAO supplement to a report to Congressional requesters)', 'DTIC_ADA239990', '1991-08'),
        ('doc_sandia_gao1991_p25', 'Sandia/GAO report Figure 1: cross-section of a 16-inch projectile rotating band, "As Loaded" / "Closure Finished" (pdf p.25)', 'DTIC_ADA239990', '1991-08'),
        ('doc_sandia_gao1991_p80', 'Sandia/GAO report Figure 26: "Initial geometry for radial symmetric DMC calculation" - turret, rigid walls, two-phase jet from the 16-inch gun (pdf p.80)', 'DTIC_ADA239990', '1991-08'),
        ('doc_sandia_gao1991_p81', 'Sandia/GAO report Figure 27: "Gas flow field predictions from DMC" - velocity vectors at 1.3 / 4.3 / 7.8 ms, rammerman\'s seat pressure text (pdf p.81)', 'DTIC_ADA239990', '1991-08'),
        ('doc_dtic1987_turret_p9', 'Figure 1-2 "16"/50 Three Gun Turret" cutaway: gunhouse, pan floor, upper/lower projectile flats, powder handling platform (Navy paper "Reactivation of 16-inch three gun turrets in the battleship", 1987, DTIC AD-A183947, pdf p.9)', 'DTIC_ADA183947', '1987'),
        ('doc_dtic1987_turret_p15', 'Figure II-1 "16-Inch Elevating Gear Mk 5 Mod 0, General Arrangement" line drawing (same paper, pdf p.15)', 'DTIC_ADA183947', '1987'),
        ('doc_senate_hearing1990_p1', 'Title page: "Review of the Department of the Navy\'s investigation into the gun turret explosion aboard the U.S.S. Iowa", Senate Armed Services Committee hearings 16 Nov, 11 Dec 1989, 25 May 1990', 'reviewofdepartme00unit', '1990')]
DR = {'DTIC_ADA239990': 'US federal document: GAO report GAO/NSIAD-91-4S (17 USC 105), distributed by DTIC, archive.org item DTIC_ADA239990 (no licence field; DTIC "approved for public release"). DOUBT: the technical content was written by Sandia National Laboratories (DOE contractor) for GAO; the GAO publication is treated as PD, credit "GAO / Sandia National Laboratories"',
      'DTIC_ADA183947': 'US Navy paper (Naval Sea Systems Command authors) published by DTIC, archive.org DTIC_ADA183947; US federal work. DOUBT: printed in a 1987 technical symposium proceedings (ADPA); author affiliation on the title page is Navy, so treated as PD',
      'reviewofdepartme00unit': 'US Senate hearing record (S. Hrg. 101-...), archive.org rights field "NOT_IN_COPYRIGHT"; US government work'}
for stem, shows, iid, d in DOCS:
    addphoto(stem=stem, group='G', file=f'src/photos/{stem}.jpg', title=shows.split(':')[0], url='https://archive.org/details/' + iid, rights=DR[iid], date=d,
             shows=shows, not_shows='A document page rendered at 200 dpi from the PDF (src/docs/); diagrams are models, not photos', source='archive.org (DTIC / US Senate)')
for p in P:
    o = OV.get(p['stem'])
    if o:
        for k, kk in (('shows', 'shows'), ('not', 'not_shows'), ('group', 'group'), ('date', 'date')):
            if o.get(k): p[kk] = o[k]
P.sort(key=lambda p: (p['group'], p['stem']))

def probe(f):
    r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height:format=duration', '-of', 'json', f], capture_output=True, text=True).stdout
    d = json.loads(r); return d['streams'][0]['width'], d['streams'][0]['height'], float(d['format']['duration'])
FN = {n['stem']: n for n in J(os.path.join(HERE, 'film_notes.jsonl'))}
META = {}
for m in J('dvids_meta.jsonl'):
    if m['type'] == 'video': META[f"dvids_vid_{m['id']}"] = dict(file=m['file'], title=m['title'], url=m['url'], date=m['date'],
        rights=f"DVIDS page licence: \"{m['licence']}\". {esc(m['copyright_line'])[:150]}", source='DVIDS', res='/'.join(m.get('ladder') or []) + ' (largest DVIDS rendition)')
NR = ('NARA useRestriction: {"status": "Undetermined"} (NARA default for unreviewed RG 428 reels). Basis: US Navy camera-unit film (Record Group 428, Naval Photographic Center / Combat Photo Unit slates), a US federal work in the public domain.')
for m in J('nara_films_meta.jsonl'):
    st = (m['use'] or {}).get('status')
    r = NR if st == 'Undetermined' else 'NARA useRestriction: ' + json.dumps(m['use'])
    if m['local'] == 'MT290A': r += ' George Bush Presidential Library, White House Television (WHTV) videocassette MT290A: federal (White House Communications Agency) recording.'
    META[m['stem']] = dict(file=m['file'], title=f"{m['title']} ({m['local']})", url='https://catalog.archives.gov/id/' + str(m['naId']),
        date=(m.get('date') or [''])[0] if isinstance(m.get('date'), list) and m.get('date') else '', rights=r, source='NARA', res='NARA mp4 access copy (SD)')
CC0 = 'archive.org licenseurl http://creativecommons.org/publicdomain/zero/1.0/ (CC0; creator "Department of Defense", DIMOC/FedFlix)'
IA = {'ia_gov_dod_dimoc_800824': ('gov.dod.dimoc.800824', 'Floating Fortress (US Naval Photographic Center, MN 7834, 1952; "Sea Power for Security" series)', '1952',
        CC0 + '. DOUBT: the NARA catalog copy 330-DVIC-800824 is marked "Restricted - Possibly"; Navy-produced film, so the PD basis holds, but prefer the NARA RG 428 reels where they cover the same shot'),
      'ia_gov_dod_dimoc_25338': ('gov.dod.dimoc.25338', 'The American Dreadnaught (DoD PIN 25338, 1968: USS New Jersey de-mothballed for Vietnam)', '1968',
        CC0 + '. DOUBT: written by historian Richard Hough, narrated by Martin Gabel, music by Thom George (credited outsiders on a Navy film) - use picture only, never the narration or music'),
      'ia_gov_dod_dimoc_804615': ('gov.dod.dimoc.804615', 'U.S. Navy: Around the Clock and Across the Globe (DoD PIN 804615, 1988)', '1988', CC0 + '. Use picture only (music track may be licensed library music)')}
for stem, (iid, t, d, r) in IA.items():
    f = f'src/film/{stem}.mpeg'
    if os.path.exists(f): META[stem] = dict(file=f, title=t, url='https://archive.org/details/' + iid, date=d, rights=r, source='archive.org (DoD DIMOC)', res='MPEG-2 original as uploaded, SD 4:3')
F = []
for stem, m in META.items():
    if not os.path.exists(m['file']): continue
    n = FN.get(stem)
    try: w, h, d = probe(m['file'])
    except Exception: continue
    sheets = sorted(x for x in os.listdir('sheets') if x.startswith(stem + '_')) if os.path.isdir('sheets') else []
    F.append(dict(stem=stem, group=n['group'] if n else 'D', file=rel(m['file']), title=m['title'], url=m['url'], rights=m['rights'], date=n.get('date') or m['date'] if n else m['date'],
                  shows=n['shows'] if n else 'Not reviewed yet: title only', not_shows=n['not_shows'] if n else 'Not reviewed yet', source=m['source'],
                  w=w, h=h, duration=round(d, 1), res=f"{w}x{h} ({m['res']})", illustrative=n.get('illustrative', '') if n else '',
                  windows=[dict(start=a, end=b, shows=s, note=no) for a, b, s, no in (n['w'] if n else [])], avoid=n['avoid'] if n else '',
                  status=n.get('status', 'reviewed on overview (5-10 s) sheets + 2 s sheets where noted') if n else 'NOT reviewed', sheets=sheets))
F.sort(key=lambda f: (f['group'], f['stem']))
json.dump(dict(photos=P, films=F, groups=GROUPS, film_groups=FG), open('footage.json', 'w'), indent=1)

mm = lambda s: f'{int(s // 60)}:{int(s % 60):02d}'
o = [open(os.path.join(HERE, 'list_head.md')).read(), '\n## Films and video\n']
for g in sorted(FG):
    it = [f for f in F if f['group'] == g]
    if not it: continue
    o.append(f'### Film group {g}: {FG[g]} ({len(it)})\n')
    for f in it:
        o.append(f"#### `{f['stem']}`: {esc(f['title'])}")
        o.append(f"- file `{f['file']}`, {f['res']}, {mm(f['duration'])} ({f['duration']} s), date {esc(f['date'])}; record {f['url']}")
        if f['illustrative']: o.append(f"- **ILLUSTRATIVE:** {esc(f['illustrative'])}")
        o.append(f"- rights: {esc(f['rights'])}"); o.append(f"- shows: {esc(f['shows'])}"); o.append(f"- does NOT show: {esc(f['not_shows'])}")
        o.append(f"- avoid: {esc(f['avoid'])}; status: {f['status']}; sheets: {len(f['sheets'])} (`sheets/{f['stem']}_NN.jpg`, overview `sheets/overview/`)")
        if f['windows']:
            o.append('- windows (seconds from file start):')
            for w in f['windows']: o.append(f"  - {mm(w['start'])}-{mm(w['end'])} ({w['start']}-{w['end']} s): {esc(w['shows'])}" + (f" [{esc(w['note'])}]" if w['note'] else ''))
        o.append('')
o.append('\n## Photos and document pages\n')
for g in sorted(GROUPS):
    it = [p for p in P if p['group'] == g]
    if not it: continue
    o.append(f'### {g}. {GROUPS[g]} ({len(it)})\n'); o.append('| stem | date | px | shows | does NOT show | record | rights |\n|---|---|---|---|---|---|---|')
    for p in it: o.append(f"| `{p['stem']}` | {esc(p['date'])} | {p['w']}x{p['h']}{' **<1920**' if p['res_flag'] else ''} | {esc(p['shows'])} | {esc(p['not_shows'])} | {p['url']} | {esc(p['rights'])} |")
    o.append('')
tl = os.path.join(HERE, 'list_tail.md')
if os.path.exists(tl): o.append(open(tl).read())
open('FOOTAGE_LIST.md', 'w').write('\n'.join(o)); print(len(P), 'photos', len(F), 'films', sum(1 for p in P if p['res_flag']), 'photos under 1920 px')
