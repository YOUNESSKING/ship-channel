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


# documentary map look (owner 2026-12-03 after the WW2-documentary map study, research/MAP_STUDY_WW2_DOCS.md)
KURITA = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../footage/src/photos/cm_Takeo_Kurita.jpg'))
T3, KU = [126.10, 11.70], [125.88, 11.90]
DOCLOOK = {'map': 'philippine_sea', 'exag': 3, 'sea': 0.6, 'seaColor': 0x2f5f7a, 'exposure': 1.45, 'sky': 'linear-gradient(180deg,#2a3640 0%,#55656f 70%,#7d8a90 100%)',
           'fog': [0x55656f, 0.0009], 'sun': {'az': 120, 'el': 35}, 'css_filter': 'saturate(.75) contrast(1.1)', 'film': {'grain': 0.08, 'vignette': 0.7}}
FILM = {'film': {'grain': 0.07, 'vignette': 0.55}}
INSET = '<div style="width:100%;height:100%;background:url({SAT}) center/cover"></div><span style="left:88px;top:40px;width:42px;height:32px"></span>'
KU_TRACK = [[124.35, 12.62], [124.9, 12.72], [125.45, 12.45], [125.75, 12.1], KU]
ESC = [[round(125.99 + k * 0.03 * 0.67, 4), round(11.80 + k * 0.03 * 0.74, 4)] for k in range(-3, 4)]

