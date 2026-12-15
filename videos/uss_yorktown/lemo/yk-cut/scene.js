// ANIMATION · SCHEMATIC: USS Indianapolis cut open (Line-Art Cutaway), starboard side, bow to the right. The profile ghosts in, the
// compartments draw, the torpedo holes tear open on their words (holes [{id:'t1'|'t2', at}]), spaces light red (lit) and flood
// forward (cyan water rising). Positions APPROXIMATE (cv5.js ROOMS / HITS).
// Params: dur, theme, title, kicker, lit [{id, at, v}], labels [{id, at, text, red, dx, dy}], flood [{id, at, dur, to}],
// holes [{id, at, dur, text, dx}], through {x, at, dur, text, sub, dx, dy, align}, zoom, zoom_at, fx, ghost, draw, only [room ids] (draw only these rooms)
import { C, L, params, theme, sheet, T, setHalo, profile, cutaway, hole, hit, through, ROOMS, pt, seg, eo, eio } from './cv5.js';
const W = 1920, H = 1080, g = document.getElementById('c').getContext('2d');
const P = params({ dur: 5, theme: 'line', title: 'USS INDIANAPOLIS · FORWARD', kicker: 'ANIMATION · SCHEMATIC · POSITIONS APPROXIMATE', lit: [], labels: [], flood: [], holes: [], through: null,
  zoom: 1.6, zoom_at: -2, fx: 470, ghost: 0.6, draw: 0.8, only: null });
window.DUR = P.dur; const th = theme(P.theme); setHalo(th.bg);
await document.fonts.load('700 60px IB'); await document.fonts.load('26px JM');
const S = 1600 / L, X0 = 160, Y0 = 600, CY = 600; let TX = [];
window.render = (t) => {
  TX = []; sheet(g, th);
  const z = 1 + (P.zoom - 1) * eio(seg(t, P.zoom_at, P.zoom_at + 1.2)); const [fx, fy] = pt(X0, Y0, S, P.fx, 0); const kz = P.zoom > 1 ? (z - 1) / (P.zoom - 1) : 0;
  g.save(); g.translate(fx + (W / 2 - fx) * kz, fy + (CY - fy) * kz); g.scale(z, z); g.translate(-fx, -fy);
  profile(g, th, X0, Y0, S, { k: eo(seg(t, 0, P.draw)), a: P.ghost });
  const lit = {}; for (const l of P.lit || []) lit[l.id] = Math.max(lit[l.id] || 0, (l.v ?? 1) * eo(seg(t, l.at, l.at + 0.3)));
  const fl = {}; for (const f of P.flood || []) fl[f.id] = Math.max(fl[f.id] || 0, (f.to ?? 1) * eio(seg(t, f.at, f.at + (f.dur || 2))));
  cutaway(g, th, X0, Y0, S, { k: eo(seg(t, 0.2, 0.8)), lit, flood: fl, only: P.only });
  for (const h of P.holes || []) hole(g, X0, Y0, S, eio(seg(t, h.at, h.at + (h.dur || 0.5))), { id: h.id });
  if (P.through) through(g, X0, Y0, S, eio(seg(t, P.through.at, P.through.at + (P.through.dur || 0.8))), { id: P.through.id || null, x: P.through.x ?? 80, decks: P.through.decks || null });
  g.restore();
  // labels drawn unscaled (phone readability): positions follow the zoomed geometry
  const map = ([x, y]) => [(x - fx) * z + fx + (W / 2 - fx) * kz, (y - fy) * z + fy + (CY - fy) * kz];
  for (const l of P.labels || []) { const r = ROOMS.find((q) => q[0] === l.id); if (!r) continue; const a = eo(seg(t, l.at, l.at + 0.3)); if (a <= 0) continue;
    const [px, py] = map(pt(X0, Y0, S, (r[2] + r[3]) / 2, r[4])); g.globalAlpha = a; T(g, l.text || r[1], px + (l.dx || 0), py + 56 + (l.dy || 0), '700 34px IB', l.red ? C.red : th.text, 'center', TX); g.globalAlpha = 1; }
  for (const h of P.holes || []) { if (!h.text) continue; const q = hit(h.id), a = eo(seg(t, h.at + 0.3, h.at + 0.7)); if (a <= 0) continue;
    const [x, y] = map(pt(X0, Y0, S, q.x, 36)); g.globalAlpha = a; T(g, h.text, x + (h.dx || 0), y - 40 + (h.dy || 0), '700 40px IB', C.red, 'center', TX); g.globalAlpha = 1; }
  if (P.through && P.through.text) { const a = eo(seg(t, P.through.at + 0.5, P.through.at + 0.9)); if (a > 0) { const [x, y] = map(pt(X0, Y0, S, P.through.x ?? 80, 60)); g.globalAlpha = a; T(g, P.through.text, x + (P.through.dx ?? 0), y - 40 + (P.through.dy ?? 0), '700 40px IB', C.red, P.through.align || 'left', TX); if (P.through.sub) T(g, P.through.sub, x + (P.through.dx ?? 0), y + 4 + (P.through.dy ?? 0), '500 30px JM', th.sub, P.through.align || 'left', TX); g.globalAlpha = 1; } }
  { const gr = g.createLinearGradient(0, 0, 0, 230); gr.addColorStop(0, th.name === 'paper' ? 'rgba(244,241,234,0.95)' : 'rgba(11,26,44,0.95)'); gr.addColorStop(0.75, th.name === 'paper' ? 'rgba(244,241,234,0.85)' : 'rgba(11,26,44,0.85)'); gr.addColorStop(1, th.name === 'paper' ? 'rgba(244,241,234,0)' : 'rgba(11,26,44,0)'); g.fillStyle = gr; g.fillRect(0, 0, W, 230); }
  T(g, P.title, 120, 130, '700 56px IB', th.text, 'left', TX); T(g, P.kicker, 120, 178, '500 28px JM', th.sub, 'left', TX);
};
window.TEXTS = (t) => { window.render(t); return TX; };
window.EV = (P.holes || []).map((h) => ({ t: h.at, type: 'hit' }));
window.render(0); window.READY = true;
