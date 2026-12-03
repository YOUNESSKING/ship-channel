"""Seek-safe Three.js scene in a shot (ship channel v8, 2026-12-03; owner: "put everything in 3D; maps cinematic, real-world colours").
Loads templates/lib/scenes/<scene>.js (export async setup({canvas, stage, base, opts, dur}) -> render(t)); the shot's GSAP clock
calls render(t) on every seek (pattern: HyperFrames registry block product-turntable). The scene registers a
window.__hf.buildReady promise, so the first seek waits for textures, meshes and shader compiles.
Pins: HTML labels the scene positions every frame (opts.pins[i].el is filled from params 'pins' = [{"text","cls"}]).
Assets: the 3D kit (templates/lib/*.js, vendor three r184) and, with opts.map, assets/maps3d/<map>/ are copied into the project."""
import json, os
from .common import rich

META = dict(name='three_scene', about='A Three.js scene module (templates/lib/scenes/<scene>.js) rendered seek-safe in this shot, with HTML pins.',
  variants=['scene'],
  params={'scene': 'module name in templates/lib/scenes', 'opts': 'JSON options passed to setup()', 'pins': 'list of {"text","cls"} HTML labels (scene positions them)',
          'grade': 'CSS filter on the canvas (default none)', 'files': '{"NAME": path} images; "{NAME}" in pin text becomes its src ("{SAT}" = the map image)'})
LONG_OK = ('scene',)
LIB = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'lib')
ROOT = os.path.dirname(os.path.dirname(LIB))

def _ship(ctx, src, rel):
    ctx.B.assets['assets/lib3d/' + rel] = src

def build(ctx):
    p = ctx.id; scene = ctx.p('scene'); opts = ctx.p('opts') or {}; pins = ctx.p('pins') or []
    for f in ('ship3d.js', 'map3d.js'): _ship(ctx, os.path.join(LIB, f), f)
    for f in os.listdir(os.path.join(LIB, 'vendor', 'three')):
        if not f.endswith('.md'): _ship(ctx, os.path.join(LIB, 'vendor', 'three', f), 'vendor/three/' + f)
    _ship(ctx, os.path.join(LIB, 'scenes', scene + '.js'), 'scenes/' + scene + '.js')
    if opts.get('map'):
        d = os.path.join(ROOT, 'assets', 'maps3d', opts['map'])
        for f in ('meta.json', 'sat.jpg', 'height_f32.bin'): _ship(ctx, os.path.join(d, f), 'maps/' + opts['map'] + '/' + f)
    def tres(o):   # time specs inside opts ('@broken', 't12.3', ...) -> seconds from the shot start
        if isinstance(o, dict): return {k: (round(ctx.t(v) - ctx.a, 3) if isinstance(v, str) and (k in ('at', 't0', 'split_at', 'number_at') or k.endswith('_at')) and (v.startswith('@') or v[:1] == 't') else tres(v)) for k, v in o.items()}
        if isinstance(o, list): return [tres(v) for v in o]
        return o
    opts = tres(opts)
    subs = {'{SAT}': './assets/lib3d/maps/' + opts['map'] + '/sat.jpg'} if opts.get('map') else {}
    for k, path in (ctx.p('files') or {}).items(): subs['{' + k + '}'] = ctx.asset(ctx.B.resolve(path))   # images used inside pins
    for pi in pins:
        for a, b in subs.items(): pi['text'] = pi['text'].replace(a, b)
    # spec for the frame-exact pre-render (owner 2026-12-03: "the maps are shaking": live WebGL in the capture juddered;
    # lemo/prerender renders each 3D shot with render(t) + wait per frame, and the shot then plays that clip)
    os.makedirs(os.path.join(ctx.B.out, 'three_specs'), exist_ok=True)
    json.dump(dict(scene=scene, opts=opts, pins=pins, dur=round(ctx.dur, 3), grade=ctx.p('grade', '')), open(os.path.join(ctx.B.out, 'three_specs', p + '.json'), 'w'))
    key = f'three-{p}'
    pin_html = ''.join(f'<div id="{p}-pin{k}" class="pin3d {pi.get("cls", "")}" style="position:absolute;left:0;top:0;opacity:0;white-space:nowrap">{pi["text"]}</div>'
                       for k, pi in enumerate(pins))
    grade = ctx.p('grade', '')
    html = (f'<div id="{p}-3d" class="clip" data-start="{ctx.a:.3f}" data-duration="{ctx.dur:.3f}" data-track-index="1" '
            f'style="position:absolute;left:0;top:0;width:1280px;height:720px;overflow:hidden;background:#05090c">'
            f'<canvas id="{p}-cv" style="position:absolute;left:0;top:0;width:1280px;height:720px;{("filter:" + grade) if grade else ""}"></canvas>{pin_html}</div>'
            f'<script>window.__hf=window.__hf||{{}};window.__hf.buildReady=window.__hf.buildReady||{{}};'
            f'window.__hf.buildReady["{key}"]=new Promise(function(r){{window["__ready_{p}"]=r;}});</script>'
            f'<script type="module">\nimport {{ setup }} from "./assets/lib3d/scenes/{scene}.js";\n'
            f'const opts = {json.dumps(opts)};\n'
            f'(opts.pins||[]).forEach((pi,k)=>{{ pi.el = document.getElementById("{p}-pin"+k); }});\n'
            f'const render = await setup({{ canvas: document.getElementById("{p}-cv"), base: "./assets/lib3d/", opts, dur: {ctx.dur:.3f} }});\n'
            f'const clock = {{ t: 0 }};\n'
            f'tl.fromTo(clock, {{ t: 0 }}, {{ t: {ctx.dur:.3f}, duration: {ctx.dur:.3f}, ease: "none", immediateRender: false, onUpdate: () => render(clock.t) }}, {ctx.a:.3f});\n'
            f'render(0); window["__ready_{p}"]();\n</script>')
    return dict(html=html)
