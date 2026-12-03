"""Kinetic type over moving film (ship channel v7, 2026-12-03; critics: "the emotional peak is a static page shown twice; put the quote
on screen phrase by phrase over moving film"). Lines write in one by one on their spoken words, centred, over a dimmed clip; an
optional kicker names the source. Also used for short spoken lists (roadmaps)."""
from .common import rich

META = dict(name='kinetic', about='Lines of big text written in one by one on their words, over a dimmed moving clip; kicker on top.',
  variants=['lines'],
  params={'lines': 'list of {"text","at","color","size"} (time specs; colour default white, size default 64)', 'kicker': 'source line on top',
          'dim': 'clip dimming 0-1 (default .55)', 'top': 'top of the first line in px (default: centred)'})

def build(ctx):
    p = ctx.id; ls = ctx.p('lines') or []; dim = float(ctx.p('dim', .55))
    sizes = [int(l.get('size', 64)) for l in ls]; H = sum(s * 1.18 for s in sizes)
    top = float(ctx.p('top', 360 - H / 2 + 20)); y = top; body = ''; js = []
    for k, l in enumerate(ls):
        body += (f'<div id="{p}-l{k}" class="blk op0" style="left:60px;top:{y:.0f}px;width:1160px;text-align:center">'
                 f'<span class="cg" style="font-size:{sizes[k]}px;color:{l.get("color", "#fff")};text-shadow:0 3px 22px #000">{rich(l["text"])}</span></div>')
        y += sizes[k] * 1.18
        t = ctx.t(l.get('at'), .3 + k * .8)
        js.append(f"tl.fromTo('#{p}-l{k}',{{opacity:0,y:14,filter:'blur(6px)'}},{{opacity:1,y:0,filter:'blur(0px)',duration:.45,ease:'power2.out',immediateRender:false}},{t - .05:.3f});")
    kick = ctx.p('kicker')
    if kick:
        body = (f'<div id="{p}-k" class="blk op0" style="left:0;top:{top - 70:.0f}px;width:1280px;text-align:center"><div class="jo gold">{rich(kick)}</div></div>') + body
        js.append(f"drop('#{p}-k',{ctx.a + .05:.3f});")
    scrim = f'<div style="position:absolute;left:0;top:0;width:1280px;height:720px;background:rgba(0,0,0,{dim})"></div>'
    ctx.js.append('\n'.join(js))
    return dict(html=ctx.video((1.0, 1.07, '50% 50%')) + ctx.overlay(scrim + body, z=10))
