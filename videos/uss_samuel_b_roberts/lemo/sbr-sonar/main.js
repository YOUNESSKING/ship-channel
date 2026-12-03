// Four Miles Down: Radar Sweep Documentary scene for the USS Samuel B. Roberts video (TREATMENT.md).
// Underwater site with sonar instead of light: black until a ping or a side-scan sweep reaches it; echoes decay.
// Deterministic: everything is a closed-form function of t.
import * as THREE from 'three';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { ShaderPass } from 'three/addons/postprocessing/ShaderPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { clamp, lerp, seg, eo, eio, ss } from '/core/lib.js';
import { makeEscort } from './ship3d.js';

const W = 1920, H = 1080;
window.DUR = 16.0;
const T = { ping1: 0.4, title: 1.2, depth: 1.8, sweep0: 3.0, sweep1: 8.0, broken: 7.2, cut: 8.5, sweepB0: 8.7, sweepB1: 12.4, mount: 10.1, pull: 13.0, ping2: 13.6 };

// ---------- shared scan uniforms ----------
const U = {
  S: { value: -1e5 }, SP: { value: -1e5 }, D: { value: new THREE.Vector2(1, 0) }, BI: { value: 0 },
  PR_: { value: 0 }, PA: { value: 0 }, PC: { value: new THREE.Vector2(0, 0) }, RL: { value: 0 }, WARM: { value: 0 },
  camPos: { value: new THREE.Vector3() },
};
const SCAN = /* glsl */`
  uniform float S; uniform float SP; uniform vec2 D; uniform float BI; uniform float PR_; uniform float PA; uniform vec2 PC; uniform float RL; uniform float WARM;
  uniform vec3 camPos;
  float scanD(vec3 wp){ float x = dot(wp.xz, D); float d = S - x; return d > 0. ? d : SP - x; }
  float beamD(vec3 wp){ return S - dot(wp.xz, D); }
  float beamF(float d, float w){ return exp(-(d*d)/(w*w)); }
  float glowF(float d, float len){ return d > 0. ? exp(-d/len) : 0.; }
  float pingF(vec3 wp, float w){ float r = length(wp.xz - PC); float x = (r - PR_) / w; return PA * exp(-x*x); }
  float pingTrail(vec3 wp){ float r = length(wp.xz - PC); float x = PR_ - r; return x > 0. ? PA * exp(-x / 30.) : 0.; }
  float lineAA(float v, float px){ float f = abs(fract(v - .5) - .5); return 1. - smoothstep(0., px, f / max(fwidth(v), 1e-5)); }
  const vec3 ECHO = vec3(0.70, 0.86, 1.0);
  const vec3 WARMC = vec3(0.95, 0.77, 0.55);
`;

// ---------- renderer, scene ----------
const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
renderer.setPixelRatio(1); renderer.setSize(W, H); renderer.outputColorSpace = THREE.SRGBColorSpace;
document.getElementById('stage').appendChild(renderer.domElement);
const scene = new THREE.Scene(); scene.background = new THREE.Color(0x000000);
const cam = new THREE.PerspectiveCamera(34, W / H, 0.3, 4000);

// ---------- sea floor: silt with contours, range rings round the wreck, a survey grid ----------
function hsh(x, z) { const s = Math.sin(x * 127.1 + z * 311.7) * 43758.5453; return s - Math.floor(s); }
function vn(x, z) { const i = Math.floor(x), j = Math.floor(z), fx = x - i, fz = z - j, u = fx * fx * (3 - 2 * fx), v = fz * fz * (3 - 2 * fz);
  return lerp(lerp(hsh(i, j), hsh(i + 1, j), u), lerp(hsh(i, j + 1), hsh(i + 1, j + 1), u), v); }
