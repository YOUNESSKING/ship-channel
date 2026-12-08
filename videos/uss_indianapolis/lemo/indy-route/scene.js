// ANIMATION (paper chart look): a voyage on a Pacific-centred chart (Natural Earth 1:50m land + 1:10m minor islands, public domain).
// The chart is drawn across the dateline: longitudes are taken east-positive 0..360 (west longitudes get +360), so San Francisco
// (-122.4) sits at 237.6. Dashed navy tracks (red only with `red: true`) draw on along waypoints with a ship marker; pins land on their words;
// a navy ring with a cyan core marks the sinking point (never a red X: red never marks the dead); dashed steel "ghost" legs (the leg never finished); the camera can drift between two views.
// Params: dur, title, kicker, route [[lon,lat],...] + draw [at, dur] (one track), or tracks [{pts, at, dur, ghost, marker, red}],
// pins [{lon, lat, text, sub, at, red, dx, dy, align}], xs [{lon, lat, text, sub, at, dx, dy, align}],
// view0 {lon, lat, ppd} -> view1 at [v_at, v_dur], notes [{text, sub, x, y, at, red, align}] (screen-placed labels)
import { C, params, T, seg, eo, eio, lerp } from './acr1.js';
const W = 1920, H = 1080, g = document.getElementById('c').getContext('2d');
const P = params({ dur: 6, title: 'THE LAST VOYAGE', kicker: 'ANIMATION · ROUTE APPROXIMATE · MAP: NATURAL EARTH', route: [], draw: [0.3, 4], tracks: null, pins: [], xs: [], notes: [],
  view0: { lon: 178, lat: 24, ppd: 14 }, view1: null, v_at: 0, v_dur: 1 });
