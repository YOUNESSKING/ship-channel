// ANIMATION · SCHEMATIC: USS Maine cut open below the waterline (Line-Art Cutaway). The profile draws on, the compartments light,
// then one of three stories plays: a MINE under the keel at a frame (1898 / 1911 boards), a FIRE in coal bunker A-16 spreading heat
// into the reserve 6-inch magazine (Rickover 1976), or nothing (labels only). Positions APPROXIMATE (acr1.js).
// Params: dur, theme, title, kicker, lit [{id, at, v}], labels [{id, at, text, red, dx, dy}], mines [{x, at, text, sub, dy}],
// fire {at, dur, spread_at, text}, zoom, zoom_at, fx (ft, focus), ghost (0..1: profile above the waterline)
import { C, L, params, theme, sheet, T, profile, cutaway, ROOMS, pt, seg, eo, eio, clamp } from './acr1.js';
const W = 1920, H = 1080, g = document.getElementById('c').getContext('2d');
const P = params({ dur: 5, theme: 'line', title: 'USS MAINE · INSIDE THE BOW', kicker: 'ANIMATION · SCHEMATIC · POSITIONS APPROXIMATE', lit: [], labels: [], mines: [], fire: null, zoom: 1, zoom_at: 0, fx: 220, ghost: 1, draw: 1.0 });
window.DUR = P.dur; const th = theme(P.theme);
await document.fonts.load('700 60px IB'); await document.fonts.load('26px JM');
const S = 1600 / L, X0 = 160, Y0 = 520; let TX = [];
function claim(x, y, r, k) { g.save(); g.strokeStyle = C.red; g.lineWidth = 4; g.setLineDash([10, 8]); g.beginPath(); g.arc(x, y, r * k, 0, 7); g.stroke(); g.setLineDash([]);
  g.beginPath(); g.moveTo(x - r * 0.45, y); g.lineTo(x + r * 0.45, y); g.moveTo(x, y - r * 0.45); g.lineTo(x, y + r * 0.45); g.stroke(); g.restore(); }
function burst(x, y, r, k) { g.save(); g.strokeStyle = C.red; g.fillStyle = C.red; g.lineWidth = 4; g.shadowColor = C.red; g.shadowBlur = 18;
  for (let i = 0; i < 12; i++) { const a = i / 12 * Math.PI * 2, r0 = r * 0.35, r1 = r * (i % 2 ? 0.75 : 1.1) * k; g.beginPath(); g.moveTo(x + Math.cos(a) * r0, y + Math.sin(a) * r0); g.lineTo(x + Math.cos(a) * r1, y + Math.sin(a) * r1); g.stroke(); }
  g.beginPath(); g.arc(x, y, r * 0.28 * k, 0, 7); g.fill(); g.restore(); }
window.render = (t) => {
  TX = []; sheet(g, th);
  const z = 1 + (P.zoom - 1) * eio(seg(t, P.zoom_at, P.zoom_at + 1.2)); const [fx, fy] = pt(X0, Y0, S, P.fx, -6);
  const kz = P.zoom > 1 ? (z - 1) / (P.zoom - 1) : 0;
  g.save(); g.translate(fx + (W / 2 - fx) * kz, fy + (470 - fy) * kz); g.scale(z, z); g.translate(-fx, -fy);
  const rec = z === 1 ? TX : null;
  profile(g, th, X0, Y0, S, { k: eo(seg(t, 0, P.draw)), a: P.ghost });
  const lit = {}; for (const l of P.lit || []) lit[l.id] = Math.max(lit[l.id] || 0, (l.v ?? 1) * eo(seg(t, l.at, l.at + 0.3)));
  if (P.fire) { const f = P.fire, k = eio(seg(t, f.at, f.at + (f.dur || 1.5))); lit.a16 = Math.max(lit.a16 || 0, k * (0.35 + 0.25 * Math.sin(t * 9) ** 2));
    if (f.spread_at !== undefined) lit.mag6 = Math.max(lit.mag6 || 0, eo(seg(t, f.spread_at, f.spread_at + 0.5))); }
  const labs = {}; for (const l of P.labels || []) { const r = ROOMS.find((q) => q[0] === l.id); const a = eo(seg(t, l.at, l.at + 0.3)); if (!r || a <= 0) continue;
    const [px, py] = pt(X0, Y0, S, (r[2] + r[3]) / 2, r[4]); labs[l.id] = { a, text: l.text, red: l.red, x: px + (l.dx || 0), y: py + 50 + (l.dy || 0) }; if (l.lx !== undefined) { labs[l.id].x = l.lx; labs[l.id].y = l.ly; }; }
  cutaway(g, th, X0, Y0, S, { k: eo(seg(t, 0.3, 0.9)), lit, labels: labs, TX: rec, fontPx: P.fontPx || 34 });
  if (P.wall) { const w = P.wall, a = eo(seg(t, w.at, w.at + 0.4)); if (a > 0) { const [x1, y1] = pt(X0, Y0, S, w.x, 8), [, y2] = pt(X0, Y0, S, w.x, -20);
    g.save(); g.globalAlpha = a; g.strokeStyle = C.red; g.lineWidth = 7; g.shadowColor = C.red; g.shadowBlur = 16; g.beginPath(); g.moveTo(x1, y1); g.lineTo(x1, y2); g.stroke(); g.restore();
    if (w.text) { g.globalAlpha = a; T(g, w.text, x1 - 30, (y1 + y2) / 2 + 12, '700 34px IB', C.red, 'right', rec); g.globalAlpha = 1; } } }
  if (P.fire && P.fire.text) { const a = eo(seg(t, P.fire.at + 0.3, P.fire.at + 0.7)); if (a > 0) { const [x, y] = pt(X0, Y0, S, 192, 2); g.globalAlpha = a; T(g, P.fire.text, x, y, '700 34px IB', C.red, 'center', rec); g.globalAlpha = 1; } }
  for (const m of P.mines || []) { const k = eo(seg(t, m.at, m.at + 0.35)); if (k <= 0) continue; const [x, y] = pt(X0, Y0, S, m.x, -21.5); const lx = x + (m.dx || 0);
    claim(x, y + 26, 40, k); g.save(); g.setLineDash([6, 6]); g.strokeStyle = C.red; g.lineWidth = 2; g.beginPath(); g.moveTo(x, y - 160); g.lineTo(x, y + 4); g.stroke(); g.restore();
    g.globalAlpha = k; T(g, m.text, lx, y + 120 + (m.dy || 0), '700 36px IB', C.red, 'center', rec); if (m.sub) T(g, m.sub, lx, y + 160 + (m.dy || 0), '500 28px JM', th.sub, 'center', rec); g.globalAlpha = 1; }
  g.restore();
  { const gr = g.createLinearGradient(0, 0, 0, 230); gr.addColorStop(0, 'rgba(11,26,44,0.95)'); gr.addColorStop(0.75, 'rgba(11,26,44,0.85)'); gr.addColorStop(1, 'rgba(11,26,44,0)'); g.fillStyle = gr; g.fillRect(0, 0, W, 230); }
  T(g, P.title, 120, 130, '700 56px IB', th.text, 'left', TX); T(g, P.kicker, 120, 178, '500 28px JM', th.sub, 'left', TX);
};
window.TEXTS = (t) => { window.render(t); return TX; };
window.EV = (P.mines || []).map((m) => ({ t: m.at, type: 'hit' }));
window.render(0); window.READY = true;
