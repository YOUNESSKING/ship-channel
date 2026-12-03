"""Action clip (ship channel v8, 2026-12-03; owner: "when they say fire, show a ship firing, cinematically"). Archive film of guns
firing, cut so each muzzle flash lands on its word, with the trailer grammar from the cinematic-editing research:
a fast punch-in aimed at the gun (never the centre), a short decaying camera shake, and an optional 2-frame white impact flash
(ration it: biggest hit only, max 3 flashes a second). Optional number / kicker card like number_clip "right"."""
from .common import rich

META = dict(name='action_clip', about='Archive firing film with punch-in, decaying shake and optional impact flash on each hit (time specs).',
  variants=['hits'],
  params={'hits': 'list of {"at": time spec of the flash, "origin": "x% y%" (the gun), "punch": scale (default 1.10), "flash": bool, "shake": px (default 7)}',
          'kicker': 'optional small caps line', 'number': 'optional big number', 'unit': 'optional unit', 'number_at': 'when the number lands',
          'sub': 'optional line under the number', 'sub_at': 'when it writes in'})

def build(ctx):
    p = ctx.id; vid = f'{p}_v'; hits = ctx.p('hits') or []
    h = ctx.video(None)                                   # no slow push: the hits drive the camera
    js = [f"tl.set('#{vid}',{{scale:1.03,transformOrigin:'50% 50%'}},{ctx.a:.3f});"]
    flash = f'<div id="{p}-fl" style="position:absolute;left:0;top:0;width:1280px;height:720px;background:#fff;opacity:0;mix-blend-mode:screen"></div>'
    for k, ht in enumerate(hits):
        t = ctx.t(ht['at']); o = ht.get('origin', '50% 45%'); pu = float(ht.get('punch', 1.10)); sh = float(ht.get('shake', 7))
        js.append(f"tl.to('#{vid}',{{scale:{pu:.3f},transformOrigin:'{o}',duration:.12,ease:'power4.out'}},{t:.3f});"
                  f"tl.to('#{vid}',{{scale:{1.03 + (pu - 1.03) * .55:.3f},duration:.9,ease:'power2.out'}},{t + .12:.3f});")
        if sh > 0:
            seq = [(1, -0.8), (-0.9, 0.6), (0.7, 0.9), (-0.5, -0.6), (0.35, 0.3), (-0.2, -0.15), (0, 0)]
            for i, (dx, dy) in enumerate(seq):
                dec = (1 - i / len(seq)) * sh
                js.append(f"tl.to('#{vid}',{{x:{dx * dec:.1f},y:{dy * dec:.1f},duration:.05,ease:'none'}},{t + i * .05:.3f});")
        if ht.get('flash'):
            js.append(f"tl.fromTo('#{p}-fl',{{opacity:0}},{{opacity:.7,duration:.034,ease:'none',immediateRender:false}},{t:.3f});"
                      f"tl.to('#{p}-fl',{{opacity:0,duration:.05,ease:'none'}},{t + .034:.3f});")
        ctx.sfx('boom', t, .8)
    ov = flash
    num = ctx.p('number')
    if num is not None or ctx.p('kicker'):
        unit = ctx.p('unit'); kick = ctx.p('kicker', '')
        ov += (f'<div class="scrimR"></div><div id="{p}-blk" class="blk op0" style="left:760px;top:430px;width:440px;text-align:right">'
               + (f'<div class="jo gold">{rich(kick)}</div>' if kick else '')
               + (f'<div id="{p}-n" class="cg" style="font-size:112px;color:#fff;line-height:1;margin-top:8px">{rich(str(num))}'
                  + (f'<i style="font-size:70px"> {rich(unit)}</i>' if unit else '') + '</div>' if num is not None else '')
               + (f'<div id="{p}-sub" class="cg op0" style="font-size:46px;color:#fff;margin-top:6px">{rich(ctx.p("sub"))}</div>' if ctx.p('sub') else '')
               + '</div>')
        js.append(f"drop('#{p}-blk',{ctx.t(None, .1):.3f});")
        if num is not None: js.append(f"tl.fromTo('#{p}-n',{{opacity:0,scale:1.3}},{{opacity:1,scale:1,duration:.3,ease:'power3.out',transformOrigin:'100% 50%',immediateRender:false}},{ctx.t(ctx.p('number_at'), .5) - .05:.3f});")
        if ctx.p('sub'): js.append(f"tl.fromTo('#{p}-sub',{{opacity:0,y:10}},{{opacity:1,y:0,duration:.35,ease:'power2.out',immediateRender:false}},{ctx.t(ctx.p('sub_at'), 1.2) - .05:.3f});")
    ctx.js.append('\n'.join(js))
    return dict(html=h + ctx.overlay(ov, z=10))
