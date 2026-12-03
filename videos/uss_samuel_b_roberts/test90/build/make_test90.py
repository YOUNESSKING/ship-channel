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
ESC = [[541, 324], [573, 283], [609, 262], [650, 255], [691, 262], [727, 283], [759, 324]]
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
 ('Almost twenty', dict(template='three_scene', variant='scene', tag='MAP: NASA BLUE MARBLE / AWS TERRAIN TILES · DEPTHS EXAGGERATED',
        params={'scene': 'map_flight', 'pins': [{'text': 'PHILIPPINE SEA', 'cls': 'c'}, {'text': 'SAMAR', 'cls': 'c'}, {'text': '<i></i>22,621 FT DOWN'}],
                'opts': {'map': 'philippine_sea', 'exag': 7, 'sea': 0.42,
                         'keys': [{'t': 0, 'lon': 124.6, 'lat': 8.4, 'alt': 430, 'look': [125.9, 11.6], 'fov': 40},
                                  {'t': 3.6, 'lon': 126.95, 'lat': 10.55, 'alt': 150, 'look': [126.3, 11.6], 'lookAlt': -40, 'fov': 34}],
                         'drop': {'lon': 126.3, 'lat': 11.6, 't0': 0.9, 'dur': 1.4},
                         'pins': [{'lon': 128.3, 'lat': 12.4, 'y': 1, 'at': 0.1}, {'lon': 125.0, 'lat': 12.0, 'y': 3, 'at': 0.1}, {'lon': 126.3, 'lat': 11.6, 'y': 0.5, 'at': 1.9}]}})),
 ('a small American warship', dict(template='three_scene', variant='scene', tag='ANIMATION · RECONSTRUCTION FROM THE 1944 CLASS PLAN',
        params={'scene': 'wreck', 'pins': [{'text': '<span style="font-size:72px;font-weight:700">BROKEN IN TWO</span>'}],
                'opts': {'mode': 'break', 'split_at': '@broken', 'pins': [{'at': '@broken', 'fixed': [70, 90]}]}})),
 ('Her torpedo launcher', dict(template='doc_quote', variant='page', params={'image': '../../footage/src/photos/cm_John_C_Butler_class_destroyer_escort_outboard_pr.jpg', 'kicker': '1944 CLASS PLAN · TRIPLE TORPEDO MOUNT',
        'boxes': [[0.395, 0.625, 0.47, 0.675]], 'at': '@launcher', 'line_dur': 0.6, 'move_at': 0.0, 'move': 1.0, 'zoom': 3.6, 'color': 'rgba(217,87,43,.55)',
        'stamp': '3 TORPEDOES', 'stamp_at': '@All-0.4', 'strike_at': '@gone', 'stamp_new': 'GONE'})),
 ('She is the deepest', dict(template='three_scene', variant='scene', tag='ANIMATION · DEPTHS TO SCALE, SHIPS ENLARGED',
        params={'scene': 'depth3d', 'pins': [{'text': '<span style="font-size:60px;font-weight:700">DEEPEST WRECK EVER FOUND</span>'}, {'text': '0 FT', 'cls': 'depth'},
                 {'text': 'TITANIC · 12,500 FT'}, {'text': '<i></i>SAMUEL B. ROBERTS · 22,621 FT'}, {'text': '<span style="font-size:120px;font-weight:700;color:#D9572B">1.8×</span><div class="jo gold">AS DEEP AS TITANIC</div>'}],
                'opts': {'sink_end': 2.6, 'pull_at': 2.8, 'pins': [{'fixed': [70, 70], 'at': 0.05}, {'counter': True, 'fixed': [930, 560], 'at': 0.1}, {'kind': 'ref', 'at': 1.2},
                                                                  {'kind': 'hero', 'at': 2.3}, {'fixed': [880, 250], 'at': '@twice'}]}})),
 ('She was built', clip('n_dc.mp4')),
 ('Yet one October', clip('f_c05_s09.mp4', 'ILLUSTRATIVE · U.S. NAVY FILM · A DESTROYER AT SPEED, 1944')),
 ('she charged a fleet', dict(template='action_clip', variant='hits', clip={'file': 'n_fire_dd_bow.mp4', 'push': None},
        params={'hits': [{'at': '@fleet', 'origin': '42% 45%', 'punch': 1.09, 'shake': 6}]})),
 ('battleships and cruisers', clip('n_yamato2.mp4')),                 # real: Yamato off Samar, 25 Oct 1944 (the Goliath, on the word)
 ('swore one', clip('n_chokai_fire.mp4')),
 ('Japanese records', dict(num('n_chokai.mp4', 'THE TORPEDO HIT ON CHOKAI', 'DISPUTED', '@disagree'), params={'kicker': 'THE TORPEDO HIT ON CHOKAI', 'number': 'DISPUTED', 'number_at': '@disagree-0.6', 'size': 96})),
 ('So what did', card('n_roberts_boston.mp4', '', 'WHAT DID SHE REALLY DO?', '@what')),
  ('And why did', clip('n_copeland.mp4')),                             # the captain's face on the captain question (portrait: still)
 ('answers are', clip('n_doc1.mp4')),                                  # his own report (real)
 ('in Japanese records', dict(template='kinetic', variant='lines', clip={'file': 'n_yamato3.mp4', 'push': None}, params={'dim': .5, 'lines': [{'text': 'JAPANESE RECORDS', 'at': '@Japanese'}]})),
 ('and four miles', dict(template='three_scene', variant='scene', tag='ANIMATION',
        params={'scene': 'wreck', 'pins': [{'text': '0 FT', 'cls': 'depth'}, {'text': '<span style="font-size:56px;font-weight:700;color:#D9572B">FOUR MILES DOWN</span>'}],
                'opts': {'mode': 'descent', 'pins': [{'at': 0, 'fixed': [470, 290], 'counter': {'to': 22621, 't0': 0, 'dur': 1.7, 'suffix': ' FT'}}, {'at': '@down-0.2', 'fixed': [395, 380]}]}})),
 ('Dawn, off', dict(template='three_scene', variant='scene', tag='MAP: NASA BLUE MARBLE / AWS TERRAIN TILES · POSITIONS APPROX.',
        params={'scene': 'map_flight', 'pins': [{'text': '<div class="jo gold">DAWN · 25 OCT 1944</div><div style="font-size:54px;font-weight:700">OFF SAMAR</div>', 'cls': 'big'}, {'text': 'SAMAR', 'cls': 'c'}, {'text': '<i></i>TAFFY 3 · 6 SMALL CARRIERS'}],
                'opts': {'map': 'philippine_sea', 'exag': 1.6, 'sea': 0.55, 'seaColor': 0x3f86ad, 'exposure': 1.5, 'sky': 'linear-gradient(180deg,#3a4a5a 0%,#8f9aa0 55%,#d8c7a8 100%)', 'sun': {'az': 95, 'el': 9}, 'fog': [0xa9a79a, 0.0009],
                         'keys': [{'t': 0, 'lon': 126.45, 'lat': 11.35, 'alt': 18, 'look': [125.85, 11.8], 'fov': 40}, {'t': 4.8, 'lon': 126.36, 'lat': 11.45, 'alt': 12, 'look': [125.9, 11.78], 'fov': 36}],
                         'ships': [{'lon': 126.085, 'lat': 11.72, 'heading': 90, 'kind': 'cruiser', 'scale': 9, 'color': 14015456, 'seed': 30, 'at': 0}, {'lon': 126.0675, 'lat': 11.746, 'heading': 90, 'kind': 'cruiser', 'scale': 9, 'color': 14015456, 'seed': 31, 'at': 0}, {'lon': 126.0325, 'lat': 11.746, 'heading': 90, 'kind': 'cruiser', 'scale': 9, 'color': 14015456, 'seed': 32, 'at': 0}, {'lon': 126.015, 'lat': 11.72, 'heading': 90, 'kind': 'cruiser', 'scale': 9, 'color': 14015456, 'seed': 33, 'at': 0}, {'lon': 126.0325, 'lat': 11.694, 'heading': 90, 'kind': 'cruiser', 'scale': 9, 'color': 14015456, 'seed': 34, 'at': 0}, {'lon': 126.0675, 'lat': 11.694, 'heading': 90, 'kind': 'cruiser', 'scale': 9, 'color': 14015456, 'seed': 35, 'at': 0}],
                         'pins': [{'fixed': [70, 520], 'at': 0.1}, {'lon': 125.1, 'lat': 11.9, 'y': 3, 'at': 0.3}, {'lon': 126.05, 'lat': 11.76, 'y': 1.5, 'at': '@carriers'}]}})),
 ('A group of small', clip('n_kitkun.mp4')),                         # real: Taffy 3 carrier deck, splashes on the horizon
 ('sees masts', dict(template='three_scene', variant='scene', tag='ANIMATION',
        params={'scene': 'horizon', 'pins': [{'text': '1'}, {'text': '2'}, {'text': '3'}, {'text': '4'},
                 {'text': '<div class="jo gold">JAPANESE BATTLESHIPS</div><div style="font-size:130px;font-weight:700;line-height:1">4</div>'}],
                'opts': {'n': 4, 'at': 0.3, 'stagger': 0.85, 'number_at': '@Four', 'pins': [{}, {}, {}, {}, {}]}})),
 ('Led by the Yamato', clip('n_yamato.mp4')),
 ('Her shells are', num('n_musashi.mp4', "YAMATO'S SHELLS", '18', '@eighteen', unit='in')),
 ('and the carriers', dict(template='three_scene', variant='scene', tag='MAP: NASA BLUE MARBLE / AWS TERRAIN TILES · POSITIONS APPROX.',
        params={'scene': 'map_flight', 'pins': [{'text': '<span style="font-size:64px;font-weight:700">7 ESCORTS</span>'}, {'text': '<i></i>JAPANESE FLEET'}, {'text': 'TAFFY 3', 'cls': 'c'}],
                'opts': {'map': 'philippine_sea', 'exag': 1.6, 'sea': 0.55, 'seaColor': 0x3f86ad, 'exposure': 1.5, 'sky': 'linear-gradient(180deg,#3a4a5a 0%,#8f9aa0 55%,#d8c7a8 100%)', 'sun': {'az': 95, 'el': 9}, 'fog': [0xa9a79a, 0.0009], 'keys': [{'t': 0, 'lon': 126.3, 'lat': 11.45, 'alt': 12, 'look': [125.97, 11.86], 'fov': 38}, {'t': 3.6, 'lon': 126.26, 'lat': 11.5, 'alt': 10, 'look': [125.97, 11.86], 'fov': 35}],
                         'ships': [{'lon': 126.085, 'lat': 11.72, 'heading': 90, 'kind': 'cruiser', 'scale': 9, 'color': 14015456, 'seed': 30, 'at': 0}, {'lon': 126.0675, 'lat': 11.746, 'heading': 90, 'kind': 'cruiser', 'scale': 9, 'color': 14015456, 'seed': 31, 'at': 0}, {'lon': 126.0325, 'lat': 11.746, 'heading': 90, 'kind': 'cruiser', 'scale': 9, 'color': 14015456, 'seed': 32, 'at': 0}, {'lon': 126.015, 'lat': 11.72, 'heading': 90, 'kind': 'cruiser', 'scale': 9, 'color': 14015456, 'seed': 33, 'at': 0}, {'lon': 126.0325, 'lat': 11.694, 'heading': 90, 'kind': 'cruiser', 'scale': 9, 'color': 14015456, 'seed': 34, 'at': 0}, {'lon': 126.0675, 'lat': 11.694, 'heading': 90, 'kind': 'cruiser', 'scale': 9, 'color': 14015456, 'seed': 35, 'at': 0}, {'lon': 125.86, 'lat': 12.02, 'heading': -35, 'kind': 'battleship', 'scale': 12, 'color': 9186076, 'seed': 50, 'at': 0}, {'lon': 125.895, 'lat': 11.995, 'heading': -35, 'kind': 'battleship', 'scale': 12, 'color': 9186076, 'seed': 51, 'at': 0}, {'lon': 125.93, 'lat': 11.97, 'heading': -35, 'kind': 'battleship', 'scale': 12, 'color': 9186076, 'seed': 52, 'at': 0}, {'lon': 125.965, 'lat': 11.945, 'heading': -35, 'kind': 'battleship', 'scale': 12, 'color': 9186076, 'seed': 53, 'at': 0}, {'lon': 126.0, 'lat': 11.92, 'heading': -35, 'kind': 'cruiser', 'scale': 12, 'color': 9186076, 'seed': 54, 'at': 0}, {'lon': 126.035, 'lat': 11.895, 'heading': -35, 'kind': 'cruiser', 'scale': 12, 'color': 9186076, 'seed': 55, 'at': 0}, {'lon': 126.07, 'lat': 11.87, 'heading': -35, 'kind': 'cruiser', 'scale': 12, 'color': 9186076, 'seed': 56, 'at': 0}, {'lon': 125.9909, 'lat': 11.8467, 'heading': 140, 'kind': 'escort', 'scale': 14, 'color': 10406399, 'at': '@stand+0.00'}, {'lon': 125.9517, 'lat': 11.8346, 'heading': 140, 'kind': 'escort', 'scale': 14, 'color': 10406399, 'at': '@stand+0.12'}, {'lon': 125.921, 'lat': 11.8117, 'heading': 140, 'kind': 'escort', 'scale': 14, 'color': 10406399, 'at': '@stand+0.24'}, {'lon': 125.9033, 'lat': 11.7813, 'heading': 140, 'kind': 'escort', 'scale': 14, 'color': 10406399, 'at': '@stand+0.36'}, {'lon': 125.9011, 'lat': 11.7478, 'heading': 140, 'kind': 'escort', 'scale': 14, 'color': 10406399, 'at': '@stand+0.48'}, {'lon': 125.9147, 'lat': 11.716, 'heading': 140, 'kind': 'escort', 'scale': 14, 'color': 10406399, 'at': '@stand+0.60'}, {'lon': 125.9423, 'lat': 11.6907, 'heading': 140, 'kind': 'escort', 'scale': 14, 'color': 10406399, 'at': '@stand+0.72'}],
                         'pins': [{'fixed': [470, 40], 'at': '@seven'}, {'lon': 125.95, 'lat': 12.0, 'y': 2, 'at': 0.2}, {'lon': 126.05, 'lat': 11.69, 'y': 1.5, 'at': 0.2}]}})),
 ('them is the', clip('n_roberts.mp4')),                              # the real ship
 ('She has two', dict(template='action_clip', variant='hits', clip={'file': 'n_fire_5in.mp4', 'push': None},
        params={'hits': [{'at': '@five-0.1', 'origin': '72% 80%', 'punch': 1.1, 'shake': 7, 'flash': True}], 'kicker': '5-INCH GUNS', 'number': '2', 'number_at': '@two'})),
 ('and three torpedoes', dict(template='action_clip', variant='hits', clip={'file': 'n_torp_launch.mp4', 'push': None},
        params={'hits': [{'at': '@three', 'origin': '55% 62%', 'punch': 1.07, 'shake': 4}], 'kicker': 'TORPEDOES', 'number': '3', 'number_at': '@three'})),
 ('Her captain, Robert', clip('n_copeland.mp4')),                   # portrait: still (owner)
 ('A fight against', dict(template='doc_quote', variant='page', params={'image': DOC, 'kicker': 'LT CDR R. W. COPELAND · ACTION REPORT',
        'boxes': [[0.136, 0.658, 0.905, 0.675], [0.136, 0.675, 0.305, 0.690]], 'line_at': ['@fight', '@be'], 'line_dur': [2.7, 0.6], 'move_at': 0.0, 'move': 0.5, 'zoom': 3.05})),
 ('through the smoke', clip('f_c04_s05.mp4', 'ILLUSTRATIVE · U.S. NAVY FILM · A DESTROYER MAKES SMOKE, 1944')),
 ('She closes', dict(template='three_scene', variant='scene', tag='MAP: NASA BLUE MARBLE / AWS TERRAIN TILES · POSITIONS APPROX.',
        params={'scene': 'map_flight', 'pins': [{'text': '<div class="jo gold">CLOSES TO</div><div style="font-size:96px;font-weight:700;line-height:1">2 <i style="font-size:60px">mi</i></div>'}, {'text': '<i></i>SAMUEL B. ROBERTS'}, {'text': 'HEAVY CRUISERS', 'cls': 'c'}],
                'opts': {'map': 'philippine_sea', 'exag': 1.6, 'sea': 0.55, 'seaColor': 0x3f86ad, 'exposure': 1.5, 'sky': 'linear-gradient(180deg,#3a4a5a 0%,#8f9aa0 55%,#d8c7a8 100%)', 'sun': {'az': 95, 'el': 9}, 'fog': [0xa9a79a, 0.0009], 'keys': [{'t': 0, 'lon': 126.14, 'lat': 11.76, 'alt': 4, 'look': [126.02, 11.94], 'fov': 36}, {'t': 3.7, 'lon': 126.12, 'lat': 11.79, 'alt': 3.2, 'look': [126.02, 11.945], 'fov': 33}],
                         'ships': [{'lon': 126.07, 'lat': 11.83, 'to': [126.04, 11.9], 't0': 0, 'dur': 3.7, 'heading': 115, 'kind': 'escort', 'scale': 14, 'color': 0x9ec9ff},
                                   {'lon': 125.98, 'lat': 11.97, 'heading': -30, 'kind': 'cruiser', 'scale': 10, 'color': 0xb4371f, 'seed': 61}, {'lon': 126.02, 'lat': 11.96, 'heading': -30, 'kind': 'cruiser', 'scale': 10, 'color': 0xb4371f, 'seed': 62},
                                   {'lon': 126.06, 'lat': 11.95, 'heading': -30, 'kind': 'cruiser', 'scale': 10, 'color': 0xb4371f, 'seed': 63}],
                         'tracks': [{'pts': [[126.07, 11.83], [126.04, 11.9]], 't0': 0, 'dur': 3.7, 'color': 0x9ec9ff}],
                         'pins': [{'fixed': [80, 470], 'at': '@two'}, {'lon': 126.06, 'lat': 11.86, 'y': 0.4, 'at': 0.2}, {'lon': 126.02, 'lat': 11.985, 'y': 0.5, 'at': 0.3}]}})),
 ('And she fires', dict(template='action_clip', variant='hits', clip={'file': 'n_torp_end.mp4', 'push': None},
        params={'hits': [{'at': 0.25, 'origin': '30% 80%', 'punch': 1.08, 'shake': 5}]})),
 ('torpedoes Now', dict(template='three_scene', variant='scene', tag='MAP: NASA BLUE MARBLE / AWS TERRAIN TILES · POSITIONS APPROX.',
        params={'scene': 'map_flight', 'pins': [{'text': '<span style="font-size:64px;font-weight:700">3 TORPEDOES</span>'}],
                'opts': {'map': 'philippine_sea', 'exag': 1.6, 'sea': 0.55, 'seaColor': 0x3f86ad, 'exposure': 1.5, 'sky': 'linear-gradient(180deg,#3a4a5a 0%,#8f9aa0 55%,#d8c7a8 100%)', 'sun': {'az': 95, 'el': 9}, 'fog': [0xa9a79a, 0.0009], 'keys': [{'t': 0, 'lon': 126.11, 'lat': 11.81, 'alt': 3.4, 'look': [126.02, 11.94], 'fov': 36}, {'t': 4.6, 'lon': 126.1, 'lat': 11.83, 'alt': 2.8, 'look': [126.02, 11.945], 'fov': 33}],
                         'ships': [{'lon': 126.04, 'lat': 11.9, 'heading': 115, 'kind': 'escort', 'scale': 14, 'color': 0x9ec9ff},
                                   {'lon': 125.98, 'lat': 11.97, 'heading': -30, 'kind': 'cruiser', 'scale': 10, 'color': 0xb4371f, 'seed': 61}, {'lon': 126.02, 'lat': 11.96, 'heading': -30, 'kind': 'cruiser', 'scale': 10, 'color': 0xb4371f, 'seed': 62},
                                   {'lon': 126.06, 'lat': 11.95, 'heading': -30, 'kind': 'cruiser', 'scale': 10, 'color': 0xb4371f, 'seed': 63}],
                         'tracks': [{'pts': [[126.04, 11.9], [125.99, 11.965]], 't0': 0.0, 'dur': 0.8}, {'pts': [[126.04, 11.9], [126.02, 11.958]], 't0': 0.12, 'dur': 0.8}, {'pts': [[126.04, 11.9], [126.055, 11.948]], 't0': 0.24, 'dur': 0.8},
                                    {'pts': [[125.98, 11.97], [126.04, 11.902]], 't0': '@Japanese', 'dur': 0.45, 'color': 0xD9572B}, {'pts': [[126.02, 11.96], [126.041, 11.9]], 't0': '@Japanese+0.15', 'dur': 0.45, 'color': 0xD9572B},
                                    {'pts': [[126.06, 11.95], [126.04, 11.898]], 't0': '@Japanese+0.3', 'dur': 0.45, 'color': 0xD9572B}, {'pts': [[125.99, 11.968], [126.039, 11.901]], 't0': '@guns', 'dur': 0.4, 'color': 0xD9572B}],
                         'pins': [{'fixed': [450, 40], 'at': 0.05}]}})),
 ('turn on her', clip('n_straddle.mp4')),                              # real: shells straddle a Taffy 3 ship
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
              fade_out=0.5, res=1080, anim_theme={'hue': 205, 'sat': 0.85}, font='oswald', shots=out)
    json.dump(ch, open(os.path.join(T, 'chapter', 'c01.json'), 'w'), indent=1, ensure_ascii=False)
    print(len(out), 'shots,', round(total, 2), 's'); print('\n'.join(bad) or 'clip lengths and 6 s cap OK')
