// ANIMATION · SCHEMATIC: the Maine as a dark silhouette over a pale dawn band (scene library: horizon silhouettes, sbr-horizon look),
// sliding slowly while era cards change on their words. Params: dur, eras [{year, text, at, red}], drift (px over the shot), title, kicker,
// mode 'eras' | 'gap' (a red bracket between two years: gap {from, to, at, text})
import { C, L, params, T, SILHOUETTE, seg, eo, eio, lerp } from './acr1.js';
const W = 1920, H = 1080, g = document.getElementById('c').getContext('2d');
const P = params({ dur: 5, drift: 90, eras: [{ year: '1943', text: 'WORLD WAR II', at: 0.2 }, { year: '1984', text: 'BACK FROM RESERVE', at: 2.2 }], title: '', kicker: 'SCHEMATIC · USS COLE (DDG-67)', gap: null });
window.DUR = P.dur;
await document.fonts.load('700 60px IB'); await document.fonts.load('26px JM');
const HZ = 690; let TX = [];
function sky() {
  const gr = g.createLinearGradient(0, 0, 0, H); gr.addColorStop(0, '#050D18'); gr.addColorStop(0.45, '#12304A'); gr.addColorStop(0.6, '#5e7f93'); gr.addColorStop(0.637, '#cfe0e8'); gr.addColorStop(0.64, '#0B1A2C'); gr.addColorStop(1, '#050D18');
  g.fillStyle = gr; g.fillRect(0, 0, W, H);
  g.fillStyle = 'rgba(217,87,43,0.55)'; g.fillRect(0, HZ - 2, W, 2);
  // faint water lines
  g.strokeStyle = 'rgba(159,220,240,0.07)'; for (let y = HZ + 20; y < H; y += 26) { g.beginPath(); g.moveTo(0, y); g.lineTo(W, y); g.stroke(); }
}
function ship(x0, y0, s) {
  const P_ = ([x, y]) => [x0 + (L - x) * s, y0 - y * s];
  g.save(); g.fillStyle = '#071322'; g.strokeStyle = 'rgba(159,220,240,0.55)'; g.lineWidth = 2;
  g.beginPath(); SILHOUETTE.hull.map(P_).forEach(([x, y], i) => (i ? g.lineTo(x, y) : g.moveTo(x, y))); g.closePath(); g.fill(); g.stroke();
  for (const [a, b, c, d] of SILHOUETTE.boxes) { const [x1, y1] = P_([b, d]); g.fillRect(x1, y1, (b - a) * s, (d - c) * s); g.strokeRect(x1, y1, (b - a) * s, (d - c) * s); }
  for (const [x, yb, yt] of SILHOUETTE.mast) { const [mx, my] = P_([x, yt]); g.fillRect(mx - 2, my, 4, (yt - yb) * s); }
  g.restore();
}
window.render = (t) => {
  TX = []; sky();
  const s = 2.9, x0 = 260 - P.drift * eio(seg(t, 0, P.dur)); ship(x0, HZ, s);
  let cur = null; for (const e of P.eras || []) if (t >= e.at) cur = e;
  for (const e of P.eras || []) { const a = eo(seg(t, e.at, e.at + 0.35)) * (cur === e ? 1 : 0); if (a <= 0) continue;
    g.globalAlpha = a; const dy = (1 - a) * 20; T(g, e.year, 120, 300 + dy, '700 150px IB', e.red ? C.red : C.ice, 'left', TX); T(g, e.text, 128, 370 + dy, '700 50px IB', e.red ? C.red : C.steel, 'left', TX); g.globalAlpha = 1; }
  if (P.gap) { const a = eo(seg(t, P.gap.at, P.gap.at + 0.5)); if (a > 0) { g.save(); g.globalAlpha = a; g.strokeStyle = C.red; g.lineWidth = 4; const xa = 1100, xb = lerp(1100, 1780, a), y = 250;
      g.beginPath(); g.moveTo(xa, y - 20); g.lineTo(xa, y + 20); g.moveTo(xa, y); g.lineTo(xb, y); g.moveTo(xb, y - 20); g.lineTo(xb, y + 20); g.stroke(); g.restore();
      g.globalAlpha = a; T(g, P.gap.from, 1100, 210, '700 46px IB', C.ice, 'left', TX); T(g, P.gap.to, 1780, 210, '700 46px IB', C.ice, 'right', TX); T(g, P.gap.text, 1440, 330, '700 64px IB', C.red, 'center', TX); g.globalAlpha = 1; } }
  if (P.title) T(g, P.title, 120, 130, '700 56px IB', C.ice, 'left', TX);
  T(g, P.kicker, 120, P.title ? 178 : 130, '500 28px JM', C.steel, 'left', TX);
};
window.TEXTS = (t) => { window.render(t); return TX; };
window.render(0); window.READY = true;
