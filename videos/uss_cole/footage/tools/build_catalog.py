#!/usr/bin/env python3
"""build_catalog.py - footage.json + FOOTAGE_LIST.md for the USS Maine (1889-1912) video.
Adapted from videos/uss_iowa/footage/tools/build_catalog.py (same schema: photos[] {stem,group,file,title,url,rights,date,shows,not_shows,source,w,h,res_flag};
films[] {... windows:[{start,end,shows,note}], illustrative}; groups; film_groups).
Inputs (footage/): meta_[A-I].jsonl (LoC stills via tools/loc_get.py), nara_photos_meta.jsonl, nara_plans_meta.jsonl, commons_meta.jsonl,
loc_films_meta.jsonl, overrides.json ({stem: {shows, not, group, date, drop}}), tools/film_notes.jsonl (windows from the contact sheets),
tools/list_head.md (hand-written head), tools/list_tail.md (optional)."""
import json, os, re, subprocess, glob
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); os.chdir(ROOT)
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
J = lambda f: [json.loads(l) for l in open(f) if l.strip()] if os.path.exists(f) else []
CROPS = json.load(open('tools/crops.json')) if os.path.exists('tools/crops.json') else {}
OV = json.load(open('overrides.json')) if os.path.exists('overrides.json') else {}
esc = lambda s: (s or '').replace('|', '/').replace('\n', ' ').replace('\r', ' ')
rel = lambda f: os.path.relpath(os.path.abspath(f), ROOT)
lst = lambda v: '; '.join(v) if isinstance(v, list) else (v or '')
GROUPS = {'A': 'The ship before 1898 (launch 1889/90, New York 1895-97, crew and life aboard)',
          'B': 'Havana, January-February 1898 (arrival 25 Jan, Sigsbee, the harbour, Morro Castle)',
          'C': 'The wreck 1898-1910 and the divers (Havana harbour, stereographs, the rusting mast and superstructure)',
          'D': 'Funeral and aftermath 1898-99 (Havana and Key West burials, court of inquiry, Arlington reburial 1899)',
          'E': 'War fever, the press and the war of 1898 (front pages, "Remember the Maine", prints)',
          'F': 'Cofferdam and raising 1910-12 (Army Corps of Engineers)',
          'G': 'Scuttling 16 March 1912 and the 1912 funerals (Havana, Washington)',
          'H': 'Memorials and today (Arlington mast, Annapolis foremast, New York 1913, Key West, Havana)',
          'I': 'Plans, charts and documents (Navy plans RG 19, telegram, harbour chart)'}
FG = {'A': 'THE MAINE ON FILM 1898 (Edison: the wreck, the burial, Sigsbee)', 'B': 'Havana harbour and Morro Castle 1898-99',
      'C': 'War fever 1898: fleet, troops, transports (ILLUSTRATIVE for the war the Maine started)', 'D': 'Other'}
NOTS = {'A': 'Before 1898: not the explosion, not Havana', 'B': 'Before the explosion', 'C': 'The wreck after the explosion; not the explosion itself (no photo of the blast exists)',
        'D': '', 'E': 'Press art / propaganda / other ships: not a photo of the Maine event', 'F': '1910-12 salvage, not 1898',
        'G': '', 'H': 'Memorial, not the ship', 'I': 'A drawing/document, not a photograph'}
NG = {}   # NARA naId -> group
for g, ids in {'A': '496080595 353696456 353696544 353696637 496080589 496080591 496080585',
               'B': '494088072 531001 405228537 405228070 505633233',
               'C': '512929 512947 496080593 155823031 505633231 505633229 505633235 405228078',
               'D': '329587585 313148690', 'E': '505633237',
               'F': '405223297 405223295 405228084 405227743 405228080 405228082 405228094 405228092 311003283',
               'G': '405228086 405228090 405227745 513477', 'H': '405225474 405225472 6491198', 'I': '300266'}.items():
    for i in ids.split(): NG[i] = g

