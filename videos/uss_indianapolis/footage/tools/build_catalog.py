#!/usr/bin/env python3
"""build_catalog.py - footage.json + FOOTAGE_LIST.md for the USS Indianapolis (CA-35) video (copied from the Cole tool, adapted).
Inputs (footage/): dvids_meta.jsonl (DVIDS stills/videos), nara_photos_meta.jsonl, nara_film_meta.jsonl, ia_meta.jsonl (archive.org copies
of NARA Navy films), commons_meta.jsonl, overrides.json (per-stem group/shows/not), tools/film_notes.jsonl (windows read from the contact
sheets), tools/list_head.md (head of the list)."""
import json, os, re, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); os.chdir(ROOT)
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
J = lambda f: [json.loads(l) for l in open(f)] if os.path.exists(f) else []
OV = json.load(open('overrides.json')) if os.path.exists('overrides.json') else {}
esc = lambda s: (s or '').replace('|', '/').replace('\n', ' ').replace('\r', ' ')
GROUPS = {'A': 'The ship 1931-1945: launch, the 1930s (FDR cruise), wartime, the last photos off Mare Island (10-12 Jul 1945), plans',
          'B': 'Spruance flagship 1944-45: admirals and staff aboard, Saipan',
          'C': 'The rescue: PBY / Lt Marks, rescue ships (Cecil J. Doyle, Bassett, Ringness), patrol planes',
          'D': 'Survivors: Peleliu hospital, USS Tranquillity, Guam (Aug 1945) - living survivors only',
          'E': 'Capt Charles B. McVay III and the court-martial; Cdr Mochitsura Hashimoto',
          'F': 'I-58 and Japanese submarines',
          'G': 'Tinian 1945: Little Boy, Enola Gay, 509th, North Field, Project Alberta',
          'H': 'Sister and class ships: USS Portland (CA-33), Northampton class (ILLUSTRATIVE)',
          'I': 'Memory: survivors later, memorials, Harold Bray, USS Indianapolis (LCS 17) 2019-2025'}
FG = {'A': 'INDIANAPOLIS HERSELF ON FILM (1944-45 Navy film)', 'B': 'The rescue at sea, Aug 1945 (real Navy film, mixed reel)',
      'C': 'Survivors reach Peleliu and Guam, Aug 1945 (real Navy film)',
      'D': 'Sister ships and the Pacific war 1944-45 (Portland, Chester; bombardments) - ILLUSTRATIVE unless stated',
      'E': 'Survivors remember (official Navy / NHHC / USMC video 2015-2026)', 'F': 'USS Indianapolis (LCS 17) and memorial ceremonies 2019-2022',
      'G': 'Submarines and torpedoes (ILLUSTRATIVE: I-400, US subs, torpedo tests)', 'H': 'Tinian, B-29s, Enola Gay (1945)',
      'I': 'Flying boats and air-sea rescue (ILLUSTRATIVE: PBM, PBY 1942-45)', 'J': 'The sea today and other ILLUSTRATIVE b-roll'}

def gmap(stem, text, date):
    o = OV.get(stem, {})
    if o.get('group'): return o['group']
    T = (text or '').lower()
    if re.search(r'lcs[ -]?17|memorial|anniversary|bray|reunion|commission(ed|ing)|bunai|mabus|wreath', T): return 'I'
    if re.search(r'i-58|i-53|japanese submarine|ijn ss|torpedo ?room', T): return 'F'
    if re.search(r'hashimoto|mcvay|court', T): return 'E'
    if re.search(r'enola|little ?boy|tinian|b-29|509th|alberta|ashworth|north field|assembly building', T): return 'G'
    if re.search(r'portland|northampton|louisville|chester', T): return 'H'
    if re.search(r'tranquil|survivor|ambulance|peleliu|hospital', T): return 'D'
    if re.search(r'doyle|bassett|ringness|pby|catalina|ventura|pv-1|marks', T): return 'C'
    if re.search(r'spruance|nimitz|mitscher|saipan|lvt', T): return 'B'
    return 'A'

NOTG = {'H': 'ILLUSTRATIVE: a sister/class ship, NOT Indianapolis', 'F': 'Japanese submarine as captioned; I-58 itself only where the title says so',
        'C': 'Rescue ships/aircraft as captioned; not the rescue itself unless stated', 'G': 'Tinian / the bomb - not Indianapolis'}
