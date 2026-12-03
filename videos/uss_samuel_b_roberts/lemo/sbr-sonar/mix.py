"""Sound for Four Miles Down (TREATMENT.md, sound design table): deep-water rumble bed, sonar pings with two echoes,
a soft surge per sweep push, a struck metallic ring when the scan meets the hull. No music (the channel's bed goes under it)."""
import json, os, sys
import numpy as np, soundfile as sf
LIB = os.environ['LIB']; sys.path.insert(0, os.path.join(LIB, 'core/audio'))
import sfx as X
HERE = os.path.dirname(os.path.abspath(__file__)); ev = json.load(open(os.path.join(HERE, 'events.json')))
SR = X.SR; dur = ev['dur']; n = int(dur * SR) + SR
L = np.zeros(n); R = np.zeros(n)
def add(x, at, g, pan=0.0):
    i = int(at * SR); x = x[: max(0, n - i)] * g; L[i:i + len(x)] += x * (1 - max(0, pan)); R[i:i + len(x)] += x * (1 + min(0, pan))
def ping():
    d = 1.6; t = X.t_(d); s = np.sin(2 * np.pi * 1180 * t) * X.env_exp(d, .35) + 0.3 * np.sin(2 * np.pi * 2360 * t) * X.env_exp(d, .12)
    return X.norm(s * np.minimum(1, t / .004))
def ring(warm=False):
    d = 2.2; t = X.t_(d); fs = [523, 1312, 2148] if warm else [741, 1867, 3013]
    s = sum(a * np.sin(2 * np.pi * f * t) * X.env_exp(d, tau) for f, a, tau in zip(fs, [1, .5, .3], [.9, .45, .25]))
    return X.norm(s + X.hp(X.noise(d), 3000) * X.env_exp(d, .004) * .3)
bed = X.lp(X.brown(dur + 1), 180)
add(bed * np.minimum(1, X.t_(dur + 1) / .8) * np.minimum(1, (dur + 1 - X.t_(dur + 1)) / 1.2), 0, .22)
for e in ev['ev']:
    if e['type'] == 'ping':
        p = ping(); add(p, e['t'], .5); add(X.lp(p, 2500), e['t'] + .45, .22, .3); add(X.lp(p, 1800), e['t'] + .9, .12, -.3)
    elif e['type'] == 'surge':
        add(X.lp(X.whoosh(.5), 900), e['t'], .16 * e.get('v', 1.0), -.4 + .8 * ((e['t'] * 7) % 1))
    elif e['type'] == 'ring':
        add(ring(e.get('warm', False)), e['t'], .28)
mix = np.stack([L, R], 1)[: int(dur * SR)]
mix = X.limit(mix / max(1e-9, np.abs(mix).max()) * .8) if hasattr(X, 'limit') else mix
sf.write(os.path.join(HERE, 'out', 'mix.wav'), mix.astype(np.float32), SR)
print('mix', mix.shape, 'peak', float(np.abs(mix).max()))
