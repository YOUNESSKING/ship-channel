// Scene: cinematic flight over a real-colour 3D map (NASA Blue Marble on AWS terrain). opts:
//  map: folder in assets/maps3d; exag; sea (surface opacity); fog: [hex, density]; keys: camera keyframes (map3d.cameraPath);
//  pins: [{lon, lat, y, at}] (el filled by the block); drop: {lon, lat, t0, dur}; tracks: [{pts:[[lon,lat],...], t0, dur, color}];
//  ships: [{lon, lat, heading, kind:'escort'|'battleship'|'cruiser'|'carrier', scale, color, at}] (models scaled up to read at map scale)
import { THREE, rng, makeEscort, makeCapitalShip } from '../ship3d.js';
import { Water } from '../vendor/three/Water.js';
import { makeMap, lights, cameraPath, pins, dropLine, track } from '../map3d.js';

export async function setup({ canvas, base, opts }) {
  const r = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, preserveDrawingBuffer: true });
  r.setPixelRatio(1); r.setSize(1920, 1080, false); r.outputColorSpace = THREE.SRGBColorSpace;
  r.toneMapping = THREE.ACESFilmicToneMapping; r.toneMappingExposure = opts.exposure ?? 1.0;
  canvas.style.background = opts.sky || 'linear-gradient(180deg,#5d7f99 0%,#a9bfcc 55%,#d7dfe2 100%)';
  if (opts.css_filter) canvas.style.filter = opts.css_filter;     // e.g. war-room grade
  const scene = new THREE.Scene(); const fog = opts.fog || [0x9fb6c6, 0.0006]; scene.fog = new THREE.FogExp2(fog[0], fog[1]);
  const map = await makeMap(scene, (opts.__mapbase ?? base + 'maps/') + opts.map + '/', { exag: opts.exag ?? 7, sea: opts.sea ?? 0.42, seaColor: opts.seaColor ?? 0x0d3a5c });
  lights(scene, opts.sun || {});
  const fns0 = []; const R = rng(opts.seed ?? 3);
  // look options (owner 2026-12-03: "a frame for each option"): photo-real water + clouds, war-room grid + flat markers, wakes
  if (opts.water) {      // real ocean surface: reflective, sun glint, moving normals; translucent so the depth colours show through
    const tex = await new THREE.TextureLoader().loadAsync(base + 'vendor/three/waternormals.jpg'); tex.wrapS = tex.wrapT = THREE.RepeatWrapping;
    const sa = (opts.sun?.az ?? 300) * Math.PI / 180, se = (opts.sun?.el ?? 28) * Math.PI / 180;
    const sun = new THREE.Vector3(Math.sin(sa) * Math.cos(se), Math.sin(se), -Math.cos(sa) * Math.cos(se));
    const w = new Water(new THREE.PlaneGeometry(map.W * 3, map.D * 3), { textureWidth: 1024, textureHeight: 1024, waterNormals: tex, sunDirection: sun, sunColor: 0xfff2d8,
      waterColor: opts.water.color ?? 0x1d5a7e, distortionScale: opts.water.distortion ?? 3.5, fog: true, alpha: opts.water.alpha ?? 0.82 });
    w.material.transparent = true; w.material.uniforms.size.value = opts.water.size ?? 6; w.rotation.x = -Math.PI / 2; w.position.y = 0.12; scene.add(w);
    fns0.push((t) => { w.material.uniforms.time.value = t * 0.4; });
  }
  if (opts.clouds) {     // soft fractal cloud sprites (seeded), drifting
    const c = document.createElement('canvas'); c.width = c.height = 256; const x = c.getContext('2d'); const id = x.createImageData(256, 256);
    const g = []; for (let i = 0; i < 4096; i++) g.push(R()); const h = (i, j) => g[((i & 63) * 64 + (j & 63))];
    const vn = (u, v) => { const i = Math.floor(u), j = Math.floor(v), fu = u - i, fv = v - j, su = fu * fu * (3 - 2 * fu), sv = fv * fv * (3 - 2 * fv);
      return h(i, j) * (1 - su) * (1 - sv) + h(i + 1, j) * su * (1 - sv) + h(i, j + 1) * (1 - su) * sv + h(i + 1, j + 1) * su * sv; };
    for (let yy = 0; yy < 256; yy++) for (let xx = 0; xx < 256; xx++) { let n = 0, a = 0.5, f = 1 / 32; for (let o = 0; o < 5; o++) { n += a * vn(xx * f, yy * f); a *= 0.5; f *= 2; }
      const d = Math.hypot(xx - 128, yy - 128) / 128, m = Math.max(0, 1 - d * d) * Math.max(0, n * 1.8 - 0.55); const k = (yy * 256 + xx) * 4; id.data[k] = id.data[k + 1] = id.data[k + 2] = 255; id.data[k + 3] = Math.min(255, m * 400); }
    x.putImageData(id, 0, 0); const tex = new THREE.CanvasTexture(c); const cl = [];
    for (let i = 0; i < (opts.clouds.n ?? 40); i++) { const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: tex, transparent: true, depthWrite: false, opacity: opts.clouds.opacity ?? 0.7, fog: true }));
      const sz = (opts.clouds.size ?? 1) * (8 + R() * 22); sp.scale.set(sz * 1.6, sz, 1); const [cx, cz] = map.xy(...(opts.clouds.center ?? [126, 11.8]));
      cl.push({ sp, x: cx + (R() - .5) * (opts.clouds.spread ?? 80), z: cz + (R() - .5) * (opts.clouds.spread ?? 80), y: (opts.clouds.alt ?? 3) + R() * 2 }); scene.add(sp); }
    fns0.push((t) => { for (const q of cl) q.sp.position.set(q.x + t * 0.4, q.y, q.z + t * 0.1); });
  }
  if (opts.grid) {       // war-room plotting grid every opts.grid degrees
    const v = [], [lo0, la0, lo1, la1] = map.meta.bounds, st = opts.grid;
    for (let lo = Math.ceil(lo0 / st) * st; lo <= lo1; lo += st) { const [a0, b0] = map.xy(lo, la0), [a1, b1] = map.xy(lo, la1); v.push(a0, 0.3, b0, a1, 0.3, b1); }
    for (let la = Math.ceil(la0 / st) * st; la <= la1; la += st) { const [a0, b0] = map.xy(lo0, la), [a1, b1] = map.xy(lo1, la); v.push(a0, 0.3, b0, a1, 0.3, b1); }
    const gg = new THREE.BufferGeometry(); gg.setAttribute('position', new THREE.Float32BufferAttribute(v, 3));
    scene.add(new THREE.LineSegments(gg, new THREE.LineBasicMaterial({ color: opts.gridColor ?? 0xe8dfc8, transparent: true, opacity: 0.35, fog: false })));
  }
  const cam = new THREE.PerspectiveCamera(38, 16 / 9, 0.05, 6000);
  const path = cameraPath(cam, map, opts.keys);
  const fns = fns0;
  if (opts.drop) fns.push(dropLine(scene, map, opts.drop.lon, opts.drop.lat, opts.drop));
  for (const tr of opts.tracks || []) fns.push(track(scene, map, tr.pts, { ...tr, color: tr.color ?? 0xffffff }));
  for (const s of opts.ships || []) {
    let m;
    if (opts.markers === 'flat') {   // plotting-table symbol: a long pointed hull shape lying flat, with a dark outline
      const L = s.kind === 'escort' ? 93 : 240, B = L * 0.16, sh = new THREE.Shape(); sh.moveTo(L / 2, 0); sh.lineTo(L * 0.2, B / 2); sh.lineTo(-L / 2, B / 2); sh.lineTo(-L / 2, -B / 2); sh.lineTo(L * 0.2, -B / 2); sh.closePath();
      const gm = new THREE.ShapeGeometry(sh); gm.rotateX(-Math.PI / 2); m = new THREE.Group();
      const ol = new THREE.Mesh(gm, new THREE.MeshBasicMaterial({ color: 0x14110d, fog: false })); ol.scale.setScalar(1.25); ol.position.y = -0.5;
      m.add(ol, new THREE.Mesh(gm, new THREE.MeshBasicMaterial({ color: s.color ?? 0xd8dde2, fog: false })));
    } else m = s.kind === 'escort' ? makeEscort({ color: s.color ?? 0xd8dde2 }) : makeCapitalShip({ L: s.kind === 'carrier' ? 160 : 240, kind: s.kind === 'cruiser' ? 'cruiser' : 'battleship', seed: s.seed ?? 1, color: s.color ?? 0x8a2f1e });
    if (opts.wakes) {                // a thin white wake astern that fades out (vertex alpha), plus a faint wider spread
      const L = s.kind === 'escort' ? 93 : 240, len = L * 2.4;
      const mk = (w0, w1, a0) => { const g = new THREE.PlaneGeometry(len, 1, 24, 1); const pa = g.attributes.position, col = [];
        for (let i = 0; i < pa.count; i++) { const u = (pa.getX(i) + len / 2) / len; const w = w1 + (w0 - w1) * u; pa.setY(i, pa.getY(i) * w); pa.setX(i, pa.getX(i) - len / 2 - L * 0.42); col.push(1, 1, 1, a0 * Math.pow(u, 1.6)); }
        g.setAttribute('color', new THREE.Float32BufferAttribute(col, 4)); g.rotateX(-Math.PI / 2);
        const wm = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ vertexColors: true, transparent: true, depthWrite: false, fog: true })); wm.position.y = 0.5; wm.rotation.y = Math.PI; return wm; };   // models have the bow at -x
      m.add(mk(L * 0.09, L * 0.22, 0.7), mk(L * 0.14, L * 0.45, 0.12));
    }
    const [x, z] = map.xy(s.lon, s.lat); m.position.set(x, 0.1, z); m.rotation.y = (s.heading ?? 0) * Math.PI / 180; m.scale.setScalar((s.scale ?? 12) / 1000);
    scene.add(m); fns.push((t) => { m.visible = t >= (s.at ?? 0); if (s.to) { const k = Math.max(0, Math.min(1, (t - (s.t0 ?? 0)) / (s.dur ?? 1))); const [bx, bz] = map.xy(...s.to); m.position.x = x + (bx - x) * k; m.position.z = z + (bz - z) * k; } });
  }
  const all = (opts.pins || []).filter((p) => p.el), fixed = all.filter((p) => p.fixed), pn = pins(cam, map, all.filter((p) => !p.fixed));
  const fx = (t) => { for (const p of fixed) { const a = p.at ?? 0; p.el.style.opacity = t >= a ? Math.min(1, (t - a) / 0.35) : 0;
    p.el.style.transform = `translate(${p.fixed[0]}px, ${p.fixed[1] + (t >= a ? 10 * Math.max(0, 1 - (t - a) / 0.5) : 10)}px)`; } };
  // compile + one throwaway frame so the first real frame is not the slow one (registry 3d.md)
  await r.compileAsync(scene, cam); path(0); r.render(scene, cam);
  return (t) => { path(t); for (const f of fns) f(t); r.render(scene, cam); pn(t); fx(t); };
}