P = []
def addphoto(**k):
    f = k['file']
    if not os.path.exists(f): return
    o = OV.get(k['stem'], {})
    if o.get('drop'): return
    im = Image.open(f); k['w'], k['h'] = im.size; k['file'] = rel(f)
    k['res_flag'] = '' if max(im.size) >= 1600 else f'UNDER 1600 px (long side {max(im.size)})'
    if im.size[0] / im.size[1] > 3: k['res_flag'] = (k['res_flag'] + '; ' if k['res_flag'] else '') + f'PANORAMA STRIP {im.size[0]}x{im.size[1]} (native height; pan, do not fill-frame)'
    cf = f"src/photos/{k['stem']}_c.jpg"
    if k['stem'] in CROPS: k['crop'] = CROPS[k['stem']]['crop']; k['stereo'] = CROPS[k['stem']].get('stereo', False)
    if os.path.exists(cf):
        k['clean_file'] = cf; k['clean_px'] = 'x'.join(map(str, Image.open(cf).size))
    for a, b in (('shows', 'shows'), ('not', 'not_shows'), ('group', 'group'), ('date', 'date'), ('title', 'title')):
        if o.get(a): k[b] = o[a]
    P.append(k)

seen = set()
for mf in sorted(glob.glob('meta_[A-I].jsonl')):
    for m in J(mf):
        if m['stem'] in seen: continue
        seen.add(m['stem'])
        cont = lst(m.get('contributors'))
        r = lst(m.get('rights')) or 'No rights statement on the record'
        addphoto(stem=m['stem'], group=m['group'], file=m['file'], title=m['title'] or '', url=m['url'],
                 rights=f'LoC rights advisory: "{esc(r)[:220]}" Published {m.get("date")}: public domain in the US by age (published before 1931).',
                 date=m.get('date') or '', shows='LoC title: ' + esc(m['title']) + ('. Notes: ' + esc(lst(m.get('notes')))[:300] if m.get('notes') else ''),
                 not_shows=NOTS.get(m['group'], ''), source='Library of Congress P&P' + (f' ({esc(cont)[:80]})' if cont else ''), src_file=m.get('src_url'))
for mf, plans in (('nara_photos_meta.jsonl', False), ('nara_plans_meta.jsonl', True)):
    for m in J(mf):
        nid = str(m['naId']); d = (m.get('date') or [''])[0] if isinstance(m.get('date'), list) else (m.get('date') or '')
        g = 'I' if plans else NG.get(nid, 'C'); loc = m.get('local') or ''
        rg = (re.match(r'(\d+)-', str(loc)) or [None, '19' if plans else ''])[1]
        addphoto(stem=m['stem'], group=g, file=m['file'], title=f"{loc + ': ' if loc else ''}{m['title']}"[:300], url='https://catalog.archives.gov/id/' + nid,
                 rights='NARA useRestriction: ' + json.dumps(m['use']) + ('; US Navy Bureau of Construction and Repair plan (RG 19), federal work' if plans else ''),
                 date=d or '', shows='NARA: ' + esc(m['title']) + ('. ' + esc(m.get('note'))[:300] if m.get('note') else ''),
                 not_shows=NOTS.get(g, ''), source=f'NARA RG {rg}' if rg else 'NARA')
AUTH = json.load(open(os.path.join(HERE, 'cc_authors.json'))) if os.path.exists(os.path.join(HERE, 'cc_authors.json')) else {}
for m in J('commons_meta.jsonl'):
    t = m['title'][5:]; lic = m.get('licence') or ', '.join(m.get('pdcats', [])[:3]); au = AUTH.get(m['stem'], '') or m.get('artist', '')
    g = OV.get(m['stem'], {}).get('group', 'H')
    addphoto(stem=m['stem'], group=g, file=m['file'], title=t, url=m.get('page') or m.get('url'),
             rights=f"Commons licence: {lic}." + (f" Author: {esc(au)[:80]} (credit required)." if au and 'CC' in lic.upper() else '') + f" Source field: {esc(m.get('credit') or m.get('source'))[:140]}",
             date=esc(m.get('date', ''))[:40], shows='Commons: ' + t + ('. ' + esc(m.get('desc'))[:260] if m.get('desc') else ''),
             not_shows=NOTS.get(g, ''), source='Wikimedia Commons' + (' (CC BY/BY-SA: attribution required)' if 'CC' in lic.upper() and 'CC0' not in lic.upper() else ''))
P.sort(key=lambda p: (p['group'], p['stem']))

def probe(f):
    r = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height,codec_name:format=duration', '-of', 'json', f], capture_output=True, text=True).stdout
    d = json.loads(r); return d['streams'][0]['width'], d['streams'][0]['height'], float(d['format']['duration']), d['streams'][0]['codec_name']
