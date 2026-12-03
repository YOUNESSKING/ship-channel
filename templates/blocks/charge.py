"""Animated charge (ship channel v7, 2026-12-03; critics: '"she charged a fleet" plays over specks'; owner: "use animation").
A hazy dawn sea: a line of big warship silhouettes on the horizon, and one small escort in the foreground racing toward them with a
bow wave and a wake, while shell splashes rise around her. Generic silhouettes, labelled ANIMATION by the shot tag."""
from .horizon_ships import _ship

META = dict(name='charge', about='Small ship races at a horizon line of big warships; wake, bow wave, shell splashes. Animation.',
  variants=['run'],
  params={'splash_at': 'list of time specs for shell splashes (default spread over the shot)', 'n': 'enemy ships on the horizon (default 6)'})

def _escort(i):
    # small destroyer-escort silhouette, viewBox 0 0 200 60, waterline y=48, bow to the right
    return (f'<svg id="{i}" viewBox="0 0 200 60" width="300" height="90" style="position:absolute;left:0;top:0;overflow:visible"><g fill="#0d1115">'
            '<path d="M0,40 L196,38 L182,50 L8,50 Z"/><rect x="40" y="33" width="110" height="7"/>'
            '<path d="M120,33 L120,20 L136,20 L140,33 Z"/><path d="M96,33 L99,18 L109,18 L110,33 Z"/>'
            '<rect x="126" y="2" width="2.5" height="20"/><rect x="150" y="30" width="14" height="5" rx="2"/><rect x="28" y="30" width="14" height="5" rx="2"/>'
            '<rect x="66" y="29" width="22" height="4"/></g></svg>')

def build(ctx):
    p = ctx.id; a, d = ctx.a, ctx.dur; n = int(ctx.p('n', 6))
    hz = 380
    sky = (f'<div style="position:absolute;left:0;top:0;width:1280px;height:{hz}px;background:linear-gradient(180deg,#4f5961 0%,#8e979c 70%,#bdb8ab 100%)"></div>'
           f'<div style="position:absolute;left:0;top:{hz}px;width:1280px;height:{720 - hz}px;background:linear-gradient(180deg,#5a656c 0%,#323c43 35%,#161c21 100%)"></div>')
    enemy = ''
    for k in range(n):
        w = 120 + (k % 3) * 25; x = 420 + k * 130
        enemy += f'<div style="position:absolute;left:0;top:{hz - 430}px;opacity:.5;filter:blur(1px)">{_ship(f"{p}-e{k}", x, w)}</div>'
    haze = ''.join(f'<div id="{p}-fog{k}" style="position:absolute;left:{-300 + k * 500}px;top:{hz - 70 + k * 12}px;width:900px;height:110px;border-radius:50%;'
                   f'background:radial-gradient(ellipse,rgba(200,205,205,.35),rgba(200,205,205,0) 70%);filter:blur(12px)"></div>' for k in range(3))
    flashes = ''.join(f'<div id="{p}-mf{k}" style="position:absolute;left:{470 + k * 260}px;top:{hz - 40}px;width:40px;height:22px;border-radius:50%;'
                      f'background:radial-gradient(ellipse,rgba(255,230,170,1),rgba(255,160,60,0) 70%);opacity:0"></div>' for k in range(3))
    # the escort: starts lower-left, runs up-right toward the line (perspective: grows smaller as it goes)
    esc = (f'<div id="{p}-esc" style="position:absolute;left:0;top:0;width:300px;height:90px">'
           f'<div style="position:absolute;left:-520px;top:58px;width:540px;height:12px;background:linear-gradient(90deg,rgba(235,240,240,0),rgba(235,240,240,.75));filter:blur(3px)"></div>'
           f'<div id="{p}-bw" style="position:absolute;left:270px;top:44px;width:60px;height:26px;border-radius:50%;background:radial-gradient(ellipse,rgba(245,248,248,.9),rgba(245,248,248,0) 70%)"></div>'
           f'{_escort(p + "-de")}</div>')
    sps = ctx.p('splash_at') or [.5, 1.2, 1.9, 2.5]
    spl = ''; js = []
    pos = [(-60, -40), (220, -30), (40, -55), (300, -45), (120, -60)]
    for k, s in enumerate(sps):
        t = ctx.t(s); dx, dy = pos[k % len(pos)]
        spl += (f'<div id="{p}-sp{k}" style="position:absolute;left:0;top:0;width:90px;height:150px;transform-origin:50% 100%;opacity:0">'
                f'<div style="position:absolute;left:30px;top:40px;width:30px;height:110px;border-radius:50% 50% 30% 30%;background:linear-gradient(0deg,rgba(240,244,244,.95),rgba(240,244,244,.35));filter:blur(3px)"></div>'
                f'<div style="position:absolute;left:5px;top:0;width:80px;height:80px;border-radius:50%;background:radial-gradient(circle,rgba(240,244,244,.8),rgba(240,244,244,0) 68%);filter:blur(4px)"></div>'
                f'<div style="position:absolute;left:-10px;top:120px;width:110px;height:30px;border-radius:50%;background:radial-gradient(ellipse,rgba(240,244,244,.7),rgba(240,244,244,0) 70%);filter:blur(3px)"></div></div>')
        frac = min(1, max(0, (t - a) / d)); ex = 80 + frac * 420; ey = 520 - frac * 150     # escort position at that time
        js.append(f"tl.set('#{p}-sp{k}',{{left:{ex + 120 + dx * (1 - frac * .5):.0f},top:{ey - 70 + dy:.0f}}},{a:.3f});"
                  f"tl.fromTo('#{p}-sp{k}',{{opacity:0,scaleY:.1}},{{opacity:1,scaleY:1,duration:.35,ease:'power2.out',immediateRender:false}},{t:.3f});"
                  f"tl.to('#{p}-sp{k}',{{opacity:0,scaleY:1.2,duration:.7,ease:'power1.in'}},{t + .35:.3f});")
        mf = k % 3
        js.append(f"tl.fromTo('#{p}-mf{mf}',{{opacity:0}},{{opacity:1,duration:.08,immediateRender:false}},{t - .45:.3f});tl.to('#{p}-mf{mf}',{{opacity:0,duration:.25}},{t - .37:.3f});")
    js += [f"tl.fromTo('#{p}-esc',{{x:80,y:520,scale:1.25}},{{x:500,y:370,scale:.8,duration:{d:.3f},ease:'none',immediateRender:false}},{a:.3f});",
           f"tl.fromTo('#{p}-bw',{{scale:.8}},{{scale:1.2,duration:.3,yoyo:true,repeat:{int(d / .3)},ease:'sine.inOut',immediateRender:false}},{a:.3f});",
           f"tl.fromTo('#{p}-cam',{{scale:1}},{{scale:1.07,duration:{d:.3f},ease:'none',transformOrigin:'60% 55%',immediateRender:false}},{a:.3f});"]
    js += [f"tl.fromTo('#{p}-fog{k}',{{x:0}},{{x:{80 - k * 50},duration:{d:.3f},ease:'none',immediateRender:false}},{a:.3f});" for k in range(3)]
    ctx.js.append('\n'.join(js))
    for s in sps[:2]: ctx.sfx('boom', ctx.t(s), .5)
    return dict(html=(f'<div id="{p}-cam" class="clip" data-start="{a:.3f}" data-duration="{d:.3f}" data-track-index="1" '
                      f'style="position:absolute;left:0;top:0;width:1280px;height:720px;overflow:hidden">{sky}{enemy}{flashes}{haze}{spl}{esc}</div>'))
