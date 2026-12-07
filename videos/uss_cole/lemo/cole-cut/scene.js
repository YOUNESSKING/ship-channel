// ANIMATION · SCHEMATIC: USS Cole cut open amidships (Line-Art Cutaway). The profile ghosts in, the compartments draw, the hole tears
// open on its word, spaces light red (damage) and flood (cyan water rising). Positions APPROXIMATE (acr1.js ROOMS / HOLE).
// Params: dur, theme, title, kicker, lit [{id, at, v}], labels [{id, at, text, red, dx, dy}], flood [{id, at, dur, to}], hole {at, dur, text},
// zoom, zoom_at, fx, ghost, draw, list {at, deg} (a slow list to port)
import { C, L, params, theme, sheet, T, profile, cutaway, hole, ROOMS, HOLE, pt, seg, eo, eio } from './acr1.js';
const W = 1920, H = 1080, g = document.getElementById('c').getContext('2d');
const P = params({ dur: 5, theme: 'line', title: 'USS COLE · AMIDSHIPS', kicker: 'ANIMATION · SCHEMATIC · POSITIONS APPROXIMATE', lit: [], labels: [], flood: [], hole: null, zoom: 1.7, zoom_at: -2, fx: 290, ghost: 0.6, draw: 0.8 });
window.DUR = P.dur; const th = theme(P.theme);
await document.fonts.load('700 60px IB'); await document.fonts.load('26px JM');
const S = 1600 / L, X0 = 160, Y0 = 560; let TX = [];
window.render = (t) => {
  TX = []; sheet(g, th);
  const z = 1 + (P.zoom - 1) * eio(seg(t, P.zoom_at, P.zoom_at + 1.2)); const [fx, fy] = pt(X0, Y0, S, P.fx, 0); const kz = P.zoom > 1 ? (z - 1) / (P.zoom - 1) : 0;
  g.save(); g.translate(fx + (W / 2 - fx) * kz, fy + (560 - fy) * kz); g.scale(z, z); g.translate(-fx, -fy);
  profile(g, th, X0, Y0, S, { k: eo(seg(t, 0, P.draw)), a: P.ghost });
  const lit = {}; for (const l of P.lit || []) lit[l.id] = Math.max(lit[l.id] || 0, (l.v ?? 1) * eo(seg(t, l.at, l.at + 0.3)));
  const fl = {}; for (const f of P.flood || []) fl[f.id] = Math.max(fl[f.id] || 0, (f.to ?? 1) * eio(seg(t, f.at, f.at + (f.dur || 2))));
  cutaway(g, th, X0, Y0, S, { k: eo(seg(t, 0.2, 0.8)), lit, flood: fl });
  if (P.hole) hole(g, X0, Y0, S, eio(seg(t, P.hole.at, P.hole.at + (P.hole.dur || 0.5))));
  g.restore();
  // labels drawn unscaled (phone readability): positions follow the zoomed geometry
  const map = ([x, y]) => [(x - fx) * z + fx + (W / 2 - fx) * kz, (y - fy) * z + fy + (560 - fy) * kz];
  for (const l of P.labels || []) { const r = ROOMS.find((q) => q[0] === l.id); const a = eo(seg(t, l.at, l.at + 0.3)); if (a <= 0) continue;
    const [px, py] = map(pt(X0, Y0, S, ((r ? r[2] + r[3] : HOLE.x * 2)) / 2, r ? r[4] : HOLE.y0)); g.globalAlpha = a; T(g, l.text || (r && r[1]), px + (l.dx || 0), py + 60 + (l.dy || 0), '700 36px IB', l.red ? C.red : th.text, 'center', TX); g.globalAlpha = 1; }
  if (P.hole && P.hole.text) { const a = eo(seg(t, P.hole.at + 0.3, P.hole.at + 0.7)); if (a > 0) { const [x, y] = map(pt(X0, Y0, S, HOLE.x, HOLE.y1)); g.globalAlpha = a; T(g, P.hole.text, x, y - 40, '700 40px IB', C.red, 'center', TX); g.globalAlpha = 1; } }
  { const gr = g.createLinearGradient(0, 0, 0, 230); gr.addColorStop(0, 'rgba(11,26,44,0.95)'); gr.addColorStop(0.75, 'rgba(11,26,44,0.85)'); gr.addColorStop(1, 'rgba(11,26,44,0)'); g.fillStyle = gr; g.fillRect(0, 0, W, 230); }
  T(g, P.title, 120, 130, '700 56px IB', th.text, 'left', TX); T(g, P.kicker, 120, 178, '500 28px JM', th.sub, 'left', TX);
};
window.TEXTS = (t) => { window.render(t); return TX; };
window.EV = P.hole ? [{ t: P.hole.at, type: 'hit' }] : [];
window.render(0); window.READY = true;
