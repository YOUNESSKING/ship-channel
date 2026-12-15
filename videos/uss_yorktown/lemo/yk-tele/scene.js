// Telestrator timeline over a real photo (from cole-tele): a red pen line runs across the picture, dates land on their words as pen
// DOTS (never crosses: an X on a timeline of the dead or the living reads as crossed out) with a big year above and a short label below; a red bracket can span two dates; a pen circle can mark the photo.
// With many dates (1945 -> 2026), `even: true` spaces them evenly instead of by year, and `alt: true` staggers the labels in two rows.
// Params: dur, bg, title, ph (photo credit line), y0, y1 (year range when not even), even, alt, yfs (year font px), lfs (label font px),
// items [{year, text, label (string or array of lines), quote [serif lines], sub, at, red}], span {from, to, at, text} (years; with even: item indices),
// circle {cx, cy, rx, ry, at}, dim (photo brightness, default 0.8), band (dark plate behind the timeline text, default true),
// line ('ice' | 'red': the timeline line colour; red is reserved for the one point), note {text, at, red, size} (a line under the timeline)
import { params, seg, eo } from './cv5.js';
const W = 1920, H = 1080, g = document.getElementById('c').getContext('2d');
const P = params({ dur: 6, bg: 'bg.jpg', title: '', ph: '', y0: 1940, y1: 2030, even: true, alt: true, yfs: 64, lfs: 32,
  items: [{ year: 1945, label: 'SUNK', at: 0.2 }, { year: 1968, label: 'McVAY DIES', at: 0.8 }, { year: 1975, label: 'JAWS', at: 1.4 }, { year: 1996, label: 'A SCHOOL PROJECT', at: 2.0 },
    { year: 2000, label: 'CONGRESS', at: 2.6 }, { year: 2001, label: 'NAVY LETTER', at: 3.2, red: true }, { year: 2017, label: 'WRECK FOUND', at: 3.8 }, { year: 2026, label: 'ONE SURVIVOR', at: 4.4 }],
  span: null, circle: null, dim: 0.8, band: true, line: 'ice', note: null });
window.DUR = P.dur;
const bgi = await new Promise((r) => { const i = new Image(); i.onload = () => r(i); i.onerror = () => r(null); i.src = P.bg; });
await document.fonts.load('700 60px IB'); await document.fonts.load('26px JM'); await document.fonts.load('italic 40px SI');
const XA = 200, XB = 1720, Y = 640, n = P.items.length;
const X = (i) => (P.even ? (n > 1 ? XA + 60 + (XB - XA - 120) * i / (n - 1) : (XA + XB) / 2) : XA + (XB - XA) * (P.items[i].year - P.y0) / (P.y1 - P.y0));
const XS = (v) => (P.even ? X(v) : XA + (XB - XA) * (v - P.y0) / (P.y1 - P.y0));
let TX = []; const push = (id, text, x0, y0, x1, y1) => TX.push({ id, text, x0, y0, x1, y1 });
function pen(pts, k, w = 7, col = '#D9572B') { if (k <= 0) return; g.save(); g.strokeStyle = col; g.lineWidth = w; g.lineCap = 'round'; g.lineJoin = 'round'; g.shadowColor = 'rgba(0,0,0,0.6)'; g.shadowBlur = 6;
  let tot = 0; const Ls = []; for (let i = 0; i < pts.length - 1; i++) { const d = Math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]); Ls.push(d); tot += d; }
  let left = tot * k; g.beginPath(); g.moveTo(...pts[0]); for (let i = 0; i < Ls.length && left > 0; i++) { const f = Math.min(1, left / Ls[i]); g.lineTo(pts[i][0] + (pts[i + 1][0] - pts[i][0]) * f, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * f); left -= Ls[i]; } g.stroke(); g.restore(); }
