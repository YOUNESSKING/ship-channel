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
 ('a small American warship', dict(template='hull_break', variant='split', tag='ANIMATION',
        params={'bg': 'abyss', 'image': '../assets/de_lineart.png', 'split': 0.30, 'at': '@broken', 'text': 'BROKEN IN TWO'})),
 ('Her torpedo launcher', dict(template='doc_quote', variant='page', params={'image': '../../footage/src/photos/cm_John_C_Butler_class_destroyer_escort_outboard_pr.jpg', 'kicker': '1944 CLASS PLAN · TRIPLE TORPEDO MOUNT',
        'boxes': [[0.395, 0.625, 0.47, 0.675]], 'at': '@launcher', 'line_dur': 0.6, 'move_at': 0.0, 'move': 1.0, 'zoom': 3.6, 'color': 'rgba(217,87,43,.55)',
        'stamp': '3 TORPEDOES', 'stamp_at': '@All-0.4', 'strike_at': '@gone', 'stamp_new': 'GONE'})),
 ('She is the deepest', dict(template='depth_bars', variant='down',
        params={'bg': 'abyss', 'title': 'DEEPEST WRECK EVER FOUND', 'title_at': 0.05, 'max': 23000, 'unit': 'ft',
                'items': [{"label": "TITANIC", "value": 12500, "at": "@twice", "dur": 0.8},
                          {"label": "SAMUEL B. ROBERTS", "value": 22600, "at": 0.0, "dur": 1.2, "hero": True}],
                'big': '1.8×', 'big_sub': 'AS DEEP AS TITANIC', 'big_at': '@twice'})),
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
 ('and four miles', dict(template='hull_break', variant='split', tag='ANIMATION', params={'bg': 'abyss', 'image': '../assets/de_lineart.png', 'split': 0.30, 'at': 0.05, 'text': 'FOUR MILES DOWN', 'text_at': '@down-0.2'})),
 ('Dawn, off', dict(template='lower_third', variant='kicker_line', clip={'file': 'm_c02_contact.mp4', 'push': None}, params={'kicker': 'DAWN · OFF SAMAR', 'text': 'THE PHILIPPINES', 'at': '@Samar'})),
 ('A group of small', clip('n_kitkun.mp4')),                         # real: Taffy 3 carrier deck, splashes on the horizon
 ('sees masts', dict(template='horizon_ships', variant='rise', tag='ANIMATION', params={'n': 4, 'at': 0.3, 'stagger': 0.85, 'kicker': 'JAPANESE BATTLESHIPS', 'number_at': '@Four'})),
 ('Led by the Yamato', clip('n_yamato.mp4')),
 ('Her shells are', num('n_musashi.mp4', "YAMATO'S SHELLS", '18', '@eighteen', unit='in')),
 ('and the carriers', dict(template='map_tracks', variant='draw', clip={'file': 'm_c02_taffy.mp4', 'push': None},
        params={'from': [600, 30], 'to': [[628, 205]], 'at': 0.05, 'dur': 0.9, 'color': '#D9572B', 'dot_color': '#D9572B', 'stamp': '7 ESCORTS', 'stamp_at': '@seven', 'stamp_top': 40,
                'label': {'text': 'JAPANESE FLEET', 'x': 640, 'y': 120, 'at': 0.3}, 'sets': [{'from': q, 'to': [q], 'at': f'{0.05 + 0.08 * k:.2f}', 'dur': 0.05, 'color': '#D9572B', 'dot_color': '#D9572B'} for k, q in enumerate([[584, 60], [592, 88], [600, 116], [608, 144], [616, 172], [560, 92], [572, 130]])] + [{'from': [559, 322], 'to': [[559, 322]], 'at': '@stand+0.00', 'dur': 0.05, 'color': '#9ec9ff', 'dot_color': '#9ec9ff'}, {'from': [585, 292], 'to': [[585, 292]], 'at': '@stand+0.12', 'dur': 0.05, 'color': '#9ec9ff', 'dot_color': '#9ec9ff'}, {'from': [618, 275], 'to': [[618, 275]], 'at': '@stand+0.24', 'dur': 0.05, 'color': '#9ec9ff', 'dot_color': '#9ec9ff'}, {'from': [650, 270], 'to': [[650, 270]], 'at': '@stand+0.36', 'dur': 0.05, 'color': '#9ec9ff', 'dot_color': '#9ec9ff'}, {'from': [682, 275], 'to': [[682, 275]], 'at': '@stand+0.48', 'dur': 0.05, 'color': '#9ec9ff', 'dot_color': '#9ec9ff'}, {'from': [715, 292], 'to': [[715, 292]], 'at': '@stand+0.60', 'dur': 0.05, 'color': '#9ec9ff', 'dot_color': '#9ec9ff'}, {'from': [741, 322], 'to': [[741, 322]], 'at': '@stand+0.72', 'dur': 0.05, 'color': '#9ec9ff', 'dot_color': '#9ec9ff'}]})),
 ('them is the', clip('n_roberts.mp4')),                              # the real ship
 ('She has two', dict(template='action_clip', variant='hits', clip={'file': 'n_fire_5in.mp4', 'push': None},
        params={'hits': [{'at': '@five-0.1', 'origin': '72% 80%', 'punch': 1.1, 'shake': 7, 'flash': True}], 'kicker': '5-INCH GUNS', 'number': '2', 'number_at': '@two'})),
 ('and three torpedoes', dict(template='action_clip', variant='hits', clip={'file': 'n_torp_launch.mp4', 'push': None},
        params={'hits': [{'at': '@three', 'origin': '55% 62%', 'punch': 1.07, 'shake': 4}], 'kicker': 'TORPEDOES', 'number': '3', 'number_at': '@three'})),
 ('Her captain, Robert', clip('n_copeland.mp4')),                   # portrait: still (owner)
 ('A fight against', dict(template='doc_quote', variant='page', params={'image': DOC, 'kicker': 'LT CDR R. W. COPELAND · ACTION REPORT',
        'boxes': [[0.136, 0.658, 0.905, 0.675], [0.136, 0.675, 0.305, 0.690]], 'line_at': ['@fight', '@be'], 'line_dur': [2.7, 0.6], 'move_at': 0.0, 'move': 0.5, 'zoom': 3.05})),
 ('through the smoke', clip('f_c04_s05.mp4', 'ILLUSTRATIVE · U.S. NAVY FILM · A DESTROYER MAKES SMOKE, 1944')),
 ('She closes', dict(num('n_run2.mp4', 'CLOSES TO', '2', '@two', unit='mi'), params={'kicker': 'CLOSES TO', 'number': '2', 'number_at': '@two', 'unit': 'mi', 'size': 90, 'side': 'left'})),
 ('And she fires', dict(template='action_clip', variant='hits', clip={'file': 'n_torp_end.mp4', 'push': None},
        params={'hits': [{'at': 0.25, 'origin': '30% 80%', 'punch': 1.08, 'shake': 5}]})),
 ('torpedoes Now', dict(template='map_tracks', variant='draw', clip={'file': 'n_run_hold.mp4', 'push': None},
        params={'from': [622, 318], 'to': [[560, 190], [604, 178], [650, 192]], 'at': 0.0, 'dur': 0.6, 'stagger': 0.12, 'stamp': '3 TORPEDOES', 'stamp_at': 0.05, 'stamp_top': 40,
                'sets': [{'from': [560, 190], 'to': [[618, 312]], 'at': '@Japanese', 'dur': 0.45}, {'from': [604, 178], 'to': [[626, 322]], 'at': '@Japanese+0.15', 'dur': 0.45},
                         {'from': [650, 192], 'to': [[620, 326]], 'at': '@Japanese+0.3', 'dur': 0.45}, {'from': [585, 184], 'to': [[628, 316]], 'at': '@guns', 'dur': 0.4},
                         {'from': [630, 186], 'to': [[616, 320]], 'at': '@guns+0.12', 'dur': 0.4}]})),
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
