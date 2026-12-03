// Scene: warships rise over a hazy dawn horizon one by one, masts first (Earth curvature faked by sinking far ships below the
// opaque sea surface and raising them as the "range closes"). Long lens. opts: n (4), at (first ship), stagger, kind ('battleship'),
// pins: [{at}] count labels 1..n follow each ship's mast top (el filled by the block); big number is an HTML pin too.
import { THREE, makeRenderer, makeSeaSky, makeCapitalShip, makeSmoke } from '../ship3d.js';

export async function setup({ canvas, base, opts, dur }) {
  const r = makeRenderer(canvas); r.toneMappingExposure = opts.exposure ?? 0.75;
  const scene = new THREE.Scene();
  const sea = await makeSeaSky(scene, r, { base, sunElev: opts.sunElev ?? 3, sunAzim: opts.sunAzim ?? 165, haze: opts.haze ?? 0.00011, fogColor: 0x8e9496,
    gradient: opts.gradient ?? { zenith: 1652264, horizon: 6056314, glow: 9466720 } });   // critics r16: darker storm-grey dawn (r17 red glow was too strong)
  const cam = new THREE.PerspectiveCamera(opts.fov ?? 5.4, 16 / 9, 1, 60000);
  const n = opts.n ?? 4, at = opts.at ?? 0.3, sg = opts.stagger ?? 0.85;
  const ships = [];
  for (let i = 0; i < n; i++) {
    const s = makeCapitalShip({ L: 255 + (i % 2) * 10, kind: opts.kind ?? 'battleship', seed: 11 + i, color: 0x23272b });
    const x = -310 + i * (620 / Math.max(1, n - 1)), z = -4800 - (i % 2) * 350;
    s.position.set(x, -90, z); s.rotation.y = Math.PI * 0.94; scene.add(s); ships.push({ s, x, z, t0: at + i * sg });
  }
  const smoke = makeSmoke(scene, { x: 0, z: -5300, y: 30, n: 22, spread: 2600, height: 40, color: 0x2c3134, size: 260, opacity: 0.3, seed: 3, wind: [10, 0, 0] });
  // gun flashes once a ship is up (critics r16: 'more threatening'): an additive glow sprite at a turret, ~0.12 s, seeded times
  const ftex = (() => { const c = document.createElement('canvas'); c.width = c.height = 64; const x = c.getContext('2d'); const g = x.createRadialGradient(32, 32, 0, 32, 32, 32);
    g.addColorStop(0, 'rgba(255,240,210,1)'); g.addColorStop(0.3, 'rgba(255,150,60,.8)'); g.addColorStop(1, 'rgba(255,90,20,0)'); x.fillStyle = g; x.fillRect(0, 0, 64, 64); return new THREE.CanvasTexture(c); })();
  const flashes = []; ships.forEach((sh, i) => { for (let k = 0; k < 3; k++) { const sp = new THREE.Sprite(new THREE.SpriteMaterial({ map: ftex, transparent: true, blending: THREE.AdditiveBlending, depthWrite: false, fog: false, toneMapped: false }));
    sp.scale.set(70, 40, 1); scene.add(sp); flashes.push({ sp, sh, t: sh.t0 + 1.3 + k * 0.95 + (i % 2) * 0.4, dx: (k % 2 ? 60 : -40) }); } });
  const v = new THREE.Vector3(); const pins = (opts.pins || []).filter((p) => p.el);
  await r.compileAsync(scene, cam);
  const render = (t) => {
    sea.update(t); smoke(t);
    cam.position.set(-20 + t * 4, 9 + Math.sin(t * 0.9) * 0.3, 300); cam.lookAt(t * 4, 60, -4800);
    ships.forEach(({ s, t0 }, i) => {
      const k = Math.max(0, Math.min(1, (t - t0) / 1.5)); const e = 1 - Math.pow(1 - k, 2.2);
      s.position.y = -90 + e * 90;                         // masts first, then the pagoda, then the hull
      if (pins[i]) { v.set(s.position.x + 20, s.position.y + 95, s.position.z).project(cam);
        pins[i].el.style.opacity = t >= t0 + 0.7 ? Math.min(1, (t - t0 - 0.7) / 0.25) : 0;
        pins[i].el.style.transform = `translate(${(v.x * .5 + .5) * 1280 - 8}px, ${(-v.y * .5 + .5) * 720 - 34}px)`; }
    });
    for (const f of flashes) { const u = t - f.t; const on = opts.flashes !== false && u >= 0 && u < 0.14; f.sp.visible = on;
      if (on) { f.sp.position.set(f.sh.s.position.x + f.dx, f.sh.s.position.y + 22, f.sh.s.position.z + 30); f.sp.material.opacity = 1 - u / 0.14; f.sp.scale.set(70 + u * 400, 40 + u * 200, 1); } }
    const big = pins[n]; if (big) { const tb = opts.number_at ?? (at + n * sg); big.el.style.opacity = t >= tb ? Math.min(1, (t - tb) / 0.2) : 0;
      big.el.style.transform = `translate(80px, 470px) scale(${t >= tb ? 1 + 0.3 * Math.max(0, 1 - (t - tb) / 0.3) : 1.3})`; }
    r.render(scene, cam);
  };
  render(0); return render;
}
