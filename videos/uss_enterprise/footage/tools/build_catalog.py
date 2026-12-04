#!/usr/bin/env python3
"""build_catalog.py - footage.json + FOOTAGE_LIST.md for the USS Enterprise (CVN-65) video.
Inputs (footage/): dvids_meta.jsonl, nara_photos_meta.jsonl, nara_films_meta.jsonl, commons_meta.jsonl, overrides.json,
tools/film_notes.jsonl (windows read from sheets), tools/list_head.md (hand-written head: rights, best items, gaps)."""
import json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); os.chdir(ROOT)
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
J = lambda f: [json.loads(l) for l in open(f)] if os.path.exists(f) else []
OV = json.load(open('overrides.json')) if os.path.exists('overrides.json') else {}
esc = lambda s: (s or '').replace('|', '/').replace('\n', ' ').replace('\r', ' ')
rel = lambda f: os.path.relpath(os.path.abspath(f), ROOT)
GROUPS = {'A': 'Build, launch, trials, commissioning 1958-61', 'B': '1960s at sea: Cuba 1962, Sea Orbit 1964, Vietnam 1965-68',
          'C': '14 Jan 1969 flight-deck fire (photos and the deck log)', 'D': '1970s-2000s (Frequent Wind 1975, Cold War, 1980s-2000s)',
          'E': '2010-2012: 21st and 22nd (last) deployments', 'F': 'End of service: homecoming Nov 2012, inactivation 1 Dec 2012, move to Newport News 2013, decommissioning 2017',
          'G': '2026 tow to Mobile / dismantling', 'H': 'Reactor plants: DOE/Navy EIS figures (Trench 94, barge), documents',
          'I': 'Name passes on: CVN-80, graphics', 'J': 'Interiors (1961 builder photos of command spaces, 1980s life aboard)'}
FG = {'A': 'Build and christening (1960) / opening of the 1969 Attack Carrier film', 'B': 'Nuclear Navy 1960s, Sea Orbit, Kennedy 1962',
      'C': 'Life and work aboard (ops b-roll; 2010-2012 and 1960s)', 'D': 'Canal transits', 'E': 'Departures, homecoming, ceremonies 2011-2017',
      'F': 'THE 1969 FIRE (real film)', 'G': 'Vietnam era and Western Pacific 1965-1970', 'H': 'Later features / social (2019, 2025)'}

def year(d):
    m = re.search(r'(19[5-9]\d|20[0-2]\d)', d or ''); return int(m.group(1)) if m else None

def grp_by(t, d):
    T = (t or '').lower(); y = year(d)
    if re.search(r'cvn.?80|first cut of steel|rudder|over the years|artist depiction', T): return 'I'
    if re.search(r'mobile|dismantl|tow|marrs|2026', T) and (y or 0) >= 2013: return 'G' if (y or 0) >= 2026 or 'mobile' in T else 'F'
    if re.search(r'trench|reactor compartment|barge|eis|dismantlement option', T): return 'H'
    if re.search(r'nuclear task force one|sea orbit', T): return 'B'
    if re.search(r'inactivation', T): return 'F'
    if re.search(r'arkansas|truxtun', T): return 'D'
    if re.search(r'1969 fire|burning|fire 1969|aircraft burning|rogers .*alongside', T) or (y == 1969 and 'fire' in T): return 'C'
    if re.search(r'galley|dining|barber|chapel|store|laundry|lounge|head aboard|berthing|weight|scullery|bakery|arcade|game room|office aboard|pay from|data processing', T): return 'J'
    if y is None: return 'D'
    if y <= 1961 or re.search(r'christening|launch(ing)? of uss enterprise|keel', T): return 'A'
    if y <= 1968: return 'B'
    if y <= 2009: return 'D'
    if y <= 2012 and not re.search(r'inactivation|homecoming|arrives at naval station norfolk|final tiger', T): return 'E'
    if y <= 2025: return 'F'
    return 'G'

P = []
def addphoto(**k):
    f = k['file']
    if not os.path.exists(f): return
    im = Image.open(f); k['w'], k['h'] = im.size; k['file'] = rel(f); P.append(k)