function fbm(x, z, o = 4) { let a = 0.5, s = 0; for (let k = 0; k < o; k++) { s += a * vn(x, z); x *= 2.03; z *= 2.03; a *= 0.5; } return s; }
const floorH = (x, z) => (fbm(x * 0.02 + 4, z * 0.02 - 2, 5) - 0.5) * 6 + (fbm(x * 0.12, z * 0.12, 3) - 0.5) * 0.6;
{
  const g = new THREE.PlaneGeometry(900, 900, 450, 450); g.rotateX(-Math.PI / 2);
  const p = g.attributes.position; for (let i = 0; i < p.count; i++) p.setY(i, floorH(p.getX(i), p.getZ(i)));
  g.computeVertexNormals();
  const m = new THREE.ShaderMaterial({ uniforms: U,
    vertexShader: `varying vec3 wp; varying vec3 nrm; void main(){ vec4 w = modelMatrix*vec4(position,1.); wp=w.xyz; nrm=normal; gl_Position=projectionMatrix*viewMatrix*w; }`,
    fragmentShader: SCAN + `varying vec3 wp; varying vec3 nrm;
      void main(){
        vec3 n = normalize(nrm); float d = scanD(wp), db = beamD(wp);
        float fw = fwidth(dot(wp.xz, D));
        float beam = beamF(db, max(0.4, fw)) * BI, halo = beamF(db, max(4., fw * 3.)) * BI;
        float glow = glowF(d, 14.), trail = glowF(d, 90.);
        float lam = clamp(dot(n, normalize(vec3(-0.3, 1., 0.4))), 0., 1.);
        float cont = lineAA(wp.y / 0.5, 0.8) * (1. - smoothstep(0.35, 1.2, fwidth(wp.y / 0.5)));
        float rr = length(wp.xz - vec2(0., 0.));
        float ring = lineAA(rr / 20., 1.0) * (1. - smoothstep(0.08, 0.5, fwidth(rr / 20.)));
        float grid = (lineAA(wp.x / 10., 0.6) + lineAA(wp.z / 10., 0.6)) * (1. - smoothstep(0.1, 0.6, fwidth(wp.x / 10.) + fwidth(wp.z / 10.))) * 0.35;
        float pg = pingF(wp, 3.), pt = pingTrail(wp);
        float dist = length(wp - camPos);
        vec3 col = ECHO * (0.04 + lam * 0.35) * (beam * 1.6 + halo * 0.3 + glow * 0.5 + trail * 0.06 + pg * 0.6);
        col += vec3(1.) * beam * 0.5;
        col += ECHO * cont * (beam * 0.5 + glow * 0.5 + trail * 0.16 + pg * 0.4 + RL * 0.035);
        col += ECHO * ring * (beam + glow * 0.7 + trail * 0.3 + pg * 1.2 + pt * 0.8 + RL * 0.05) * 0.8;
        col += ECHO * grid * (glow * 0.12 + trail * 0.04 + pg * 0.3);
        col *= exp(-dist / 260.);
        gl_FragColor = vec4(col, 1.);
      }` });
  scene.add(new THREE.Mesh(g, m));
}

