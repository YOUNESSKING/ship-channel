"""Depth comparison that goes DOWN (ship channel v6, 2026-12-03; critics: "the horizontal depth bars read like a spreadsheet; deep should
feel like going down"). Over a dimmed moving deep-sea clip: a surface line, then one column per item grows downward from it to scale,
with a counter at its tip; a big title line writes in on top, and an optional big comparison ("2x") lands on its word."""
from .common import rich, esc
from .abyss import scene

META = dict(name='depth_bars', about='Vertical depth columns growing down from a surface line, counters at the tips, big title and comparison.',
  variants=['down'],
  params={'items': 'list of {"label","value","at","dur","hero":bool}; the hero column is red', 'max': 'the scale maximum (default: the largest value)',
          'unit': 'unit after the counters (default "ft")', 'title': 'big line on top', 'title_at': 'when it writes in (default 0.1 s)',
          'big': 'optional big comparison, e.g. "2×"', 'big_sub': 'small line under it', 'big_at': 'when it lands'})

def build(ctx):
    p = ctx.id; its = ctx.p('items') or []; mx = float(ctx.p('max', max(float(i['value']) for i in its))); unit = ctx.p('unit', 'ft')
    top, H = 250.0, 370.0; xs = [430, 700] if len(its) == 2 else [400 + k * 220 for k in range(len(its))]; w = 130
    cols = ''; js = []
    for k, it in enumerate(its):
        h = H * float(it['value']) / mx; x = xs[k]; hero = it.get('hero')
        col = 'linear-gradient(180deg,rgba(217,87,43,.95),rgba(150,40,20,.95))' if hero else 'linear-gradient(180deg,rgba(200,220,235,.85),rgba(110,140,165,.85))'
        cols += (f'<div id="{p}-l{k}" class="blk op0" style="left:{x - 110}px;top:{top - 40}px;width:{w + 220}px;text-align:center"><div class="jo" style="color:#fff;font-size:20px;white-space:nowrap">{rich(it["label"])}</div></div>'
                 f'<div id="{p}-c{k}" style="position:absolute;left:{x}px;top:{top}px;width:{w}px;height:{h:.0f}px;background:{col};transform:scaleY(0);transform-origin:50% 0;box-shadow:0 0 24px rgba(0,0,0,.6)"></div>'
                 f'<div id="{p}-n{k}" class="cg" style="position:absolute;left:{x - 80}px;top:{top + h + 8:.0f}px;width:{w + 160}px;text-align:center;font-size:{50 if hero else 40}px;color:#fff;opacity:0;text-shadow:0 2px 14px #000">0</div>')
        at = ctx.t(it.get('at'), .3 + k); du = float(it.get('dur', .9))
        js.append(f"tl.fromTo('#{p}-l{k}',{{opacity:0}},{{opacity:1,duration:.25,immediateRender:false}},{at - .15:.3f});"
                  f"tl.to('#{p}-c{k}',{{scaleY:1,duration:{du},ease:'power2.in'}},{at:.3f});"
                  f"tl.set('#{p}-n{k}',{{opacity:1}},{at:.3f});counter('#{p}-n{k}',{at:.3f},{du},0,{float(it['value']):.0f},v=>Math.round(v).toLocaleString('en-US')+' {esc(unit).upper()}','power2.in');")
    surf = (f'<div style="position:absolute;left:330px;top:{top - 2}px;width:620px;height:3px;background:rgba(255,255,255,.85)"></div>'
            f'<div class="jo" style="position:absolute;left:220px;top:{top - 12}px;color:rgba(255,255,255,.75);font-size:16px">SURFACE</div>')
    title = ctx.p('title', '')
    tt = (f'<div id="{p}-t" class="blk op0" style="left:70px;top:105px;width:1100px;text-align:left"><span class="cg" style="font-size:66px;color:#fff;text-shadow:0 2px 18px #000">{rich(title)}</span></div>') if title else ''
    big = ctx.p('big'); bg = ''
    if big:
        bg = (f'<div id="{p}-b" class="blk op0" style="left:900px;top:360px;width:330px;text-align:left"><div class="cg" style="font-size:130px;color:#D9572B;line-height:1;text-shadow:0 2px 18px #000">{rich(big)}</div>'
              f'<div class="jo" style="color:#fff;font-size:22px;margin-top:8px">{rich(ctx.p("big_sub", ""))}</div></div>')
        js.append(f"drop('#{p}-b',{ctx.t(ctx.p('big_at'), 2.5) - .1:.3f});")
    if title: js.append(f"write('#{p}-t',{ctx.t(ctx.p('title_at'), .1):.3f},.5);")
    inner = (f'<div style="position:absolute;left:0;top:0;width:1280px;height:720px;background:rgba(2,10,18,{.15 if ctx.p("bg") == "abyss" else .55})"></div>' + surf + cols + tt + bg)
    ctx.js.append('\n'.join(js))
    return dict(html=(scene(ctx, floor=False, light=True, rise=1100) if ctx.p('bg') == 'abyss' else ctx.video((1.0, 1.06, '50% 70%'))) + ctx.overlay(inner))
