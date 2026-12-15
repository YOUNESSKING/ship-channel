// Archive light table (from cole-light): real photos lie on a backlit table as cards; a red pen ticks each one on its word; the camera
// can lean toward one card (focus). Used here as the roadmap: three threads (cards from `cards`, photos img0..img2.jpg).
// Params: dur, cards [{label, cap}] (3 or 5), ticks [at per card] or tk0..tk4, focus (-1 = none), title, kicker
import { sheet, params, seg, eo, eio, clamp } from './cv5.js';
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
const P = params({ dur: 5, ticks: [99, 99, 99, 99, 99], focus: -1, title: 'THREE THREADS', kicker: 'THE ANSWER RUNS THROUGH',
  cards: [{ label: 'A SECRET CARGO', cap: 'TINIAN, JULY 1945 (U.S. NAVY)' }, { label: 'A WARNING THAT NEVER ARRIVED', cap: 'GUAM, 1945 (U.S. NAVY)' }, { label: "A SCHOOLBOY'S PROJECT", cap: '1996 (PHOTO CREDIT)' }] });
window.DUR = P.dur;
P.ticks = [0, 1, 2, 3, 4].map((i) => (P['tk' + i] !== undefined ? P['tk' + i] : P.ticks[i]));
await document.fonts.load('italic 40px SI');
const IMG = await Promise.all([0, 1, 2, 3, 4].map((i) => new Promise((r) => { const im = new Image(); im.onload = () => r(im); im.onerror = () => r(null); im.src = 'img' + i + '.jpg'; })));
// [label, caption, x, y, rotation]; card 1 is a crop of the NASA world map around Panama (no PD canal photo on file)
const CARDS0 = [['THE BLOCK WAS TOO BIG', 'REACTOR COMPARTMENT ON ITS BARGE (DOE)', 170, 250, -0.05], ['TOO WIDE FOR THE CANAL', 'PANAMA (NASA BLUE MARBLE)', 760, 220, 0.04],
  ['TOO BIG FOR THE TRENCH', 'TRENCH 94, HANFORD (DOE)', 1340, 260, -0.03], ['THE ONLY YARD WAS FULL', 'A NAVAL SHIPYARD, 1968 (NAVY)', 470, 610, 0.03], ['A NEW METHOD, TRIED FIRST', 'MOBILE, NOV 2026 (USACE)', 1060, 620, -0.04]];
const CARDS = P.cards ? P.cards.map((c, i) => [c.label, c.cap, ...CARDS0[i].slice(2)]) : CARDS0;
const POSG = (P.cards && P.cards.length <= 3) ? [[420, 560], [960, 540], [1500, 565]] : (P.cards && P.cards.length === 4) ? [[640, 380], [1280, 370], [640, 750], [1280, 745]] : [[400, 340], [960, 330], [1520, 345], [680, 700], [1240, 705]];
function cover(im, x, y, w, h, crop) { if (!im) return; let sx = 0, sy = 0, sw = im.width, sh = im.height; if (crop) { [sx, sy, sw, sh] = crop.map((v, i) => v * (i % 2 ? im.height : im.width)); }
  const s = Math.max(w / sw, h / sh); g.save(); g.beginPath(); g.rect(x, y, w, h); g.clip(); g.filter = 'grayscale(1) contrast(1.1)'; g.drawImage(im, sx, sy, sw, sh, x + (w - sw * s) / 2, y + (h - sh * s) / 2, sw * s, sh * s); g.restore(); }
window.render = (t) => {
  TX = []; const f = P.focus >= 0 ? CARDS[P.focus] : null, z = 1 + 0.03 * seg(t, 0, P.dur);
  const gr = g.createRadialGradient(960, 540, 100, 960, 540, 1100); gr.addColorStop(0, '#2a4a66'); gr.addColorStop(1, C.ink); g.fillStyle = gr; g.fillRect(0, 0, W, H);
  g.save(); const cx = f ? POSG[P.focus][0] : 960, cy = f ? POSG[P.focus][1] : 540, k = f ? eio(seg(t, 0, 0.9)) : 0; const zz = z * (f ? 1 + (POSG[P.focus][1] > 600 ? 0.3 : 0.6) * k : 1); g.translate(960, 540); g.scale(zz, zz); g.translate(-(960 + (cx - 960) * k), -(540 + (cy - 540) * k));
  CARDS.forEach(([label, cap, x0_, y0_, r], i) => { const POS = POSG[i]; const x = POS[0] - 230, y = POS[1] - 150; g.save(); g.translate(x + 230, y + 150); g.scale(CARDS.length <= 3 ? 1.0 : 0.8, CARDS.length <= 3 ? 1.0 : 0.8); g.rotate(r); g.shadowColor = 'rgba(0,0,0,0.5)'; g.shadowBlur = 30; g.fillStyle = '#fbfaf6'; g.fillRect(-250, -170, 500, 425); g.shadowBlur = 0;
    cover(IMG[i], -230, -150, 460, 290, null);
    g.font = '700 42px IB'; { const w = g.measureText(label).width; if (w > 450) g.font = `700 ${Math.floor(42 * 450 / w)}px IB`; } g.fillStyle = C.ink; g.fillText(label, -225, 186); g.font = '30px JM'; { const w = g.measureText(cap).width; if (w > 450) g.font = `${Math.floor(30 * 450 / w)}px JM`; } g.fillStyle = '#5a6a78'; g.fillText(cap, -225, 226);
    const tk = eo(seg(t, P.ticks[i], P.ticks[i] + 0.35)); if (tk > 0) { g.strokeStyle = (P.cards[i] && P.cards[i].red) ? C.red : C.ice; g.lineWidth = 10; g.lineCap = 'round'; g.lineJoin = 'round'; g.beginPath(); g.moveTo(150, 60);
      const p1 = [185, 100], p2 = [255, 10]; if (tk < 0.4) g.lineTo(150 + (p1[0] - 150) * tk / 0.4, 60 + (p1[1] - 60) * tk / 0.4); else { g.lineTo(...p1); const q = (tk - 0.4) / 0.6; g.lineTo(p1[0] + (p2[0] - p1[0]) * q, p1[1] + (p2[1] - p1[1]) * q); } g.stroke(); }
    g.restore(); push('c' + i, label, POS[0] - 180, POS[1] + 125, POS[0] + 30, POS[1] + 165); });
  g.restore();
  { const gb = g.createLinearGradient(0, 0, 0, 230); gb.addColorStop(0, 'rgba(11,26,44,0.96)'); gb.addColorStop(0.7, 'rgba(11,26,44,0.88)'); gb.addColorStop(1, 'rgba(11,26,44,0)'); g.fillStyle = gb; g.fillRect(0, 0, W, 230); }
  txt('t', P.title, 120, 120, '700 56px IB', C.ice); txt('k', P.kicker, 120, 166, '28px JM', C.steel);
};
window.EV = P.ticks.filter((a) => a < 90).map((a) => ({ t: a, type: 'pen' }));

window.TEXTS = (t) => { window.render(t); return TX; };
window.render(0); window.READY = true;
