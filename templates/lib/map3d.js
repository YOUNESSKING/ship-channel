// map3d.js: seek-safe cinematic 3D map (ship channel v8, 2026-12-03; owner: "maps are weak, make them cinematic, colours toward the
// real world"). Real-colour NASA Blue Marble (topography + bathymetry, public domain, via GIBS) draped on AWS Terrain Tiles
// elevation (open data), exaggerated so trenches and mountains read; translucent sea surface, low sun, haze, seeded cloud wisps;
// camera keyframes in lon/lat/altitude; HTML labels and 3D tracks pinned to coordinates. Everything is a pure function of t.
import { THREE, rng } from './ship3d.js';

const smooth = (x) => x <= 0 ? 0 : x >= 1 ? 1 : x * x * (3 - 2 * x);
const lerp = (a, b, k) => a + (b - a) * k;

export async function makeMap(scene, base, { exag = 6, sea = 0.22, seaColor = 0x0d3a5c } = {}) {
  const meta = await (await fetch(base + 'meta.json')).json();
  const buf = await (await fetch(base + 'height_f32.bin')).arrayBuffer();
  const H = new Float32Array(buf); const [gx, gy] = meta.grid; const [lon0, lat0, lon1, lat1] = meta.bounds;
  const lonc = (lon0 + lon1) / 2, latc = (lat0 + lat1) / 2, kx = 111.32 * Math.cos(latc * Math.PI / 180), ky = 110.57;
  const W = (lon1 - lon0) * kx, D = (lat1 - lat0) * ky;
  const geo = new THREE.PlaneGeometry(W, D, gx - 1, gy - 1); geo.rotateX(-Math.PI / 2);
  const pos = geo.attributes.position;
  // land never shares the sea plane's height (y 0.05): coastal flats are lifted to >= 0.2, so the two cannot z-fight (owner: 'maps shaking')
  for (let j = 0; j < gy; j++) for (let i = 0; i < gx; i++) { const h = H[j * gx + i]; pos.setY(j * gx + i, h > 0 ? Math.max(0.2, h / 1000 * exag) : h / 1000 * exag); }
  geo.computeVertexNormals();
  const tex = await new THREE.TextureLoader().loadAsync(base + 'sat.jpg'); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
  const land = new THREE.Mesh(geo, new THREE.MeshStandardMaterial({ map: tex, roughness: 0.95, metalness: 0 })); scene.add(land);
  const water = new THREE.Mesh(new THREE.PlaneGeometry(W * 3, D * 3), new THREE.MeshStandardMaterial({ color: seaColor, transparent: true, opacity: sea, roughness: 0.18, metalness: 0.0, depthWrite: false }));
  water.rotation.x = -Math.PI / 2; water.position.y = 0.05; scene.add(water);
  const xy = (lon, lat) => [(lon - lonc) * kx, -(lat - latc) * ky];
  const heightAt = (lon, lat) => { const i = Math.round((lon - lon0) / (lon1 - lon0) * (gx - 1)), j = Math.round((lat1 - lat) / (lat1 - lat0) * (gy - 1));
    return (H[Math.max(0, Math.min(gy - 1, j)) * gx + Math.max(0, Math.min(gx - 1, i))] || 0) / 1000 * exag; };
  return { meta, xy, heightAt, exag, W, D };
}

export function lights(scene, { az = 300, el = 28 } = {}) {
  const sun = new THREE.DirectionalLight(0xfff0dc, 3.0);
  const a = az * Math.PI / 180, e = el * Math.PI / 180; sun.position.set(Math.sin(a) * Math.cos(e) * 1000, Math.sin(e) * 1000, -Math.cos(a) * Math.cos(e) * 1000);
  scene.add(sun); scene.add(new THREE.HemisphereLight(0xcfe2f0, 0x1a2a33, 0.9));
}

// cloud wisps: seeded soft sprites at altitude, drifting slowly (parallax over the map)
export function clouds(scene, map, { n = 90, seed = 4, alt = [6, 14], area = 1 } = {}) {
  const R = rng(seed); const c = document.createElement('canvas'); c.width = c.height = 128; const x = c.getContext('2d');
  for (let k = 0; k < 9; k++) { const g = x.createRadialGradient(30 + R() * 68, 30 + R() * 68, 0, 64, 64, 50 + R() * 14); g.addColorStop(0, 'rgba(255,255,255,.55)'); g.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = g; x.fillRect(0, 0, 128, 128); }
  const tex = new THREE.CanvasTexture(c); const parts = [];
  for (let i = 0; i < n; i++) {
    const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: tex, transparent: true, depthWrite: false, opacity: 0.35 + R() * 0.35, fog: true }));
    const px = (R() - .5) * map.W * area, pz = (R() - .5) * map.D * area, py = alt[0] + R() * (alt[1] - alt[0]), sz = 25 + R() * 60;
    s.scale.set(sz, sz * 0.55, 1); scene.add(s); parts.push({ s, px, pz, py });
  }
  return (t) => { for (const p of parts) p.s.position.set(p.px + t * 1.6, p.py, p.pz + t * 0.4); };
}

