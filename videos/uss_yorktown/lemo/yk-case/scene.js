// Case file (visual-investigation style, from cole-case): McVay's record as one dated timeline over a dimmed, blurred, slowly moving
// photo. Each shot shows card `focus` (its own photo img<focus>.jpg on the left, halftone, slow push; the source and its words on the
// right, quotes in a document serif only when `quote` is true), a dated strip along the bottom; a stamp can land on its word.
// Params: dur, focus, from (slide from card), slide, at, stamp, stamp_at, stamp_red (default true), title, kicker,
// cards [{date, tag, lines[], red, quote, small, cap}], strip (false = no dated strip, e.g. a single-date card)
import { sheet, params, seg, eo, clamp } from './cv5.js';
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
const P = params({ dur: 4, focus: 0, from: -1, slide: 0.6, at: 0.15, stamp: '', stamp_at: 99, title: 'THE RECORD OF CAPT. CHARLES B. McVAY III', kicker: 'SOURCES: U.S. CONGRESS (PUBLIC LAW 106-398), U.S. NAVY', stamp_red: true, cards: [], strip: true });
window.DUR = P.dur;
// cards: [{date, tag, lines[], red}] ; every shot passes the whole list; cards up to `focus` are shown, `focus` appears at `at`.
// visual-investigation look (critics 2026-12-04): dark page, the card's own real photo (halftone, slow push) on the left, the source and
// its words on the right (quotes in a document serif), a dated strip along the bottom; stamps land on their words.
await document.fonts.load('italic 60px SI');
const IMG = await Promise.all(P.cards.map((c, i) => new Promise((r) => { const im = new Image(); im.onload = () => r(im); im.onerror = () => r(null); im.src = 'img' + i + '.jpg'; })));
function photo(im, a, t) { if (!im || a <= 0) return; const x = 90, y = 170, w = 860, h = 620, z = 1.03 + 0.05 * clamp(t / P.dur), s = Math.max(w / im.width, h / im.height) * z;
  g.save(); g.globalAlpha = a; g.beginPath(); g.rect(x, y, w, h); g.clip(); g.filter = 'grayscale(1) contrast(1.25) brightness(0.85)'; g.drawImage(im, x + (w - im.width * s) / 2, y + (h - im.height * s) / 2, im.width * s, im.height * s); g.filter = 'none';
  g.globalAlpha = a * 0.35; g.fillStyle = '#0a0f16'; for (let yy = y; yy < y + h; yy += 7) for (let xx = x + ((yy / 7) % 2 ? 3 : 0); xx < x + w; xx += 7) { g.beginPath(); g.arc(xx, yy, 1.6, 0, 7); g.fill(); } g.restore(); }
window.render = (t) => {
  TX = []; g.fillStyle = '#0B1A2C'; g.fillRect(0, 0, W, H);
  { const im = IMG[P.focus]; if (im) { const z = 1.12 + 0.06 * clamp(t / P.dur), sc = Math.max(W / im.width, H / im.height) * z; g.save(); g.filter = 'grayscale(1) blur(6px) brightness(0.32)'; g.drawImage(im, (W - im.width * sc) / 2, (H - im.height * sc) / 2, im.width * sc, im.height * sc); g.restore(); } }
  const from = P.from < 0 ? P.focus : P.from, k = eo(seg(t, 0, P.slide)), c = P.cards[P.focus], a = from === P.focus ? clamp((t - P.at) / 0.2 + (P.at <= 0 ? 1 : 0)) : k;
  if (from !== P.focus) photo(IMG[from], 1 - k, t); photo(IMG[P.focus], from === P.focus ? 1 : k, t);
  if (c.ph) txt('ph', c.ph, 90, 830, '28px JM', C.steel, 1);
  const X = 1040, dy = 30 * (1 - a);
  txt('tag', c.tag, X, 250 + dy, '30px JM', C.steel, a); txt('date', c.date, X, 340 + dy, '700 72px IB', C.ice, a);
  g.save(); g.globalAlpha = a; g.fillStyle = C.steel; g.fillRect(X, 390 + dy, 8, 60 + 90 * c.lines.length); g.restore();
  { const q = c.quote, f0 = q ? 76 : 80; g.font = q ? `italic ${f0}px SI` : `700 ${f0}px IB`; const mw = Math.max(...c.lines.map((l) => g.measureText(l).width)); const fs = Math.floor(f0 * Math.min(1, 780 / mw));
    c.lines.forEach((l, j) => txt('l' + j, l, X + 40, 470 + j * 92 + dy, q ? `italic ${fs}px SI` : `700 ${fs}px IB`, q ? C.paper : ((c.red && j === 0) ? C.red : C.ice), a)); }
  if (c.small) txt('sm', c.small, X + 40, 470 + c.lines.length * 92 + 10 + dy, '30px JM', C.steel, a);
  // the dated strip
  const n = P.cards.length, x0 = 160, x1 = 1760, ys = 888; if (P.strip !== false) { g.save(); g.strokeStyle = 'rgba(127,166,186,0.5)'; g.lineWidth = 2; g.beginPath(); g.moveTo(x0, ys); g.lineTo(x1, ys); g.stroke(); g.restore();
  P.cards.forEach((cc, i) => { if (i > P.focus) return; const x = n > 1 ? x0 + (x1 - x0) * i / (n - 1) : (x0 + x1) / 2, on = i === P.focus; g.save(); g.fillStyle = on ? C.ice : C.steel; g.beginPath(); g.arc(x, ys, on ? 12 : 8, 0, 7); g.fill(); g.restore();
    txt('sd' + i, cc.date, x, ys + 44, on ? '700 28px IB' : '28px JM', on ? C.ice : C.steel, 1, 'center'); }); }
  if (P.stamp && t >= P.stamp_at) { const sa = clamp((t - P.stamp_at) / 0.12), sc = 1 + 0.35 * (1 - eo(seg(t, P.stamp_at, P.stamp_at + 0.3)));
    g.save(); g.globalAlpha = sa; g.translate(1440, 760); g.rotate(-0.1); g.scale(sc, sc); g.strokeStyle = P.stamp_red ? C.red : C.ice; g.lineWidth = 6; g.font = '700 66px IB';
    const w = g.measureText(P.stamp).width; g.strokeRect(-w / 2 - 24, -62, w + 48, 88); g.fillStyle = P.stamp_red ? C.red : C.ice; g.textAlign = 'center'; g.fillText(P.stamp, 0, 0); g.restore();
    push('st', P.stamp, 1440 - w / 2 - 24, 698, 1440 + w / 2 + 24, 786); }
  { const cc = P.cards[P.focus]; if (cc && cc.cap) txt('cap', cc.cap, 90, 830, '28px JM', C.steel, 1); }
  txt('t', P.title, 90, 110, '700 40px IB', C.ice); txt('k', P.kicker, 90, 150, '26px JM', C.steel);
};
window.EV = [{ t: P.at, type: 'card' }].concat(P.stamp ? [{ t: P.stamp_at, type: 'stamp' }] : []);

window.TEXTS = (t) => { window.render(t); return TX; };
window.render(0); window.READY = true;