P = []
def addphoto(**k):
    f = k['file']
    if not os.path.exists(f): return
    im = Image.open(f); k['w'], k['h'] = im.size; k['res_flag'] = 'low' if max(im.size) < 1080 else ''
    o = OV.get(k['stem'], {})
    if o.get('shows'): k['shows'] = o['shows']
    if o.get('not'): k['not_shows'] = o['not']
    if not k.get('not_shows'): k['not_shows'] = NOTG.get(k['group'], '')
    P.append(k)

for m in J('dvids_meta.jsonl'):
    if m['type'] != 'image': continue
    st = f"dvids_img_{m['id']}"; t = m['title'] + '. ' + m['desc']
    addphoto(stem=st, group=gmap(st, t, m['date']), file=f'src/photos/{st}.jpg', title=m['title'], url=m['url'],
             rights=f"DVIDS page licence line: \"{m['licence']}\" (US Navy/DoD work). Page: \"{esc(m['copyright_line'])[:150]}\"",
             date=m['date'], shows='DVIDS caption: ' + esc(m['desc'])[:420], not_shows='Modern (2018-2025) event, not 1945', source='DVIDS',
             orig_px=m['resolution_page'], got='2000 px wide DVIDS CDN copy (original needs a login)')
for m in J('nara_photos_meta.jsonl'):
    d = (m.get('date') or [''])[0] if isinstance(m.get('date'), list) else (m.get('date') or '')
    st = m['stem']; t = m['title'] + ' ' + (m.get('note') or '') + ' ' + str(m.get('local'))
    rg = {'19': 'RG 19 Bureau of Ships', '80': 'RG 80 Navy Dept (80-G)', '77': 'RG 77 Chief of Engineers (Manhattan Project, 77-BT)', '342': 'RG 342 USAF',
          '61': 'NARA still', '428': 'RG 428 Navy'}.get(str(m.get('local') or '').split('-')[0], 'FDR Library / NARA')
    addphoto(stem=st, group=gmap(st, t, d), file=m['file'], title=f"{m['local']}: {m['title']}", url='https://catalog.archives.gov/id/' + str(m['naId']),
             rights='NARA useRestriction: ' + json.dumps(m['use']) + f' ({rg}; US federal work)', date=d or '',
             shows='NARA: ' + esc(m['title'])[:200] + '. ' + esc(m.get('note'))[:260], not_shows='', source='NARA catalog',
             orig_px='NARA master (capped to 3840 px long side)', got='')
for m in J('commons_meta.jsonl'):
    if 'file' not in m: continue
    st = m['stem']; t = m['title'][5:]
    lic = ', '.join(m.get('pdcats') or [])
    addphoto(stem=st, group=gmap(st, t + ' ' + m.get('desc', ''), m.get('date', '')), file=m['file'], title=t, url=m['url'],
             rights=f"Wikimedia Commons licence: {lic}. Licence text: \"{esc(m.get('licence'))[:200]}\" Source field: {esc(m.get('source'))[:140]}",
             date=esc(m.get('date', ''))[:60], shows='Commons description: ' + esc(m.get('desc'))[:380], not_shows='',
             source='Wikimedia Commons' + (' (CC: credit author, share-alike)' if 'CC-BY' in lic else ''),
             orig_px=f"{m.get('w')}x{m.get('h')}", got=f"{m.get('out_w')}x{m.get('out_h')} (Commons thumbnail; originals answer HTTP 429)")
P = list({p['stem']: p for p in P}.values())  # same stem twice (Commons title collisions) -> keep the last
P.sort(key=lambda p: (p['group'], p['stem']))

def probe(f):
    r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height:format=duration', '-of', 'json', f], capture_output=True, text=True).stdout
    d = json.loads(r); return d['streams'][0]['width'], d['streams'][0]['height'], float(d['format']['duration'])
FN = {}
for n in J(os.path.join(HERE, 'film_notes.jsonl')): FN[n['stem']] = n
NARA_STATUS = {'79046': 'Unrestricted', '77170': 'Undetermined', '80021': 'Undetermined', '80058': 'Undetermined', '77228': 'Undetermined', '79134': 'Undetermined', '79048': 'Restricted - Possibly', '2519033': 'Restricted - Possibly', '88425': 'Undetermined', '76499': 'Undetermined',
               '77289': 'Undetermined', '77402': 'Undetermined', '78599': 'Unrestricted'}
