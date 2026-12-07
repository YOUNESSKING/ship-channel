// Timeline rail: years tick in on their words; a red bracket spans the wait and a big number lands. Over the navy sheet with
// the faint plan of the ship in the background. Params: dur, y0, y1 (rail range), items [{year, label, at}], span {from, to, at, text}.
import { sheet, params, seg, eo, L } from './acr1.js';
const W = 1920, H = 1080, g = document.getElementById('c').getContext('2d');
const P = params({ dur: 5, y0: 2010, y1: 2032, items: [{ year: 2012, label: 'INACTIVATED', at: 0.3 }, { year: 2017, label: 'DECOMMISSIONED', at: 1.2 }, { year: 2026, label: 'TOWED TO MOBILE', at: 2.1 }, { year: 2030, label: 'GONE (PLANNED)', at: 3.0 }],
  span: { from: 2012, to: 2030, at: 3.6, text: '≈18 YEARS' }, title: '', bg: 'bg.jpg', ph: '', circle: null });
window.DUR = P.dur;
const bgi = await new Promise((r) => { const i = new Image(); i.onload = () => r(i); i.onerror = () => r(null); i.src = P.bg; });
await document.fonts.load('700 60px IB'); await document.fonts.load('26px JM');
const XA = 200, XB = 1720, Y = 700, X = (y) => XA + (XB - XA) * (y - P.y0) / (P.y1 - P.y0);
let TX = []; const push = (id, text, x0, y0, x1, y1) => TX.push({ id, text, x0, y0, x1, y1 });
// telestrator over a real photo (critics 2026-12-04): red pen marks over the ship, dates written along a pen line
function pen(pts, k, w = 7) { if (k <= 0) return; g.save(); g.strokeStyle = '#D9572B'; g.lineWidth = w; g.lineCap = 'round'; g.lineJoin = 'round'; g.shadowColor = 'rgba(0,0,0,0.6)'; g.shadowBlur = 6;
  let tot = 0; const Ls = []; for (let i = 0; i < pts.length - 1; i++) { const d = Math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]); Ls.push(d); tot += d; }
  let left = tot * k; g.beginPath(); g.moveTo(...pts[0]); for (let i = 0; i < Ls.length && left > 0; i++) { const f = Math.min(1, left / Ls[i]); g.lineTo(pts[i][0] + (pts[i + 1][0] - pts[i][0]) * f, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * f); left -= Ls[i]; } g.stroke(); g.restore(); }
function label(s, x, y, font, col, align = 'center') { g.save(); g.font = font; g.fillStyle = col; g.textAlign = align; g.shadowColor = 'rgba(0,0,0,0.85)'; g.shadowBlur = 14; g.fillText(s, x, y); g.restore(); }
window.render = (t) => {
  TX = [];
  if (bgi) { const z = 1.04 + 0.07 * seg(t, 0, P.dur), s = Math.max(W / bgi.width, H / bgi.height) * z; g.filter = 'saturate(0.55) brightness(0.8)'; g.drawImage(bgi, (W - bgi.width * s) / 2, (H - bgi.height * s) / 2, bgi.width * s, bgi.height * s); g.filter = 'none'; }
  else { g.fillStyle = '#0B1A2C'; g.fillRect(0, 0, W, H); }
  const gr = g.createLinearGradient(0, 520, 0, H); gr.addColorStop(0, 'rgba(11,26,44,0)'); gr.addColorStop(1, 'rgba(11,26,44,0.85)'); g.fillStyle = gr; g.fillRect(0, 520, W, H - 520);
  g.fillStyle = 'rgba(11,26,44,0.55)'; g.fillRect(0, 0, W, 210);
  if (P.circle) { const c = P.circle, k = eo(seg(t, c.at || 0.2, (c.at || 0.2) + 0.7)); const pts = []; for (let a = 0; a <= 1.08; a += 0.02) { const th = -Math.PI / 2 + a * Math.PI * 2; pts.push([c.cx + Math.cos(th) * c.rx * (1 + 0.03 * a), c.cy + Math.sin(th) * c.ry * (1 + 0.03 * a)]); } pen(pts, k); }
  if (P.title) { g.font = '700 56px IB'; g.fillStyle = '#CFE8F2'; g.fillText(P.title, 120, 130); push('t', P.title, 120, 80, 1400, 140); }
  if (P.ph) { g.font = '28px JM'; g.fillStyle = '#9FDCF0'; g.fillText(P.ph, 120, 180); push('ph', P.ph, 120, 152, 1500, 186); }
  if (P.items.length) pen([[XA, Y], [XB, Y + 6]], eo(seg(t, 0, 0.6)), 6);
  P.items.forEach((it, i) => { const a = seg(t, it.at, it.at + 0.25); if (a <= 0) return; const x = X(it.year);
    g.globalAlpha = a; pen([[x - 16, Y - 16], [x + 16, Y + 16]], 1, 6); pen([[x + 16, Y - 16], [x - 16, Y + 16]], 1, 6);
    label(it.text || String(it.year), x, Y - 46, '700 84px IB', '#FFFFFF'); label(it.label, x, Y + 70, '700 38px IB', it.red ? '#D9572B' : '#CFE8F2');
    { g.font = '700 84px IB'; const w1 = g.measureText(it.text || String(it.year)).width; g.font = '700 38px IB'; const w2 = g.measureText(it.label).width; const w = Math.max(w1, w2) / 2; push('i' + i, (it.text || it.year) + ' ' + it.label, x - w, Y - 120, x + w, Y + 80); } g.globalAlpha = 1; });
  if (P.span) { const k = eo(seg(t, P.span.at, P.span.at + 0.6)); if (k > 0) { const a = X(P.span.from), b = X(P.span.from) + (X(P.span.to) - X(P.span.from)) * k, yb = Y + 110;
    pen([[a, yb - 20], [a + 10, yb], [b - 10, yb + 4], [b, yb - 18]], 1, 6);
    if (k >= 1) { label(P.span.text, (a + b) / 2, yb + 100, '700 104px IB', '#D9572B'); push('s', P.span.text, (a + b) / 2 - 260, yb + 10, (a + b) / 2 + 260, yb + 105); } } }
};
window.TEXTS = (t) => { window.render(t); return TX; };
window.EV = P.items.map((it) => ({ t: it.at, type: 'tick' })).concat(P.span ? [{ t: P.span.at + 0.6, type: 'hit' }] : []);
window.render(0); window.READY = true;
