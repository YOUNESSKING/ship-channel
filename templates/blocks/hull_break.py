"""Hull break reconstruction (ship channel v5, 2026-12-03; critics: "show the wreck idea, not mud"). A ship's line art (a transparent PNG
made from a public-domain plan) lies on a moving deep-sea clip; on the cue word it splits into two pieces (the stern piece tilts and slides
away, the bow settles), with a silt puff on the break. Always labelled as an illustrative reconstruction."""
from .common import rich
from .abyss import scene
from PIL import Image

LONG_OK = ('split',)
META = dict(name='hull_break', about='Line-art hull on a moving deep-sea clip that breaks in two on a word (illustrative reconstruction).',
  variants=['split'],
  params={'image': 'transparent PNG of the hull line art (relative to the chapter json)', 'split': 'break position as a fraction of the width from the left (default 0.30)',
          'at': 'when the hull breaks (time spec, e.g. "@broken")', 'kicker': 'small caps line on top', 'text': 'big line under it (e.g. "BROKEN IN TWO")',
          'text_at': 'when the big line writes in (default: the break)', 'width': 'drawing width in px (default 1150)', 'top': 'drawing top in px (default 250)'})

def build(ctx):
    p = ctx.id; img = ctx.p('image'); sp = float(ctx.p('split', 0.30))
    src_path = ctx.B.resolve(img); src = ctx.asset(src_path); iw, ih = Image.open(src_path).size
    w = float(ctx.p('width', 1150)); h = w * ih / iw; L = (1280 - w) / 2; T = float(ctx.p('top', 250))
    at = ctx.t(ctx.p('at'), 1.2); tat = ctx.t(ctx.p('text_at'), at - ctx.a + .15)
    bx = sp * w
    piece = lambda pid, clip: (f'<div id="{p}-{pid}" style="position:absolute;left:{L:.1f}px;top:{T:.1f}px;width:{w:.1f}px;height:{h:.1f}px;'
                               f'clip-path:{clip};filter:brightness(1.35) drop-shadow(0 0 4px rgba(170,225,255,.85)) drop-shadow(0 0 14px rgba(120,200,255,.45))"><img src="{src}" style="width:100%;height:100%;display:block"/></div>')
    ov = 'rgba(2,10,18,.12),rgba(2,8,14,.55)' if ctx.p('bg') == 'abyss' else 'rgba(2,10,18,.55),rgba(2,8,14,.9)'
    inner = (f'<div style="position:absolute;left:0;top:0;width:1280px;height:720px;background:radial-gradient(ellipse at 50% 65%,{ov})"></div>'
             + f'<div id="{p}-hull" style="position:absolute;left:0;top:0;width:1280px;height:720px;opacity:0">'
             + piece('st', f'inset(0 {100 - sp * 100:.2f}% 0 0)') + piece('bw', f'inset(0 0 0 {sp * 100:.2f}%)')
             + f'<div id="{p}-puff" style="position:absolute;left:{L + bx - 160:.1f}px;top:{T + h * .55:.1f}px;width:320px;height:200px;border-radius:50%;'
               f'background:radial-gradient(ellipse at center,rgba(200,215,220,.55),rgba(200,215,220,0) 70%);opacity:0;filter:blur(6px)"></div></div>'
             + f'<div id="{p}-k" class="blk op0" style="left:70px;top:70px;width:1100px;text-align:left"><div class="jo">{rich(ctx.p("kicker", ""))}</div></div>'
             + f'<div id="{p}-t" class="blk op0" style="left:70px;top:120px;width:1100px;text-align:left"><span class="cg" style="font-size:72px;color:#fff">{rich(ctx.p("text", ""))}</span></div>')
    h_ = (scene(ctx, floor=True, light=False, rise=500) if ctx.p('bg') == 'abyss' else ctx.video((1.0, 1.06, '50% 60%'))) + ctx.overlay(inner)
    ox, oy = L + bx, T + h * .9   # pivot of the stern piece: the bottom of the break
    js = f"""tl.fromTo('#{p}-hull',{{opacity:0}},{{opacity:1,duration:.6,ease:'power1.out'}},{ctx.a + .1:.3f});
drop('#{p}-k',{ctx.a + .2:.3f});
tl.fromTo('#{p}-hull',{{y:-18,scale:1.0}},{{y:22,scale:1.035,duration:{ctx.dur:.3f},ease:'none',immediateRender:false}},{ctx.a:.3f});
tl.to('#{p}-st',{{x:-46,y:26,rotation:-6,transformOrigin:'{bx:.0f}px {h * .9:.0f}px',duration:1.1,ease:'power2.out'}},{at:.3f});
tl.to('#{p}-bw',{{x:10,y:12,rotation:1.8,transformOrigin:'{bx:.0f}px {h * .9:.0f}px',duration:1.3,ease:'power2.out'}},{at + .05:.3f});
tl.fromTo('#{p}-puff',{{opacity:0,scale:.4}},{{opacity:1,scale:1.4,duration:.7,ease:'power2.out'}},{at:.3f});
tl.to('#{p}-puff',{{opacity:0,duration:1.4,ease:'power1.in'}},{at + .7:.3f});
write('#{p}-t',{tat:.3f},.6);"""
    ctx.js.append(js)
    ctx.sfx('thud', at, .6)
    return dict(html=h_)
