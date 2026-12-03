// Scene: the wreck on the sea floor, lit like ROV footage (no real wreck imagery: an illustrative reconstruction from the class
// plan). Black water, marine snow in the beam, silt floor with nodules, the destroyer escort in two pieces (clipping planes).
// opts.mode: 'break' (the intact hull splits at opts.split_at s, silt puff) | 'rest' (already broken) | 'descent' (camera sinks
// from dim blue light to the floor; pins[k].counter = {to, t0, dur, suffix} turns a pin into a depth counter).
// opts.pins: [{at, fixed:[x,y]} | {at, counter:{...}, fixed:[x,y]}] (el filled by the block). Seek-safe: all state from t.
import { THREE, rng, makeEscort } from '../ship3d.js';

function noise2(R) { const g = []; for (let i = 0; i < 256; i++) g.push(R());
  const h = (x, y) => g[((x * 73856093) ^ (y * 19349663)) & 255];
  return (x, y) => { const xi = Math.floor(x), yi = Math.floor(y), fx = x - xi, fy = y - yi, sx = fx * fx * (3 - 2 * fx), sy = fy * fy * (3 - 2 * fy);
    const a = h(xi, yi), b = h(xi + 1, yi), c = h(xi, yi + 1), d = h(xi + 1, yi + 1); return a + (b - a) * sx + (c - a) * sy + (a - b - c + d) * sx * sy; }; }

