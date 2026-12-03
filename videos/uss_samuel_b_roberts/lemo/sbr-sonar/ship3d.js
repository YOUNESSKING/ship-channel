// ship3d.js: seek-safe Three.js kit for naval scenes (ship channel v8, 2026-12-03; owner: "look for skills on GitHub to nail the
// animations"). Pattern from the HyperFrames registry block product-turntable: everything is a pure function of time t; the page's
// GSAP timeline tweens a clock and calls render(t). No requestAnimationFrame, no Math.random at runtime (seeded RNG only).
// Water/Sky: three.js examples (MIT). waternormals.jpg: jbouny/ocean (MIT). Ships are procedural (boxes, extrusions, cylinders).
import * as THREE from 'three';
import { Water } from 'three/addons/objects/Water.js';
import { Sky } from 'three/addons/objects/Sky.js';

export { THREE };

export function rng(seed) {                       // mulberry32
  let a = seed >>> 0;
  return () => { a |= 0; a = (a + 0x6D2B79F5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
}

export function makeRenderer(canvas, w = 1920, h = 1080) {
  const r = new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true });
  r.setPixelRatio(1); r.setSize(w, h, false);
  r.outputColorSpace = THREE.SRGBColorSpace; r.toneMapping = THREE.ACESFilmicToneMapping; r.toneMappingExposure = 0.42;
  return r;
}

// ---------- sea + sky ----------
export async function makeSeaSky(scene, renderer, { sunElev = 4, sunAzim = 200, haze = 0.00045, fogColor = 0x8d969b, waterColor = 0x0f2a33, distortion = 2.2, base = './',
                                                    gradient = null } = {}) {
  // gradient: {zenith, horizon, glow} -> a controllable sky dome whose horizon band equals the fog colour (aerial perspective);
  // otherwise three.js's physical Sky.
  let sky, u;
  if (gradient) {
    sky = new THREE.Mesh(new THREE.SphereGeometry(30000, 32, 16), new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, fog: false,
      uniforms: { zen: { value: new THREE.Color(gradient.zenith) }, hor: { value: new THREE.Color(gradient.horizon) }, glow: { value: new THREE.Color(gradient.glow ?? gradient.horizon) },
                  sdir: { value: new THREE.Vector3() } },
      vertexShader: 'varying vec3 vd; void main(){ vd = normalize(position); gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.0); }',
      fragmentShader: 'uniform vec3 zen; uniform vec3 hor; uniform vec3 glow; uniform vec3 sdir; varying vec3 vd; void main(){ float h = max(vd.y, 0.0);' +
        ' vec3 c = mix(hor, zen, pow(h, 0.45)); float g = pow(max(dot(normalize(vd), sdir), 0.0), 24.0) * (1.0 - h) * 0.8; c = mix(c, glow, clamp(g, 0.0, 1.0));' +
        ' if (vd.y < 0.0) c = hor * 0.6; gl_FragColor = vec4(c, 1.0); }' }));
    scene.add(sky); u = null;
  } else { sky = new Sky(); sky.scale.setScalar(20000); scene.add(sky); u = sky.material.uniforms; }
  const sun = new THREE.Vector3().setFromSphericalCoords(1, THREE.MathUtils.degToRad(90 - sunElev), THREE.MathUtils.degToRad(sunAzim));
  if (u) { u.turbidity.value = 6; u.rayleigh.value = 2.6; u.mieCoefficient.value = 0.006; u.mieDirectionalG.value = 0.82; u.sunPosition.value.copy(sun); }
  else sky.material.uniforms.sdir.value.copy(sun);
  const tex = await new THREE.TextureLoader().loadAsync(base + 'vendor/three/waternormals.jpg');
  tex.wrapS = tex.wrapT = THREE.RepeatWrapping;
  const water = new Water(new THREE.PlaneGeometry(20000, 20000), {
    textureWidth: 1024, textureHeight: 1024, waterNormals: tex, sunDirection: sun.clone(), sunColor: 0xffe6c8,
    waterColor, distortionScale: distortion, fog: true });
  water.rotation.x = -Math.PI / 2; scene.add(water);
  scene.fog = new THREE.FogExp2(fogColor, haze);
  const hemi = new THREE.HemisphereLight(0xb8c4cc, 0x2a3238, 2.6); scene.add(hemi);
  const rim = new THREE.DirectionalLight(0xcfd8de, 1.6); rim.position.set(-sun.x * 1000, 300, -sun.z * 1000); scene.add(rim);
  const key = new THREE.DirectionalLight(0xffe2c0, 4.5); key.position.copy(sun).multiplyScalar(1000); scene.add(key);
  return { sky, water, sun, update: (t) => { water.material.uniforms.time.value = t * 0.55; } };
}

