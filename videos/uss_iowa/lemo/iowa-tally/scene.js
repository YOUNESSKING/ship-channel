// ANIMATION: the drop test as a tally. Boxes 1..N appear in turn (each a drop); every box but the last is ticked "no fire"; the last
// turns red. Params: dur, theme, n (18), start, step (s per drop; the run speeds up), last_at, title, kicker, last_text, sub
import { C, params, theme, sheet, T, seg, eo } from './bb61.js';
const W = 1920, H = 1080, g = document.getElementById('c').getContext('2d');
const P = params({ dur: 5, theme: 'paper', n: 18, start: 0.3, step: 0.16, last_at: 3.2, title: 'THE DROP TEST, DAHLGREN, VIRGINIA', kicker: 'ANIMATION · NAVY TESTS FOR SANDIA, MAY 1990', last_text: 'DROP 18: THE BAGS IGNITE', sub: '24 MAY 1990' });
window.DUR = P.dur; const th = theme(P.theme);
await document.fonts.load('700 60px IB'); await document.fonts.load('26px JM');
const COLS = 9, BW = 150, BH = 150, GX = 24, X0 = (W - (COLS * BW + (COLS - 1) * GX)) / 2, Y0 = 330; let TX = [];
window.render = (t) => {
  TX = []; sheet(g, th);
  for (let i = 0; i < P.n; i++) { const last = i === P.n - 1, at = last ? P.last_at : P.start + i * P.step * (1 - i / (P.n * 2.2)); const a = eo(seg(t, at, at + 0.2)); if (a <= 0) continue;
    const x = X0 + (i % COLS) * (BW + GX), y = Y0 + Math.floor(i / COLS) * (BH + GX); g.save(); g.globalAlpha = a;
    g.strokeStyle = last ? C.red : th.line; g.lineWidth = last ? 5 : 2.5; if (th.glow) { g.shadowColor = g.strokeStyle; g.shadowBlur = last ? 22 : 8; }
    if (last) { g.fillStyle = 'rgba(217,87,43,0.22)'; g.fillRect(x, y, BW, BH); } g.strokeRect(x, y, BW, BH); g.shadowBlur = 0;
    T(g, String(i + 1), x + BW / 2, y + 92, '700 64px IB', last ? C.red : th.text, 'center', TX);
    if (!last) { g.strokeStyle = th.soft; g.lineWidth = 3; g.beginPath(); g.moveTo(x + BW - 44, y + BH - 22); g.lineTo(x + BW - 18, y + BH - 48); g.stroke(); }
    g.restore(); }
  const la = eo(seg(t, P.last_at + 0.25, P.last_at + 0.6)); if (la > 0) { g.globalAlpha = la; T(g, P.last_text, W / 2, 800, '700 76px IB', C.red, 'center', TX); T(g, P.sub, W / 2, 856, '500 34px JM', th.sub, 'center', TX); g.globalAlpha = 1; }
  T(g, 'NO FIRE', X0, Y0 - 24, '500 30px JM', th.sub, 'left', TX);
  T(g, P.title, 120, 130, '700 56px IB', th.text, 'left', TX); T(g, P.kicker, 120, 178, '500 28px JM', th.sub, 'left', TX);
};
window.TEXTS = (t) => { window.render(t); return TX; };
window.render(0); window.READY = true;
