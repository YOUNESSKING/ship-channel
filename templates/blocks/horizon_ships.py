"""Animated horizon (ship channel v7, 2026-12-03; critics: "the 4 lands on a grainy photo with two hulls"; owner: "no footage? use
animation"). A dawn sky and a moving sea; warship silhouettes rise over the horizon one by one (masts first, as lookouts saw them),
each with a small count; the last count lands big on its word. Shapes are generic silhouettes, labelled ANIMATION by the shot tag."""
from .common import rich

META = dict(name='horizon_ships', about='Dawn horizon; ship silhouettes rise over it one by one with a count; big number on a word.',
  variants=['rise'],
  params={'n': 'number of ships (default 4)', 'at': 'first ship starts rising (default 0.2)', 'stagger': 'gap between ships (default 0.55)',
          'kicker': 'small caps line', 'number_at': 'when the big number lands (time spec)', 'kind': '"battleship" (pagoda mast, default)'})

def _ship(i, x, w):
    # generic pagoda-mast battleship silhouette, viewBox 0 0 200 80, waterline at y=66
    return (f'<svg id="{i}" viewBox="0 0 200 80" width="{w}" height="{w * .4:.0f}" style="position:absolute;left:{x}px;top:{430 - w * .4 * 66 / 80:.0f}px;overflow:visible">'
            '<g fill="#14191e">'
            '<path d="M0,58 L200,58 L190,66 L12,66 Z"/>'                                   # hull
            '<rect x="24" y="52" width="150" height="7"/>'                                 # deck line
            '<rect x="36" y="46" width="16" height="7" rx="2"/><rect x="56" y="45" width="16" height="8" rx="2"/>'   # fore turrets
            '<rect x="146" y="46" width="16" height="7" rx="2"/>'                          # aft turret
            '<path d="M84,52 L84,30 L88,30 L88,14 L92,14 L92,4 L95,4 L95,14 L99,14 L99,30 L104,30 L104,52 Z"/>'   # pagoda tower
            '<path d="M110,52 L113,26 L123,26 L126,52 Z"/>'                                # funnel
            '<rect x="132" y="22" width="2.5" height="31"/>'                               # main mast
            '<rect x="60" y="40" width="22" height="2"/><rect x="64" y="45" width="10" height="2"/>'   # gun barrels
            '</g></svg>')

def build(ctx):
    p = ctx.id; n = int(ctx.p('n', 4)); at = ctx.t(ctx.p('at'), .2); sg = float(ctx.p('stagger', .55))
    xs = [470, 660, 850, 1040][:n]; ws = [170, 190, 205, 225][:n]
    shimmer = ''.join(f'<div style="position:absolute;left:{-200 + (k * 137) % 1300}px;top:{440 + k * 13}px;width:{120 + (k * 53) % 200}px;height:2px;'
                      f'background:rgba(220,230,235,{.10 + (k % 3) * .05:.2f})"></div>' for k, _ in enumerate(range(20)))
    ships = ''.join(f'<div id="{p}-w{k}" style="position:absolute;left:0;top:0;width:1280px;height:430px;overflow:hidden">'
                    f'<div id="{p}-s{k}" style="position:absolute;left:0;top:0;width:1280px;height:430px">{_ship(f"{p}-g{k}", xs[k], ws[k])}</div></div>'
                    f'<div id="{p}-c{k}" class="cg" style="position:absolute;left:{xs[k] + ws[k] * .45 - 20:.0f}px;top:{430 - ws[k] * .4 - 60:.0f}px;width:40px;'
                    f'text-align:center;font-size:30px;color:#fff;opacity:0;text-shadow:0 2px 10px #000">{k + 1}</div>' for k in range(n))
    sky = ('<div style="position:absolute;left:0;top:0;width:1280px;height:430px;background:linear-gradient(180deg,#59626b 0%,#9aa3a8 70%,#c9c7bd 100%)"></div>'
           '<div style="position:absolute;left:0;top:0;width:1280px;height:430px;background:radial-gradient(ellipse 30% 20% at 25% 98%,rgba(255,226,190,.55),rgba(0,0,0,0))"></div>'
           '<div style="position:absolute;left:0;top:430px;width:1280px;height:290px;background:linear-gradient(180deg,#5d6870 0%,#2b343b 40%,#141a1f 100%)"></div>'
           f'<div id="{p}-sh" style="position:absolute;left:0;top:0;width:1280px;height:720px">{shimmer}</div>'
           '<div style="position:absolute;left:0;top:428px;width:1280px;height:3px;background:rgba(235,235,225,.35);filter:blur(1px)"></div>')
    haze = ''.join(f'<div id="{p}-fog{k}" style="position:absolute;left:{-300 + k * 520}px;top:{360 + k * 14}px;width:900px;height:120px;border-radius:50%;'
                   f'background:radial-gradient(ellipse,rgba(210,212,208,.42),rgba(210,212,208,0) 70%);filter:blur(14px)"></div>' for k in range(3))
    kick = ctx.p('kicker', '')
    big = (f'<div id="{p}-big" class="blk op0" style="left:80px;top:470px;width:600px;text-align:left">'
           + (f'<div class="jo gold">{rich(kick)}</div>' if kick else '') + f'<div class="cg" style="font-size:140px;color:#fff;line-height:1;text-shadow:0 3px 20px #000">{n}</div></div>')
    js = [f"tl.fromTo('#{p}-sh',{{x:0}},{{x:-60,duration:{ctx.dur:.3f},ease:'none',immediateRender:false}},{ctx.a:.3f});",
          f"tl.fromTo('#{p}-cam',{{scale:1}},{{scale:1.06,duration:{ctx.dur:.3f},ease:'none',transformOrigin:'70% 60%',immediateRender:false}},{ctx.a:.3f});"]
    for k in range(n):
        t = at + k * sg; hgt = ws[k] * .4
        js.append(f"tl.set('#{p}-s{k}',{{y:{hgt + 4:.0f}}},{ctx.a:.3f});tl.set('#{p}-c{k}',{{opacity:0}},{ctx.a:.3f});")
        js.append(f"tl.fromTo('#{p}-s{k}',{{y:{hgt:.0f}}},{{y:{hgt * .55:.0f},duration:.5,ease:'power1.out',immediateRender:false}},{t:.3f});"    # masts first
                  f"tl.to('#{p}-s{k}',{{y:0,duration:.9,ease:'power2.out'}},{t + .5:.3f});"
                  f"tl.fromTo('#{p}-c{k}',{{opacity:0,y:8}},{{opacity:1,y:0,duration:.25,immediateRender:false}},{t + .7:.3f});")
    js += [f"tl.fromTo('#{p}-fog{k}',{{x:0}},{{x:{90 - k * 60},duration:{ctx.dur:.3f},ease:'none',immediateRender:false}},{ctx.a:.3f});" for k in range(3)]
    nat = ctx.t(ctx.p('number_at'), at + n * sg + .3)
    js.append(f"tl.fromTo('#{p}-big',{{opacity:0,scale:1.3}},{{opacity:1,scale:1,duration:.35,ease:'power3.out',immediateRender:false,transformOrigin:'0 50%'}},{nat - .05:.3f});")
    ctx.js.append('\n'.join(js)); ctx.sfx('click', nat, .4)
    scene = (f'<div id="{p}-cam" class="clip" data-start="{ctx.a:.3f}" data-duration="{ctx.dur:.3f}" data-track-index="1" '
             f'style="position:absolute;left:0;top:0;width:1280px;height:720px;overflow:hidden">{sky}{ships}{haze}</div>')
    return dict(html=scene + ctx.overlay(big, z=10))
