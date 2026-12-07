#!/usr/bin/env python3
"""build_catalog.py - footage.json + FOOTAGE_LIST.md for the USS Cole (DDG-67) video.
Inputs (footage/): dvids_meta.jsonl + dvids_meta2.jsonl (DVIDS stills/videos), nara_photos_meta.jsonl, commons_meta.jsonl,
overrides.json (per-stem group/shows/not_shows), tools/film_notes.jsonl (windows read from 1 s sheets), tools/list_head.md (head)."""
import json, os, re, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); os.chdir(ROOT)
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
J = lambda f: [json.loads(l) for l in open(f)] if os.path.exists(f) else []
OV = json.load(open('overrides.json')) if os.path.exists('overrides.json') else {}
esc = lambda s: (s or '').replace('|', '/').replace('\n', ' ').replace('\r', ' ')
GROUPS = {'A': 'The ship before: commissioning 1996, underway 1998 - Sep 2000, the Arleigh Burke class',
          'B': 'Aden, 12 Oct 2000: the damage, the crew, the commanding officer (Navy/DoD photos)',
          'C': 'The dead and wounded come home: Ramstein, Dover, Norfolk, funerals (no photos of the dead)',
          'D': 'Memorial services Oct-Nov 2000 (Norfolk with President Clinton, San Diego) and the investigations',
          'E': 'Tow out of Aden and the Blue Marlin voyage (Oct-Dec 2000); heavy-lift method',
          'F': 'Pascagoula repair and return to the fleet 2001-2002',
          'G': 'Later service 2003-2025 (deployments, operations, homecomings)',
          'H': 'Memorials and anniversaries (Cole Memorial Norfolk, Arlington, ceremonies at sea, Hall of Heroes)',
          'I': 'Guantanamo Bay: Camp Justice, Expeditionary Legal Complex, the military commission',
          'J': 'Places and people: Aden/Yemen, Sgt Darrell S. Cole, the 17 (official portraits)'}
FG = {'A': 'THE DAMAGE IN ADEN (real Oct 2000 Navy video)', 'B': 'BLUE MARLIN AND PASCAGOULA (real 2000 Navy video)',
      'C': 'Heavy-lift method (ILLUSTRATIVE: Fitzgerald, McCain 2017)', 'D': 'Features: namesake, Heroes of Cole',
      'E': 'Damage-control drills (Cole 2025 + ILLUSTRATIVE other destroyers)', 'F': 'Memorials and anniversaries 2014-2024',
      'G': 'Later service 2017-2025 (Cole at sea, homecoming, operations)', 'H': 'Guantanamo Bay: Camp Justice, the courtroom, Cole at GTMO'}

def gmap(stem, text, date):
    o = OV.get(stem, {})
    if o.get('group'): return o['group']
    T = (text or '').lower(); y = re.search(r'(199\d|20[0-2]\d)', date or text or ''); y = int(y.group(1)) if y else None
    if re.search(r'guantanamo|camp justice|legal complex|commission|nashiri|martins|kammen', T): return 'I'
    if re.search(r'blue marlin|marlin|towed|tow |catawba|heavy lift|transshelf', T): return 'E'
    if re.search(r'pascagoula|refloat|completing repairs|ingalls|hall of heroes', T): return 'F'
    if re.search(r'remains|casket|dover|ramstein|injured|wounded|starlifter|burial|cemetery', T) and (y or 0) <= 2001: return 'C'
    if re.search(r'memorial|remembrance|anniversary|wreath|commemoration|taps', T): return 'D' if (y or 0) <= 2001 else 'H'
    if re.search(r'aden|terrorist attack|lippold|parlier', T) and (y or 0) <= 2001: return 'B'
    if re.search(r'aden|yemen|steamer point|lighthouse|iss047', T): return 'J'
    if y and y <= 2000: return 'A'
    if y and y <= 2002 and re.search(r'homeport|returns', T): return 'F'
    return 'G'