// ---------- the wreck: the 1944 class plan as a model, in two pieces (break 30 % of the length from the stern) ----------
const L = 93, BX = -L / 2 + L * 0.30;
const MOUNT = new THREE.Vector3(-L * 0.12, 3.7, 0);               // torpedo mount, ship coordinates
function pieceMats(sign, rootInv) {
  const pu = { ...U, rootInv: { value: rootInv }, CS: { value: sign }, CX: { value: BX }, MT: { value: MOUNT.clone() } };
  const vert = `uniform mat4 rootInv; varying vec3 wp; varying vec3 lp; varying vec3 nrm;
    void main(){ vec4 w = modelMatrix*vec4(position,1.); wp=w.xyz; lp=(rootInv*w).xyz; nrm=normalize(mat3(modelMatrix)*normal); gl_Position=projectionMatrix*viewMatrix*w; }`;
  const surf = new THREE.ShaderMaterial({ uniforms: pu, side: THREE.DoubleSide, vertexShader: vert,
    fragmentShader: SCAN + `uniform float CS; uniform float CX; uniform vec3 MT; varying vec3 wp; varying vec3 lp; varying vec3 nrm;
      void main(){
        if (CS * (lp.x - CX) < 0.) discard;
        vec3 n = normalize(nrm); if (!gl_FrontFacing) n = -n; vec3 V = normalize(camPos - wp);
        float d = scanD(wp), db = beamD(wp);
        float beam = beamF(db, 0.8) * BI, halo = beamF(db, 5.) * BI, glow = glowF(d, 10.), trail = glowF(d, 70.);
        float pg = pingF(wp, 2.5);
        float lam = clamp(dot(n, normalize(vec3(-0.3, 1., 0.4))), 0., 1.);
        float rim = pow(1. - clamp(dot(n, V), 0., 1.), 3.);
        vec3 col = vec3(0.0008) * (0.3 + lam);
        col += ECHO * (0.03 + lam * 0.30 + rim * 0.25) * (beam * 1.2 + halo * 0.3 + glow * 0.45 + trail * 0.07 + pg * 0.5);
        col += vec3(1.) * beam * 0.25;
        col += vec3(0.50, 0.70, 1.0) * rim * RL * 0.45;
        float mt = 1. - smoothstep(1.6, 3.2, length(lp - MT));
        col += WARMC * mt * WARM * (0.35 + rim * 1.2);
        gl_FragColor = vec4(col, 1.);
      }` });
  const line = new THREE.ShaderMaterial({ uniforms: pu, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, vertexShader: vert,
    fragmentShader: SCAN + `uniform float CS; uniform float CX; uniform vec3 MT; varying vec3 wp; varying vec3 lp; varying vec3 nrm;
      void main(){ if (CS * (lp.x - CX) < 0.) discard; float d = scanD(wp), db = beamD(wp);
        float a = beamF(db, 1.) * 1.4 * BI + glowF(d, 12.) * 0.8 + glowF(d, 90.) * 0.34 + pingF(wp, 2.) * 0.9 + RL * 0.30;
        float mt = 1. - smoothstep(1.6, 3.2, length(lp - MT));
        gl_FragColor = vec4(mix(ECHO, WARMC, mt * WARM) * a, 1.); }` });
  return { surf, line };
}
function piece(sign, pos, rot) {
  const pivot = new THREE.Group(); pivot.position.copy(pos); pivot.rotation.set(rot[0], rot[1], rot[2]); scene.add(pivot);
  const ship = makeEscort({ color: 0x777777 }); pivot.add(ship); scene.updateMatrixWorld(true);
  const mats = pieceMats(sign, ship.matrixWorld.clone().invert());
  ship.traverse((o) => { if (o.isMesh) { o.material = mats.surf; const e = new THREE.LineSegments(new THREE.EdgesGeometry(o.geometry, 22), mats.line); o.add(e); } });
  return { pivot, ship };
}
const sternP = piece(-1, new THREE.Vector3(-9, -1.8, 4), [0.0, 0.32, -0.12]);    // stern piece: pushed aft, swung and listing
const bowP = piece(1, new THREE.Vector3(0, -1.2, 0), [0.03, 0.0, 0.08]);        // bow piece upright, slight list
scene.updateMatrixWorld(true);
const worldOf = (p, v) => v.clone().applyMatrix4(p.ship.matrixWorld);
const BREAK_W = worldOf(bowP, new THREE.Vector3(BX + 1, 4, 0)), MOUNT_W = worldOf(bowP, MOUNT), STERN_W = worldOf(sternP, new THREE.Vector3(-36, 4, 0));
const WRECK_C = new THREE.Vector3(-8, 0, 1);

// ---------- post ----------
const composer = new EffectComposer(renderer, new THREE.WebGLRenderTarget(W, H, { type: THREE.HalfFloatType, samples: 4 }));
composer.addPass(new RenderPass(scene, cam));
composer.addPass(new UnrealBloomPass(new THREE.Vector2(W, H), 0.55, 0.5, 0.55));
const grade = new ShaderPass({ uniforms: { tDiffuse: { value: null }, fade: { value: 1 } },
  vertexShader: `varying vec2 vUv; void main(){ vUv = uv; gl_Position = vec4(position.xy, 0., 1.); }`,
  fragmentShader: `varying vec2 vUv; uniform sampler2D tDiffuse; uniform float fade;
    float h(vec2 p){ return fract(sin(dot(p, vec2(12.9898, 78.233))) * 43758.5453); }
    void main(){ vec3 c = texture2D(tDiffuse, vUv).rgb; vec2 q = vUv - .5; c *= 1. - dot(q, q) * 0.9;
      c = c / (1. + c * 0.18); c += (h(gl_FragCoord.xy) - .5) / 255.; gl_FragColor = vec4(c * fade, 1.); }` });
composer.addPass(grade); composer.addPass(new OutputPass());