function label(id, s, x, y, px, col, w = 700, fam = null) { g.save(); g.font = fam || `${w} ${px}px ${w === 700 ? 'IB' : 'JM'}`; g.fillStyle = col; g.textAlign = 'center'; g.shadowColor = 'rgba(0,0,0,0.9)'; g.shadowBlur = 14; g.fillText(s, x, y); const tw = g.measureText(s).width; g.restore(); push(id, s, x - tw / 2, y - px * 0.85, x + tw / 2, y + px * 0.15); }
window.render = (t) => {
  TX = [];
  if (bgi) { const z = 1.04 + 0.07 * seg(t, 0, P.dur), s = Math.max(W / bgi.width, H / bgi.height) * z; g.filter = `grayscale(1) brightness(${P.dim})`; g.drawImage(bgi, (W - bgi.width * s) / 2, (H - bgi.height * s) / 2, bgi.width * s, bgi.height * s); g.filter = 'none'; }
  else { g.fillStyle = '#0B1A2C'; g.fillRect(0, 0, W, H); }
  const gr = g.createLinearGradient(0, 440, 0, H); gr.addColorStop(0, 'rgba(11,26,44,0)'); gr.addColorStop(0.3, 'rgba(11,26,44,0.7)'); gr.addColorStop(1, 'rgba(11,26,44,0.9)'); g.fillStyle = gr; g.fillRect(0, 440, W, H - 440);
  g.fillStyle = 'rgba(11,26,44,0.55)'; g.fillRect(0, 0, W, 210);
  if (P.band && n) { g.fillStyle = 'rgba(8,16,28,0.72)'; g.fillRect(0, Y - 150, W, 470); }
  if (P.circle) { const c = P.circle, k = eo(seg(t, c.at || 0.2, (c.at || 0.2) + 0.7)); const pts = []; for (let a = 0; a <= 1.08; a += 0.02) { const th = -Math.PI / 2 + a * Math.PI * 2; pts.push([c.cx + Math.cos(th) * c.rx * (1 + 0.03 * a), c.cy + Math.sin(th) * c.ry * (1 + 0.03 * a)]); } pen(pts, k); }
  if (P.title) { g.font = '700 56px IB'; g.fillStyle = '#CFE8F2'; g.fillText(P.title, 120, 130); push('t', P.title, 120, 82, 120 + g.measureText(P.title).width, 138); }
  if (P.ph) { g.font = '28px JM'; g.fillStyle = '#9FDCF0'; g.fillText(P.ph, 120, 180); push('ph', P.ph, 120, 156, 120 + g.measureText(P.ph).width, 186); }
  if (n) pen([[XA, Y], [XB, Y + 6]], eo(seg(t, 0, 0.6)), 6, P.line === 'red' ? '#D9572B' : 'rgba(207,232,242,0.85)');
  P.items.forEach((it, i) => { const a = seg(t, it.at, it.at + 0.25); if (a <= 0) return; const x = X(i), yy = Y + 3 * (x - XA) / (XB - XA), row = P.alt && i % 2 ? 1 : 0;
    g.globalAlpha = a; g.save(); g.shadowColor = 'rgba(0,0,0,0.6)'; g.shadowBlur = 6; g.fillStyle = it.red ? '#D9572B' : '#9FDCF0'; g.beginPath(); g.arc(x, yy, 15, 0, 7); g.fill();
    g.strokeStyle = '#0B1A2C'; g.lineWidth = 3; g.stroke(); g.restore();
    label('y' + i, it.text || String(it.year), x, yy - 40 - row * (P.yfs + 6), P.yfs, '#FFFFFF');
    let ly = yy + 62 + row * (P.lfs + 22); for (const [j, l] of [].concat(it.label || []).entries()) { label('l' + i + '_' + j, l, x, ly, P.lfs, it.red ? '#D9572B' : '#CFE8F2'); ly += P.lfs + 8; }
    for (const [j, q] of (it.quote || []).entries()) { label('q' + i + '_' + j, q, x, ly + 4, P.lfs, '#F4F1EA', 400, `italic ${P.lfs}px SI`); ly += P.lfs + 8; }
    if (it.sub) label('sb' + i, it.sub, x, ly + 6, 28, '#9FDCF0', 500);
    g.globalAlpha = 1; });
  if (P.note) { const a = eo(seg(t, P.note.at ?? 0, (P.note.at ?? 0) + 0.35)); if (a > 0) { g.globalAlpha = a; label('note', P.note.text, W / 2, P.note.y ?? 930, P.note.size || 46, P.note.red ? '#D9572B' : '#FFFFFF'); g.globalAlpha = 1; } }
  if (P.span) { const k = eo(seg(t, P.span.at, P.span.at + 0.6)); if (k > 0) { const a = XS(P.span.from), b = a + (XS(P.span.to) - a) * k, yb = Y + 170;
    pen([[a, yb - 20], [a + 10, yb], [b - 10, yb + 4], [b, yb - 18]], 1, 6, 'rgba(207,232,242,0.85)');
    if (k >= 1) label('s', P.span.text, (a + b) / 2, yb + 96, 88, '#D9572B'); } }
};
window.TEXTS = (t) => { window.render(t); return TX; };
window.EV = P.items.map((it) => ({ t: it.at, type: 'pen' })).concat(P.span ? [{ t: P.span.at + 0.6, type: 'hit' }] : []);
window.render(0); window.READY = true;
