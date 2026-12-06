// Inflation twist as physical money blocks (data-physical look, critics 2026-12-04) on a paper sheet over a dimmed, moving photo.
import { sheet, params, seg, eo, clamp } from './bb61.js';
const W = 1920, H = 1080, g = document.getElementById('c').getContext('2d'); const lerp = (a, b, k) => a + (b - a) * k;
const C = { cyan: '#9FDCF0', ice: '#CFE8F2', steel: '#7FA6BA', red: '#D9572B', paper: '#F4F1EA', ink: '#1D1D1B' };
await document.fonts.load('700 60px IB'); await document.fonts.load('26px JM');
let TX = []; const push = (id, text, x0, y0, x1, y1) => TX.push({ id, text, x0, y0, x1, y1 });
function txt(id, s, x, y, font, col, a = 1, align = 'left') { if (a <= 0 || !s) return 0; g.save(); g.globalAlpha = Math.min(1, a); g.font = font; g.fillStyle = col; g.textAlign = align; g.fillText(s, x, y);
  const w = g.measureText(s).width, h = parseInt(font.match(/(\d+)px/)[1]); const x0 = align === 'center' ? x - w / 2 : align === 'right' ? x - w : x; g.restore(); push(id, s, x0, y - h, x0 + w, y + 8); return w; }
function poly(pts, k = 1, col = C.cyan, lw = 2.6, blur = 14, close = false) {
  const P = close ? pts.concat([pts[0]]) : pts; g.save(); g.strokeStyle = col; g.lineWidth = lw; g.lineJoin = 'round'; g.lineCap = 'round'; g.shadowColor = col; g.shadowBlur = blur;
  let tot = 0; const L = []; for (let i = 0; i < P.length - 1; i++) { const a = P[i], b = P[i + 1]; const d = Math.hypot(b[0] - a[0], b[1] - a[1]); L.push([a, b, d]); tot += d; }
  let left = tot * k; g.beginPath(); g.moveTo(...L[0][0]);
  for (const [a, b, d] of L) { if (left <= 0) break; const f = Math.min(1, left / d); g.lineTo(a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f); left -= d; }
  g.stroke(); g.restore(); }
function heads(t, title, kicker) { txt('t', title, 120, 130, '700 44px IB', C.ice); txt('k', kicker, 120, 178, '30px JM', C.steel); }
// One block = her 1961 price ($451M); x11 in 2026 dollars (BLS CPI) ≈ $5.1B; the bill ≈ $1.43B = about 3.2 blocks ("roughly a third").
const P = params({ dur: 4, one_at: 0.2, grow_at: 99, tower_at: 99, bill_at: 99, third_at: 99, bg: 'bg.jpg', title: 'THE TWIST', kicker: 'ONE BLOCK = HER 1961 PRICE, $451M · BLS CPI', ph: '' });
window.DUR = P.dur;
const bgi = await new Promise((r) => { const i = new Image(); i.onload = () => r(i); i.onerror = () => r(null); i.src = P.bg; });
const INK = '#0B1A2C', GREY = '#5a6a78', S = 50, BASE = 880;
function cube(x, y, s, red, a = 1) { g.save(); g.globalAlpha = a; const [top, side, front] = red ? ['#e98a68', '#a63f1d', C.red] : ['#3d5a73', '#12304A', '#1f3d58'];
  g.fillStyle = front; g.fillRect(x, y, s, s); g.fillStyle = top; g.beginPath(); g.moveTo(x, y); g.lineTo(x + s * 0.4, y - s * 0.28); g.lineTo(x + s * 1.4, y - s * 0.28); g.lineTo(x + s, y); g.fill();
  g.fillStyle = side; g.beginPath(); g.moveTo(x + s, y); g.lineTo(x + s * 1.4, y - s * 0.28); g.lineTo(x + s * 1.4, y + s * 0.72); g.lineTo(x + s, y + s); g.fill(); g.strokeStyle = 'rgba(11,26,44,0.35)'; g.lineWidth = 1.5; g.strokeRect(x, y, s, s); g.restore(); }
window.render = (t) => {
  TX = [];
  if (bgi) { const z = 1.06 + 0.06 * seg(t, 0, P.dur), s = Math.max(W / bgi.width, H / bgi.height) * z; g.filter = 'grayscale(1) brightness(0.55)'; g.drawImage(bgi, (W - bgi.width * s) / 2, (H - bgi.height * s) / 2, bgi.width * s, bgi.height * s); g.filter = 'none'; }
  else { g.fillStyle = C.ink; g.fillRect(0, 0, W, H); }
  g.fillStyle = 'rgba(11,26,44,0.35)'; g.fillRect(0, 0, W, H);
  g.save(); g.shadowColor = 'rgba(0,0,0,0.5)'; g.shadowBlur = 40; g.fillStyle = C.paper; g.fillRect(90, 70, W - 180, H - 140); g.restore();
  txt('t', P.title, 160, 175, '700 64px IB', INK); txt('k', P.kicker, 160, 225, '30px JM', GREY);
  // 1961: one block
  const a1 = seg(t, P.one_at, P.one_at + 0.3); if (a1 > 0) { cube(300, BASE - S * eo(a1), S, false, a1); txt('l1', '1961 PRICE', 270, BASE + 60, '700 44px IB', INK, a1); txt('v1', '$451M', 270, BASE + 104, '700 36px IB', GREY, a1); }
  // the same money in 2026 dollars: the stack grows to 11
  const gk = clamp((t - P.grow_at) / 1.2); const nb = Math.floor(gk * 11 + (gk > 0 ? 1 : 0));
  for (let i = 0; i < Math.min(11, nb); i++) cube(840, BASE - S * (i + 1), S, false);
  if (gk > 0) { txt('x', '×11', 790, BASE - S * 6, '700 110px IB', INK, 1, 'right'); txt('l2', 'IN 2026 DOLLARS', 760, BASE + 60, '700 44px IB', INK); }
  const ta = seg(t, P.tower_at, P.tower_at + 0.2); txt('v2', '≈ $5.1 BILLION', 760, BASE + 104, '700 36px IB', C.red, ta);
  // the bill: about 3.2 blocks, in red
  const bk = clamp((t - P.bill_at) / 0.8); if (bk > 0) { const nbl = 3.17 * bk; for (let i = 0; i < Math.floor(nbl); i++) cube(1380, BASE - S * (i + 1), S, true);
    const fr = nbl - Math.floor(nbl); if (fr > 0.02) { g.save(); g.beginPath(); g.rect(1370, BASE - S * Math.floor(nbl) - S * fr, S * 1.6, S * fr); g.clip(); cube(1380, BASE - S * (Math.floor(nbl) + 1), S, true); g.restore(); }
    txt('l3', 'TO GET RID OF HER', 1300, BASE + 60, '700 44px IB', C.red); txt('v3', '≈ $1.43B', 1300, BASE + 104, '700 36px IB', GREY); }
  const ra = seg(t, P.third_at, P.third_at + 0.2); txt('r', 'ROUGHLY A THIRD', 1300, BASE - S * 3.6 - 40, '700 64px IB', C.red, ra);
  if (P.ph) txt('ph', P.ph, 90, H - 30, '22px JM', C.ice);
};
window.EV = [{ t: P.bill_at, type: 'thump' }, { t: P.third_at, type: 'hit' }];

window.TEXTS = (t) => { window.render(t); return TX; };
window.render(0); window.READY = true;