// ---------- timeline ----------
// sweep 1 (wide): -70 → +60 m in six surges; sweep 2 (low shot): -45 → +20 m, slower, over the break and the mount
const surge = (t, a, b, s0, s1, n) => { const k = seg(t, a, b) * n, i = Math.min(n - 1, Math.floor(k)), f = k - i; return lerp(s0, s1, (0.65 * (i + eo(f)) + 0.35 * k) / n); };
function scanState(t) {
  if (t < T.sweep0) return { S: -1e5, SP: -1e5, BI: 0 };
  if (t < T.sweepB0) return { S: surge(t, T.sweep0, T.sweep1, -70, 60, 6), SP: -1e5, BI: seg(t, T.sweep0, T.sweep0 + 0.2) * (1 - 0.6 * seg(t, T.sweep1, T.sweep1 + 0.4)) };
  return { S: surge(t, T.sweepB0, T.sweepB1, -45, 20, 5), SP: 60 + 0 * t, BI: 0.55 * seg(t, T.sweepB0, T.sweepB0 + 0.2) * (1 - 0.7 * seg(t, T.sweepB1, T.sweepB1 + 0.6)) };
}
function pingState(t) {
  const p = (tp, c, spd, amp) => { const u = t - tp; return u < 0 ? null : { r: u * spd, a: amp * Math.exp(-u / 2.2), c }; };
  return (t >= T.ping2 ? p(T.ping2, BREAK_W, 34, 1.3) : p(T.ping1, WRECK_C, 30, 1.4)) || { r: 0, a: 0, c: WRECK_C };
}
const V = (x, y, z) => new THREE.Vector3(x, y, z);
function camAt(t) {
  if (t < T.cut) { const k = eio(seg(t, 0, T.cut)); return { p: V(lerp(70, 46, k), lerp(64, 40, k), lerp(120, 84, k)), l: V(lerp(-6, -10, k), 0, lerp(4, 2, k)) }; }
  if (t < T.pull) { const k = eio(seg(t, T.cut, T.pull)); return { p: V(lerp(14, 6, k), lerp(13, 11, k), lerp(56, 46, k)), l: V(lerp(-16, -18, k), lerp(2.5, 3, k), lerp(0, 0, k)) }; }
  const k = eio(seg(t, T.pull, window.DUR)); return { p: V(lerp(6, 52, k), lerp(11, 58, k), lerp(46, 96, k)), l: V(lerp(-18, -8, k), lerp(3, 0, k), lerp(0, 2, k)) };
}

