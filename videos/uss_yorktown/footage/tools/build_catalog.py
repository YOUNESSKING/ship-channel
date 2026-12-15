#!/usr/bin/env python3
"""build_catalog.py - footage.json + FOOTAGE_LIST.md for the USS Yorktown (CV-5) video (copied from the Indianapolis tool, adapted).
Inputs (footage/): nara_photos_meta.jsonl, nara_film_meta.jsonl, ia_meta.jsonl (archive.org copies of NARA Navy films),
commons_meta.jsonl, dvids_meta.jsonl (none used yet), overrides.json (per-stem group/shows/not), tools/film_notes.jsonl
(windows read from the contact sheets), tools/list_head.md (head of the list)."""
import json, os, re, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); os.chdir(ROOT)
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
J = lambda f: [json.loads(l) for l in open(f)] if os.path.exists(f) else []
OV = json.load(open('overrides.json')) if os.path.exists('overrides.json') else {}
esc = lambda s: (s or '').replace('|', '/').replace('\n', ' ').replace('\r', ' ')
GROUPS = {'A': 'Yorktown before the war 1936-1941: launch and christening, fitting out, trials, commissioning, at sea, plans',
          'B': 'Early 1942 and the Coral Sea (Feb-May 1942): raids, Coral Sea operations, the 8 May bomb damage',
          'C': 'Pearl Harbor 27-30 May 1942: return in whites, Dry Dock No. 1, the 72-hour repair',
          'D': 'Midway, 4 June 1942: morning strike, the noon dive-bomber hits, smoke, the afternoon torpedo hits',
          'E': 'Listing and abandoned (4 Jun), survivors, Hammann alongside and both torpedoed (6 Jun), the sinking (7 Jun)',
          'F': 'USS Hammann (DD-412)',
          'G': 'People: Capt Elliott Buckmaster, RAdm Frank Jack Fletcher, aviators',
          'H': 'The Japanese side: Hiryu, submarine I-168 (ex I-68), Japanese aircraft',
          'I': 'Sister ships and other US ships of Coral Sea / Midway (ILLUSTRATIVE unless Yorktown is in frame)',
          'J': 'Maps, charts, dioramas and Midway Atoll / Papahanaumokuakea today (NOAA / USFWS)'}
FG = {'A': 'YORKTOWN UNDER ATTACK AT MIDWAY ON FILM (burning carrier, torpedo attack)',
      'B': "John Ford's 'The Battle of Midway' (1942) and Midway island under attack",
      'C': 'Carrier operations 1942 - Yorktown-class stand-ins, SBD/TBD/F4F (ILLUSTRATIVE unless stated)',
      'D': 'Pearl Harbor and Oahu 1942 (Navy Yard, salvage) - ILLUSTRATIVE',
      'E': 'Yorktown herself before Midway on film', 'F': 'Damage control and other ILLUSTRATIVE b-roll',
      'G': 'Maps and animated charts (Navy training film)', 'H': 'Awards and people'}

def gmap(stem, text, date):
    o = OV.get(stem, {})
    if o.get('group'): return o['group']
    T = (text or '').lower()
    if re.search(r'diorama|map|chart|atoll|papahanaumokuakea|pmnm|satellite', T): return 'J'
    if re.search(r'hiryu|i-68|i-168|japanese submarine|b5n|type 97', T): return 'H'
    if re.search(r'hammann', T) and not re.search(r'yorktown', T): return 'F'
    if re.search(r'buckmaster|fletcher', T): return 'G'
    if re.search(r'abandon|listing|lists heavily|sinking|survivor|hammann|benham|fulton', T): return 'E'
    if re.search(r'midway|4 june 1942|hiryu', T) and re.search(r'yorktown', T): return 'D'
    if re.search(r'dry dock|drydock|27 may 1942|returns to pearl', T): return 'C'
    if re.search(r'coral sea|1942', T) and re.search(r'yorktown', T): return 'B'
    if re.search(r'lexington|enterprise|hornet|astoria|portland|pensacola', T): return 'I'
    return 'A'

NOTG = {'I': 'ILLUSTRATIVE: another US ship, NOT Yorktown (unless the caption says she is in frame)',
        'H': 'Japanese side as captioned', 'F': 'Hammann alone, not Yorktown',
        'J': 'Map/chart/diorama or modern view - not a wartime photograph of Yorktown'}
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
    rg = {'19': 'RG 19 Bureau of Ships', '80': 'RG 80 Navy Dept (80-G)', '342': 'RG 342 USAF',
          '428': 'RG 428 Navy'}.get(str(m.get('local') or '').split('-')[0], 'NARA (series in the record)')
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
NARA_STATUS = {'13196': 'not checked (FedFlix transfer of 80-MN-9168; IA licence publicdomain)', '79082': 'Undetermined', '79083': 'Undetermined', '79084': 'Undetermined',
               '76877': 'Undetermined', '76254': 'Undetermined', '76520': 'Undetermined', '80317': 'Undetermined', '77150': 'Undetermined',
               '804?': 'not matched (NARA 428-NPC-804 is a different film today; IA description is the Doolittle-raid reel)'}
IA_NID = {'NPC-11587': '79082', 'NPC-11588': '79083', 'NPC-11589': '79084', 'NPC-3641': '76877', 'NPC-1907': '76254', 'NPC-2704': '76520',
          'NPC-16148': '80317', 'NPC-4534': '77150', 'NPC-804': '804?', 'gov.archives.arc.13196': '13196'}  # checked 2026-12-15 by local id 428-NPC-<n>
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
            'NARA useRestriction: ' + json.dumps(m['use']) + ' - RG 428 = US Navy Naval Photographic Center film, a US federal work (no copyright claim in the record)' +
            (' - RIGHTS DOUBT: NARA flags "Restricted - Possibly" (probably a blanket flag; ask the owner before use)' if (m.get('use') or {}).get('status') == 'Restricted - Possibly' else ''),
            d or '', 'NARA catalog (mopix 428-NPC)', 'NARA access mp4')
for m in J('ia_meta.jsonl'):
    nid = re.search(r'description/(\d+)', m.get('description') or '') or re.search(r'catalog.archives.gov/id/(\d+)', m.get('description') or '')
    nid = nid.group(1) if nid else IA_NID.get(m['id'], '')
    addfilm(m['stem'], m['file'], f"{m['title']} (archive.org {m['id']})", m['url'],
            f"archive.org licenseurl: {m.get('licenseurl')}; creator: {m.get('creator')}; copy of NARA {nid} (useRestriction status: {NARA_STATUS.get(nid, 'not checked')}); US Navy / US gov film" +
            (' - RIGHTS DOUBT: NARA flags \"Restricted - Possibly\" (copyright); ask before use' if NARA_STATUS.get(nid) == 'Restricted - Possibly' else ''),
            str(m.get('date') or ''), 'Internet Archive (' + ', '.join(m.get('collection') or [])[:60] + '; NARA transfer)', f"IA file {m['src_file']} (re-encoded to H.264 mp4 if .mov)")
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
