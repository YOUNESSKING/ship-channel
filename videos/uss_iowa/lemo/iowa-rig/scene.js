// ANIMATION · SCHEMATIC: the Dahlgren drop rig. A heavy weight falls on a stack of powder bags pressed against a steel plate (stand-in
// for the base of the shell); a counter counts the drops; on the last one the bags glow red. Params: dur, theme, from, to (drop numbers),
// drops_at [t...], ignite (bool), title, kicker, label
import { C, params, theme, sheet, T, seg, eo } from './bb61.js';
const W = 1920, H = 1080, g = document.getElementById('c').getContext('2d');
const P = params({ dur: 5, theme: 'line', from: 16, drops_at: [0.5, 1.6, 2.8], ignite: true, title: 'THE DROP TEST', kicker: 'ANIMATION · SCHEMATIC · DAHLGREN, VIRGINIA, MAY 1990', label: 'DROP' });
window.DUR = P.dur; const th = theme(P.theme);
await document.fonts.load('700 60px IB'); await document.fonts.load('26px JM');
const CX = 1000, BASE = 860, TOP = 300; let TX = [];
window.render = (t) => {
  TX = []; sheet(g, th); g.save(); g.strokeStyle = th.line; g.lineWidth = 3; g.lineJoin = 'round'; if (th.glow) { g.shadowColor = th.line; g.shadowBlur = 12; }
  // frame: two guide rails, base plate, steel plate
  g.beginPath(); g.moveTo(CX - 170, BASE); g.lineTo(CX - 170, TOP - 60); g.moveTo(CX + 170, BASE); g.lineTo(CX + 170, TOP - 60); g.moveTo(CX - 260, BASE); g.lineTo(CX + 260, BASE); g.stroke();
  g.strokeRect(CX - 150, BASE - 50, 300, 50);
  // which drop is it
  let k = -1; for (let i = 0; i < P.drops_at.length; i++) if (t >= P.drops_at[i] - 0.6) k = i;
  const last = k === P.drops_at.length - 1 && P.ignite; const td = k >= 0 ? P.drops_at[k] : 99;
  // weight: lifts up, falls on td (accelerating), bounces a little
  let wy; if (k < 0) wy = P.drops_at.length === 1 ? (BASE - 230) + (TOP - BASE + 230) * eo(seg(t, 0.2, Math.max(0.6, P.drops_at[0] - 0.8))) : TOP; else { const up = seg(t, td - 0.6, td - 0.3), fall = seg(t, td - 0.3, td); wy = t < td ? (fall > 0 ? TOP + (BASE - 230 - TOP) * fall * fall : (k > 0 ? (BASE - 230) + (TOP - BASE + 230) * eo(up) : TOP)) : BASE - 230 - 12 * Math.exp(-(t - td) * 8) * Math.abs(Math.sin((t - td) * 30)); }
  const wr = last ? eo(seg(t, td, td + 0.6)) : 0; if (wr > 0) wy = BASE - 230 - 330 * wr;
  g.save(); g.translate(CX, wy - 60); g.rotate(0.35 * wr); g.translate(-CX, -(wy - 60));
  g.strokeRect(CX - 140, wy - 120, 280, 120); g.beginPath(); for (let i = 1; i < 4; i++) { g.moveTo(CX - 140, wy - 120 + i * 30); g.lineTo(CX + 140, wy - 120 + i * 30); } g.stroke(); g.restore();
  if (wr > 0) { g.save(); g.strokeStyle = C.red; g.lineWidth = 4; g.beginPath(); g.moveTo(CX - 170, BASE - 300); g.lineTo(CX - 170 - 90 * wr, TOP - 60); g.moveTo(CX + 170, BASE - 300); g.lineTo(CX + 170 + 110 * wr, TOP - 40); g.stroke(); g.restore(); }
  // bag stack (3 bags, upright) between weight and plate
  const squash = t >= td ? 0.06 * Math.exp(-(t - td) * 5) : 0; const bh = (180 - 0) * (1 - squash);
  const ig = last ? eo(seg(t, td, td + 0.25)) : 0;
  for (let i = 0; i < 2; i++) { const y = BASE - 50 - (i + 1) * bh / 2; g.save(); g.fillStyle = ig > 0 ? `rgba(217,87,43,${0.25 + 0.5 * ig})` : th.fillDim; g.strokeStyle = ig > 0 ? C.red : th.line; g.fillRect(CX - 110, y, 220, bh / 2 - 6); g.strokeRect(CX - 110, y, 220, bh / 2 - 6); g.restore(); }
  g.restore();
  if (ig > 0) { const gr = g.createRadialGradient(CX, BASE - 140, 0, CX, BASE - 140, 520 * ig); gr.addColorStop(0, 'rgba(244,241,234,0.85)'); gr.addColorStop(0.3, 'rgba(217,87,43,0.6)'); gr.addColorStop(1, 'rgba(217,87,43,0)'); g.fillStyle = gr; g.fillRect(0, 0, W, H); }
  T(g, 'WEIGHT', CX + 200, Math.min(wy - 50, BASE - 300), '500 30px JM', th.sub, 'left', TX); T(g, 'POWDER BAGS', CX + 200, BASE - 120, '500 30px JM', last && ig > 0 ? C.red : th.sub, 'left', TX); T(g, 'STEEL PLATE', CX + 200, BASE - 14, '500 30px JM', th.sub, 'left', TX);
  if (last && t >= td + 0.12) T(g, 'RIG WRECKED', 300, 760, '700 52px IB', C.red, 'center', TX);
  if (k < 0 && P.drops_at.length === 1) { T(g, P.label, 300, 470, '500 40px JM', th.sub, 'center', TX); T(g, String(P.from), 300, 640, '700 180px IB', th.text, 'center', TX); }
  if (k >= 0) { T(g, P.label, 300, 470, '500 40px JM', th.sub, 'center', TX); T(g, String(P.from + k), 300, 640, '700 180px IB', last ? C.red : th.text, 'center', TX); }
  T(g, P.title, 120, 130, '700 56px IB', th.text, 'left', TX); T(g, P.kicker, 120, 178, '500 28px JM', th.sub, 'left', TX);
};
window.TEXTS = (t) => { window.render(t); return TX; };
window.render(0); window.READY = true;
