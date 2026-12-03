"""Document highlight (ship channel v5, 2026-12-02; Forgotten Fleet study: they show the paper when they quote it). A real public-domain
page (action report, war diary, Navy press release) sits on its own blurred, slowly moving copy; the camera travels into the quoted
line, a marker sweep runs along it line by line while the words are spoken, and a source kicker names the document.
Boxes are fractions of the page image: [x0, y0, x1, y1] (measure them once on the page)."""
from .common import esc, rich
from PIL import Image

LONG_OK = ('page',)
META = dict(name='doc_quote',
  about='A real document page; the camera moves into the quoted line and a marker sweep highlights it word-synced. Source kicker on top.',
  variants=['page'],
  params={'image': 'page image path (relative to the chapter json, or absolute)',
          'boxes': 'the quoted line(s) as page fractions [[x0,y0,x1,y1], ...] in reading order',
          'at': 'when the sweep starts (time spec, e.g. "@overwhelming"); default 1.6 s',
          'line_dur': 'sweep time per line in s (default: the box width x 1.6 s), or a list, one per line',
          'line_at': 'optional list of start times, one per line (time specs), instead of back-to-back sweeps',
          'zoom': 'scale on the line (default: the widest box fills ~78 % of the frame width)',
          'move_at': 'when the move into the line starts (default 0.25 s)', 'move': 'move length in s (default 1.5)',
          'kicker': 'source line on top, e.g. "LT CDR R. W. COPELAND · ACTION REPORT · 20 NOV 1944"',
          'color': 'marker colour (default warm amber)',
          'stamp': 'optional big line at the bottom, e.g. "3 TORPEDOES"', 'stamp_at': 'when it appears', 'strike_at': 'when a red line strikes it out',
          'stamp_new': 'word that replaces it after the strike, e.g. "GONE"'})