F = []
def addfilm(st, f, title, url, rights, date, src, resnote):
    if not os.path.exists(f) or any(x['stem'] == st for x in F): return
    n = FN.get(st); w, h, d = probe(f)
    F.append(dict(stem=st, group=n['group'] if n else 'J', file=f, title=title, url=url, rights=rights, date=date,
                  shows=n['shows'] if n else 'NOT reviewed', not_shows=n['not_shows'] if n else 'NOT reviewed', source=src,
                  w=w, h=h, duration=round(d, 1), res=f"{w}x{h} ({resnote})", illustrative=n.get('illustrative', '') if n else '',
                  windows=[dict(start=a, end=b, shows=s, note=no) for a, b, s, no in (n['w'] if n else [])], avoid=n['avoid'] if n else '',
                  status=('reviewed on 4 s overview sheets (1 s sheets in sheets/)' if n and n['w'] else ('reviewed: NO usable window' if n else 'NOT reviewed'))))
for m in J('dvids_meta.jsonl'):
    if m['type'] != 'video': continue
    st = f"dvids_vid_{m['id']}"
    addfilm(st, f'src/film/{st}.mp4', m['title'], m['url'], f"DVIDS page licence line: \"{m['licence']}\". Page: \"{esc(m['copyright_line'])[:140]}\"",
            m['date'], 'DVIDS', 'DVIDS progressive mp4, best rung of ' + '/'.join(m.get('ladder') or []))
for m in J('nara_film_meta.jsonl'):
    d = (m.get('date') or [''])[0] if isinstance(m.get('date'), list) else ''
    addfilm(m['stem'], m['file'], f"{m['local']}: {m['title']}", 'https://catalog.archives.gov/id/' + str(m['naId']),
            'NARA useRestriction: ' + json.dumps(m['use']) + ' - RG 428 = US Navy Naval Photographic Center film, a US federal work (no copyright claim in the record)',
            d or '', 'NARA catalog (mopix 428-NPC)', 'NARA access mp4, SD transfer')
for m in J('ia_meta.jsonl'):
    nid = re.search(r'description/(\d+)', m.get('description') or '') or re.search(r'catalog.archives.gov/id/(\d+)', m.get('description') or '')
    nid = nid.group(1) if nid else ''
    addfilm(m['stem'], m['file'], f"{m['title']} (archive.org {m['id']})", m['url'],
            f"archive.org licenseurl: {m.get('licenseurl')} (Public Domain Mark); creator: {m.get('creator')}; copy of NARA {nid} (useRestriction status: {NARA_STATUS.get(nid, 'not checked')}); US Navy / US gov film" +
            (' - RIGHTS DOUBT: NARA flags \"Restricted - Possibly\" (copyright); ask before use' if NARA_STATUS.get(nid) == 'Restricted - Possibly' else ''),
            str(m.get('date') or ''), 'Internet Archive (wwIIarchive collection, NARA transfer)', f"IA file {m['src_file']} (re-encoded to H.264 mp4 if .mov)")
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
        if not f['windows']: o.append('  - **no usable window** (see does NOT show)')
    o.append('')
o.append('\n## Photos\n')
for g in sorted(GROUPS):
    it = [p for p in P if p['group'] == g]
    if not it: continue
    o.append(f'### {g}. {GROUPS[g]} ({len(it)})\n'); o.append('| stem | date | got px (orig) | shows | does NOT show | record | rights |\n|---|---|---|---|---|---|---|')
    for p in it: o.append(f"| `{p['stem']}` | {esc(p['date'])} | {p['w']}x{p['h']}{' LOW' if p['res_flag'] else ''} ({esc(p.get('orig_px',''))}) | {esc(p['shows'])} | {esc(p['not_shows'])} | {p['url']} | {esc(p['rights'])} |")
    o.append('')
open('FOOTAGE_LIST.md', 'w').write('\n'.join(o))
tot = sum(w['end'] - w['start'] for f in F for w in f['windows'])
print(len(P), 'photos', len(F), 'films', 'usable window seconds', tot, {g: len([p for p in P if p['group'] == g]) for g in GROUPS}, {g: len([f for f in F if f['group'] == g]) for g in FG})
