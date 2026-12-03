// Scene: cinematic flight over a real-colour 3D map (NASA Blue Marble on AWS terrain). opts:
//  map: folder in assets/maps3d; exag; sea (surface opacity); fog: [hex, density]; keys: camera keyframes (map3d.cameraPath);
//  pins: [{lon, lat, y, at}] (el filled by the block); drop: {lon, lat, t0, dur}; tracks: [{pts:[[lon,lat],...], t0, dur, color}];
//  ships: [{lon, lat, heading, kind:'escort'|'battleship'|'cruiser'|'carrier', scale, color, at}] (models scaled up to read at map scale)
import { THREE, makeEscort, makeCapitalShip } from '../ship3d.js';
import { makeMap, lights, cameraPath, pins, dropLine, track } from '../map3d.js';

export async function setup({ canvas, base, opts }) {
  const r = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, preserveDrawingBuffer: true });
  r.setPixelRatio(1); r.setSize(1920, 1080, false); r.outputColorSpace = THREE.SRGBColorSpace;
  r.toneMapping = THREE.ACESFilmicToneMapping; r.toneMappingExposure = opts.exposure ?? 1.0;
  canvas.style.background = opts.sky || 'linear-gradient(180deg,#5d7f99 0%,#a9bfcc 55%,#d7dfe2 100%)';
  const scene = new THREE.Scene(); const fog = opts.fog || [0x9fb6c6, 0.0006]; scene.fog = new THREE.FogExp2(fog[0], fog[1]);
  const map = await makeMap(scene, (opts.__mapbase ?? base + 'maps/') + opts.map + '/', { exag: opts.exag ?? 7, sea: opts.sea ?? 0.42, seaColor: opts.seaColor ?? 0x0d3a5c });
  lights(scene, opts.sun || {});
  const cam = new THREE.PerspectiveCamera(38, 16 / 9, 0.05, 6000);
  const path = cameraPath(cam, map, opts.keys);
  const fns = [];
  if (opts.drop) fns.push(dropLine(scene, map, opts.drop.lon, opts.drop.lat, opts.drop));
  for (const tr of opts.tracks || []) fns.push(track(scene, map, tr.pts, { ...tr, color: tr.color ?? 0xffffff }));
  for (const s of opts.ships || []) {
    const m = s.kind === 'escort' ? makeEscort({ color: s.color ?? 0xd8dde2 }) : makeCapitalShip({ L: s.kind === 'carrier' ? 160 : 240, kind: s.kind === 'cruiser' ? 'cruiser' : 'battleship', seed: s.seed ?? 1, color: s.color ?? 0x8a2f1e });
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