P = []
def addphoto(**k):
    f = k['file']
    if not os.path.exists(f): return
    im = Image.open(f); k['w'], k['h'] = im.size; k['res_flag'] = 'low' if im.size[0] < 1600 else ''
    o = OV.get(k['stem'], {})
    if o.get('shows'): k['shows'] = o['shows']
    if o.get('not'): k['not_shows'] = o['not']
    P.append(k)

for m in J('dvids_meta.jsonl') + J('dvids_meta2.jsonl'):
    if m['type'] != 'image': continue
    st = f"dvids_img_{m['id']}"; t = m['title'] + '. ' + m['desc']
    addphoto(stem=st, group=gmap(st, t, m['date']), file=f'src/photos/{st}.jpg', title=m['title'], url=m['url'],
             rights=f"DVIDS page licence line: \"{m['licence']}\" (US Navy/DoD work). Page: \"{esc(m['copyright_line'])[:150]}\"",
             date=m['date'], shows='DVIDS caption: ' + esc(m['desc'])[:420], not_shows='', source='DVIDS',
             res_note=f"original {m['resolution_page']}; DVIDS CDN serves 2000 px wide without login")
for m in J('nara_photos_meta.jsonl'):
    d = (m.get('date') or [''])[0] if isinstance(m.get('date'), list) else (m.get('date') or '')
    st = m['stem']; t = m['title'] + ' ' + (m.get('note') or '')
    addphoto(stem=st, group=gmap(st, t, d), file=m['file'], title=f"{m['local']}: {m['title']}", url='https://catalog.archives.gov/id/' + str(m['naId']),
             rights='NARA useRestriction: ' + json.dumps(m['use']) + ' (RG 330 DoD still photo, 330-CFD)', date=d, shows='NARA title: ' + esc(m['title'])[:300] + '. ' + esc(m.get('note'))[:200],
             not_shows='', source='NARA (330-CFD, Defense Visual Information)')
for m in J('commons_meta.jsonl'):
    if 'file' not in m: continue
    st = m['stem']; t = m['title'][5:]
    lic = ', '.join(m.get('pdcats') or [])
    addphoto(stem=st, group=gmap(st, t + ' ' + m.get('desc', ''), m.get('date', '')), file=m['file'], title=t, url=m['url'],
             rights=f"Wikimedia Commons licence: {lic}. Licence text: \"{esc(m.get('licence'))[:200]}\" Source field: {esc(m.get('source'))[:140]}",
             date=esc(m.get('date', ''))[:60], shows='Commons description: ' + esc(m.get('desc'))[:380], not_shows='',
             source='Wikimedia Commons' + (' (CC: credit author, share-alike)' if 'CC-BY' in lic else ' (US federal work, PD)'),
             orig_px=f"{m.get('w')}x{m.get('h')}", got=f"{m.get('out_w')}x{m.get('out_h')} (Commons thumbnail; originals rate-limited)")
for g in (json.load(open('grabs_meta.json')) if os.path.exists('grabs_meta.json') else []):
    addphoto(stem=g['stem'], group='J', file=g['file'], title=f"Roll-call name card: {g['name']} (frame from DVIDS video 769201 at {g['t']:.0f} s)", url='https://www.dvidshub.net/video/769201',
             rights='Frame grab from DVIDS video 769201 "Ceremony Commemorates 20th Anniversary of USS Cole Bombing", page licence line "PUBLIC DOMAIN" (US Navy work); the portrait is the sailor\'s official Navy portrait as shown by the Navy',
             date='2000 portrait; card 2020-10-12', shows=f"Official Navy portrait of {g['name']}, one of the 17 killed, on the Navy's 2020 name card (name, hometown, Cole's bow '67'); portrait-only crop: {g['clean_file']}",
             not_shows='A 1080p video frame of a print of the portrait (halftone visible); the card design is the Navy\'s; use the _c crop for a clean portrait', source='DVIDS video frame', clean_file=g['clean_file'])
P.sort(key=lambda p: (p['group'], p['stem']))

