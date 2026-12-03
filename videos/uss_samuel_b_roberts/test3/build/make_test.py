"""3-minute test (2026-12-02): shot lists for the new-gate script (script/NARRATION_test3min.txt) with the visual tricks v2
(STYLE_LOCK 3: label on every archive shot, number cards, timeline_bar + callback, doc_quote, moving maps). Reuses the v2 segments
(full/segments) and copies the approved v2 gauges / number cards. Writes test3/chapter/c01.json, c02.json.
Each shot: (anchor phrase, kind, clip, extra). The cut lands 0.12 s before the first word of the anchor phrase."""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); T3 = os.path.dirname(HERE); FULL = os.path.join(T3, '..', 'full')
W = json.load(open(os.path.join(HERE, 'words.json'))); CH = json.load(open(os.path.join(T3, 'chapters.json')))['chapters']
norm = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())
OLD = {}
for k in ('c01', 'c02', 'c03', 'c04'):
    for s in json.load(open(os.path.join(FULL, 'chapter', k + '.json')))['shots']: OLD[(k, s['id'])] = s
_SEG = json.load(open(os.path.join(FULL, 'build', 'segments.json')))
SEGDUR = {s['file']: s['dur'] for s in _SEG}
LABELLED = {s['file'] for s in _SEG if s.get('label')}   # v2 caption burned into the clip: never add a second label
DOC = '../../footage/src/photos/nara_78682556_p14.jpg'
OFF_SAMAR = 'OFF SAMAR · 25 OCT 1944'

# segments whose v2 caption is burned in (bottom left): never add a second label on top
BAKED = {'p_c01_s02', 'p_c01_s10', 'p_c01_s11', 'p_c01_s12', 'p_c01_s14', 'p_c01_s15', 'p_c01_s16', 'p_c02_s06', 'p_c02_s07', 'p_c02_s08', 'p_c02_s13',
         'p_c02_s18', 'p_c02_s19', 'p_c02_s20', 'p_c02_s22', 'p_c02_s23', 'p_c02_s32', 'p_c03_s08', 'p_c03_s11', 'p_c04_s03', 'p_c04_s08', 'p_c04_s11', 'p_c04_s22', 'p_c08_s15'}
def photo(f, tag):
    d = dict(template='clip_plain', variant='push', clip={'file': f, 'push': None}, params={})
    if f[:-4] not in BAKED: d['tag'] = tag
    return d
def film(f, tag): return photo(f, tag)
def mp(f): return dict(template='map_clip', variant='baked', clip={'file': f, 'push': None}, params={})
def old(k, i, **chg):
    s = json.loads(json.dumps(OLD[(k, i)])); s.pop('id'); s.pop('start')
    for a, b in chg.items():
        if a == 'params': s['params'].update(b)
        else: s[a] = b
    return s
def lt(f, kicker, text, at, tag=None):
    d = dict(template='lower_third', variant='kicker_line', clip={'file': f, 'push': None}, params={'kicker': kicker, 'text': text, 'at': at})
    if tag: d['tag'] = tag
    return d
def card(f, kicker, text, at):
    return dict(template='text_card', variant='line', card=True, card_bg=True, clip={'file': f, 'push': None}, params={'kicker': kicker, 'text': text, 'at': at, 'kicker_at': 0.15})
def num(f, kicker, number, at, unit=None, tag=None, sub=None):
    p = {'kicker': kicker, 'number': number, 'number_at': at}
    if unit: p['unit'] = unit
    if sub: p['subline'] = sub
    d = dict(template='number_clip', variant='right', clip={'file': f, 'push': None}, params=p)
    if tag: d['tag'] = tag
    return d
NOAA = 'ILLUSTRATIVE · NOAA OCEAN EXPLORATION · DEEP SEA, NOT THE WRECK'