// ---------- ships ----------
const grey = (c = 0x3c4248, rough = 0.85) => new THREE.MeshStandardMaterial({ color: c, roughness: rough, metalness: 0.15 });
function box(g, w, h, d, x, y, z, m) { const o = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m); o.position.set(x, y, z); g.add(o); return o; }
function cyl(g, r1, r2, h, x, y, z, m, seg = 16) { const o = new THREE.Mesh(new THREE.CylinderGeometry(r1, r2, h, seg), m); o.position.set(x, y, z); g.add(o); return o; }
function hull(L, B, H, m) {        // lofted hull: stations along x (bow toward +x), sheer rising to the bow, flared V sections, transom stern
  const N = 40, P = [], idx = [];
  const half = (u) => { // u: 0 stern .. 1 bow -> half-breadth factor
    if (u > 0.62) return Math.cos((u - 0.62) / 0.38 * Math.PI / 2) ** 0.8; if (u < 0.1) return 0.82 + u * 1.8; return 1; };
  const sheer = (u) => H * (0.48 + 0.32 * Math.pow(Math.max(0, u - 0.45) / 0.55, 2) + 0.06 * (1 - u));
  const draft = H * 0.55;
  const sec = [[1.0, 1], [1.0, 0.62], [0.97, 0.0], [0.86, -0.45], [0.55, -0.85], [0.0, -1]];   // [breadth factor, height factor]
  for (let i = 0; i <= N; i++) {
    const u = i / N, x = -L / 2 + u * L, b = B / 2 * half(u) + 0.05, d = sheer(u);
    for (const [bf, hf] of sec) { const y = hf > 0 ? hf * d : hf * draft * (u > 0.85 ? 1 - (u - 0.85) * 2.5 : 1); P.push(x, y, bf * b); }
    for (let j = sec.length - 2; j >= 0; j--) { const [bf, hf] = sec[j]; const y = hf > 0 ? hf * d : hf * draft; P.push(x, y, -bf * b); }
  }
  const M = sec.length * 2 - 1;
  for (let i = 0; i < N; i++) for (let j = 0; j < M - 1; j++) { const a = i * M + j, b2 = a + M; idx.push(a, b2, a + 1, a + 1, b2, b2 + 1); }
  // deck (top) as a strip between the two deck-edge rows
  for (let i = 0; i < N; i++) { const a = i * M, c = i * M + M - 1, a2 = a + M, c2 = c + M; idx.push(a, c, a2, a2, c, c2); }
  for (let j = 1; j < M - 1; j++) idx.push(0, j + 1, j);           // transom: close the stern section (fan from the deck edge)
  const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.Float32BufferAttribute(P, 3)); geo.setIndex(idx); geo.computeVertexNormals();
  const mm = m.clone(); mm.side = THREE.DoubleSide;
  return new THREE.Mesh(geo, mm);
}
function turret(g, x, y, r, barrels, len, dir, m) {
  const t = new THREE.Group(); t.position.set(x, y, 0); g.add(t);
  const b = cyl(t, r, r * 1.05, r * 0.8, 0, 0, 0, m, 20);
  for (let i = 0; i < barrels; i++) {
    const z = (i - (barrels - 1) / 2) * r * 0.42;
    const br = cyl(t, r * 0.09, r * 0.11, len, dir * len / 2 + dir * r * 0.6, r * 0.12, z, m, 8); br.rotation.z = Math.PI / 2;
  }
  return t;
}

// Generic Japanese battleship / heavy cruiser silhouette: long hull, pagoda tower, raked funnel, 3-4 turrets. Units: metres.
export function makeCapitalShip({ L = 240, kind = 'battleship', seed = 1, color = 0x3a4046 } = {}) {
  const R = rng(seed), m = grey(color), g = new THREE.Group(); const B = L * 0.13, H = L * 0.06;
  g.add(hull(L, B, H, m));
  box(g, L * 0.62, H * 0.5, B * 0.55, -L * 0.02, H * 0.7, 0, m);                         // deck house
  // pagoda: stacked platforms, narrowing
  const px = L * 0.12; let y = H * 0.9, w = B * 0.55;
  for (let i = 0; i < 7; i++) { const h = H * (0.42 - i * 0.02); box(g, w * (1 - i * 0.07), h, w * 0.8 * (1 - i * 0.07), px, y + h / 2, 0, m); y += h;
    if (i % 2 === 1) box(g, w * 1.25 * (1 - i * 0.06), H * 0.05, w * 1.1 * (1 - i * 0.06), px, y, 0, m); }
  cyl(g, 0.5, 0.6, H * 1.2, px - w * 0.2, y + H * 0.6, 0, m, 6);                          // top mast
  const f = cyl(g, B * 0.16, B * 0.19, H * 1.6, -L * 0.05, H * 1.6, 0, m, 18); f.rotation.z = kind === 'cruiser' ? 0.35 : 0.18;
  cyl(g, 0.4, 0.5, H * 2.2, -L * 0.2, H * 1.9, 0, m, 6);                                  // main mast
  const tr = B * 0.2, len = kind === 'battleship' ? B * 0.75 : B * 0.5;
  const fore = kind === 'battleship' ? [L * 0.33, L * 0.22] : [L * 0.36, L * 0.27, L * 0.19];
  fore.forEach((x, i) => turret(g, x, H * (0.65 + i * 0.25), tr, kind === 'battleship' ? 3 : 2, len, 1, m));
  [-L * 0.3, -L * 0.4].forEach((x, i) => turret(g, x, H * (0.65 + (1 - i) * 0.25), tr, kind === 'battleship' ? 3 : 2, len, -1, m));
  for (let i = 0; i < 6; i++) box(g, B * 0.08, H * 0.25, B * 0.08, -L * 0.15 + R() * L * 0.3, H * 1.1, (R() - .5) * B * .6, m);   // AA clutter
  return g;
}