export async function setup({ canvas, opts, dur }) {
  const r = new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true });
  r.setPixelRatio(1); r.setSize(1920, 1080, false); r.outputColorSpace = THREE.SRGBColorSpace; r.toneMapping = THREE.ACESFilmicToneMapping;
  r.toneMappingExposure = opts.exposure ?? 1.45; r.localClippingEnabled = true;
  const R = rng(opts.seed ?? 5), N = noise2(R);
  const scene = new THREE.Scene(); scene.background = new THREE.Color(0x01060a); scene.fog = new THREE.FogExp2(0x02090e, opts.fog ?? 0.012);
  scene.add(new THREE.AmbientLight(0x0d1b24, 0.6));
  // sea floor: displaced silt + nodules
  const fg = new THREE.PlaneGeometry(400, 400, 160, 160); fg.rotateX(-Math.PI / 2);
  const fp = fg.attributes.position; for (let i = 0; i < fp.count; i++) { const x = fp.getX(i), z = fp.getZ(i); fp.setY(i, (N(x * 0.04, z * 0.04) - 0.5) * 3 + (N(x * 0.3, z * 0.3) - 0.5) * 0.4); }
  fg.computeVertexNormals();
  scene.add(new THREE.Mesh(fg, new THREE.MeshStandardMaterial({ color: 0x5a5a52, roughness: 1 })));
  const nod = new THREE.InstancedMesh(new THREE.SphereGeometry(0.35, 8, 6), new THREE.MeshStandardMaterial({ color: 0x24231f, roughness: 0.9 }), 900);
  const mtx = new THREE.Matrix4(); for (let i = 0; i < 900; i++) { const x = (R() - .5) * 160, z = (R() - .5) * 160, s = 0.5 + R() * 1.3;
    mtx.compose(new THREE.Vector3(x, (N(x * 0.04, z * 0.04) - 0.5) * 3 + 0.05, z), new THREE.Quaternion(), new THREE.Vector3(s, s * 0.45, s)); nod.setMatrixAt(i, mtx); }
  scene.add(nod);
  // the hull in two pieces (bow toward +x); break at 30 % of the length from the stern, as on the reconstruction
  const L = 93, bx = -L / 2 + L * 0.30;
  const piece = (keepBow) => { const g = makeEscort({ color: 0x585a53 });
    const plane = keepBow ? new THREE.Plane(new THREE.Vector3(1, 0, 0), -bx) : new THREE.Plane(new THREE.Vector3(-1, 0, 0), bx);
    g.traverse((o) => { if (o.isMesh) { o.material = o.material.clone(); o.material.clippingPlanes = [plane]; o.material.side = THREE.DoubleSide; o.material.roughness = 0.95; } });
    const pivot = new THREE.Group(); pivot.position.set(bx, 0, 0); g.position.set(-bx, 0, 0); pivot.add(g); scene.add(pivot); return pivot; };
  const stern = piece(false), bow = piece(true);
  const brk = opts.split_at ?? -1, mode = opts.mode ?? 'rest';
  const setHull = (t) => {
    const k = mode === 'break' ? Math.max(0, Math.min(1, (t - brk) / 1.3)) : 1; const e = 1 - Math.pow(1 - k, 3);
    bow.position.set(bx + 4 * e, -1.6 - 0.6 * e, 0); bow.rotation.set(0.05 * e, 0, 0.04 * e);
    stern.position.set(bx - 9 * e, -1.6 - 1.4 * e, 3 * e); stern.rotation.set(-0.12 * e, -0.22 * e, -0.10 * e);
  };
  // silt puff at the break
  const puffTex = (() => { const c = document.createElement('canvas'); c.width = c.height = 64; const x = c.getContext('2d'); const g = x.createRadialGradient(32, 32, 0, 32, 32, 32);
    g.addColorStop(0, 'rgba(255,255,255,.7)'); g.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = g; x.fillRect(0, 0, 64, 64); return new THREE.CanvasTexture(c); })();
  const puff = []; for (let i = 0; i < 40; i++) { const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: puffTex, color: 0x8f8c80, transparent: true, depthWrite: false, opacity: 0 })); scene.add(s);
    puff.push({ s, a: R() * Math.PI * 2, v: 2 + R() * 6, up: 0.5 + R() * 2.5, sz: 4 + R() * 8 }); }
  // marine snow (seeded points around the camera path)
  const SN = 2600, sp = new Float32Array(SN * 3); for (let i = 0; i < SN; i++) { sp[i * 3] = (R() - .5) * 120; sp[i * 3 + 1] = R() * 420 - 10; sp[i * 3 + 2] = (R() - .5) * 120; }
  const sg = new THREE.BufferGeometry(); sg.setAttribute('position', new THREE.BufferAttribute(sp, 3));
  const snow = new THREE.Points(sg, new THREE.PointsMaterial({ color: 0xcfe0e6, size: 0.18, transparent: true, opacity: 0.75, depthWrite: false })); scene.add(snow);
  // ROV lights: a key spot with a visible beam cone, and a dim fill
  const key = new THREE.SpotLight(0xdfefff, 1400, 260, opts.beam ?? 0.5, 0.75, 1.2); scene.add(key); scene.add(key.target);
  const fill = new THREE.SpotLight(0x8fb3c8, 160, 120, 0.7, 0.9, 1.4); scene.add(fill); scene.add(fill.target);
  const beamGeo = new THREE.ConeGeometry(14, 60, 32, 1, true); beamGeo.translate(0, -30, 0); beamGeo.rotateX(-Math.PI / 2);
  const beam = new THREE.Mesh(beamGeo, new THREE.MeshBasicMaterial({ color: 0xbfd8e6, transparent: true, opacity: 0.018, blending: THREE.AdditiveBlending, depthWrite: false, fog: false, side: THREE.DoubleSide }));
  scene.add(beam);
  const cam = new THREE.PerspectiveCamera(opts.fov ?? 36, 16 / 9, 0.1, 1000);
  const pins = (opts.pins || []).filter((p) => p.el);
  await r.compileAsync(scene, cam);
  const render = (t) => {
    setHull(t);
    // camera: descent from high and dim, or a slow lateral ROV dolly past the break
    let cy, cx, cz;
    if (mode === 'descent') { const k = Math.min(1, t / (dur * 0.92)); const e = 1 - Math.pow(1 - k, 2.4); cy = 380 - e * 356; cx = -10 + 4 * e; cz = 90 - 14 * e;
      cam.position.set(cx, cy, cz); cam.lookAt(bx + 16, Math.max(0, cy - 120 * (1 - e)) * 0.2 - 2, 0);
      scene.fog.density = (opts.fog ?? 0.012) * (0.5 + 0.5 * e); scene.background.setRGB(0.02 * (1 - e) + 0.004, 0.08 * (1 - e) + 0.02, 0.12 * (1 - e) + 0.035); }
    else { cx = (opts.cam0 ?? -30) + t * (opts.camv ?? 2.4); cy = 24 + Math.sin(t * 0.7) * 0.4; cz = 78 - t * 1.0; cam.position.set(cx, cy, cz); cam.lookAt(bx + 14 + t * 1.0, -2, 0); }
    key.position.set(cam.position.x + 3, cam.position.y + 4, cam.position.z + 2); key.target.position.set(bx + (opts.key_dx ?? 2), opts.key_y ?? -1, 0);
    fill.position.set(cam.position.x - 8, cam.position.y + 2, cam.position.z); fill.target.position.set(bx + 18, -1, 0);
    beam.position.copy(key.position); beam.lookAt(key.target.position);
    const pk = mode === 'break' ? t - brk : -1;
    for (const p of puff) { if (pk < 0 || pk > 3.5) { p.s.material.opacity = 0; continue; }
      const e = 1 - Math.pow(1 - Math.min(1, pk / 2), 2); p.s.position.set(bx + Math.cos(p.a) * p.v * e, 0.5 + p.up * e, Math.sin(p.a) * p.v * e); p.s.scale.setScalar(p.sz * (0.5 + e));
      p.s.material.opacity = 0.55 * Math.min(1, pk / 0.2) * (1 - Math.max(0, pk - 1.5) / 2); }
    snow.position.set(Math.sin(t * 0.13) * 1.5, -t * 0.6, t * 0.4);
    for (const p of pins) {
      const a = p.at ?? 0, on = t >= a; p.el.style.opacity = on ? Math.min(1, (t - a) / 0.35) : 0;
      if (p.fixed) p.el.style.transform = `translate(${p.fixed[0]}px, ${p.fixed[1]}px)`;
      if (p.counter) { const c = p.counter, k = Math.max(0, Math.min(1, (t - (c.t0 ?? 0)) / (c.dur ?? dur))); const v = Math.round((c.from ?? 0) + ((c.to) - (c.from ?? 0)) * (1 - Math.pow(1 - k, 2)));
        p.el.textContent = v.toLocaleString('en-US') + (c.suffix ?? ''); }
    }
    r.render(scene, cam);
  };
  render(0); return render;
}