// camera keyframes: [{t, lon, lat, alt (km above sea), look: [lon, lat], lookAlt}] eased with smoothstep between keys
export function cameraPath(cam, map, keys) {
  return (t) => {
    let a = keys[0], b = keys[keys.length - 1];
    for (let i = 0; i < keys.length - 1; i++) if (t >= keys[i].t && t <= keys[i + 1].t) { a = keys[i]; b = keys[i + 1]; break; }
    const k = b.t > a.t ? smooth((t - a.t) / (b.t - a.t)) : (t >= b.t ? 1 : 0);
    const [ax, az] = map.xy(a.lon, a.lat), [bx, bz] = map.xy(b.lon, b.lat);
    const [lax, laz] = map.xy(...a.look), [lbx, lbz] = map.xy(...b.look);
    cam.position.set(lerp(ax, bx, k), lerp(a.alt, b.alt, k), lerp(az, bz, k));
    cam.lookAt(lerp(lax, lbx, k), lerp(a.lookAlt || 0, b.lookAlt || 0, k), lerp(laz, lbz, k));
    if (a.fov && b.fov) { cam.fov = lerp(a.fov, b.fov, k); cam.updateProjectionMatrix(); }
  };
}

// a track drawn over time along lon/lat points (drawRange grows), lifted slightly above the sea
export function track(scene, map, pts, { color = 0xffffff, t0 = 0, dur = 1, y = 0.25, width = 0.05 } = {}) {
  // a flat glowing ribbon that grows along each segment of pts (lon/lat) between t0 and t0 + dur; width in km
  const segs = []; let total = 0;
  for (let i = 0; i < pts.length - 1; i++) { const [ax, az] = map.xy(...pts[i]), [bx, bz] = map.xy(...pts[i + 1]); const L = Math.hypot(bx - ax, bz - az); segs.push({ ax, az, bx, bz, L, s0: total }); total += L; }
  const mat = new THREE.MeshBasicMaterial({ color, transparent: true, opacity: 0.95, fog: false, depthWrite: false });
  const meshes = segs.map((sg) => { const m = new THREE.Mesh(new THREE.BoxGeometry(1, 0.01, width), mat); m.rotation.y = -Math.atan2(sg.bz - sg.az, sg.bx - sg.ax); scene.add(m); return m; });
  const head = new THREE.Mesh(new THREE.SphereGeometry(width * 1.6, 12, 8), new THREE.MeshBasicMaterial({ color, fog: false })); scene.add(head);
  return (t) => {
    const k = Math.max(0, Math.min(1, (t - t0) / dur)), d = (1 - Math.pow(1 - k, 2)) * total;
    segs.forEach((sg, i) => { const m = meshes[i], l = Math.max(0, Math.min(sg.L, d - sg.s0)); m.visible = l > 0.001;
      const f = sg.L ? l / sg.L : 0; m.scale.x = Math.max(0.001, l); m.position.set(sg.ax + (sg.bx - sg.ax) * f / 2, y, sg.az + (sg.bz - sg.az) * f / 2);
      if (d >= sg.s0 && d <= sg.s0 + sg.L) head.position.set(sg.ax + (sg.bx - sg.ax) * f, y, sg.az + (sg.bz - sg.az) * f); });
    head.visible = k > 0 && k < 1;
  };
}

// HTML labels pinned to lon/lat (projected every frame); el must be absolutely positioned inside a 1280x720 stage
export function pins(cam, map, items, stageW = 1280, stageH = 720) {
  const v = new THREE.Vector3();
  return (t) => {
    for (const it of items) {
      const [x, z] = map.xy(it.lon, it.lat); v.set(x, it.y ?? 0.5, z).project(cam);
      const on = v.z < 1 && t >= (it.at ?? 0);
      it.el.style.opacity = on ? Math.min(1, (t - (it.at ?? 0)) / 0.3) : 0;
      it.el.style.transform = `translate(${(v.x * .5 + .5) * stageW}px, ${(-v.y * .5 + .5) * stageH}px)`;
    }
  };
}

// a glowing vertical line from the sea surface down to the sea floor at lon/lat (depth made visible), grows over time
export function dropLine(scene, map, lon, lat, { t0 = 0, dur = 1, color = 0xD9572B } = {}) {
  const [x, z] = map.xy(lon, lat), y1 = map.heightAt(lon, lat);
  const geo = new THREE.CylinderGeometry(0.35, 0.35, 1, 8); geo.translate(0, -0.5, 0);
  const m = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ color, transparent: true, opacity: 0.9, fog: false })); m.position.set(x, 0.2, z); scene.add(m);
  const ring = new THREE.Mesh(new THREE.RingGeometry(1.2, 2.0, 32), new THREE.MeshBasicMaterial({ color, transparent: true, side: THREE.DoubleSide, fog: false }));
  ring.rotation.x = -Math.PI / 2; ring.position.set(x, y1 + 0.3, z); scene.add(ring);
  return (t) => { const k = Math.max(0, Math.min(1, (t - t0) / dur)); const e = 1 - Math.pow(1 - k, 3);
    m.scale.y = Math.max(0.001, -y1 * e); m.visible = k > 0; ring.visible = k >= 1; ring.scale.setScalar(1 + Math.max(0, t - t0 - dur) * 0.6); ring.material.opacity = Math.max(0, 1 - Math.max(0, t - t0 - dur) * 0.5); };
}
