// ANIMATION · SCHEMATIC: a depth cutaway on the navy drafting sheet (scene library "line-art depth cutaway", after sbr-depth). A marker
// sinks down the water column with a feet counter; objects are drawn to the same vertical scale (a tower, the harbour bottom).
// Params: dur, max (ft at the floor), sink_at, sink_dur, to (ft), unit2 (metres text), marks [{ft, label, at, kind:'line'|'tower', h}],
// big, big_at, title, kicker
import { C, params, theme, sheet, T, seg, eo, eio, lerp } from './acr1.js';
const W = 1920, H = 1080, g = document.getElementById('c').getContext('2d');
const P = params({ dur: 5, max: 4000, sink_at: 0.4, sink_dur: 3, to: 3770, unit2: '≈1,150 M', marks: [], big: '', big_at: 99, title: '', kicker: 'ANIMATION · SCHEMATIC · DEPTHS APPROXIMATE' });
window.DUR = P.dur; const th = theme('line');
await document.fonts.load('700 60px IB'); await document.fonts.load('26px JM');
const SURF = 250, FLOOR0 = 940, AX = 760, yOf = (ft) => SURF + (FLOOR0 - SURF) * ft / P.max, FLOOR = yOf(P.floor ?? P.max); let TX = [];
window.render = (t) => {
  TX = []; sheet(g, th);
  const gr = g.createLinearGradient(0, SURF, 0, FLOOR); gr.addColorStop(0, 'rgba(18,48,74,0.9)'); gr.addColorStop(1, 'rgba(5,13,24,0.95)'); g.fillStyle = gr; g.fillRect(0, SURF, W, FLOOR - SURF);
  g.strokeStyle = C.cyan; g.lineWidth = 2; g.beginPath(); g.moveTo(0, SURF); g.lineTo(W, SURF); g.stroke();
  g.fillStyle = '#050D18'; g.fillRect(0, FLOOR, W, H - FLOOR); g.strokeStyle = C.steel; g.lineWidth = 1; for (let x = -100; x < W; x += 18) { g.beginPath(); g.moveTo(x, FLOOR); g.lineTo(x + 50, H); g.stroke(); }
  g.strokeStyle = C.steel; g.lineWidth = 1.5; g.beginPath(); g.moveTo(AX, SURF); g.lineTo(AX, FLOOR); g.stroke();
  for (let f = 0; f <= P.max; f += 1000) { const y = yOf(f); g.beginPath(); g.moveTo(AX - 12, y); g.lineTo(AX, y); g.stroke(); T(g, f.toLocaleString('en-US') + ' FT', AX - 24, y + 10, '500 28px JM', C.steel, 'right', TX); }
  for (const m of P.marks || []) { const a = eo(seg(t, m.at, m.at + 0.4)); if (a <= 0) continue; g.save(); g.globalAlpha = a;
    if (m.kind === 'tower') { const top = yOf(0) , h = (FLOOR - SURF) * m.h / P.max, x = m.x || 1450; g.strokeStyle = C.cyan; g.lineWidth = 2.5; g.shadowColor = C.cyan; g.shadowBlur = 10;
      for (let i = 0; i < (m.n || 1); i++) { const y0 = top + i * h; g.beginPath(); g.moveTo(x - 40, y0 + h); g.lineTo(x - 30, y0 + h * 0.25); g.lineTo(x - 12, y0 + h * 0.12); g.lineTo(x, y0); g.lineTo(x + 12, y0 + h * 0.12); g.lineTo(x + 30, y0 + h * 0.25); g.lineTo(x + 40, y0 + h); g.stroke(); }
      g.shadowBlur = 0; T(g, m.label, x + 70, top + 60, '700 34px IB', C.ice, 'left', TX); }
    else { const y = yOf(m.ft); g.strokeStyle = m.red ? C.red : C.steel; g.setLineDash([10, 8]); g.lineWidth = 2; g.beginPath(); g.moveTo(AX, y); g.lineTo(AX + 560, y); g.stroke(); g.setLineDash([]);
      T(g, m.label, AX + 40, y - 14, '700 34px IB', m.red ? C.red : C.ice, 'left', TX); }
    g.restore(); }
  const k = eio(seg(t, P.sink_at, P.sink_at + P.sink_dur)), d = lerp(0, P.to, k), y = yOf(d);
  if (t >= P.sink_at) { g.save(); g.fillStyle = C.red; g.shadowColor = C.red; g.shadowBlur = 16; g.beginPath(); g.moveTo(AX + 260, y); g.lineTo(AX + 236, y - 20); g.lineTo(AX + 284, y - 20); g.closePath(); g.fill(); g.restore();
    g.strokeStyle = C.red; g.lineWidth = 3; g.beginPath(); g.moveTo(AX + 260, SURF); g.lineTo(AX + 260, y - 20); g.stroke();
    T(g, Math.round(d / 10) * 10 >= P.to ? P.to.toLocaleString('en-US') + ' FT' : (Math.round(d / 10) * 10).toLocaleString('en-US') + ' FT', AX + 310, Math.max(SURF + 80, y) - 4, '700 64px IB', C.red, 'left', TX);
    if (k >= 1 && P.unit2) T(g, P.unit2, AX + 314, y + 44, '500 32px JM', C.ice, 'left', TX); }
  if (P.big) { const a = eo(seg(t, P.big_at, P.big_at + 0.4)); if (a > 0) { g.globalAlpha = a; T(g, P.big, 120, 560, '700 90px IB', C.ice, 'left', TX); g.globalAlpha = 1; } }
  if (P.title) T(g, P.title, 120, 130, '700 56px IB', C.ice, 'left', TX); T(g, P.kicker, 120, P.title ? 178 : 130, '500 28px JM', C.steel, 'left', TX);
};
window.TEXTS = (t) => { window.render(t); return TX; };
window.render(0); window.READY = true;