def build(ctx):
    p = ctx.id; a, b = ctx.a, ctx.b
    img = ctx.p('image'); boxes = ctx.p('boxes')
    if not img or not boxes: raise KeyError('"image" and "boxes"')
    src_path = ctx.B.resolve(img); src = ctx.asset(src_path)
    iw, ih = Image.open(src_path).size
    H = 700.0; W = H * iw / ih; L = (1280 - W) / 2; T = 10.0          # page fitted to the frame height, centred
    bx = [[x0 * W, y0 * H, x1 * W, y1 * H] for x0, y0, x1, y1 in boxes]
    cx = (min(r[0] for r in bx) + max(r[2] for r in bx)) / 2; cy = (min(r[1] for r in bx) + max(r[3] for r in bx)) / 2
    wmax = max(r[2] - r[0] for r in bx)
    z = float(ctx.p('zoom', min(3.2, 1280 * .78 / wmax)))
    X, Y = 640 - L - z * cx, 380 - T - z * cy
    z2 = z * 1.05; X2, Y2 = 640 - L - z2 * cx, 380 - T - z2 * cy
    mat = ctx.t(ctx.p('move_at'), .25); mv = float(ctx.p('move', 1.5))
    col = ctx.p('color', 'rgba(217,87,43,.42)')
    hl = ''.join(f'<div id="{p}-h{k}" style="position:absolute;left:{r[0]:.1f}px;top:{r[1]-1:.1f}px;width:{r[2]-r[0]:.1f}px;height:{r[3]-r[1]+2:.1f}px;'
                 f'background:{col};mix-blend-mode:multiply;border-radius:3px;transform:scaleX(0);transform-origin:0 50%"></div>' for k, r in enumerate(bx))
    bg = (f'<div id="{p}_bg" class="clip" data-start="{a:.3f}" data-duration="{ctx.dur:.3f}" data-track-index="1" '
          f'style="position:absolute;left:-60px;top:-60px;width:1400px;height:840px;background:#0b0d10 url(\'{src}\') center/cover;filter:blur(22px) brightness(.32)"></div>')
    page = (f'<div id="{p}_doc" class="clip" data-start="{a:.3f}" data-duration="{ctx.dur:.3f}" data-track-index="2" '
            f'style="position:absolute;left:{L:.1f}px;top:{T:.1f}px;width:{W:.1f}px;height:{H:.1f}px;transform-origin:0 0;z-index:5">'
            f'<img src="{src}" style="width:100%;height:100%;display:block;box-shadow:0 12px 70px rgba(0,0,0,.85)"/>{hl}</div>')
    html_extra = []
    kick = ctx.p('kicker', '')
    ov = ctx.overlay(f'<div style="position:absolute;left:0;top:0;width:1280px;height:190px;background:linear-gradient(180deg,rgba(0,0,0,.75),rgba(0,0,0,0))"></div>'
                     f'<div id="{p}-k" class="blk op0" style="left:70px;top:96px;width:900px;text-align:left"><div class="jo" style="color:#fff">{rich(kick)}</div></div>', z=20, track=3) if kick else ''
    js = [f"tl.fromTo('#{p}_bg',{{scale:1.0}},{{scale:1.08,duration:{ctx.dur:.3f},ease:'none'}},{a:.3f});",
          f"tl.fromTo('#{p}_doc',{{x:0,y:0,scale:1}},{{x:{X:.1f},y:{Y:.1f},scale:{z:.3f},duration:{mv},ease:'power2.inOut',immediateRender:false}},{mat:.3f});",
          f"tl.to('#{p}_doc',{{x:{X2:.1f},y:{Y2:.1f},scale:{z2:.3f},duration:{max(.5, b - mat - mv):.3f},ease:'none'}},{mat + mv:.3f});"]
    if kick: js.append(f"drop('#{p}-k',{a + .1:.3f});")
    t = ctx.t(ctx.p('at'), 1.6); lat = ctx.p('line_at'); ld = ctx.p('line_dur')
    for k, r in enumerate(boxes):
        d = (ld[k] if isinstance(ld, list) else ld) if ld is not None else max(.5, (r[2] - r[0]) * 1.6)
        if isinstance(lat, list) and k < len(lat): t = ctx.t(lat[k])
        js.append(f"tl.to('#{p}-h{k}',{{scaleX:1,duration:{float(d):.3f},ease:'none'}},{t:.3f});")
        t += float(d)
    st = ctx.p('stamp')
    if st:
        sa = ctx.t(ctx.p('stamp_at'), 1.0); sk = ctx.p('strike_at'); nw = ctx.p('stamp_new', '')
        ov_s = (f'<div style="position:absolute;left:0;top:440px;width:1280px;height:280px;background:linear-gradient(0deg,rgba(4,8,12,.96) 55%,rgba(4,8,12,0))"></div>'
                f'<div id="{p}-sb" class="blk op0" style="left:0;top:520px;width:1280px;text-align:center"><span id="{p}-s" class="cg" style="font-size:78px;color:#fff;position:relative">{rich(st)}'
                f'<span id="{p}-sl" style="position:absolute;left:-2%;top:52%;width:104%;height:8px;background:#D9572B;transform:scaleX(0);transform-origin:0 50%"></span></span>'
                + (f'<span id="{p}-sn" class="cg" style="font-size:78px;color:#D9572B;margin-left:.4em;opacity:0">{rich(nw)}</span>' if nw else '') + '</div>')
        html_extra.append(f'<div id="ovs-{p}" class="clip ov" data-start="{ctx.a:.3f}" data-duration="{ctx.dur:.3f}" data-track-index="4" style="z-index:21;">{ov_s}</div>')
        js.append(f"drop('#{p}-sb',{sa - .1:.3f});")
        if sk is not None:
            kt = ctx.t(sk); js.append(f"tl.to('#{p}-sl',{{scaleX:1,duration:.3,ease:'power2.out'}},{kt - .1:.3f});tl.to('#{p}-s',{{opacity:.22,duration:.3}},{kt + .15:.3f});")
            if nw: js.append(f"tl.fromTo('#{p}-sn',{{opacity:0,y:10}},{{opacity:1,y:0,duration:.4,ease:'power2.out',immediateRender:false}},{kt + .2:.3f});")
    ctx.js.append('\n'.join(js))
    ctx.sfx('marker', ctx.t(ctx.p('at'), 1.6), .35)
    return dict(html=bg + page + ov + ''.join(html_extra))
