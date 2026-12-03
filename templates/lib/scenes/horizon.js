// Scene: warships rise over a hazy dawn horizon one by one, masts first (Earth curvature faked by sinking far ships below the
// opaque sea surface and raising them as the "range closes"). Long lens. opts: n (4), at (first ship), stagger, kind ('battleship'),
// pins: [{at}] count labels 1..n follow each ship's mast top (el filled by the block); big number is an HTML pin too.
import { THREE, makeRenderer, makeSeaSky, makeCapitalShip, makeSmoke } from '../ship3d.js';

export async function setup({ canvas, base, opts, dur }) {
  const r = makeRenderer(canvas); r.toneMappingExposure = opts.exposure ?? 0.75;
  const scene = new THREE.Scene();
  const sea = await makeSeaSky(scene, r, { base, sunElev: opts.sunElev ?? 3, sunAzim: opts.sunAzim ?? 165, haze: opts.haze ?? 0.00011, fogColor: 0x8e9496,
    gradient: { zenith: 0x37414b, horizon: 0x8e9496, glow: 0xb9a586 } });
  const cam = new THREE.PerspectiveCamera(opts.fov ?? 6.5, 16 / 9, 1, 60000);
  const n = opts.n ?? 4, at = opts.at ?? 0.3, sg = opts.stagger ?? 0.85;
  const ships = [];
  for (let i = 0; i < n; i++) {
    const s = makeCapitalShip({ L: 255 + (i % 2) * 10, kind: opts.kind ?? 'battleship', seed: 11 + i, color: 0x23272b });
    const x = -310 + i * (620 / Math.max(1, n - 1)), z = -4800 - (i % 2) * 350;
    s.position.set(x, -90, z); s.rotation.y = Math.PI * 0.94; scene.add(s); ships.push({ s, x, z, t0: at + i * sg });
  }
  const smoke = makeSmoke(scene, { x: 0, z: -5300, y: 30, n: 22, spread: 2600, height: 40, color: 0x2c3134, size: 260, opacity: 0.3, seed: 3, wind: [10, 0, 0] });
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
    const big = pins[n]; if (big) { const tb = opts.number_at ?? (at + n * sg); big.el.style.opacity = t >= tb ? Math.min(1, (t - tb) / 0.2) : 0;
      big.el.style.transform = `translate(80px, 470px) scale(${t >= tb ? 1 + 0.3 * Math.max(0, 1 - (t - tb) / 0.3) : 1.3})`; }
    r.render(scene, cam);
  };
  render(0); return render;
}