def probe(f):
    r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height:format=duration', '-of', 'json', f], capture_output=True, text=True).stdout
    d = json.loads(r); return d['streams'][0]['width'], d['streams'][0]['height'], float(d['format']['duration'])
FN = {n['stem']: n for n in J(os.path.join(HERE, 'film_notes.jsonl'))}
F = []
for m in J('dvids_meta.jsonl') + J('dvids_meta2.jsonl'):
    if m['type'] != 'video': continue
    st = f"dvids_vid_{m['id']}"; f = f'src/film/{st}.mp4'
    if not os.path.exists(f) or any(x['stem'] == st for x in F): continue
    n = FN.get(st); w, h, d = probe(f)
    sheets = sorted(x for x in os.listdir('sheets') if x.startswith(st + '_'))
    F.append(dict(stem=st, group=n['group'] if n else 'G', file=f, title=m['title'], url=m['url'],
                  rights=f"DVIDS page licence line: \"{m['licence']}\" (US Navy/DoD video). Page: \"{esc(m['copyright_line'])[:140]}\"", date=m['date'],
                  shows=n['shows'] if n else 'NOT reviewed', not_shows=n['not_shows'] if n else 'NOT reviewed', source='DVIDS',
                  w=w, h=h, duration=round(d, 1), res=f"{w}x{h} (DVIDS progressive mp4, best rung of {'/'.join(m.get('ladder') or [])})",
                  illustrative=n.get('illustrative', '') if n else '',
                  windows=[dict(start=a, end=b, shows=s, note=no) for a, b, s, no in (n['w'] if n else [])], avoid=n['avoid'] if n else '',
                  status='reviewed on 1 s contact sheets (+4 s overviews)' if n and n['w'] else ('reviewed: no usable window' if n else 'NOT reviewed'), sheets=len(sheets)))
F.sort(key=lambda f: (f['group'], f['stem']))
json.dump(dict(photos=P, films=F, groups=GROUPS, film_groups=FG), open('footage.json', 'w'), indent=1)

mm = lambda s: f'{int(s // 60)}:{int(s % 60):02d}'
o = [open(os.path.join(HERE, 'list_head.md')).read(), '\n## Films\n']
for g in sorted(FG):
    it = [f for f in F if f['group'] == g]
    if not it: continue
    o.append(f'### Film group {g}: {FG[g]} ({len(it)})\n')
    for f in it:
        o.append(f"- `{f['stem']}` {esc(f['title'])} | {f['date']} | {f['res'].split(' ')[0]} | {mm(f['duration'])} | {f['url']} | rights: {esc(f['rights'])}")
        if f['illustrative']: o.append(f"  - **ILLUSTRATIVE:** {esc(f['illustrative'])}")
        o.append(f"  - shows: {esc(f['shows'])}"); o.append(f"  - does NOT show: {esc(f['not_shows'])}"); o.append(f"  - avoid: {esc(f['avoid'])}")
        for w in f['windows']: o.append(f"  - {mm(w['start'])}-{mm(w['end'])} ({w['start']}-{w['end']} s): {esc(w['shows'])}" + (f" [{esc(w['note'])}]" if w['note'] else ''))
    o.append('')
o.append('\n## Photos\n')
for g in sorted(GROUPS):
    it = [p for p in P if p['group'] == g]
    if not it: continue
    o.append(f'### {g}. {GROUPS[g]} ({len(it)})\n'); o.append('| stem | date | px | shows | does NOT show | record | rights |\n|---|---|---|---|---|---|---|')
    for p in it: o.append(f"| `{p['stem']}` | {esc(p['date'])} | {p['w']}x{p['h']}{' LOW' if p['res_flag'] else ''} | {esc(p['shows'])} | {esc(p['not_shows'])} | {p['url']} | {esc(p['rights'])} |")
    o.append('')
open('FOOTAGE_LIST.md', 'w').write('\n'.join(o))
tot = sum(w['end'] - w['start'] for f in F for w in f['windows'])
print(len(P), 'photos', len(F), 'films', 'usable window seconds', tot, {g: len([p for p in P if p['group'] == g]) for g in GROUPS})
