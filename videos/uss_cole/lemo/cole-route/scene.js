// ANIMATION (paper chart look): a voyage drawn on a nautical-chart style world map (Natural Earth 1:50m land, public domain).
// A dashed red track draws on along waypoints with a ship marker; pins land on their words; the camera can drift between two views.
// Params: dur, title, kicker, route [[lon,lat],...], draw [at, dur], pins [{lon, lat, text, sub, at, red, dx, dy, align}],
// view0 {lon, lat, ppd} -> view1 at [v_at, v_dur], legend
import { C, params, T, seg, eo, eio, lerp } from './acr1.js';
const W = 1920, H = 1080, g = document.getElementById('c').getContext('2d');
const P = params({ dur: 6, title: 'THE LONG WAY HOME', kicker: 'ANIMATION · ROUTE APPROXIMATE · MAP: NATURAL EARTH', route: [], draw: [0.3, 4], pins: [],
  view0: { lon: -20, lat: 5, ppd: 12 }, view1: null, v_at: 0, v_dur: 1, legend: '' });
window.DUR = P.dur;
await document.fonts.load('700 60px IB'); await document.fonts.load('26px JM');
const LAND = await (await fetch('land.json')).json(); let TX = [];
let V = P.view0;
const pr = (lon, lat) => [W / 2 + (lon - V.lon) * V.ppd, H / 2 - (lat - V.lat) * V.ppd];
function pathLen(pts) { let s = 0; const d = [0]; for (let i = 1; i < pts.length; i++) { s += Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]); d.push(s); } return d; }
window.render = (t) => {
  TX = [];
  const kv = P.view1 ? eio(seg(t, P.v_at, P.v_at + P.v_dur)) : 0; V = P.view1 ? { lon: lerp(P.view0.lon, P.view1.lon, kv), lat: lerp(P.view0.lat, P.view1.lat, kv), ppd: lerp(P.view0.ppd, P.view1.ppd, kv) } : P.view0;
  g.fillStyle = C.paper; g.fillRect(0, 0, W, H);
  // graticule every 10 degrees
  g.strokeStyle = 'rgba(11,26,44,0.08)'; g.lineWidth = 1;
  for (let lo = -180; lo <= 180; lo += 10) { const [x] = pr(lo, 0); g.beginPath(); g.moveTo(x, 0); g.lineTo(x, H); g.stroke(); }
  for (let la = -80; la <= 80; la += 10) { const [, y] = pr(0, la); g.beginPath(); g.moveTo(0, y); g.lineTo(W, y); g.stroke(); }
  g.fillStyle = '#e2ddd0'; g.strokeStyle = 'rgba(11,26,44,0.75)'; g.lineWidth = 1.4;
  for (const r of LAND) { g.beginPath(); r.forEach(([lo, la], i) => { const [x, y] = pr(lo, la); i ? g.lineTo(x, y) : g.moveTo(x, y); }); g.closePath(); g.fill(); g.stroke(); }
  // track
  if (P.route.length > 1) { const pts = P.route.map(([lo, la]) => pr(lo, la)), d = pathLen(pts), tot = d[d.length - 1]; const k = eio(seg(t, P.draw[0], P.draw[0] + P.draw[1])); const L_ = tot * k;
    g.save(); g.strokeStyle = C.red; g.lineWidth = 5; g.setLineDash([16, 10]); g.beginPath(); g.moveTo(...pts[0]); let hx = pts[0][0], hy = pts[0][1], ang = 0;
    for (let i = 1; i < pts.length; i++) { if (d[i] <= L_) { g.lineTo(...pts[i]); hx = pts[i][0]; hy = pts[i][1]; ang = Math.atan2(pts[i][1] - pts[i - 1][1], pts[i][0] - pts[i - 1][0]); } else { const f = (L_ - d[i - 1]) / (d[i] - d[i - 1]); hx = lerp(pts[i - 1][0], pts[i][0], f); hy = lerp(pts[i - 1][1], pts[i][1], f); ang = Math.atan2(pts[i][1] - pts[i - 1][1], pts[i][0] - pts[i - 1][0]); g.lineTo(hx, hy); break; } }
    g.stroke(); g.setLineDash([]); if (k > 0) { g.translate(hx, hy); g.rotate(ang); g.fillStyle = C.ink; g.beginPath(); g.moveTo(16, 0); g.lineTo(-12, -9); g.lineTo(-12, 9); g.closePath(); g.fill(); } g.restore(); }
  for (const p of P.pins) { const a = eo(seg(t, p.at, p.at + 0.35)); if (a <= 0) continue; const [x, y] = pr(p.lon, p.lat);
    g.save(); g.globalAlpha = a; g.fillStyle = p.red ? C.red : C.ink; g.beginPath(); g.arc(x, y, 9, 0, 7); g.fill(); g.restore();
    g.globalAlpha = a; const al = p.align || 'left', ox = al === 'right' ? -20 : 20; T(g, p.text, x + ox + (p.dx || 0), y + 12 + (p.dy || 0), '700 36px IB', p.red ? C.red : C.ink, al, TX); if (p.sub) T(g, p.sub, x + ox + (p.dx || 0), y + 48 + (p.dy || 0), '500 26px JM', C.inkSoft, al, TX); g.globalAlpha = 1; }
  { const gr = g.createLinearGradient(0, 0, 0, 220); gr.addColorStop(0, 'rgba(244,241,234,0.96)'); gr.addColorStop(1, 'rgba(244,241,234,0)'); g.fillStyle = gr; g.fillRect(0, 0, W, 220); }
  T(g, P.title, 120, 130, '700 56px IB', C.ink, 'left', TX); T(g, P.kicker, 120, 178, '500 28px JM', C.inkSoft, 'left', TX);
};
window.TEXTS = (t) => { window.render(t); return TX; };
window.EV = []; window.render(0); window.READY = true;