# DVIDS stills (US Navy / DoD / USACE, page licence line read)
for m in J('dvids_meta.jsonl'):
    if m['type'] != 'image': continue
    t = m['title'] + '. ' + m['desc']; g = grp_by(t, m['date'])
    if m['id'] in ('1011931', '1011932', '1011933', '1011934', '1011935', '1011936', '1011937', '1011938'): g = 'F'
    nots = {'E': 'Last-deployment era (2010-12): modern air wing, not the 1960s', 'F': 'Ceremony/port pictures: not at sea',
            'G': 'Single USACE photo; tow/arrival only', 'I': 'CVN-80, the NEXT Enterprise, not CVN-65'}.get(g, '')
    addphoto(stem=f"dvids_img_{m['id']}", group=g, file=m['file'], title=m['title'], url=m['url'],
             rights=f"DVIDS page licence: \"{m['licence']}\" (US federal work). {esc(m['copyright_line'])[:160]}",
             date=m['date'], shows='DVIDS caption: ' + esc(m['desc'])[:420], not_shows=nots, source='DVIDS (US Navy/DoD/USACE)',
             res_note=f"original {m['resolution_page']}, DVIDS CDN serves max 2000 px wide without login")
# NARA stills
for m in J('nara_photos_meta.jsonl'):
    loc = str(m.get('local') or ''); t = m['title']; d = (m.get('date') or [''])[0] if isinstance(m.get('date'), list) else (m.get('date') or '')
    g = 'J' if loc.startswith('19-NN') else grp_by(t, d)
    addphoto(stem=m['stem'], group=g, file=m['file'], title=f"{loc}: {t}", url='https://catalog.archives.gov/id/' + str(m['naId']),
             rights='NARA useRestriction: ' + json.dumps(m['use']), date=d or '', shows='NARA caption: ' + esc(m.get('note') or t)[:420], not_shows='', source='NARA')
# Commons stills
CCAT = {}
for f in ('scratch/ccrawl.jsonl',):
    for r in J(f):
        if 'file' in r: CCAT.setdefault(r['file'], r['cat'])
for m in J('commons_meta.jsonl'):
    t = m['title'][5:]; cat = CCAT.get(m['title'], ''); d = m.get('date', '') or ''
    if re.search(r'\d{1,2}:\d{2}', d): d = ''  # Flickr/upload timestamp, not the photo date
    dd = str(year(t) or year(m.get('desc', '')) or year(d) or '')
    if re.search(r'CVAN|CVA\(N\)', t) and (not dd or int(dd) > 1975): dd = ''
    g = grp_by(t + ' ' + (m.get('desc') or ''), dd)
    if 'fire' in cat: g = 'C'
    elif 'Sea Orbit' in cat: g = 'B'
    elif 'CVN-80' in cat: g = 'I'
    elif not dd and re.search(r'CVAN|CVA\(N\)', t): g = 'B'
    m['date'] = m.get('date', '') if not re.search(r'\d{1,2}:\d{2}', m.get('date', '') or '') else ('(upload date only) ' + m['date'])
    addphoto(stem=m['stem'], group=g, file=m['file'], title=t, url=m['url'],
             rights='Commons licence markers: ' + ', '.join(m['pdcats'][:4]) + '. Page: ' + m['url'] + '. Commons source field: ' + esc(m.get('source'))[:140],
             date=esc(m.get('date', ''))[:40], shows='Commons title: ' + t + ('. Description: ' + esc(m.get('desc'))[:260] if m.get('desc') else ''),
             not_shows='Date/identity from the Commons page only; check the source NHHC/NARA number before captioning', source='Wikimedia Commons (US Navy / NHHC / NARA / DoD, PD)')
# DOE / Navy EIS figures and the 1969 deck log pages (hand entries)
EIS = 'https://www.energy.gov/sites/default/files/2022-08/draft-eis-0524-uss-enterprise-reactor-plants-vol-1-2022-08_0.pdf'
ER = ('US federal work: figure in the Navy/DOE Draft EIS/OEIS DOE/EIS-0524 "Disposal of Decommissioned, Defueled Ex-Enterprise (CVN 65) and its Associated Naval Reactor Plants" (Aug 2022), published by the Department of the Navy and DOE (17 USC 105). '
      'The figure carries no third-party copyright credit in the PDF; cropped from a 300 dpi page render (image embedded at reduced resolution)')