window.DUR = P.dur;
await document.fonts.load('700 60px IB'); await document.fonts.load('26px JM');
const LAND = await (await fetch('land.json')).json(); let TX = [];
const E = (lon) => (lon < 0 ? lon + 360 : lon);   // east-positive 0..360
const BB = LAND.map((r) => { let a = 1e9, b = -1e9, c = 1e9, d = -1e9; for (const [lo, la] of r) { a = Math.min(a, lo); b = Math.max(b, lo); c = Math.min(c, la); d = Math.max(d, la); } return [a, b, c, d]; });
let V = { ...P.view0, lon: E(P.view0.lon) };
const pr = (lon, lat) => [W / 2 + (lon - V.lon) * V.ppd, H / 2 - (lat - V.lat) * V.ppd];
function pathLen(pts) { let s = 0; const d = [0]; for (let i = 1; i < pts.length; i++) { s += Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]); d.push(s); } return d; }
const TRACKS = P.tracks || (P.route.length > 1 ? [{ pts: P.route, at: P.draw[0], dur: P.draw[1], marker: true }] : []);
function track(tr, t) {
  const pts = tr.pts.map(([lo, la]) => pr(E(lo), la)), d = pathLen(pts), tot = d[d.length - 1]; const k = eio(seg(t, tr.at, tr.at + (tr.dur || 2))); const L_ = tot * k; if (k <= 0) return;
  g.save(); g.strokeStyle = tr.ghost ? C.inkSoft : tr.red ? C.red : C.navy2; g.lineWidth = tr.ghost ? 3.5 : 5; g.setLineDash(tr.ghost ? [8, 12] : [16, 10]); g.beginPath(); g.moveTo(...pts[0]); let hx = pts[0][0], hy = pts[0][1], ang = 0;
  for (let i = 1; i < pts.length; i++) { if (d[i] <= L_) { g.lineTo(...pts[i]); hx = pts[i][0]; hy = pts[i][1]; ang = Math.atan2(pts[i][1] - pts[i - 1][1], pts[i][0] - pts[i - 1][0]); } else { const f = (L_ - d[i - 1]) / (d[i] - d[i - 1]); hx = lerp(pts[i - 1][0], pts[i][0], f); hy = lerp(pts[i - 1][1], pts[i][1], f); ang = Math.atan2(pts[i][1] - pts[i - 1][1], pts[i][0] - pts[i - 1][0]); g.lineTo(hx, hy); break; } }
  g.stroke(); g.setLineDash([]); if (tr.marker !== false && !tr.ghost && k < 1) { g.translate(hx, hy); g.rotate(ang); g.fillStyle = C.ink; g.beginPath(); g.moveTo(16, 0); g.lineTo(-12, -9); g.lineTo(-12, 9); g.closePath(); g.fill(); } g.restore();
}
function label(p, x, y, a, col) { g.globalAlpha = a; const al = p.align || 'left', ox = al === 'right' ? -22 : al === 'center' ? 0 : 22; T(g, p.text, x + ox + (p.dx || 0), y + 12 + (p.dy || 0), '700 36px IB', col, al, TX); if (p.sub) T(g, p.sub, x + ox + (p.dx || 0), y + 50 + (p.dy || 0), '500 28px JM', C.inkSoft, al, TX); g.globalAlpha = 1; }
window.render = (t) => {
  TX = [];
  const kv = P.view1 ? eio(seg(t, P.v_at, P.v_at + P.v_dur)) : 0; V = P.view1 ? { lon: lerp(E(P.view0.lon), E(P.view1.lon), kv), lat: lerp(P.view0.lat, P.view1.lat, kv), ppd: lerp(P.view0.ppd, P.view1.ppd, kv) } : { ...P.view0, lon: E(P.view0.lon) };
  g.fillStyle = C.paper; g.fillRect(0, 0, W, H);
  // graticule every 10 degrees (5 when zoomed in)
  const st = V.ppd > 40 ? 5 : 10; g.strokeStyle = 'rgba(11,26,44,0.08)'; g.lineWidth = 1;
  for (let lo = 0; lo <= 360; lo += st) { const [x] = pr(lo, 0); if (x < -5 || x > W + 5) continue; g.beginPath(); g.moveTo(x, 0); g.lineTo(x, H); g.stroke(); }
  for (let la = -80; la <= 80; la += st) { const [, y] = pr(0, la); if (y < -5 || y > H + 5) continue; g.beginPath(); g.moveTo(0, y); g.lineTo(W, y); g.stroke(); }
  // land: each ring drawn at its own longitudes and again shifted +360 (the dateline wrap), culled to the view
  g.fillStyle = '#e2ddd0'; g.strokeStyle = 'rgba(11,26,44,0.75)'; g.lineWidth = 1.4;
  const lo0 = V.lon - W / 2 / V.ppd - 1, lo1 = V.lon + W / 2 / V.ppd + 1, la0 = V.lat - H / 2 / V.ppd - 1, la1 = V.lat + H / 2 / V.ppd + 1;
  for (let i = 0; i < LAND.length; i++) { const [a, b, c, d] = BB[i]; if (d < la0 || c > la1) continue;
    for (const off of [0, 360]) { if (b + off < lo0 || a + off > lo1) continue; g.beginPath(); LAND[i].forEach(([lo, la], j) => { const [x, y] = pr(lo + off, la); j ? g.lineTo(x, y) : g.moveTo(x, y); }); g.closePath(); g.fill(); g.stroke(); } }
  for (const tr of TRACKS) track(tr, t);
  for (const p of P.pins || []) { const a = eo(seg(t, p.at, p.at + 0.35)); if (a <= 0) continue; const [x, y] = pr(E(p.lon), p.lat);
    g.save(); g.globalAlpha = a; g.fillStyle = p.red ? C.red : C.ink; g.beginPath(); g.arc(x, y, 9, 0, 7); g.fill(); g.restore(); label(p, x, y, a, p.red ? C.red : C.ink); }
  for (const p of P.xs || []) { const a = eo(seg(t, p.at, p.at + 0.35)); if (a <= 0) continue; const [x, y] = pr(E(p.lon), p.lat), r = 18 * (1.6 - 0.6 * a);
    g.save(); g.globalAlpha = a; g.strokeStyle = C.navy2; g.lineWidth = 5; g.beginPath(); g.arc(x, y, r, 0, 7); g.stroke(); g.fillStyle = C.navy2; g.beginPath(); g.arc(x, y, 9, 0, 7); g.fill();
    g.fillStyle = C.cyan; g.beginPath(); g.arc(x, y, 5, 0, 7); g.fill(); g.restore(); label(p, x + 8, y, a, C.ink); }
  for (const n of P.notes || []) { const a = eo(seg(t, n.at, n.at + 0.35)); if (a <= 0) continue; g.globalAlpha = a; T(g, n.text, n.x, n.y, `700 ${n.size || 44}px IB`, n.red ? C.red : C.ink, n.align || 'left', TX); if (n.sub) T(g, n.sub, n.x, n.y + 44, '500 30px JM', C.inkSoft, n.align || 'left', TX); g.globalAlpha = 1; }
  { const gr = g.createLinearGradient(0, 0, 0, 250); gr.addColorStop(0, 'rgba(244,241,234,0.97)'); gr.addColorStop(0.72, 'rgba(244,241,234,0.9)'); gr.addColorStop(1, 'rgba(244,241,234,0)'); g.fillStyle = gr; g.fillRect(0, 0, W, 250); }   // a plate under the title: no coastline through the type
  T(g, P.title, 120, 130, '700 56px IB', C.ink, 'left', TX); T(g, P.kicker, 120, 178, '500 28px JM', C.inkSoft, 'left', TX);
};
window.TEXTS = (t) => { window.render(t); return TX; };
window.EV = (P.xs || []).map((x) => ({ t: x.at, type: 'hit' }));
window.render(0); window.READY = true;