SHOTS = [
 ('Almost twenty', dict(template='three_scene', variant='scene', tag='MAP: NASA BLUE MARBLE / AWS TERRAIN TILES · DEPTHS EXAGGERATED',
        params={'scene': 'map_flight', 'pins': [{'text': 'PHILIPPINE SEA', 'cls': 'c'}, {'text': 'SAMAR', 'cls': 'c'}, {'text': '<i></i><span style="font-size:64px;font-weight:700">22,621 FT</span>'}],
                'opts': {**FILM, 'map': 'philippine_sea', 'exag': 7, 'sea': 0.42, 'exposure': 1.35,
                         'keys': [{'t': 0, 'lon': 125.3, 'lat': 9.3, 'alt': 260, 'look': [126.1, 11.6], 'fov': 38},
                                  {'t': 3.6, 'lon': 126.95, 'lat': 10.55, 'alt': 150, 'look': [126.3, 11.6], 'lookAlt': -40, 'fov': 34}],
                         'drop': {'lon': 126.3, 'lat': 11.6, 't0': 0.9, 'dur': 1.4},
                         'pins': [{'lon': 128.3, 'lat': 12.4, 'y': 1, 'at': 0.1}, {'lon': 125.0, 'lat': 12.0, 'y': 3, 'at': 0.1}, {'lon': 126.3, 'lat': 11.6, 'y': 0.5, 'at': '@thousand'}]}})),
 ('a small American warship', dict(template='hull_break', variant='split', tag='ANIMATION',      # owner 2026-12-03: the 2D class-plan drawing snapping in two beats the 3D wreck here
        params={'bg': 'abyss', 'image': '../assets/de_lineart.png', 'split': 0.30, 'at': '@broken', 'text': 'BROKEN IN TWO'})),
 ('Her torpedo launcher', dict(template='doc_quote', variant='page', params={'image': '../../footage/src/photos/cm_John_C_Butler_class_destroyer_escort_outboard_pr.jpg', 'kicker': '1944 CLASS PLAN · TRIPLE TORPEDO MOUNT',
        'boxes': [[0.395, 0.625, 0.47, 0.675]], 'at': '@launcher', 'line_dur': 0.6, 'move_at': 0.0, 'move': 1.0, 'zoom': 3.6, 'color': 'rgba(217,87,43,.55)',
        'stamp': '3 TORPEDOES', 'stamp_at': '@All-0.4', 'strike_at': '@gone', 'stamp_new': 'GONE'})),
 ('She is the deepest', dict(template='three_scene', variant='scene', tag='ANIMATION · DEPTHS TO SCALE, SHIPS ENLARGED',
        params={'scene': 'depth3d', 'pins': [{'text': '<span style="font-size:60px;font-weight:700">DEEPEST WRECK EVER FOUND</span>'}, {'text': '0 FT', 'cls': 'depth'},
                 {'text': 'TITANIC · 12,500 FT'}, {'text': '<i></i>SAMUEL B. ROBERTS · 22,621 FT'}, {'text': '<span style="font-size:120px;font-weight:700;color:#D9572B">1.8×</span><div class="jo gold">AS DEEP AS TITANIC</div>'}],
                'opts': {'sink_end': 2.6, 'pull_at': 2.8, 'pins': [{'fixed': [70, 70], 'at': 0.05}, {'counter': True, 'fixed': [80, 560], 'at': 0.1}, {'kind': 'ref', 'at': 1.2},
                                                                  {'kind': 'hero', 'at': 2.3}, {'fixed': [70, 150], 'at': '@twice'}]}})),
 ('She was built', clip('n_dc.mp4')),
 ('Yet one October', clip('f_c05_s09.mp4', 'ILLUSTRATIVE · U.S. NAVY FILM · A DESTROYER AT SPEED, 1944')),
 ('she charged a fleet', dict(template='action_clip', variant='hits', clip={'file': 'n_fire_dd_bow.mp4', 'push': None},
        params={'hits': [{'at': '@fleet', 'origin': '42% 45%', 'punch': 1.09, 'shake': 6}]})),
 ('battleships and cruisers', clip('n_yamato2.mp4')),                 # real: Yamato off Samar, 25 Oct 1944 (the Goliath, on the word)
 ('swore one', clip('n_torp_side_c.mp4')),                         # critics r16: Chokai only once; a torpedo on "torpedoes hit"
 ('the cruiser Chokai', dict(num('n_chokai.mp4', 'THE TORPEDO HIT ON CHOKAI', 'DISPUTED', '@disagree'), params={'kicker': 'THE TORPEDO HIT ON CHOKAI', 'number': 'DISPUTED', 'number_at': '@disagree-0.6', 'size': 96})),
 ('So what did', dict(template='kinetic', variant='lines', clip={'file': 'n_roberts_boston.mp4', 'push': None}, params={'dim': .3, 'top': 70, 'lines': [{'text': 'WHAT DID SHE REALLY DO?', 'at': '@what', 'size': 76}]})),   # critics r17: text in the sky, not over the hull
  ('And why did', clip('n_copeland.mp4')),                             # the captain's face on the captain question (portrait: still)
 ('answers are', clip('n_doc1.mp4')),                                  # his own report (real)
 ('in Japanese records', dict(template='kinetic', variant='lines', clip={'file': 'n_fleet.mp4', 'push': None}, params={'dim': .7, 'lines': [{'text': 'JAPANESE RECORDS', 'at': '@Japanese', 'size': 80}]})),
 ('and four miles', dict(template='three_scene', variant='scene', tag='ANIMATION',
        params={'scene': 'wreck', 'pins': [{'text': '<span style="font-size:64px;font-weight:700;color:#D9572B">FOUR MILES DOWN</span>'}],      # critics r16: no 3rd depth count, no black frame: lit hull from frame 1
                'opts': {'mode': 'rest', 'cam0': -34, 'camv': 3.0, 'exposure': 1.9, 'beam': 0.85, 'key_dx': 14, 'key_y': 3, 'pins': [{'at': '@four', 'fixed': [380, 300]}]}})),
 ('Dawn, off', dict(template='three_scene', variant='scene', tag='MAP: NASA BLUE MARBLE / AWS TERRAIN TILES · POSITIONS APPROX.',
        params={'scene': 'map_flight', 'pins': [{'text': 'OFF SAMAR<small>DAWN · 25 OCTOBER 1944</small>', 'cls': 'banner'}, {'text': 'SAMAR', 'cls': 'place'}, {'text': 'PHILIPPINE SEA', 'cls': 'place'},
                 {'text': '<b></b>TAFFY 3 · 6 SMALL CARRIERS', 'cls': 'sym us'}, {'text': INSET, 'cls': 'inset'}],
                'opts': dict(DOCLOOK, keys=[{'t': 0, 'lon': 126.75, 'lat': 9.4, 'alt': 330, 'look': [125.75, 12.05], 'fov': 36}, {'t': 4.8, 'lon': 126.55, 'lat': 10.6, 'alt': 135, 'look': [125.8, 11.98], 'fov': 33}],
                             rings=[{'lon': T3[0], 'lat': T3[1], 'color': 0x3f8fe0, 'radius': 9, 'at': '@carriers'}],
                             pins=[{'fixed': [36, 64], 'at': 0}, {'lon': 125.0, 'lat': 12.1, 'at': 0.2}, {'lon': 126.75, 'lat': 12.35, 'at': 0.4}, {'lon': T3[0], 'lat': T3[1], 'at': '@carriers'}, {'fixed': [36, 480], 'at': 0.3}])})),
 ('A group of small', clip('n_kitkun.mp4')),                         # real: Taffy 3 carrier deck, splashes on the horizon
 ('sees masts', dict(template='three_scene', variant='scene', tag='ANIMATION',
        params={'scene': 'horizon', 'pins': [{'text': f'<span style="font-size:44px;font-weight:700">{k}</span>'} for k in (1, 2, 3)] + [{'text': '<span style="font-size:44px;font-weight:700">4</span>'},
                 {'text': '<div class="jo gold">JAPANESE BATTLESHIPS</div><div style="font-size:130px;font-weight:700;line-height:1">4</div>'}],
                'opts': {'n': 4, 'at': 0.15, 'stagger': 0.85, 'number_at': '@Four', 'big_xy': [430, 40], 'pins': [{}, {}, {}, {}, {}]}})),
 ('Led by the Yamato', clip('n_yamato.mp4')),
 ('Her shells are', num('n_musashi.mp4', "YAMATO'S SHELLS", '18', '@eighteen', unit='in')),
 ('and the carriers', dict(template='three_scene', variant='scene', tag='MAP: NASA BLUE MARBLE / AWS TERRAIN TILES · POSITIONS APPROX.',
        params={'scene': 'map_flight', 'files': {'KURITA': KURITA},
                'pins': [{'text': 'BATTLE OFF SAMAR<small>CA. 06:45 · 25 OCTOBER 1944</small>', 'cls': 'banner'}, {'text': '<b></b>JAPANESE FLEET', 'cls': 'sym jp'},
                         {'text': '<img src="{KURITA}"><div>VADM T. KURITA<small>4 BATTLESHIPS · 6 HEAVY CRUISERS</small></div>', 'cls': 'badge'}, {'text': '<b></b>THE CARRIERS', 'cls': 'sym us'}]
                        + [{'text': '<b></b>', 'cls': 'sym us esc'} for _ in ESC] + [{'text': '7 SMALL ESCORTS', 'cls': 'big7'}],
                'opts': dict(DOCLOOK, keys=[{'t': 0, 'lon': 126.6, 'lat': 10.5, 'alt': 140, 'look': [125.78, 12.02], 'fov': 33}, {'t': 3.6, 'lon': 126.5, 'lat': 10.75, 'alt': 105, 'look': [125.85, 11.95], 'fov': 31}],
                             dashed=[{'pts': KU_TRACK, 't0': 0, 'dur': 0.9, 'color': 0xff5a26, 'dash': 3, 'gap': 1.6, 'width': 1.5}],
                             rings=[{'lon': T3[0], 'lat': T3[1], 'color': 0x3f8fe0, 'radius': 9, 'at': 0.3}],
                             pins=[{'fixed': [36, 64], 'at': 0}, {'lon': KU[0], 'lat': KU[1], 'at': 0.6}, {'fixed': [36, 178], 'at': 0.8}, {'lon': T3[0], 'lat': T3[1], 'at': 0.3}]
                                  + [{'lon': e[0], 'lat': e[1], 'at': f'@stand+{0.12 * k:.2f}'} for k, e in enumerate(ESC)] + [{'fixed': [700, 250], 'at': '@seven'}])})),
 ('them is the', clip('n_roberts.mp4')),                              # the real ship
 ('She has two', dict(template='action_clip', variant='hits', clip={'file': 'n_fire_5in.mp4', 'push': None},
        params={'hits': [{'at': '@five-0.1', 'origin': '72% 80%', 'punch': 1.1, 'shake': 7, 'flash': True}], 'kicker': '5-INCH GUNS', 'number': '2', 'number_at': '@two'})),
 ('The Yamato is almost', dict(num('n_yamato3.mp4', 'THE YAMATO', '3×', '@three', unit='HER LENGTH'))),   # r18 script: size instead of a 2nd 'three torpedoes'
 ('Her captain, Robert', dict(template='kinetic', variant='lines', clip={'file': 'n_de_side.mp4', 'push': None},
        params={'dim': .55, 'kicker': 'LT CDR ROBERT W. COPELAND', 'lines': [{'text': 'RESERVE OFFICER', 'at': '@reserve'}, {'text': 'PEACETIME LAWYER', 'at': '@practised', 'color': '#D9572B'}]})),
 ('Now he tells', clip('n_dd_wake.mp4')),                             # 'his crew' = a gun crew at sea
 ('A fight against', dict(template='doc_quote', variant='page', params={'image': DOC, 'kicker': 'LT CDR R. W. COPELAND · ACTION REPORT',
        'boxes': [[0.136, 0.658, 0.905, 0.675], [0.136, 0.675, 0.305, 0.690]], 'line_at': ['@fight', '@be'], 'line_dur': [2.7, 0.6], 'move_at': 0.0, 'move': 0.5, 'zoom': 3.05})),
 ('The escorts lay', clip('n_smoke.mp4')),                             # real: Heermann and a DE laying smoke off Samar
 ('Then the Roberts', clip('n_de_far.mp4')),                          # a destroyer escort at speed (illustrative, label burned in)
 ('She closes', dict(template='three_scene', variant='scene', tag='MAP: NASA BLUE MARBLE / AWS TERRAIN TILES · POSITIONS APPROX.',
        params={'scene': 'map_flight', 'pins': [{'text': '<div class="jo gold">CLOSES TO</div><div style="font-size:96px;font-weight:700;line-height:1">2 <i style="font-size:60px">mi</i></div>'}, {'text': '<i></i>SAMUEL B. ROBERTS'}, {'text': 'HEAVY CRUISERS', 'cls': 'c'}],
                'opts': {**FILM, 'map': 'philippine_sea', 'exag': 1.6, 'sea': 0.55, 'seaColor': 0x3f86ad, 'exposure': 1.5, 'sky': 'linear-gradient(180deg,#3a4a5a 0%,#8f9aa0 55%,#d8c7a8 100%)', 'sun': {'az': 95, 'el': 9}, 'fog': [0xa9a79a, 0.0009], 'keys': [{'t': 0, 'lon': 126.14, 'lat': 11.76, 'alt': 4, 'look': [126.02, 11.94], 'fov': 36}, {'t': 3.7, 'lon': 126.12, 'lat': 11.79, 'alt': 3.2, 'look': [126.02, 11.945], 'fov': 33}],
                         'ships': [{'lon': 126.07, 'lat': 11.83, 'to': [126.04, 11.9], 't0': 0, 'dur': 3.7, 'heading': 115, 'kind': 'escort', 'scale': 14, 'color': 0x9ec9ff},
                                   {'lon': 125.98, 'lat': 11.97, 'heading': -30, 'kind': 'cruiser', 'scale': 10, 'color': 0xb4371f, 'seed': 61}, {'lon': 126.02, 'lat': 11.96, 'heading': -30, 'kind': 'cruiser', 'scale': 10, 'color': 0xb4371f, 'seed': 62},
                                   {'lon': 126.06, 'lat': 11.95, 'heading': -30, 'kind': 'cruiser', 'scale': 10, 'color': 0xb4371f, 'seed': 63}],
                         'tracks': [{'pts': [[126.07, 11.83], [126.04, 11.9]], 't0': 0, 'dur': 3.7, 'color': 0x9ec9ff}],
                         'pins': [{'fixed': [80, 470], 'at': '@two'}, {'lon': 126.06, 'lat': 11.86, 'y': 0.4, 'at': 0.2}, {'lon': 126.02, 'lat': 11.985, 'y': 0.5, 'at': 0.3}]}})),
 ('And she fires', dict(template='action_clip', variant='hits', clip={'file': 'n_torp_side_t.mp4', 'push': None},
        params={'hits': [{'at': 0.3, 'origin': '30% 80%', 'punch': 1.08, 'shake': 5}]})),
 ('torpedoes Now', dict(template='three_scene', variant='scene', tag='MAP: NASA BLUE MARBLE / AWS TERRAIN TILES · POSITIONS APPROX.',
        params={'scene': 'map_flight', 'pins': [{'text': '<span style="font-size:64px;font-weight:700">3 TORPEDOES</span>'}],
                'opts': {**FILM, 'map': 'philippine_sea', 'exag': 1.6, 'sea': 0.55, 'seaColor': 0x3f86ad, 'exposure': 1.5, 'sky': 'linear-gradient(180deg,#3a4a5a 0%,#8f9aa0 55%,#d8c7a8 100%)', 'sun': {'az': 95, 'el': 9}, 'fog': [0xa9a79a, 0.0009], 'keys': [{'t': 0, 'lon': 126.11, 'lat': 11.81, 'alt': 3.4, 'look': [126.02, 11.94], 'fov': 36}, {'t': 4.6, 'lon': 126.1, 'lat': 11.83, 'alt': 2.8, 'look': [126.02, 11.945], 'fov': 33}],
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
