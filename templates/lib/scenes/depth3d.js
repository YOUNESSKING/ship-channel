// Scene: depth comparison as a 3D cut-away of the ocean (owner: "turn the remaining 2D into 3D"). The camera sinks through the
// water column past a liner wreck at opts.ref_ft (Titanic 12,500 ft) to the hero wreck at opts.hero_ft (22,621 ft), then pulls back
// so both sit on one depth scale. Units: 1 = 100 ft. Ships are exaggerated in size (labelled ANIMATION). Seek-safe.
// opts: ref_ft, hero_ft, sink_end (s), pull_at (s), pins: [{kind:'ref'|'hero'|'fixed', at, fixed:[x,y]} | {counter:true, fixed}]
import { THREE, rng, makeEscort, makeLiner } from '../ship3d.js';

export async function setup({ canvas, opts, dur }) {
  const r = new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true });
  r.setPixelRatio(1); r.setSize(1920, 1080, false); r.outputColorSpace = THREE.SRGBColorSpace; r.toneMapping = THREE.ACESFilmicToneMapping; r.toneMappingExposure = 1.0;
  const R = rng(opts.seed ?? 9);
  const refY = -(opts.ref_ft ?? 12500) / 100, heroY = -(opts.hero_ft ?? 22621) / 100;
  const scene = new THREE.Scene();
  // water-column backdrop: a tall plane behind everything, light at the surface, black at depth
  const bg = new THREE.Mesh(new THREE.PlaneGeometry(2000, 320), new THREE.ShaderMaterial({ depthWrite: false,
    vertexShader: 'varying float vy; void main(){ vy = (modelMatrix * vec4(position,1.0)).y; gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.0); }',
    fragmentShader: 'varying float vy; void main(){ float d = clamp(-(vy + 0.0) / 230.0, 0.0, 1.0); vec3 top = vec3(0.16,0.42,0.55); vec3 mid = vec3(0.04,0.17,0.26); vec3 bot = vec3(0.012,0.045,0.075);' +
      ' vec3 c = vy > 0.0 ? vec3(0.55,0.62,0.66) : mix(mix(top, mid, smoothstep(0.0,0.35,d)), bot, smoothstep(0.35,1.0,d)); gl_FragColor = vec4(c,1.0); }' }));
  bg.position.set(0, -130, -60); scene.add(bg);
  // sea floor: dark ridge at the hero depth, a shelf near the reference depth
  const mound = (y, x, w) => { const m = new THREE.Mesh(new THREE.SphereGeometry(1, 24, 12), new THREE.MeshStandardMaterial({ color: 0x2c2b27, roughness: 1 }));
    m.scale.set(w, 2.2, 9); m.position.set(x, y - 1.6, 0); scene.add(m); };
  mound(heroY, 24, 30); mound(refY, -22, 26);
  scene.add(new THREE.HemisphereLight(0x9cc6d8, 0x101418, 1.4));
  const key = new THREE.DirectionalLight(0xffffff, 1.6); key.position.set(-30, 60, 80); scene.add(key);
  // the two wrecks (sizes exaggerated x6 so they read at this scale), both broken in two
  const S = 0.075;   // metres -> 100 ft units would be 0.0033; x23 so the wrecks read at this scale (labelled ANIMATION)
  const liner = new THREE.Group(); const l1 = makeLiner({ color: 0x5a5c58 }), l2 = makeLiner({ color: 0x5a5c58 });
  l1.position.x = -110; l2.position.x = 120; l2.rotation.y = 2.6; liner.add(l1, l2); liner.scale.setScalar(S); liner.position.set(-22, refY + 0.6, 0); scene.add(liner);
  const hero = new THREE.Group(); const h1 = makeEscort({ color: 0x7c7e78 }), h2 = makeEscort({ color: 0x7c7e78 });
  h1.position.x = -20; h2.position.x = 34; h2.rotation.set(0.1, 0.4, 0.08); hero.add(h1, h2); hero.scale.setScalar(S * 1.6); hero.position.set(24, heroY + 0.6, 0); scene.add(hero);
  // depth ruler: ticks every 2,500 ft along the left
  const tick = new THREE.MeshBasicMaterial({ color: 0xcfdde4, transparent: true, opacity: 0.55, fog: false });
  for (let f = 0; f <= 25000; f += 2500) { const m = new THREE.Mesh(new THREE.BoxGeometry(f % 5000 ? 3 : 6, 0.18, 0.1), tick); m.position.set(-73, -f / 100, 2); scene.add(m); }
  const rail = new THREE.Mesh(new THREE.BoxGeometry(0.25, 250, 0.1), tick); rail.position.set(-75, -125, 2); scene.add(rail);
  // marine snow
  const N = 1800, sp = new Float32Array(N * 3); for (let i = 0; i < N; i++) { sp[i * 3] = (R() - .5) * 320; sp[i * 3 + 1] = -R() * 240; sp[i * 3 + 2] = (R() - .5) * 60; }
  const sg = new THREE.BufferGeometry(); sg.setAttribute('position', new THREE.BufferAttribute(sp, 3));
  scene.add(new THREE.Points(sg, new THREE.PointsMaterial({ color: 0xd8e6ea, size: 0.25, transparent: true, opacity: 0.55, depthWrite: false })));
  const cam = new THREE.PerspectiveCamera(40, 16 / 9, 0.1, 2000);
  const sinkEnd = opts.sink_end ?? 3.2, pullAt = opts.pull_at ?? 3.4;
  const v = new THREE.Vector3(); const pins = (opts.pins || []).filter((p) => p.el);
  const ease = (x) => (x <= 0 ? 0 : x >= 1 ? 1 : x * x * (3 - 2 * x));
  await r.compileAsync(scene, cam);
  const render = (t) => {
    // sink: follow depth from the surface to the hero wreck; pull back to show the whole column
    const k = ease(t / sinkEnd), y = 5 + (heroY + 8 - 5) * k;
    const pk = ease((t - pullAt) / Math.max(0.5, dur - pullAt - 0.3));
    const camY = y + (-118 - y) * pk, camZ = 70 + 360 * pk, camX = 0;
    cam.position.set(camX, camY, camZ); cam.lookAt(camX + 6, camY - 4 * (1 - pk), 0);
    for (const p of pins) {
      const a = p.at ?? 0; p.el.style.opacity = t >= a ? Math.min(1, (t - a) / 0.3) : 0;
      if (p.fixed) p.el.style.transform = `translate(${p.fixed[0]}px, ${p.fixed[1]}px)`;
      else { const yy = p.kind === 'ref' ? refY : heroY, xx = p.kind === 'ref' ? -22 : 24; v.set(xx + 4, yy + 4, 0).project(cam);
        p.el.style.transform = `translate(${(v.x * .5 + .5) * 1280}px, ${(-v.y * .5 + .5) * 720}px)`; }
      if (p.counter) p.el.textContent = Math.round((opts.hero_ft ?? 22621) * k).toLocaleString('en-US') + ' FT';   // lands exactly on the hero depth
    }
    window.__dbg = { y: cam.position.y, z: cam.position.z, k, pk };
    r.render(scene, cam);
  };
  render(0); return render;
}