// ---------- overlay type: every text is written by a scan bar ----------
const ov = document.getElementById('ov'); const g2 = ov.getContext('2d');
const SANS = '"InterL", sans-serif', MONO = '"JBM", monospace';
const C = { hi: [238, 242, 246], mid: [196, 206, 216], lo: [150, 162, 176], echo: [190, 220, 255], warm: [242, 196, 141] };
const rgba = (c, a) => `rgba(${c[0]},${c[1]},${c[2]},${clamp(a).toFixed(3)})`;
function spaced(txt, x, y, sp) { for (const ch of txt) { g2.fillText(ch, x, y); x += g2.measureText(ch).width + sp; } return x; }
function spacedW(txt, sp) { let w = 0; for (const ch of txt) w += g2.measureText(ch).width + sp; return w - sp; }
function scanWrite(txt, x, y, font, sp, col, a, k, eh) {
  if (k <= 0 || a <= 0) return 0; g2.font = font; const w = spacedW(txt, sp); const xe = x - 4 + (w + 8) * eo(clamp(k));
  g2.save(); g2.beginPath(); g2.rect(x - 6, y - eh * 1.1, xe - x + 6, eh * 1.6); g2.clip(); g2.fillStyle = rgba(col, a); spaced(txt, x, y, sp); g2.restore();
  if (k < 1) { g2.fillStyle = rgba([235, 245, 255], Math.sin(Math.PI * clamp(k)) * 0.9 * a); g2.fillRect(xe, y - eh * 1.05, 1.2, eh * 1.45); }
  return w;
}
const proj = (v) => { const p = v.clone().project(cam); return [(p.x + 1) / 2 * W, (1 - p.y) / 2 * H, p.z]; };
let TX = []; const push = (id, text, x0, y0, x1, y1) => TX.push({ id, text, x0, y0, x1, y1 });
function label(id, t, t0, t1, anchor, dx, dy, txt, col) {     // a label on a thin leader next to its object
  if (t < t0 || t > t1 + 0.3) return; const a = 1 - seg(t, t1, t1 + 0.3); const [ax, ay] = proj(anchor); const x = ax + dx, y = ay + dy;
  const kl = seg(t, t0, t0 + 0.35); g2.strokeStyle = rgba(col, 0.7 * a); g2.lineWidth = 1; g2.beginPath(); g2.moveTo(ax, ay); g2.lineTo(lerp(ax, x - 8, kl), lerp(ay, y - 6, kl)); g2.stroke();
  g2.fillStyle = rgba(col, a); g2.beginPath(); g2.arc(ax, ay, 3, 0, 6.283); g2.fill();
  const w = scanWrite(txt, x, y, `300 17px ${MONO}`, 2.2, col, a, seg(t, t0 + 0.3, t0 + 0.8), 14);
  if (t >= t0 + 0.8 && a >= 1) push(id, txt, x, y - 16, x + w, y + 4);
}
function overlay(t) {
  g2.clearRect(0, 0, W, H); TX = [];
  const ta = 1 - seg(t, 7.6, 8.1);
  const wT = scanWrite('Four miles down', 96, 150, `300 66px ${SANS}`, 0.5, C.hi, ta, seg(t, T.title, T.title + 0.7), 52);
  const wD = scanWrite('DEPTH  22,621 FT', 99, 196, `300 17px ${MONO}`, 2.4, C.mid, ta, seg(t, T.depth, T.depth + 0.5), 14);
  if (t > T.title + 0.7 && ta >= 1) push('title', 'Four miles down', 96, 100, 96 + wT, 162);
  if (t > T.depth + 0.5 && ta >= 1) push('depth', 'DEPTH  22,621 FT', 99, 180, 99 + wD, 200);
  label('broken', t, T.broken, T.cut - 0.25, BREAK_W, 60, -90, 'BROKEN IN TWO', C.echo);
  label('mount', t, T.mount, T.pull + 0.4, MOUNT_W, -260, 150, 'TORPEDO MOUNT  ·  EMPTY', C.warm);
  const tg = 'ANIMATION  ·  RECONSTRUCTION FROM THE 1944 CLASS PLAN';
  scanWrite(tg, 99, 930, `300 13px ${MONO}`, 1.6, C.lo, 0.85, seg(t, 0.6, 1.2), 11);
}

// ---------- render(t) ----------
window.render = (t) => {
  const s = scanState(t); U.S.value = s.S; U.SP.value = s.SP; U.BI.value = s.BI;
  const pg = pingState(t); U.PR_.value = pg.r; U.PA.value = pg.a; U.PC.value.set(pg.c.x, pg.c.z);
  U.RL.value = seg(t, 4.0, 6.8) * 0.9 + 0.1 * seg(t, T.cut, T.cut + 1);           // cold rim once she has been scanned
  U.WARM.value = seg(t, T.mount - 0.4, T.mount + 0.4) * (1 - 0.5 * seg(t, T.pull + 1.5, window.DUR));
  const c = camAt(t); cam.position.copy(c.p); cam.lookAt(c.l); U.camPos.value.copy(c.p);
  grade.uniforms.fade.value = seg(t, 0, 0.15) * (1 - seg(t, window.DUR - 0.35, window.DUR));
  composer.render(); overlay(t);
};
window.TEXTS = (t) => { window.render(t); return TX; };
window.EV = [
  { t: T.ping1, type: 'ping' }, { t: T.ping2, type: 'ping' },
  ...[0, 1, 2, 3, 4, 5].map((i) => ({ t: T.sweep0 + i * (5 / 6), type: 'surge' })),
  ...[0, 1, 2, 3, 4].map((i) => ({ t: T.sweepB0 + i * ((T.sweepB1 - T.sweepB0) / 5), type: 'surge', v: 0.6 })),
  { t: 4.3, type: 'ring', note: 'bow' }, { t: 6.7, type: 'ring', note: 'stern' }, { t: T.mount, type: 'ring', note: 'mount', warm: true },
];
await document.fonts.load(`300 66px ${SANS}`); await document.fonts.load(`300 17px ${MONO}`);
window.render(0); window.READY = true;
