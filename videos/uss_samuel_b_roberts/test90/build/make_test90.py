"""90 s test (2026-12-03, owner: "boring, too many stills, random zooms; portraits still; film, another ship if needed; when you say
torpedo, she should torpedo"). Film-first shot list for script/NARRATION_test90.txt. New clips: build/segs.json (labels burned in);
reused v2 clips are hard-linked into test90/segments. Every stand-in is labelled ILLUSTRATIVE. Writes chapter/c01.json."""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); T = os.path.dirname(HERE); FULL = os.path.join(T, '..', 'full')
W = json.load(open(os.path.join(HERE, 'words.json'))); CH = json.load(open(os.path.join(T, 'chapters.json')))['chapters'][0]
norm = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())
OLD = {s['id']: s for s in json.load(open(os.path.join(FULL, 'chapter', 'c01.json')))['shots']}
DOC = '../../footage/src/photos/nara_78682556_p14.jpg'
NOAA = 'ILLUSTRATIVE · NOAA OCEAN EXPLORATION · DEEP-SEA FLOOR, NOT THE WRECK'
def clip(f, tag=None, **kw):
    d = dict(template='clip_plain', variant='push', clip={'file': f, 'push': None}, params={})
    if tag: d['tag'] = tag
    d.update(kw); return d
def mp(f): return dict(template='map_clip', variant='baked', clip={'file': f, 'push': None}, params={})
def card(f, kicker, text, at, tag=None):
    d = dict(template='text_card', variant='line', card=True, card_bg=True, clip={'file': f, 'push': None}, params={'kicker': kicker, 'text': text, 'at': at, 'kicker_at': 0.15})
    if tag: d['tag'] = tag
    return d
def num(f, kicker, number, at, unit=None):
    p = {'kicker': kicker, 'number': number, 'number_at': at}
    if unit: p['unit'] = unit
    return dict(template='number_clip', variant='right', clip={'file': f, 'push': None}, params=p)
def gauge(i, **chg):
    s = json.loads(json.dumps(OLD[i])); s.pop('id'); s.pop('start'); s['params'].update(chg); return s