FN = {n['stem']: n for n in J(os.path.join(HERE, 'film_notes.jsonl'))}
F = []
for m in J('loc_films_meta.jsonl'):
    stem = m['stem']
    if not os.path.exists(m['file']) or any(f['stem'] == stem for f in F): continue
    n = FN.get(stem)
    try: w, h, d, codec = probe(m['file'])
    except Exception: continue
    sheets = sorted(x for x in os.listdir('sheets') if x.startswith(stem + '_')) if os.path.isdir('sheets') else []
    r = lst(m.get('rights')) or 'no rights statement on the record'
    F.append(dict(stem=stem, group=n['group'] if n else 'D', file=rel(m['file']), title=m['title'], url=m['url'],
                  rights=f'LoC rights advisory: "{esc(r)[:200]}" Paper Print Collection / {lst(m.get("contributors"))[:80]}; copyrighted {m.get("date")} and long expired: public domain in the US (published before 1931).',
                  date=(n or {}).get('date') or m.get('date') or '', shows=n['shows'] if n else 'Not reviewed yet: title only. LoC summary: ' + esc(lst(m.get('summary')))[:300],
                  not_shows=n['not_shows'] if n else 'Not reviewed yet', source='Library of Congress (Paper Print Collection, MBRS)',
                  w=w, h=h, duration=round(d, 1), res=f"{w}x{h} ({codec}, LoC .mov master, the largest file offered; an mp4 access copy also exists)",
                  illustrative=(n or {}).get('illustrative', ''), windows=[dict(start=a, end=b, shows=s, note=no) for a, b, s, no in (n['w'] if n else [])],
                  avoid=(n or {}).get('avoid', ''), status=(n or {}).get('status', 'NOT reviewed'), sheets=sheets, summary=esc(lst(m.get('summary')))[:600]))
F.sort(key=lambda f: (f['group'], f['stem']))
json.dump(dict(photos=P, films=F, groups=GROUPS, film_groups=FG), open('footage.json', 'w'), indent=1)

mm = lambda s: f'{int(s // 60)}:{int(s % 60):02d}'
o = [open(os.path.join(HERE, 'list_head.md')).read() if os.path.exists(os.path.join(HERE, 'list_head.md')) else '# USS Maine - footage list (draft)\n', '\n## Films\n']
for g in sorted(FG):
    it = [f for f in F if f['group'] == g]
    if not it: continue
    o.append(f'### Film group {g}: {FG[g]} ({len(it)})\n')
    for f in it:
        o.append(f"#### `{f['stem']}`: {esc(f['title'])}")
        o.append(f"- file `{f['file']}`, {f['res']}, {mm(f['duration'])} ({f['duration']} s), date {esc(f['date'])}; record {f['url']}")
        if f['illustrative']: o.append(f"- **ILLUSTRATIVE:** {esc(f['illustrative'])}")
        o.append(f"- rights: {esc(f['rights'])}"); o.append(f"- shows: {esc(f['shows'])}"); o.append(f"- does NOT show: {esc(f['not_shows'])}")
        o.append(f"- avoid: {esc(f['avoid'])}; status: {f['status']}; sheets: {len(f['sheets'])} (`sheets/{f['stem']}_NN.jpg`)")
        if f['windows']:
            o.append('- windows (seconds from file start):')
            for w in f['windows']: o.append(f"  - {w['start']}-{w['end']} s: {esc(w['shows'])}" + (f" [{esc(w['note'])}]" if w['note'] else ''))
        o.append('')
o.append('\n## Photos, prints and plans\n')
for g in sorted(GROUPS):
    it = [p for p in P if p['group'] == g]
    if not it: continue
    o.append(f'### {g}. {GROUPS[g]} ({len(it)})\n'); o.append('| stem | date | px | shows | does NOT show | record | rights |\n|---|---|---|---|---|---|---|')
    for p in it: o.append(f"| `{p['stem']}`{' (clean crop `' + p['clean_file'].split('/')[-1] + '` ' + p['clean_px'] + ')' if p.get('clean_file') else ''} | {esc(p['date'])} | {p['w']}x{p['h']}{' **' + p['res_flag'] + '**' if p['res_flag'] else ''} | {esc(p['shows'])} | {esc(p['not_shows'])} | {p['url']} | {esc(p['rights'])} |")
    o.append('')
tl = os.path.join(HERE, 'list_tail.md')
if os.path.exists(tl): o.append(open(tl).read())
open('FOOTAGE_LIST.md', 'w').write('\n'.join(o)); print(len(P), 'photos', len(F), 'films', sum(1 for p in P if p['res_flag']), 'photos under 1600 px')