// US destroyer escort (John C. Butler class, ~93 m): low hull, one funnel, open bridge, 5-inch guns fore and aft, torpedo mount.
export function makeEscort({ color = 0x2f353a } = {}) {
  const m = grey(color, 0.8), g = new THREE.Group(); const L = 93, B = 11, H = 6.5;
  g.add(hull(L, B, H, m));
  box(g, L * 0.36, 3.4, B * 0.62, L * 0.06, H * 0.45 + 1.7, 0, m);                        // deckhouse
  box(g, 7, 3.0, B * 0.55, L * 0.17, H * 0.45 + 4.9, 0, m);                               // bridge
  box(g, 4.5, 2.6, B * 0.42, L * 0.165, H * 0.45 + 7.6, 0, m);                            // open bridge level
  cyl(g, 1.1, 1.3, 2.0, L * 0.15, H * 0.45 + 9.8, 0, m, 12);                               // gun director
  for (const x of [L * 0.22, -L * 0.25]) cyl(g, 1.6, 1.6, 1.2, x, H * 0.45 + 2.1, 0, m, 14);   // 40 mm tubs
  box(g, 0.3, 0.3, 9, L * 0.12, H * 0.45 + 14, 0, m);                                      // yardarm
  cyl(g, 1.7, 2.0, 5.5, -L * 0.02, H * 0.45 + 5.5, 0, m, 16);                              // funnel
  cyl(g, 0.25, 0.3, 14, L * 0.12, H * 0.45 + 11, 0, m, 6);                                 // mast
  turret(g, L * 0.31, H * 0.45 + 0.9, 1.5, 1, 4.5, 1, m); turret(g, -L * 0.36, H * 0.45 + 0.9, 1.5, 1, 4.5, -1, m);
  const tm = cyl(g, 1.0, 1.0, 0.6, -L * 0.12, H * 0.45 + 0.8, 0, m, 12);                   // torpedo mount
  for (let i = 0; i < 3; i++) { const tb = cyl(g, 0.32, 0.32, 7, -L * 0.12, H * 0.45 + 1.3, (i - 1) * 0.75, m, 8); tb.rotation.z = Math.PI / 2; }
  return g;
}

// RMS Titanic-type liner silhouette (~269 m): long hull, four raked funnels, two masts (generic; used for depth comparisons)
export function makeLiner({ color = 0x34383b } = {}) {
  const m = grey(color, 0.9), g = new THREE.Group(); const L = 269, B = 28, H = 19;
  g.add(hull(L, B, H, m));
  box(g, L * 0.62, 9, B * 0.8, L * 0.0, H * 0.5 + 4.5, 0, m);                              // superstructure decks
  box(g, L * 0.5, 4, B * 0.7, L * 0.02, H * 0.5 + 11, 0, m);
  [0.22, 0.09, -0.04, -0.17].forEach((f) => { const c = cyl(g, 3.6, 3.9, 19, L * f, H * 0.5 + 21, 0, m, 18); c.rotation.z = 0.1; });   // funnels
  for (const x of [L * 0.38, -L * 0.36]) cyl(g, 0.5, 0.6, 50, x, H * 0.5 + 25, 0, m, 6);  // masts
  return g;
}

// ---------- particles ----------
function softTex(stops = [[0, 'rgba(255,255,255,1)'], [0.45, 'rgba(255,255,255,.55)'], [1, 'rgba(255,255,255,0)']], noise = 0, seed = 3) {
  const c = document.createElement('canvas'); c.width = c.height = 128; const x = c.getContext('2d');
  const gr = x.createRadialGradient(64, 64, 0, 64, 64, 64); stops.forEach(([o, col]) => gr.addColorStop(o, col)); x.fillStyle = gr; x.fillRect(0, 0, 128, 128);
  if (noise) { const R = rng(seed), d = x.getImageData(0, 0, 128, 128); for (let i = 0; i < d.data.length; i += 4) d.data[i + 3] *= 1 - noise * R(); x.putImageData(d, 0, 0); }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; return t;
}
const SPRAY = () => softTex(undefined, 0.5, 11), SMOKE = () => softTex([[0, 'rgba(255,255,255,.9)'], [0.6, 'rgba(255,255,255,.35)'], [1, 'rgba(255,255,255,0)']], 0.7, 21);

