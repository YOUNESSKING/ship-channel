"""Torpedo / course tracks drawn on a (held) map frame (ship channel v5, 2026-12-03; critics: "animate three torpedo tracks toward the
cruiser"). Dashed white lines grow from a start point to targets, staggered, landing on a word; an optional stamp writes in at the top."""
from .common import rich

META = dict(name='map_tracks', about='Dashed tracks that draw from one point to targets on a map clip, on a word; optional stamp text.',
  variants=['draw'],
  params={'from': '[x, y] start point in the 1280x720 stage', 'to': 'list of [x, y] targets', 'at': 'when the first track starts (time spec)',
          'dur': 'draw time per track (default 0.9 s)', 'stagger': 'delay between tracks (default 0.25 s)', 'stamp': 'optional text, e.g. "3 TORPEDOES"',
          'stamp_at': 'when the stamp writes in (default: the first track)', 'color': 'track colour (default white)', 'stamp_top': 'stamp top in px (default 560)', 'dot_color': 'end-dot colour (default red)',
          'sets': 'extra track sets: list of {"from","to","at","color","dot_color","dur","stagger"} (e.g. red fire lines converging on a ship)',
          'label': 'optional {"text","x","y","at"} small caps label on the map'})

def build(ctx):
    p = ctx.id; x0, y0 = ctx.p('from'); tos = ctx.p('to') or []
    at = ctx.t(ctx.p('at'), .3); du = float(ctx.p('dur', .9)); sg = float(ctx.p('stagger', .25)); col = ctx.p('color', '#ffffff'); dc = ctx.p('dot_color', '#D9572B')
    paths = ''.join(f'<path id="{p}-t{k}" pathLength="1" d="M{x0},{y0} L{x},{y}" stroke="{col}" stroke-width="4" stroke-linecap="round" fill="none" '
                    f'stroke-dasharray="1" stroke-dashoffset="1" style="filter:drop-shadow(0 0 4px rgba(0,0,0,.8))"/>'
                    f'<circle id="{p}-h{k}" cx="{x}" cy="{y}" r="9" fill="{dc}" stroke="#fff" stroke-width="2" opacity="0"/>' for k, (x, y) in enumerate(tos))
    for m, st in enumerate(ctx.p('sets') or []):
        fx, fy = st['from']; c2 = st.get('color', '#D9572B'); d2 = st.get('dot_color', c2)
        paths += ''.join(f'<path id="{p}-s{m}t{k}" pathLength="1" d="M{fx},{fy} L{x},{y}" stroke="{c2}" stroke-width="4" stroke-linecap="round" fill="none" '
                         f'stroke-dasharray="1" stroke-dashoffset="1" style="filter:drop-shadow(0 0 5px rgba(0,0,0,.9))"/>'
                         f'<circle id="{p}-s{m}h{k}" cx="{x}" cy="{y}" r="10" fill="{d2}" stroke="#fff" stroke-width="2" opacity="0"/>' for k, (x, y) in enumerate(st['to']))
    stamp = ctx.p('stamp'); stop = float(ctx.p('stamp_top', 560))
    inner = (f'<svg width="1280" height="720" viewBox="0 0 1280 720" style="position:absolute;left:0;top:0">{paths}</svg>'
             + (f'<div id="{p}-sb" class="blk op0" style="left:0;top:{stop:.0f}px;width:1280px;text-align:center"><span class="cg" style="font-size:70px;color:#fff;'
                f'text-shadow:0 2px 18px #000">{rich(stamp)}</span></div>' if stamp else ''))
    lb = ctx.p('label')
    if lb: inner += (f'<div id="{p}-lb" class="blk op0" style="left:{lb["x"]}px;top:{lb["y"]}px;width:420px;text-align:left"><span class="jo" style="color:#fff;background:rgba(4,10,16,.7);padding:4px 10px;border:1px solid rgba(255,255,255,.6)">{rich(lb["text"])}</span></div>')
    h = ctx.video((1.0, 1.05, f'{x0 / 12.8:.0f}% {y0 / 7.2:.0f}%')) + ctx.overlay(inner)
    js = []
    for k in range(len(tos)):
        t = at + k * sg
        js.append(f"tl.fromTo('#{p}-t{k}',{{strokeDashoffset:1}},{{strokeDashoffset:0,duration:{du},ease:'power1.out',immediateRender:false}},{t:.3f});")
        js.append(f"tl.fromTo('#{p}-h{k}',{{opacity:0}},{{opacity:1,duration:.2,immediateRender:false}},{t + du:.3f});")
    for m, st in enumerate(ctx.p('sets') or []):
        t0 = ctx.t(st.get('at'), 1.0); d2 = float(st.get('dur', .5)); g2 = float(st.get('stagger', .12))
        for k in range(len(st['to'])):
            t = t0 + k * g2
            js.append(f"tl.fromTo('#{p}-s{m}t{k}',{{strokeDashoffset:1}},{{strokeDashoffset:0,duration:{d2},ease:'power2.in',immediateRender:false}},{t:.3f});")
            js.append(f"tl.fromTo('#{p}-s{m}h{k}',{{opacity:0,scale:.3,transformOrigin:'50% 50%'}},{{opacity:1,scale:1.6,duration:.25,immediateRender:false}},{t + d2:.3f});")
    if lb: js.append(f"drop('#{p}-lb',{ctx.t(lb.get('at'), .2) - .1:.3f});")
    if stamp: js.append(f"drop('#{p}-sb',{ctx.t(ctx.p('stamp_at'), at - ctx.a) - .1:.3f});")
    ctx.js.append('\n'.join(js))
    return dict(html=h)
