"""Animated deep ocean (ship channel v7, 2026-12-03; owner: "no footage? use animation, be creative" - replaces NOAA sea-floor
film, which showed unrelated creatures). Pure HTML/CSS: a water gradient that darkens with depth, three layers of marine snow
rising past the camera (= we sink), fading light shafts near the surface, and optionally a lit sea floor with silt and nodules.

Use as a block (variant "descent": depth counter running to a value, then a big line on its word), or call `scene(ctx, ...)` from
another block (hull_break, depth_bars) to get the background html."""
import random
from .common import rich

LONG_OK = ('descent',)
META = dict(name='abyss', about='Animated deep ocean: sinking camera, marine snow, fading light, optional sea floor; depth counter + big line.',
  variants=['descent'],
  params={'to': 'depth counted to (default 22600)', 'unit': 'counter unit (default FT)', 'count_at': 'when the count starts (default 0.1)',
          'count_dur': 'count length (default: to the big line)', 'text': 'big line, e.g. "4 MILES DOWN"', 'text_at': 'when it lands',
          'floor': 'show the sea floor at the end (default true)'})

def scene(ctx, floor=False, light=True, rise=1100, seed=7, track=1, floor_in=None):
    """Background html for the current shot; appends its js to ctx.js."""
    p = ctx.id; a, d = ctx.a, ctx.dur; R = random.Random(seed)
    layers = ''
    for k, (n, smin, smax, op, sp) in enumerate([(70, 1, 2, .35, .45), (45, 2, 3, .5, .75), (18, 3, 6, .55, 1.15)]):
        dots = ''.join(f'<i style="position:absolute;left:{R.uniform(0, 1280):.0f}px;top:{R.uniform(0, 720 + rise * sp):.0f}px;width:{(s := R.uniform(smin, smax)):.1f}px;'
                       f'height:{s:.1f}px;border-radius:50%;background:rgba(210,230,240,{R.uniform(op * .5, op):.2f});'
                       f'{"filter:blur(1.5px);" if k == 2 else ""}"></i>' for _ in range(n))
        layers += f'<div id="{p}-ms{k}" style="position:absolute;left:0;top:0;width:1280px;height:{720 + rise * sp:.0f}px">{dots}</div>'
        ctx.js.append(f"tl.fromTo('#{p}-ms{k}',{{y:0}},{{y:{-rise * sp:.0f},duration:{d:.3f},ease:'none',immediateRender:false}},{a:.3f});")
    rays = ''
    if light:
        rays = ''.join(f'<div style="position:absolute;left:{x}px;top:-120px;width:{w}px;height:900px;transform:rotate({r}deg);transform-origin:50% 0;'
                       f'background:linear-gradient(180deg,rgba(140,200,230,.20),rgba(140,200,230,0) 75%);filter:blur(10px)"></div>'
                       for x, w, r in [(260, 90, 14), (520, 140, 6), (760, 70, -4), (980, 120, -12)])
        rays = f'<div id="{p}-rays" style="position:absolute;left:0;top:0;width:1280px;height:720px">{rays}</div>'
        ctx.js.append(f"tl.fromTo('#{p}-rays',{{opacity:1,y:0}},{{opacity:0,y:-160,duration:{min(d, 3.5):.3f},ease:'power1.in',immediateRender:false}},{a:.3f});")
    fl = ''
    if floor:
        nod = ''.join(f'<i style="position:absolute;left:{R.uniform(0, 1280):.0f}px;top:{(y := R.uniform(30, 250)):.0f}px;width:{(w := 6 + y / 14 + R.uniform(0, 8)):.0f}px;'
                      f'height:{w * .45:.0f}px;border-radius:50%;background:rgba(10,14,16,.75);box-shadow:0 1px 0 rgba(140,160,160,.25)"></i>' for _ in range(110))
        fl = (f'<div id="{p}-floor" style="position:absolute;left:-40px;top:470px;width:1360px;height:300px;'
              f'background:linear-gradient(180deg,rgba(40,50,52,0),rgba(52,62,62,.95) 18%,rgba(34,40,40,1));">{nod}</div>'
              f'<div style="position:absolute;left:0;top:0;width:1280px;height:720px;background:radial-gradient(ellipse 55% 42% at 50% 66%,rgba(170,210,225,.20),rgba(0,0,0,0) 70%)"></div>')
    if floor and floor_in is not None:   # the sea floor comes up into view at the end of a descent
        ctx.js.append(f"tl.set('#{p}-floor',{{y:330}},{a:.3f});tl.to('#{p}-floor',{{y:0,duration:{max(.4, a + d - floor_in):.3f},ease:'power2.out'}},{floor_in:.3f});")
    dark = f'<div id="{p}-dk" style="position:absolute;left:0;top:0;width:1280px;height:720px;background:#000;opacity:0"></div>'
    ctx.js.append(f"tl.fromTo('#{p}-dk',{{opacity:0}},{{opacity:{.15 if floor else .45},duration:{d:.3f},ease:'none',immediateRender:false}},{a:.3f});")
    ctx.js.append(f"tl.fromTo('#{p}-ab',{{scale:1}},{{scale:1.05,duration:{d:.3f},ease:'none',transformOrigin:'50% 60%',immediateRender:false}},{a:.3f});")
    bg = 'linear-gradient(180deg,#0d3448 0%,#06202e 45%,#020b11 100%)' if light else 'linear-gradient(180deg,#041722 0%,#020c13 55%,#010508 100%)'
    return (f'<div id="{p}-ab" class="clip" data-start="{a:.3f}" data-duration="{d:.3f}" data-track-index="{track}" '
            f'style="position:absolute;left:0;top:0;width:1280px;height:720px;overflow:hidden;background:{bg}">{rays}{layers}{fl}{dark}</div>')

def build(ctx):
    p = ctx.id; to = float(ctx.p('to', 22600)); unit = ctx.p('unit', 'FT')
    tat = ctx.t(ctx.p('text_at'), ctx.dur - 1.0); cat = ctx.t(ctx.p('count_at'), .1); cd = float(ctx.p('count_dur', max(.8, tat - cat)))
    h = scene(ctx, floor=bool(ctx.p('floor', True)), light=True, rise=1400, floor_in=cat + cd * .6)
    inner = (f'<div id="{p}-n" class="cg" style="position:absolute;left:0;top:250px;width:1280px;text-align:center;font-size:120px;color:#fff;text-shadow:0 4px 30px #000">0</div>'
             f'<div id="{p}-t" class="blk op0" style="left:0;top:410px;width:1280px;text-align:center"><span class="cg" style="font-size:64px;color:#D9572B;text-shadow:0 3px 20px #000">{rich(ctx.p("text", ""))}</span></div>')
    ctx.js.append(f"counter('#{p}-n',{cat:.3f},{cd:.3f},0,{to:.0f},v=>Math.round(v).toLocaleString('en-US')+' {unit}','power1.in');"
                  f"tl.fromTo('#{p}-t',{{opacity:0,scale:1.25}},{{opacity:1,scale:1,duration:.35,ease:'power3.out',immediateRender:false}},{tat - .05:.3f});")
    ctx.sfx('thud', tat, .5)
    return dict(html=h + ctx.overlay(inner, z=10))