// A shell splash: a column of spray sprites that rises fast, hangs, then collapses (pure function of t - t0).
export function makeSplash(scene, { x, z, t0, height = 55, seed = 1, n = 70, color = 0xf2f4f4 }) {
  const R = rng(seed), tex = SPRAY(), group = new THREE.Group(); group.position.set(x, 0, z); scene.add(group);
  const parts = [];
  for (let i = 0; i < n; i++) {
    const mat = new THREE.SpriteMaterial({ map: tex, color, transparent: true, depthWrite: false, opacity: 0 });
    const s = new THREE.Sprite(mat); group.add(s);
    parts.push({ s, h: Math.pow(R(), 0.6) * height, r: (R() - .5) * height * 0.11, a: R() * Math.PI * 2, size: 2 + R() * 3.5, d: R() * 0.15 });
  }
  return (t) => {
    const k = t - t0;
    for (const p of parts) {
      const kk = k - p.d;
      if (kk < 0 || kk > 3.2) { p.s.material.opacity = 0; continue; }
      const up = Math.min(1, kk / 0.45), fall = Math.max(0, kk - 1.1);
      const y = p.h * (1 - Math.pow(1 - up, 3)) - 9.8 * fall * fall * 2.2;
      const spread = 1 + kk * 0.5;
      p.s.position.set(Math.cos(p.a) * p.r * spread, Math.max(0, y), Math.sin(p.a) * p.r * spread);
      p.s.scale.setScalar(p.size * (1 + kk * 0.9));
      p.s.material.opacity = Math.max(0, Math.min(1, kk / 0.15)) * Math.max(0, 1 - Math.max(0, kk - 1.6) / 1.6) * 0.85;
    }
  };
}

// Drifting smoke (screens, funnel smoke): sprites on a slow wind, seeded.
export function makeSmoke(scene, { x, z, y = 6, n = 40, spread = 120, height = 40, color = 0x2a2d30, seed = 5, wind = [6, 0, 1], size = 60, opacity = 0.75 }) {
  const R = rng(seed), tex = SMOKE(), parts = [];
  for (let i = 0; i < n; i++) {
    const mat = new THREE.SpriteMaterial({ map: tex, color, transparent: true, depthWrite: false, opacity: opacity * (0.5 + R() * 0.5) });
    const s = new THREE.Sprite(mat); scene.add(s);
    parts.push({ s, x: x + (R() - .5) * spread, z: z + (R() - .5) * spread * 0.4, y: y + R() * height, sz: size * (0.6 + R() * 0.8), ph: R() * 6 });
  }
  return (t) => { for (const p of parts) { p.s.position.set(p.x + wind[0] * t, p.y + wind[1] * t + Math.sin(t * 0.4 + p.ph) * 2, p.z + wind[2] * t); p.s.scale.setScalar(p.sz * (1 + t * 0.04)); } };
}

// Bow wave + wake for a moving ship: foam sprites along the hull and a fading trail behind it.
export function makeWake(scene, ship, { L = 93, n = 60, seed = 9 } = {}) {
  const R = rng(seed), tex = SPRAY(), parts = [];
  for (let i = 0; i < n; i++) {
    const mat = new THREE.SpriteMaterial({ map: tex, color: 0xf4f6f6, transparent: true, depthWrite: false, opacity: 0 });
    const s = new THREE.Sprite(mat); scene.add(s); parts.push({ s, u: R(), side: R() < .5 ? -1 : 1, sz: 4 + R() * 7, ph: R() });
  }
  return (t, speed = 1) => {
    const p0 = ship.position, h = ship.rotation.y, fx = Math.cos(h), fz = -Math.sin(h);
    for (const p of parts) {
      const u = (p.u + t * 0.35) % 1;                             // 0 = bow, 1 = far astern
      const along = L / 2 - u * L * 2.2, wide = 3 + u * 22;
      p.s.position.set(p0.x + fx * along + (-fz) * p.side * wide * 0.5, 0.6 + (u < 0.08 ? 2.5 * (1 - u / 0.08) : 0), p0.z + fz * along + fx * p.side * wide * 0.5);
      p.s.scale.setScalar(p.sz * (1 + u * 2));
      p.s.material.opacity = speed * (u < 0.06 ? 0.95 : 0.7 * (1 - u));
    }
  };
}