SHOTS = {
 'c01': [
  ('Almost twenty', mp('m_c01_open.mp4')),
  ('a small American warship', photo('p_c01_s10.mp4', 'USS SAMUEL B. ROBERTS · OFF BOSTON, JUNE 1944')),
  ('in total darkness', film('f_c07_s09.mp4', NOAA)),
  ('Her hull is broken', lt('p_c02_s26.mp4', '2022 DIVES', 'BROKEN IN TWO', '@broken', tag='JOHN C. BUTLER-CLASS PLAN · 1944')),
  ('Her number', num('p_c01_s13.mp4', 'HULL NUMBER', '413', '@four', tag='USS SAMUEL B. ROBERTS · OCT 1944')),
  ('Her depth charges', lt('p_c03_s03.mp4', '2022 DIVES', 'DEPTH CHARGES STILL IN THE RACKS', '@still', tag='JOHN C. BUTLER-CLASS PLAN · 1944')),
  ('And her torpedo launcher', dict(template='number_clip', variant='strike_swap', clip={'file': 'f_c07_s29.mp4', 'push': None}, tag=NOAA,
        params={'lead1': 'HER TORPEDO LAUNCHER', 'lead2': 'THE TORPEDOES', 'old': '3', 'new': 'GONE', 'show_at': '@torpedo', 'swap_at': '@The', 'strike_at': '@gone'})),
  ('She is the deepest', old('c01', 's05')),
  ('Nearly twice', old('c01', 's06')),
  ('But that is not', photo('p_c01_s12.mp4', '')),
  ('The strange part is', photo('p_c01_s15.mp4', 'USS ST. LO EXPLODES · ' + OFF_SAMAR)),
  ('how she got there', mp('m_c01_where.mp4')),
  ('She was built to chase', photo('p_c01_s14.mp4', 'LAUNCHED · HOUSTON, 20 JAN 1944')),
  ('And on one October', dict(template='timeline_bar', variant='top', clip={'file': 'p_c02_s25.mp4', 'push': None}, tag='USS FANSHAW BAY UNDER FIRE · ' + OFF_SAMAR,
        params={'span': [1941, 1945], 'ticks': [1941, 1942, 1943, 1944, 1945], 'from': 1941, 'mark': 1944.82, 'label': '25 OCT 1944', 'at': '@October-0.2'})),
  ('her captain turned', photo('p_c02_s13.mp4', 'JAPANESE CENTER FORCE · BRUNEI, 22 OCT 1944')),
  ('the biggest battleship', photo('p_c02_s21.mp4', 'YAMATO · ' + OFF_SAMAR)),
  ('and told his crew', photo('p_c08_s15.mp4', '')),
  ('So how does', mp('m_c07_deep.mp4')),
  ('Most people who', photo('p_c04_s22.mp4', 'JAPANESE HEAVY CRUISER HAGURO · 1936')),
  ('Her torpedoes hit', photo('p_c04_s24.mp4', 'HEAVY CRUISER CHOKAI · 1939')),
  ('Almost nobody', card('p_c04_s27.mp4', 'THE TORPEDO HIT ON CHOKAI', 'DISPUTED', '@never')),
  ('Remember those', dict(template='number_clip', variant='center_bars', clip={'file': 'f_c07_s43.mp4', 'push': None}, tag=NOAA,
        params={'kicker': 'REMEMBER', 'number': '3', 'unit': 'torpedoes', 'number_at': '@three', 'subline': 'the key to this story', 'subline_at': '@key'})),
 ],
 'c02': [
  ('Dawn, on the', dict(template='timeline_bar', variant='top', clip={'file': 'p_c02_s04.mp4', 'push': None}, tag='USS GAMBIER BAY AND ESCORTS MAKING SMOKE · ' + OFF_SAMAR,
        params={'span': [1941, 1945], 'ticks': [1941, 1942, 1943, 1944, 1945], 'from': 1944.3, 'mark': 1944.82, 'label': '25 OCT 1944', 'at': '@twenty-0.3', 'ghosts': [[1944.82, '']]})),
  ('Off the island', mp('m_c02_samar.mp4')),
  ('A small group', photo('b_c02_s03.mp4', 'USS KALININ BAY · TAFFY 3, 1944')),
  ('Six small', old('c02', 's06')),
  ('Three destroyers', old('c02', 's07')),
  ('Four destroyer', old('c02', 's08')),
  ('Their radio call', mp('m_c02_taffy.mp4')),
  ('Their job', film('f_c02_s09.mp4', 'U.S. NAVY FILM · CONVOY ENTERS LEYTE GULF, OCT 1944')),
  ('landing on Leyte', film('f_c02_s10.mp4', 'U.S. NAVY FILM · CONVOY ENTERS LEYTE GULF, OCT 1944')),
  ('Not to fight', film('f_c02_s11.mp4', 'U.S. NAVY FILM · USS KITKUN BAY (LATER TAFFY 3), MAY 1944')),
  ('At about a quarter', mp('m_c02_contact.mp4')),
  ('Then the shapes', photo('p_c03_s08.mp4', 'JAPANESE BATTLESHIPS · BRUNEI, OCT 1944')),
  ('It is the Japanese', lt('p_c02_s14.mp4', 'VICE ADMIRAL', 'TAKEO KURITA', '@Japanese')),
  ('Four battleships', old('c02', 's15', params={'text': '4 BATTLESHIPS · 6 HEAVY CRUISERS · 11 DESTROYERS'})),
  ('The American battleships', mp('m_c02_decoy.mp4')),
  ('Nobody stands', photo('p_c01_s11.mp4', '')),
  ('Nobody, except', photo('p_c02_s32.mp4', 'DESTROYERS LAYING SMOKE · ' + OFF_SAMAR)),
  ('At the head', photo('p_c03_s28.mp4', 'YAMATO · ' + OFF_SAMAR)),
  ('Almost three times', old('c02', 's29', params={'number': '3×', 'unit': 'longer', 'number_at': '@three'})),
  ('About fifty', num('p_c02_s23.mp4', 'YAMATO VS ROBERTS', '50×', '@fifty', unit='heavier')),
  ('Her shells are', old('c02', 's28', params={'number': '18', 'number_at': '@eighteen'})),
  ('biggest guns are', old('c02', 's27')),
  ('Think about that', photo('p_c03_s25.mp4', 'USS JOHN C. BUTLER, HER SISTER SHIP · 1944')),
  ('against the largest', card('b_c08_s08.mp4', 'YAMATO CLASS', 'THE LARGEST BATTLESHIPS IN THE WORLD', '@largest')),
  ('The admiral', lt('p_c04_s01.mp4', 'REAR ADMIRAL', 'CLIFTON SPRAGUE', '@Clifton')),
  ('He runs', photo('p_c02_s20.mp4', '')),
  ('He makes smoke', photo('p_c01_s16.mp4', '')),
  ('And he sends', photo('p_c04_s08.mp4', 'USS HOEL · AUG 1944')),
  ('The captain of', lt('p_c03_s21.mp4', 'LT CDR', 'ROBERT W. COPELAND', '@Robert')),
  ('Not a career', old('c03', 's22')),
  ('His crew are', old('c04', 's17', params={'at': '@newly'})),
  ('with an average', old('c04', 's18')),
  ('A month later', photo('p_c04_s13.mp4', 'COPELAND\'S ACTION REPORT · 20 NOV 1944 · NATIONAL ARCHIVES')),
  ('Copeland wrote', dict(template='doc_quote', variant='page', params={'image': DOC, 'kicker': 'ACTION REPORT · PAGE 14 · 20 NOV 1944',
        'boxes': [[0.539, 0.613, 0.905, 0.629], [0.136, 0.629, 0.49, 0.644]], 'line_at': ['@told', '@over'], 'line_dur': [1.2, 1.0], 'move_at': 0.2, 'move': 1.6})),
  ('A fight against', dict(template='doc_quote', variant='page', params={'image': DOC, 'kicker': 'LT CDR R. W. COPELAND · ACTION REPORT · 20 NOV 1944',
        'boxes': [[0.136, 0.658, 0.905, 0.675], [0.136, 0.675, 0.305, 0.690]], 'line_at': ['@fight', '@be'], 'line_dur': [2.9, 0.7], 'move_at': 0.0, 'move': 0.6, 'zoom': 1.9})),
  ('During which', dict(template='doc_quote', variant='page', params={'image': DOC, 'kicker': 'LT CDR R. W. COPELAND · ACTION REPORT · 20 NOV 1944',
        'boxes': [[0.313, 0.675, 0.905, 0.690]], 'at': '@During', 'line_dur': 2.0, 'move_at': 0.0, 'move': 0.6, 'zoom': 2.5})),
  ('At around half', photo('p_c01_s02.mp4', 'USS HEERMANN AND A DESTROYER ESCORT MAKE SMOKE · ' + OFF_SAMAR)),
  ('the Roberts comes', mp('m_c04_run.mp4')),
  ('straight at a column', photo('p_c04_s20.mp4', 'JAPANESE HEAVY CRUISER HAGURO')),
 ]}

