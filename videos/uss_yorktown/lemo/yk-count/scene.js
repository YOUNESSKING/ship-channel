// ANIMATION: a quiet memorial count over a dimmed, slowly moving real photo. One small mark per man, all of them appearing in rows;
// then phases change the marks by group: the men who went down with her dim to steel, the men in the water stay lit, and at the end
// only the survivors stay lit in ice. Never red for the dead: red is kept for nothing here unless a phase asks for it (big_red).
// Groups are scattered through the grid (fixed pseudo-random order), not blocks. Numbers come in as params.
// Params: dur, bg, n (1195), down (≈300), saved (316), at, rate (marks per s), phases [{at, show:'all'|'down'|'water'|'saved', big, sub, foot, big_red, lit (only the first `lit` survivors stay lit)}],
// title, kicker
import { C, params, seg, eo, T, clamp } from './cv5.js';
const W = 1920, H = 1080, g = document.getElementById('c').getContext('2d');
const P = params({ dur: 8, bg: 'bg.jpg', n: 1195, down: 300, saved: 316, at: 0.2, rate: 900, title: '', kicker: 'ANIMATION · ONE MARK PER MAN · NUMBERS APPROXIMATE', ordered: true,
  phases: [{ at: 0.3, show: 'all', big: '1,195', sub: 'ABOARD' }, { at: 2.4, show: 'down', big: '≈300', sub: 'WENT DOWN WITH HER' }, { at: 4.2, show: 'water', big: '≈900', sub: 'IN THE WATER' }, { at: 6.0, show: 'saved', big: '316', sub: 'SURVIVED' }] });
window.DUR = P.dur;
const bgi = await new Promise((r) => { const i = new Image(); i.onload = () => r(i); i.onerror = () => r(null); i.src = P.bg; });
await document.fonts.load('700 60px IB'); await document.fonts.load('26px JM');
let TX = [];
// grid: fit n marks into the right two-thirds
const GX0 = 860, GX1 = 1800, GY0 = 290, GY1 = 900;
const COLS = Math.ceil(Math.sqrt(1.9 * P.n * (GX1 - GX0) / (GY1 - GY0))), ROWS = Math.ceil(P.n / COLS);
const PX = (GX1 - GX0) / COLS, PY = Math.min((GY1 - GY0) / ROWS, PX * 2.2), MW = Math.max(3, PX * 0.62), MH = Math.max(6, PY * 0.68);
// group of each mark: 0 = went down, 1 = died in the water, 2 = survived (scattered with a fixed shuffle)
const ORD = Array.from({ length: P.n }, (_, i) => i); let sd = 12345; if (!P.ordered) for (let i = P.n - 1; i > 0; i--) { sd = (sd * 16807) % 2147483647; const j = sd % (i + 1); [ORD[i], ORD[j]] = [ORD[j], ORD[i]]; }
const GRP = new Array(P.n).fill(1); const SR = new Array(P.n).fill(-1); ORD.forEach((m, r) => { GRP[m] = r < P.down ? 0 : r < P.down + P.saved ? 2 : 1; if (GRP[m] === 2) SR[m] = r - P.down; });
// target look per phase and group: [alpha, colour]
const LOOK = { all: [[0.85, C.ice], [0.85, C.ice], [0.85, C.ice]], down: [[0.18, C.steel], [0.85, C.ice], [0.85, C.ice]], water: [[0.12, C.steel], [0.95, C.cyan], [0.95, C.cyan]], saved: [[0.12, C.steel], [0.2, C.steel], [1, C.ice]] };
function mix(a, b, k) { const pa = [1, 3, 5].map((i) => parseInt(a.slice(i, i + 2), 16)), pb = [1, 3, 5].map((i) => parseInt(b.slice(i, i + 2), 16)); return `rgb(${pa.map((v, i) => Math.round(v + (pb[i] - v) * k)).join(',')})`; }
window.render = (t) => {
  TX = [];
  if (bgi) { const z = 1.05 + 0.05 * seg(t, 0, P.dur), s = Math.max(W / bgi.width, H / bgi.height) * z; g.filter = 'grayscale(1) brightness(0.5)'; g.drawImage(bgi, (W - bgi.width * s) / 2, (H - bgi.height * s) / 2, bgi.width * s, bgi.height * s); g.filter = 'none'; }
  else { g.fillStyle = C.navy; g.fillRect(0, 0, W, H); }
  g.fillStyle = 'rgba(8,16,28,0.74)'; g.fillRect(0, 0, W, H);
  // current and previous phase -> blend
  const ph = P.phases || []; let i = -1; for (let j = 0; j < ph.length; j++) if (t >= ph[j].at) i = j;
  const cur = ph[i] || { show: 'all' }, prev = ph[i - 1] || { show: cur.show }, k = i >= 0 ? eo(seg(t, cur.at, cur.at + 0.6)) : 1;
  const shown = Math.floor(Math.max(0, (t - P.at) * P.rate));
  for (let m = 0; m < Math.min(P.n, shown); m++) { const gr = GRP[m], dimS = (ph) => gr === 2 && ph.lit !== undefined && SR[m] >= ph.lit, A = dimS(prev) ? LOOK.saved[1] : LOOK[prev.show][gr], B = dimS(cur) ? LOOK.saved[1] : LOOK[cur.show][gr];
    const x = GX0 + (m % COLS) * PX, y = GY0 + Math.floor(m / COLS) * PY; g.globalAlpha = A[0] + (B[0] - A[0]) * k; g.fillStyle = mix(A[1], B[1], k); g.fillRect(x, y, MW, MH); }
  g.globalAlpha = 1;
  if (cur.big) { const a = eo(seg(t, cur.at, cur.at + 0.4)), dy = (1 - a) * 18; g.globalAlpha = a; T(g, cur.big, 450, 600 + dy, '700 220px IB', cur.big_red ? C.red : C.ice, 'center', TX); T(g, cur.sub, 450, 680 + dy, '700 44px IB', C.steel, 'center', TX); if (cur.foot) T(g, cur.foot, 450, 770 + dy, '700 38px IB', C.ice, 'center', TX); g.globalAlpha = 1; }
  if (P.title) T(g, P.title, 120, 130, '700 56px IB', C.ice, 'left', TX);
  T(g, P.kicker, 120, P.title ? 178 : 130, '500 28px JM', C.steel, 'left', TX);
};
window.TEXTS = (t) => { window.render(t); return TX; };
window.EV = (P.phases || []).map((p) => ({ t: p.at, type: 'tick' }));
window.render(0); window.READY = true;