for stem, page, date, shows, nots in [
    ('eis0524_fig_ES1_enterprise', 'ES-2 (pdf p.6)', '', 'EIS Figure ES-1 "USS Enterprise": the carrier at sea (Navy photo used as the EIS cover figure)', 'Low-res print figure; date of photo not given'),
    ('eis0524_fig_ES2_barge', 'ES-3 (pdf p.7)', '', 'EIS Figure ES-2 left: barge transport of a (cruiser) reactor compartment package with a tug', 'Not an Enterprise reactor compartment: an earlier cruiser package (illustrative of the method)'),
    ('eis0524_fig_ES2_trench94', 'ES-3 (pdf p.7)', '', 'EIS Figure ES-2 right: reactor compartment packages in Trench 94, Hanford', 'Narrow portrait crop; not Enterprise packages'),
    ('eis0524_fig_2_10_trench94_oct2021', '2-36 (pdf p.84)', '2021-10', 'EIS Figure 2-10 "Various Cruiser and Submarine Reactor Compartment Packages in Trench 94 at the DOE Hanford Site" (aerial, October 2021 per caption)', 'Shows cruiser and submarine packages, none from Enterprise (her eight reactors were not sent there as of the EIS); low resolution'),
    ('eis0524_fig_2_11_barge_cruiser_rc', '2-37 (pdf p.85)', '', 'EIS Figure 2-11 "Example of Transport Barge with Cruiser Reactor Compartment Package"', 'A cruiser package, illustrative')]:
    addphoto(stem=stem, group='H', file=f'src/photos/{stem}.jpg', title=f'DOE/EIS-0524 Draft (2022), page {page}', url=EIS, rights=ER, date=date, shows=shows, not_shows=nots, source='US Navy / DOE EIS-0524 (PDF figure)')
for p in (29, 30, 31, 32):
    addphoto(stem=f'nara_6034902_deck_log_jan1969_p{p}', group='C', file=f'src/photos/nara_6034902_deck_log_jan1969_p{p}.jpg',
             title=f'Deck log, Enterprise (CVAN-65), January 1969, PDF page {p} of 72', url='https://catalog.archives.gov/id/6034902',
             rights='NARA useRestriction: {"status": "Unrestricted"} (RG 24 deck logs)', date='1969-01-14' if p in (30, 31) else '1969-01',
             shows=('THE 14 JAN 1969 PAGE: "0824 ... Fire aft on flight deck. 0825 Explosion on flight deck aft. 0826 Explosion ... 0830 Explosion ... 0833 aircraft gas tank explosion ... 0840 USS Rogers DD 876 alongside port quarter bringing their fire hose to bear ... 0851 Helo picking up survivors from water ... 0921 hot bomb on the starboard side aft has been defused ... 0926 ... hole reported in elevator #3 approximately 26 ft, 20 ft hole aft of elevator 3 ... 15 ft hole in flight deck centerline"' if p == 30 else 'Handwritten deck-log remarks sheet for mid-January 1969 (the fire and its aftermath; read before quoting)'),
             not_shows='A document: zoom to lines; transcription above is mine (verify against the page)', source='NARA (RG 24 deck logs)')
for p in P:
    o = OV.get(p['stem'])
    if o:
        for k, kk in (('shows', 'shows'), ('not', 'not_shows'), ('group', 'group')):
            if o.get(k): p[kk] = o[k]
P.sort(key=lambda p: (p['group'], p['stem']))

# ---------------- films
def probe(f):
    r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height:format=duration', '-of', 'json', f], capture_output=True, text=True).stdout
    d = json.loads(r); return d['streams'][0]['width'], d['streams'][0]['height'], float(d['format']['duration'])
FN = {}
for l in open(os.path.join(HERE, 'film_notes.jsonl')):
    if l.strip(): n = json.loads(l); FN[n['stem']] = n
META = {}
for m in J('dvids_meta.jsonl'):
    if m['type'] == 'video': META[f"dvids_vid_{m['id']}"] = dict(file=m['file'], title=m['title'], url=m['url'], date=m['date'],
        rights=f"DVIDS page licence: \"{m['licence']}\" (US Navy/DoD video). {esc(m['copyright_line'])[:140]}", source='DVIDS', res=('/'.join(m.get('ladder') or [])))
NR = ('NARA useRestriction: {"status": "Undetermined"} (NARA default for unreviewed RG 428 reels). Basis: US Navy camera-unit film (Record Group 428, Naval Photographic Center / Pacific Fleet Combat Camera Group slates), a US federal work in the public domain; also on archive.org (FedFlix) where noted.')
for m in J('nara_films_meta.jsonl'):
    st = (m['use'] or {}).get('status')
    META[m['stem']] = dict(file=m['file'], title=f"{m['title']} ({m['local']})", url='https://catalog.archives.gov/id/' + str(m['naId']),
        date=(m.get('date') or [''])[0] if isinstance(m.get('date'), list) else '', rights=NR if st == 'Undetermined' else 'NARA useRestriction: ' + json.dumps(m['use']), source='NARA', res='NARA mp4 (Digital Betacam copy, SD)')