def find(phrase, i0):
    toks = [norm(x) for x in phrase.split()]
    for i in range(i0, len(W)):
        if all(i + k < len(W) and norm(W[i + k]['w']) == toks[k] for k in range(len(toks))): return i
    raise SystemExit(f'anchor not found after word {i0}: {phrase}')

def main():
    wi = 0; problems = []
    for c in CH:
        k = c['key']; a0, a1 = c['start'], c['end']; out = []
        for n, (anchor, d) in enumerate(SHOTS[k]):
            i = find(anchor, wi); wi = i + 1
            t = 0.0 if n == 0 else max(0.0, W[i]['start'] - 0.12 - a0)
            s = dict(id=f's{n+1:02d}', start=f't{t:.2f}', sfx=False); s.update(d)
            if (s.get('clip') or {}).get('file') in LABELLED: s.pop('tag', None)
            out.append(s)
        for n, s in enumerate(out):
            st = float(s['start'][1:]); en = float(out[n + 1]['start'][1:]) if n + 1 < len(out) else a1 - a0
            f = (s.get('clip') or {}).get('file') or (s.get('bg_clip') or {}).get('file')
            if f and SEGDUR.get(f, 99) < en - st - 0.02: problems.append(f'{k} {s["id"]} {f}: shot {en-st:.2f}s > clip {SEGDUR[f]:.2f}s')
            if en - st > 6.0 and s['template'] not in ('anim_gauge',): problems.append(f'{k} {s["id"]}: {en-st:.2f}s > 6 s')
        ch = dict(key=k, title='SBR test 3-min · ' + c['title'], words='../build/words.json', audio_offset=a0, clips_dir='../../full/segments',
                  duration=round(a1 - a0, 3), fade_out=0.0, res=1080, anim_theme={'hue': 205, 'sat': 0.85}, font='oswald', shots=out)
        json.dump(ch, open(os.path.join(T3, 'chapter', k + '.json'), 'w'), indent=1, ensure_ascii=False)
        print(k, len(out), 'shots')
    print('\n'.join(problems) or 'clip lengths and 6 s cap OK')

if __name__ == '__main__': main()