SHOTS = [
 ('Almost twenty', mp('m_c01_open.mp4')),
 ('a small American warship', card('f_c07_s32.mp4', '2022 DIVES', 'BROKEN IN TWO', '@broken', tag=NOAA)),
 ('Her depth charges', clip('n_de_side.mp4')),
 ('Her torpedo launcher', clip('n_torp_tube.mp4')),                 # the torpedo leaves the tube on "gone"
 ('She is the deepest', gauge('s05')),
 ('Nearly twice', gauge('s06', items=[{"label": "SAMUEL B. ROBERTS", "value": 22600, "at": 0.05, "count_at": 0.05, "dur": 0.3},
                                     {"label": "TITANIC", "value": 12500, "at": 0.3, "count_at": "@twice", "dur": 0.9, "hero": True}])),   # critic fix: lands before the cut and holds
 ('But the strange part', clip('f_c05_s24.mp4', 'ILLUSTRATIVE · U.S. NAVY FILM · AN ESCORT CARRIER UNDER ATTACK, LEYTE GULF, OCT 1944')),
 ('She was built to hunt', clip('f_c06_s05.mp4', 'ILLUSTRATIVE · U.S. NAVY FILM · A DESTROYER IN HEAVY SEA, 1944')),
 ('And one October', dict(template='timeline_bar', variant='top', clip={'file': 'n_dd_wake.mp4', 'push': None},
        params={'span': [1941, 1945], 'ticks': [1941, 1942, 1943, 1944, 1945], 'from': 1941, 'mark': 1944.82, 'label': '25 OCT 1944', 'at': '@October-0.2'})),
 ('she charged a fleet', clip('n_bb_fire1.mp4')),
 ('So how does', mp('m_c07_deep.mp4')),
 ('Her crew swore', clip('n_chokai.mp4')),
 ('Almost nobody', card('n_splash.mp4', 'THE TORPEDO HIT ON CHOKAI', 'DISPUTED', '@never', tag='ILLUSTRATIVE · U.S. NAVY FILM · NEAR MISSES, 1944')),
 ('Dawn, the', dict(template='timeline_bar', variant='top', clip={'file': 'f_c03_s01.mp4', 'push': None}, tag='U.S. NAVY FILM · USS KALININ BAY (TAFFY 3), 1944',
        params={'span': [1941, 1945], 'ticks': [1941, 1942, 1943, 1944, 1945], 'from': 1944.3, 'mark': 1944.82, 'label': '25 OCT 1944', 'at': '@twenty-0.3'})),
 ('Off Samar', mp('m_c02_samar.mp4')),
 ('a group of small', clip('f_c02_s11.mp4', 'U.S. NAVY FILM · USS KITKUN BAY (TAFFY 3), MAY 1944')),
 ('masts on the horizon', mp('m_c02_contact.mp4')),
 ('Japanese battleships', num('n_fleet.mp4', 'JAPANESE BATTLESHIPS', '4', '@Four')),
 ('Led by the Yamato', clip('n_yamato.mp4')),
 ('Her shells are', num('n_bb_fire2.mp4', "YAMATO'S SHELLS", '18', '@eighteen', unit='in')),
 ('The Samuel B', clip('n_roberts.mp4')),
 ('has two five', clip('n_dd_guns.mp4')),
 ('Her captain', clip('n_copeland.mp4')),                           # portrait: still
 ('tells his crew', dict(template='doc_quote', variant='page', params={'image': DOC, 'kicker': 'ACTION REPORT · 20 NOV 1944',
        'boxes': [[0.539, 0.613, 0.905, 0.629], [0.136, 0.629, 0.49, 0.644]], 'line_at': ['@crew', '@loudspeaker'], 'line_dur': [0.9, 1.0], 'move_at': 0.1, 'move': 1.2, 'zoom': 2.2})),
 ('A fight against', dict(template='doc_quote', variant='page', params={'image': DOC, 'kicker': 'LT CDR R. W. COPELAND · ACTION REPORT',
        'boxes': [[0.136, 0.658, 0.905, 0.675], [0.136, 0.675, 0.305, 0.690]], 'line_at': ['@fight', '@be'], 'line_dur': [2.7, 0.6], 'move_at': 0.0, 'move': 0.5, 'zoom': 2.6})),
 ('She comes out', clip('f_c04_s05.mp4', 'ILLUSTRATIVE · U.S. NAVY FILM · A DESTROYER MAKES SMOKE, 1944')),
 ('She closes', mp('m_c04_run.mp4')),
 ('And she fires', clip('n_torp_side.mp4')),
]

def find(phrase, i0):
    toks = [norm(x) for x in phrase.split()]
    for i in range(i0, len(W)):
        if all(i + k < len(W) and norm(W[i + k]['w']) == toks[k] for k in range(len(toks))): return i
    raise SystemExit(f'anchor not found after word {i0}: {phrase}')

def dur(f):
    import subprocess
    return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', os.path.join(T, 'segments', f)]))

if __name__ == '__main__':
    wi = 0; out = []
    for n, (anchor, d) in enumerate(SHOTS):
        i = find(anchor, wi); wi = i + 1
        t = 0.0 if n == 0 else W[i]['start'] - 0.12
        s = dict(id=f's{n+1:02d}', start=f't{t:.2f}', sfx=False); s.update(d); out.append(s)
    total = CH['end']; bad = []
    for n, s in enumerate(out):
        a = float(s['start'][1:]); b = float(out[n + 1]['start'][1:]) if n + 1 < len(out) else total
        f = (s.get('clip') or {}).get('file') or (s.get('bg_clip') or {}).get('file')
        if f and dur(f) < b - a - 0.02: bad.append(f'{s["id"]} {f}: shot {b-a:.2f}s > clip {dur(f):.2f}s')
        if b - a > 6.0 and s['template'] != 'anim_gauge': bad.append(f'{s["id"]}: {b-a:.2f}s > 6 s')
    ch = dict(key='c01', title='SBR test 90 s', words='../build/words.json', audio_offset=0.0, clips_dir='../segments', duration=round(total, 3),
              fade_out=0.0, res=1080, anim_theme={'hue': 205, 'sat': 0.85}, font='oswald', shots=out)
    json.dump(ch, open(os.path.join(T, 'chapter', 'c01.json'), 'w'), indent=1, ensure_ascii=False)
    print(len(out), 'shots,', round(total, 2), 's'); print('\n'.join(bad) or 'clip lengths and 6 s cap OK')
