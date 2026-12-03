"""Sound for Did Her Torpedo Hit Chokai? (TREATMENT.md): room tone, a pendulum tick every 0.5 s (accent every 2 s), shutter on
photo cut-ins, paper on cards, pencil on the circle and the strike, one deep thump on DISPUTED, then ticks only. No music."""
import json, os, sys
import numpy as np, soundfile as sf
LIB = os.environ['LIB']; sys.path.insert(0, os.path.join(LIB, 'core/audio'))
import sfx as X
HERE = os.path.dirname(os.path.abspath(__file__)); ev = json.load(open(os.path.join(HERE, 'events.json')))
SR = X.SR; dur = ev['dur']; n = int(dur * SR) + SR; L = np.zeros(n); R = np.zeros(n)
def add(x, at, g, pan=0.0):
    i = int(at * SR); x = x[: max(0, n - i)] * g; L[i:i + len(x)] += x * (1 - max(0, pan)); R[i:i + len(x)] += x * (1 + min(0, pan))
def tick(acc):
    d = .05; t = X.t_(d); return X.norm(X.bp(X.noise(d), 1800, 5200) * X.env_exp(d, .004) + np.sin(2 * np.pi * (1650 if acc else 1320) * t) * X.env_exp(d, .01) * .4)
def shutter():
    d = .12; return X.norm(X.hp(X.noise(d), 1500) * (X.env_exp(d, .006) + np.roll(X.env_exp(d, .008), int(.05 * SR)) * .7))
def paper():
    d = .35; t = X.t_(d); return X.norm(X.bp(X.noise(d), 900, 6000) * np.sin(np.pi * t / d) ** 2 * (0.6 + 0.4 * np.sin(2 * np.pi * 23 * t)))
def pencil():
    d = .5; t = X.t_(d); return X.norm(X.bp(X.noise(d), 2500, 7000) * (0.5 + 0.5 * np.abs(np.sin(2 * np.pi * 9 * t))) * np.minimum(1, (d - t) / .1))
room = X.lp(X.brown(dur + 1), 400); add(room, 0, .05)
for e in ev['ev']:
    k = e['type']
    if k == 'tick': add(tick(e.get('acc')), e['t'], .10 if e['t'] < 15.2 else .07, -.2)
    elif k == 'shutter': add(shutter(), e['t'], .28)
    elif k == 'paper': add(paper(), e['t'], .22, .2)
    elif k == 'pencil': add(pencil(), e['t'], .18, -.1)
    elif k == 'thump': add(X.thump(1.0, 55), e['t'], .7)
mix = np.stack([L, R], 1)[: int(dur * SR)]; mix = mix / max(1e-9, np.abs(mix).max()) * .8
sf.write(os.path.join(HERE, 'out', 'mix.wav'), mix.astype(np.float32), SR); print('mix', mix.shape)
