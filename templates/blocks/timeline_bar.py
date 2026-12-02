"""Timeline bar over a moving clip (ship channel v5, 2026-12-02; Forgotten Fleet study: their timelines come back every time the script
returns to a date). A bar slides in at the top, the gold marker travels from `from` to `mark` and lands with a soft pulse, then the
date label writes in under it. Earlier visits ("ghosts") stay on the bar as hollow dots, so a callback to 1944 shows the 1944 dot
already there. Labels stay out of the YouTube top-right corner and the bottom 10 % (safe_area.js)."""
from .common import esc, rich, WARM
RED = '#D9572B'   # channel accent (STYLE_LOCK: no gold/yellow)

META = dict(name='timeline_bar',
  about='Year bar at the top of a moving clip; the marker travels to a date and the label writes in. Reuse with "ghosts" for callbacks.',
  variants=['top'],
  params={'span': '[first_year, last_year] of the bar, e.g. [1941, 2022]',
          'mark': 'where the marker lands (a year, decimals allowed: 1944.82 = late Oct 1944)',
          'from': 'where the marker starts (default: first year; set it to the previous mark for a callback)',
          'label': 'date text under the marker, e.g. "25 OCT 1944"',
          'ticks': 'years printed on the bar (default: first and last year)',
          'ghosts': 'earlier marks shown as hollow dots: [[1944.82, "1944"], ...] (the label is optional)',
          'at': 'when the bar appears (time spec; default 0.15 s)', 'move': 'marker travel time in s (default 1.0)',
          'push': 'clip push [from, to, origin] (default [1.0, 1.07, "50% 55%"])'})

X0, X1, Y = 150, 1130, 124

def _x(year, y0, y1):
    return X0 + (X1 - X0) * (float(year) - y0) / float(y1 - y0)

def build(ctx):
    p = ctx.id
    span = ctx.p('span');
    if not span or len(span) != 2: raise KeyError('"span" = [first_year, last_year]')
    y0, y1 = float(span[0]), float(span[1])
    mk = float(ctx.p('mark')); fr = float(ctx.p('from', y0)); lab = ctx.p('label', '')
    ticks = ctx.p('ticks') or [int(y0), int(y1)]; ghosts = ctx.p('ghosts') or []
    at = ctx.t(ctx.p('at'), .15); mv = float(ctx.p('move', 1.0))
    xm, xf = _x(mk, y0, y1), _x(fr, y0, y1)
    svg = [f'<svg width="1280" height="720" viewBox="0 0 1280 720" style="position:absolute;left:0;top:0;overflow:visible">',
           f'<line x1="{X0}" y1="{Y}" x2="{X1}" y2="{Y}" stroke="{WARM}" stroke-opacity=".35" stroke-width="3"/>',
           f'<line id="{p}-prog" x1="{X0}" y1="{Y}" x2="{xf:.1f}" y2="{Y}" stroke="{RED}" stroke-width="5" stroke-linecap="round"/>']
    for t in ticks:
        x = _x(t, y0, y1)
        svg.append(f'<line x1="{x:.1f}" y1="{Y-10}" x2="{x:.1f}" y2="{Y+10}" stroke="{WARM}" stroke-width="2" stroke-opacity=".8"/>')
    for g in ghosts:
        gx = _x(g[0], y0, y1)
        svg.append(f'<circle cx="{gx:.1f}" cy="{Y}" r="9" fill="none" stroke="{WARM}" stroke-width="2.5" stroke-opacity=".85"/>')
    svg.append(f'<circle id="{p}-ring" cx="0" cy="{Y}" r="12" fill="none" stroke="{RED}" stroke-width="3" opacity="0"/>'
               f'<g id="{p}-mk"><circle cx="0" cy="{Y}" r="11" fill="{RED}" stroke="#000" stroke-width="2"/></g></svg>')
    tick_txt = ''.join(f'<div class="jo abs tl-t" style="left:{_x(t, y0, y1) - 80:.0f}px;top:{Y-62}px;width:160px;text-align:center">{esc(t)}</div>' for t in ticks)
    gh_txt = ''.join(f'<div class="jo abs tl-g" style="left:{_x(g[0], y0, y1) - 150:.0f}px;top:{Y+22}px;width:300px;text-align:center;opacity:.75;white-space:nowrap">{esc(g[1])}</div>'
                     for g in ghosts if len(g) > 1 and g[1] and abs(_x(g[0], y0, y1) - xm) > 260)
    lx = min(max(xm - 170, 70), 1280 - 70 - 340)
    label = f'<div id="{p}-lab" class="cg abs op0" style="left:{lx:.0f}px;top:{Y+24}px;width:340px;text-align:center;font-size:44px;color:#fff">{rich(lab)}</div>' if lab else ''
    inner = (f'<div style="position:absolute;left:0;top:0;width:1280px;height:300px;background:linear-gradient(180deg,rgba(6,8,10,.88) 0%,rgba(6,8,10,.82) 62%,rgba(6,8,10,0) 100%)"></div>'
             f'<div id="{p}-blk" class="op0" style="position:absolute;left:0;top:0;width:1280px;height:720px">{"".join(svg)}{tick_txt}{gh_txt}{label}</div>')
    pu = ctx.p('push', [1.0, 1.07, '50% 55%'])
    h = ctx.video(tuple(pu)) + ctx.overlay(inner)
    land = at + .35 + mv
    js = [f"drop('#{p}-blk',{at - .1:.3f});",
          f"gsap.set('#{p}-mk',{{x:{xf:.1f}}});gsap.set('#{p}-ring',{{attr:{{cx:{xm:.1f}}}}});",
          f"tl.to('#{p}-mk',{{x:{xm:.1f},duration:{mv},ease:'power2.inOut'}},{at + .35:.3f});",
          f"tl.fromTo('#{p}-prog',{{attr:{{x2:{xf:.1f}}}}},{{attr:{{x2:{xm:.1f}}},duration:{mv},ease:'power2.inOut',immediateRender:false}},{at + .35:.3f});",
          f"tl.fromTo('#{p}-ring',{{opacity:.9,attr:{{r:12}}}},{{opacity:0,attr:{{r:46}},duration:.9,ease:'power2.out',immediateRender:false}},{land:.3f});"]
    if lab: js.append(f"write('#{p}-lab',{land + .05:.3f},.6);")
    ctx.js.append('\n'.join(js))
    ctx.sfx('tick', land, .5)
    return dict(html=h, css='.tl-t,.tl-g{font-size:26px !important;letter-spacing:.12em !important}')