IA = {'ia_1965-08-30_Enterprise_in_War': ('1965-08-30_Enterprise_in_War', 'Universal Newsreel: Enterprise in War. Nuclear Carrier Joins 7th Fleet, 1965/08/30', '1965-08-30',
        'archive.org licenseurl http://creativecommons.org/licenses/publicdomain/ (Universal Newsreel collection, released to the public domain by Universal via NARA; collection universal_newsreels)'),
      'ia_1965-12-09_Vietnam_Action': ('1965-12-09_Vietnam_Action', 'Universal Newsreel: Vietnam Action. Enterprise Planes Support Troops, 1965/12/09', '1965-12-09',
        'archive.org licenseurl http://creativecommons.org/licenses/publicdomain/ (Universal Newsreel collection, released to the public domain by Universal via NARA)'),
      'ia_gov_dod_dimoc_25027': ('gov.dod.dimoc.25027', 'The Nuclear Navy (DoD PIN 25027)', '1967', 'archive.org licenseurl http://creativecommons.org/publicdomain/zero/1.0/ (CC0; Department of Defense film, DIMOC)'),
      'ia_gov_dod_dimoc_25082': ('gov.dod.dimoc.25082', 'The Attack Carrier - from USS Langley CV1 to USS Enterprise CVAN 65 (DoD PIN 25082, Naval Photographic Center)', '1969', 'archive.org licenseurl http://creativecommons.org/publicdomain/zero/1.0/ (CC0; Department of Defense film, DIMOC)'),
      'ia_gov_dod_dimoc_25139': ('gov.dod.dimoc.25139', 'The American Navy in Vietnam (DoD PIN 25139)', '1967', 'archive.org licenseurl http://creativecommons.org/publicdomain/zero/1.0/ (CC0; Department of Defense film, DIMOC)')}
for stem, (iid, t, d, r) in IA.items():
    f = f'src/film/{stem}.mpeg'
    if os.path.exists(f): META[stem] = dict(file=f, title=t, url='https://archive.org/details/' + iid, date=d, rights=r, source='archive.org (NARA/DoD)', res='MPEG-2 original as uploaded (SD 4:3)')
F = []
for stem, m in META.items():
    if not os.path.exists(m['file']): continue
    n = FN.get(stem)
    try: w, h, d = probe(m['file'])
    except Exception: continue
    sheets = sorted(x for x in os.listdir('sheets') if x.startswith(stem + '_'))
    F.append(dict(stem=stem, group=n['group'] if n else 'C', file=rel(m['file']), title=m['title'], url=m['url'], rights=m['rights'], date=m['date'],
                  shows=n['shows'] if n else 'Not reviewed yet: title only', not_shows=n['not_shows'] if n else 'Not reviewed yet', source=m['source'],
                  w=w, h=h, duration=round(d, 1), res=f"{w}x{h} ({m['res']})",
                  windows=[dict(start=a, end=b, shows=s, note=no) for a, b, s, no in (n['w'] if n else [])], avoid=n['avoid'] if n else '',
                  status=('reviewed on overview + 2 s sheets' if n and n['w'] else ('reviewed: no usable window' if n else 'NOT reviewed')), sheets=sheets))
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
        o.append(f"- rights: {esc(f['rights'])}"); o.append(f"- shows: {esc(f['shows'])}"); o.append(f"- does NOT show: {esc(f['not_shows'])}")
        o.append(f"- avoid: {esc(f['avoid'])}; status: {f['status']}; sheets: {len(f['sheets'])} (`sheets/{f['stem']}_NN.jpg`, overview `sheets/overview/`)")
        if f['windows']:
            o.append('- windows (seconds from file start):')
            for w in f['windows']: o.append(f"  - {mm(w['start'])}-{mm(w['end'])} ({w['start']}-{w['end']} s): {esc(w['shows'])}" + (f" [{esc(w['note'])}]" if w['note'] else ''))
        o.append('')
o.append('\n## Photos\n')
for g in sorted(GROUPS):
    it = [p for p in P if p['group'] == g]
    if not it: continue
    o.append(f'### {g}. {GROUPS[g]} ({len(it)})\n'); o.append('| stem | date | px | shows | does NOT show | record | rights |\n|---|---|---|---|---|---|---|')
    for p in it: o.append(f"| `{p['stem']}` | {esc(p['date'])} | {p['w']}x{p['h']} | {esc(p['shows'])} | {esc(p['not_shows'])} | {p['url']} | {esc(p['rights'])} |")
    o.append('')
tl = os.path.join(HERE, 'list_tail.md')
if os.path.exists(tl): o.append(open(tl).read())
open('FOOTAGE_LIST.md', 'w').write('\n'.join(o)); print(len(P), 'photos', len(F), 'films')
