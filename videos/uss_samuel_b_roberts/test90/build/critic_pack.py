"""Critic package: 1 fps frame sheets + BRIEF.md (narration with times, shot list with type/motion, screen-time split) into OUT."""
import json, glob, os, subprocess, sys
from collections import Counter
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__)); T = os.path.dirname(HERE)
OUT = sys.argv[1]; os.makedirs(OUT + '/fr', exist_ok=True)
for f in glob.glob(OUT + '/fr/*') + glob.glob(OUT + '/sheet_*'): os.remove(f)
subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', os.path.join(T, 'uss_samuel_b_roberts_test90.mp4'), '-vf', 'fps=1,scale=480:270', OUT + '/fr/%03d.jpg'], check=True)
fs = sorted(glob.glob(OUT + '/fr/*.jpg')); per = 20
for s in range(0, len(fs), per):
    g = fs[s:s + per]; im = Image.new('RGB', (5 * 480, 4 * 270), 'black'); d = ImageDraw.Draw(im)
    for i, f in enumerate(g):
        x, y = (i % 5) * 480, (i // 5) * 270; im.paste(Image.open(f), (x, y)); t = s + i
        d.rectangle([x, y, x + 70, y + 18], fill='black'); d.text((x + 3, y + 3), f"{t // 60}:{t % 60:02d}", fill='yellow')
    im.save(f'{OUT}/sheet_{s // per + 1:02d}_{s}s-{s + len(g) - 1}s.jpg', quality=78)
W = json.load(open(os.path.join(HERE, 'words.json'))); segs = {j['file']: j for j in json.load(open(os.path.join(HERE, 'segs.json')))}
ch = json.load(open(os.path.join(T, 'chapter', 'c01.json'))); sh = ch['shots']; st = [float(s['start'][1:]) for s in sh] + [ch['duration']]
L = ['# Material for review: 90-second opening of a YouTube documentary (draft)', '',
     'Channel: faceless naval-history documentaries (14-24 min), AI narration (~150 wpm), archive public-domain imagery only. Video: USS Samuel B. Roberts, "This Tiny Warship Charged a Battleship Fleet. Now It\'s the Deepest Wreck Ever Found". This file is the first 1:37. No film or photo of the Roberts in battle exists and no imagery of her wreck may be shown (copyright). Owner rule: where no footage of the real thing exists, stand-in film of OTHER US Navy ships may be used, always labelled "ILLUSTRATIVE"; real Japanese photos are used where they exist; owner 2026-12-03: "if there is no footage, use animation, be creative", so the wreck, the deep sea and the battleships rising over the horizon are labelled ANIMATION scenes. Portraits are held still on purpose (owner rule).',
     'Sound (measured): -14.0 LUFS, true peak -1.6 dB; one music bed under the whole film, ducked under the voice, with two planned silences (DISPUTED, "survival could not be expected"); background beds only under archive film (projector) and the deep-sea scenes (underwater); 31 designed sound effects, each chosen for its shot (real artillery recordings for each gun, sonar pings, camera shutter / page turn / pen / hit on the evidence board, typewriter on records, compressed-air torpedo launch and splash, incoming shell whistle into the ending, rising builds into the two key questions); no recording used more than 3 times; effects panned left/right. One shared palette for all drawings: navy, cyan line, brand red (#D9572B). Owner rule (long form): no sound on every cut; quiet cuts are deliberate, effects only on moments that earn one. Do not ask for sounds on bare cuts.', '', '## Narration with start times (s)', '']
line = ''; t0 = None
for x in W:
    if t0 is None: t0 = x['start']
    line += x['w'] + ' '
    if x['w'].endswith(('.', '?')): L.append(f"- {t0:5.1f}  {line.strip()}"); line = ''; t0 = None
L += ['', '## Shot list (start s, length s, type and motion, what it is)', '']
cnt = Counter()
for i, s in enumerate(sh):
    a = st[i]; d = st[i + 1] - st[i]; f = (s.get('clip') or {}).get('file') or (s.get('bg_clip') or {}).get('file') or ''; tp = s['template']; j = segs.get(f)
    if tp == 'doc_quote': kind, cat = 'document/plan page: camera moves into a detail, which is highlighted as it is spoken', 'document'
    elif tp == 'anim_gauge': kind, cat = 'animated depth gauge over moving deep-sea film', 'graphic over film'
    elif tp == 'hull_break': kind, cat = 'animated reconstruction: glowing line drawing of the ship (1944 class plan) lying on an animated sea floor (marine snow drifting), splits in two on "broken"', 'animation'
    elif tp == 'action_clip': kind, cat = 'archive film of guns/torpedo firing, cut so the muzzle flash lands on its word: punch-in on the gun, short camera shake' + (' + number' if (s.get('params') or {}).get('number') else ''), 'film'
    elif tp == 'charge': kind, cat = 'ANIMATION: hazy dawn sea, a line of big warship silhouettes on the horizon; a small escort races toward them with bow wave and wake while shell splashes rise around her', 'animation'
    elif tp == 'kinetic': kind, cat = 'kinetic type: lines write in one by one on their spoken words, over dimmed moving film / page: ' + ' / '.join(l['text'] for l in (s.get('params') or {}).get('lines', [])), 'kinetic text over film'
    elif tp == 'abyss': kind, cat = 'ANIMATION: deep ocean, camera sinks (marine snow rising, light fading), depth counter runs to 22,600 FT, sea floor comes into view, big line lands', 'animation'
    elif tp == 'horizon_ships': kind, cat = 'ANIMATION: dawn horizon, four battleship silhouettes rise over it one by one (masts first) with counts 1-4, big "4" lands on "Four"', 'animation'
    elif tp == 'depth_bars': kind, cat = 'animated depth graphic over moving deep-sea film: columns grow DOWN from a surface line with counters; big title + "1.8x", over animated deep water', 'animation'
    elif tp == 'map_tracks': kind, cat = 'animated map: tracks draw from one point to targets, dots land, + stamp "' + str((s.get('params') or {}).get('stamp', '')) + '"' + (' ; then red fire lines from the cruisers converge on the Roberts icon' if (s.get('params') or {}).get('sets') else ''), 'map'
    elif tp == 'three_scene':
        sc = (s.get('params') or {}).get('scene'); o = (s.get('params') or {}).get('opts') or {}
        kind, cat = {'depth3d': ('3D ANIMATION: camera sinks through a cut-away ocean past the Titanic wreck to the Roberts wreck, depth counter, then pulls back to show both depths', 'animation'),
                     'wreck': ('3D ANIMATION: ROV-lit descent to the broken hull on the sea floor, marine snow, depth counter to 22,621 FT', 'animation'),
                     'horizon': ('3D ANIMATION: hazy dawn sea, four battleships rise over the horizon masts-first, counted 1-4, big "4" on "Four"', 'animation'),
                     }.get(sc, ('3D map flight over real NASA satellite terrain' + (' in documentary-map style (title banner with date/time, blue/red fleet symbols, commander portrait badge, pulsing ring, dashed course drawing on, locator inset, film grain)' if o.get('dashed') or o.get('rings') else ' with 3D ship models, tracks drawing on'), 'map'))
    elif f.startswith('l_'): kind, cat = {'l_depth.mp4': 'ANIMATION, line-art cutaway on drafting paper: the ocean in section, depth ruler, the wreck in two on the floor, Titanic line at 12,500 ft, NEARLY 2x', 'l_chokai.mp4': 'visual-investigation board over a dimmed moving photo: the camera moves onto each card as it is read (DANFS ship-history quote highlighted, Chokai photo circled, Military Times 2025 paraphrase: all three torpedoes missed), then pulls back as the claim is struck through and DISPUTED lands', 'l_sonar.mp4': 'ANIMATION, sonar sweep: black sea floor lit by a scan, the hull revealed in two pieces, title Four miles down', 'l_sonar2.mp4': 'ANIMATION, 2D sonar sweep in black: the scan reveals the same glowing line-art hull from 0:04 lying in two pieces, a warm ring on the break, title Four miles down', 'l_horizon.mp4': 'ANIMATION, four distinct schematic battleship silhouettes (Yamato, Nagato, Kongo, Haruna) rise masts-first over a pale dawn band, counted 1-4, gun flashes, big red 4', 'l_guns.mp4': 'her 1944 class plan (navy blueprint), both single 5-inch mounts circled AFT and FORWARD, big red 2 5-INCH GUNS', 'l_scale.mp4': 'blueprint scale sheet (navy): Roberts class plan and a Yamato outline to one scale, dimension lines 306 ft / 862 ft, approx 3x'}[f], 'animation'
    elif f.startswith('p_'): kind, cat = ('3D ANIMATION: battleships rise over a dawn horizon, counted 1-4' if f == 'p_s17.mp4' else '3D map flight over real NASA satellite terrain (documentary-map style: banner, fleet symbols, tracks drawing on)'), ('animation' if f == 'p_s17.mp4' else 'map')
    elif f.startswith('m_'): kind, cat = 'animated map', 'map'
    elif j and j['kind'] == 'photo': kind, cat = ('still photo, held still' if j.get('move') == 'still' else 'still photo, slow push toward the ship'), 'still photo'
    else: kind, cat = 'archive/NOAA film (moving)', 'film'
    extra = {'text_card': ' + text card', 'number_clip': ' + number landing on its spoken word', 'timeline_bar': ' + animated timeline bar landing on 25 OCT 1944'}.get(tp, '')
    what = (j or {}).get('label') or s.get('tag') or (s.get('params') or {}).get('kicker') or f
    cnt[cat] += d; L.append(f"- {a:5.1f}  {d:4.1f}s  {kind}{extra} | {what}")
tot = sum(cnt.values()); L += ['', 'Screen time by type: ' + ', '.join(f"{k} {v / tot * 100:.0f}%" for k, v in cnt.most_common()), '',
                               'Frame sheets: sheet_NN_*.jpg, one frame per second, time stamped top-left (m:ss).']
open(OUT + '/BRIEF.md', 'w').write('\n'.join(L) + '\n'); print(L[-3])
