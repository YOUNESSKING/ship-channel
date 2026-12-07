// USS Cole (DDG-67, Arleigh Burke class Flight I) schematic drawings for the Fleet's End scene library (STYLE_LOCK_V6).
// SCHEMATIC: proportions from published figures (505 ft overall, 59 ft beam at the waterline, ~31 ft navigational draught over the
// bow sonar dome); one 5-inch gun forward, forward and after missile launchers, two raked stacks, a raked tripod mast on the forward
// deckhouse with the four flat radar faces, a landing pad aft (Flight I: no hangar). Compartment positions are APPROXIMATE, drawn
// for explanation after published damage descriptions, not traced from a plan. x = feet from the stern, y = feet above the waterline. Drawn as seen from PORT (bow to the left): screen x = x0 + (L - x) * s.
// Themes: 'line' = glowing cyan line art on a navy drafting grid; 'paper' = navy ink on paper. Red #D9572B = the ONE point.
export const C = { navy: '#0B1A2C', navy2: '#12304A', abyss: '#050D18', cyan: '#9FDCF0', ice: '#CFE8F2', steel: '#7FA6BA', red: '#D9572B', paper: '#F4F1EA', ink: '#0B1A2C', inkSoft: '#5a6a78' };
export const L = 505;
export function params(def) { try { return Object.assign({}, def, JSON.parse(new URLSearchParams(location.search).get('p') || '{}')); } catch (e) { return def; } }
export const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
export const seg = (t, a, b) => (b <= a ? (t >= a ? 1 : 0) : clamp((t - a) / (b - a)));
export const eo = (x) => 1 - Math.pow(1 - x, 3);
export const eio = (x) => (x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2);
export const lerp = (a, b, k) => a + (b - a) * k;

// theme colours
export function theme(name) {
  return name === 'paper'
    ? { name, bg: C.paper, line: C.ink, soft: C.inkSoft, text: C.ink, sub: C.inkSoft, glow: 0, grid: 'rgba(11,26,44,0.06)', fillDim: 'rgba(11,26,44,0.06)' }
    : { name: 'line', bg: C.navy, line: C.cyan, soft: C.steel, text: C.ice, sub: C.steel, glow: 14, grid: 'rgba(159,220,240,0.07)', fillDim: 'rgba(159,220,240,0.06)' };
}
export function sheet(g, th, W = 1920, H = 1080) {
  if (!th || typeof th !== 'object') th = theme('line');
  if (th.name === 'paper') {
    g.fillStyle = C.paper; g.fillRect(0, 0, W, H);
    let sd = 7; for (let i = 0; i < 7000; i++) { sd = (sd * 16807) % 2147483647; const x = sd % W; sd = (sd * 16807) % 2147483647; const y = sd % H; g.fillStyle = 'rgba(11,26,44,0.035)'; g.fillRect(x, y, 2, 2); }
  } else {
    const gr = g.createRadialGradient(W * 0.42, H * 0.45, 100, W * 0.47, H * 0.5, W * 0.7); gr.addColorStop(0, C.navy2); gr.addColorStop(1, C.navy);
    g.fillStyle = gr; g.fillRect(0, 0, W, H);
  }
  g.strokeStyle = th.grid; g.lineWidth = 1;
  for (let x = 0; x < W; x += 40) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, H); g.stroke(); }
  for (let y = 0; y < H; y += 40) { g.beginPath(); g.moveTo(0, y); g.lineTo(W, y); g.stroke(); }
}
// text with an optional record for the frame checker (TX list)
export function T(g, s, x, y, font, col, align = 'left', TX = null) {
  g.save(); g.font = font; g.fillStyle = col; g.textAlign = align; g.fillText(s, x, y);
  if (TX) { const w = g.measureText(s).width, px = parseInt(font.match(/(\d+)px/)[1]); const x0 = align === 'center' ? x - w / 2 : align === 'right' ? x - w : x; TX.push({ text: s, x0, y0: y - px * 0.85, x1: x0 + w, y1: y + px * 0.15 }); }
  g.restore();
}
// partial polyline (draw-on)
export function pline(g, pts, k = 1, close = false) {
  const P = close ? pts.concat([pts[0]]) : pts; let tot = 0; const d = [];
  for (let i = 0; i < P.length - 1; i++) { const l = Math.hypot(P[i + 1][0] - P[i][0], P[i + 1][1] - P[i][1]); d.push(l); tot += l; }
  let left = tot * clamp(k); g.beginPath(); g.moveTo(P[0][0], P[0][1]);
  for (let i = 0; i < d.length; i++) { if (left <= 0) break; const f = Math.min(1, left / d[i]); g.lineTo(P[i][0] + (P[i + 1][0] - P[i][0]) * f, P[i][1] + (P[i + 1][1] - P[i][1]) * f); left -= d[i]; }
  g.stroke();
}
function stroke(g, th, lw, col) { g.strokeStyle = col || th.line; g.lineWidth = lw; g.lineJoin = 'round'; g.lineCap = 'round'; if (th.glow) { g.shadowColor = col || th.line; g.shadowBlur = th.glow; } else g.shadowBlur = 0; }



// ---------------------------------------------------------------- side profile (port side view: bow to the RIGHT)
export const HULL = [[0, 11], [0, -3], [14, -12], [50, -18], [400, -18], [425, -22], [445, -31], [468, -31], [478, -20], [492, -6], [505, 31],
  [470, 28.5], [420, 26], [330, 23], [200, 19.5], [90, 15], [40, 12.5], [0, 11]];
// blocks: [points, name]
const SUPER = [
  [[[300, 23], [300, 40], [304, 52], [318, 58], [356, 58], [366, 50], [372, 36], [374, 24.5]], 'FWD'],     // forward deckhouse + bridge
  [[[152, 18.5], [152, 40], [160, 46], [228, 46], [234, 38], [236, 20.5]], 'AFT'],                          // after deckhouse
];
const STACKS = [[[[270, 22], [272, 66], [292, 66], [296, 22.5]]], [[[230, 20.5], [232, 62], [250, 62], [254, 21]]]];
const MAST = [[[318, 58], [334, 128]], [[340, 58], [334, 128]], [[334, 128], [336, 150]], [[324, 100], [346, 100]]];
const SPY = [[[350, 50], [362, 50], [362, 40], [350, 40]], [[160, 42], [172, 42], [172, 33], [160, 33]]];   // the flat radar faces
export const GUN = { x: 448, y: 27.5 };
const VLS = [[392, 410, 26], [86, 108, 15.5]];
export function profile(g, th, x0, y0, s, { k = 1, hl = 0, detail = true, water = true, a = 1, hlAlpha = 1 } = {}) {
  const P = ([x, y]) => [x0 + (L - x) * s, y0 - y * s];
  g.save(); g.globalAlpha *= a; stroke(g, th, 2.6);
  if (water) { g.save(); g.globalAlpha *= 0.5 * clamp(k * 2); g.setLineDash([10, 10]); g.lineWidth = 1.5; g.shadowBlur = 0; g.beginPath(); g.moveTo(x0 - 60, y0); g.lineTo(x0 + (L + 60) * s, y0); g.stroke(); g.restore(); }
  pline(g, HULL.map(P), k);
  if (detail && k > 0.5) {
    const d = clamp((k - 0.5) / 0.5); g.globalAlpha *= d; g.lineWidth = 2;
    for (const [sp] of SUPER) pline(g, sp.map(P), 1);
    for (const [sp] of STACKS) pline(g, sp.map(P), 1);
    for (const sp of SPY) pline(g, sp.map(P), 1, true);
    for (const [a1, b1] of MAST) { g.beginPath(); g.moveTo(...P(a1)); g.lineTo(...P(b1)); g.stroke(); }
    // 5-inch gun: a sloped mount and the barrel forward
    { const red = hl === 1; g.save(); if (red) { stroke(g, th, 3, C.red); g.globalAlpha *= hlAlpha; }
      pline(g, [[GUN.x - 9, GUN.y], [GUN.x - 8, GUN.y + 6], [GUN.x + 4, GUN.y + 7], [GUN.x + 9, GUN.y]].map(P), 1);
      g.lineWidth = red ? 4 : 3; g.beginPath(); g.moveTo(...P([GUN.x + 6, GUN.y + 4])); g.lineTo(...P([GUN.x + 36, GUN.y + 6])); g.stroke(); g.restore(); }
    for (const [a1, b1, y] of VLS) { g.save(); g.lineWidth = 1.6; g.strokeRect(...P([b1, y + 2]), (b1 - a1) * s, 2 * s); g.restore(); }
    // landing pad marking aft
    g.save(); g.setLineDash([6, 6]); g.lineWidth = 1.4; g.beginPath(); g.moveTo(...P([4, 12.5])); g.lineTo(...P([70, 14.5])); g.stroke(); g.restore();
  }
  g.restore();
}
export const pt = (x0, y0, s, x, y) => [x0 + (L - x) * s, y0 - y * s];   // port-side view: bow to the LEFT
// for older scenes that expect turret data
export const TURRETS = [{ n: 1, x: GUN.x, base: GUN.y, len: 18, h: 7, dir: 1, name: '5-INCH GUN' }];
export function turretGeom(t) { const x0 = t.x - t.len / 2, x1 = t.x + t.len / 2; const front = t.dir > 0 ? x1 : x0; return { x0, x1, front, top: t.base + t.h, gy: t.base + t.h * 0.5 }; }
export function turretCentre(x0, y0, s) { return [x0 + (L - GUN.x) * s, y0 - (GUN.y + 3) * s]; }
export const SILHOUETTE = { hull: [[0, 0], [0, 11], [90, 15], [200, 19.5], [330, 23], [420, 26], [470, 28.5], [505, 31], [495, 0]],
  boxes: [[300, 372, 23, 52], [318, 356, 52, 58], [152, 236, 18.5, 44], [272, 292, 22, 66], [232, 250, 20.5, 62]], mast: [[334, 23, 150]] };

// ---------------------------------------------------------------- inboard cutaway (port side; compartments APPROXIMATE)
// [id, label, x0, x1, y0, y1]  (published damage: the blast hole amidships on the port side at the waterline, by the galley and
// the main engine room; the engineering spaces below flooded). Positions are approximate, for explanation only.
export const ROOMS = [
  ['amr1', 'AUX. MACHINERY ROOM 1', 330, 362, -17, 2],
  ['mer1', 'MAIN ENGINE ROOM 1', 276, 330, -17, 2],
  ['amr2', 'AUX. MACHINERY ROOM 2', 248, 276, -17, 2],
  ['mer2', 'MAIN ENGINE ROOM 2', 192, 248, -17, 2],
  ['galley', 'GALLEY AND MESS DECKS', 252, 312, 4, 18],
  ['berth', 'BERTHING', 330, 400, 4, 20],
];
export const HOLE = { x: 286, w: 40, y0: -10, y1: 14 };   // approx: amidships, port side, at the waterline
export function cutaway(g, th, x0, y0, s, { k = 1, lit = {}, labels = {}, TX = null, fontPx = 30, flood = {} } = {}) {
  const P = ([x, y]) => [x0 + (L - x) * s, y0 - y * s];
  g.save(); stroke(g, th, 2);
  g.save(); g.setLineDash([5, 6]); g.lineWidth = 1.4; g.beginPath(); g.moveTo(...P([20, 2])); g.lineTo(...P([440, 2])); g.stroke(); g.restore();
  for (const [id, lab, a, b, c, d] of ROOMS) {
    const l = lit[id] || 0, fl = flood[id] || 0; const [px, py] = P([b, d]); const w = (b - a) * s, h = (d - c) * s;
    g.save(); g.globalAlpha *= clamp(k);
    if (fl > 0) { g.shadowBlur = 0; g.fillStyle = 'rgba(159,220,240,0.32)'; g.fillRect(px, py + h * (1 - fl), w, h * fl); }
    if (l > 0) { g.shadowBlur = 0; g.fillStyle = `rgba(217,87,43,${(0.55 * l).toFixed(3)})`; g.fillRect(px, py, w, h); }
    g.strokeStyle = l > 0.5 ? C.red : th.line; g.lineWidth = l > 0.5 ? 3 : 1.8; g.strokeRect(px, py, w, h);
    g.restore();
    const lb = labels[id]; if (lb && lb.a > 0) { g.save(); g.globalAlpha = lb.a; T(g, lb.text || lab, lb.x ?? (px + w / 2), lb.y ?? (py + h + 44), `700 ${fontPx}px IB`, lb.red ? C.red : th.text, 'center', TX); g.restore(); }
  }
  g.restore();
}
// the blast hole: a ragged red-outlined opening that tears open with k (0..1)
export function hole(g, x0, y0, s, k, { x = HOLE.x, w = HOLE.w, y0h = HOLE.y0, y1h = HOLE.y1 } = {}) {
  if (k <= 0) return; const cx = x0 + (L - x) * s, cy = y0 - ((y0h + y1h) / 2) * s, rx = (w / 2) * s * k, ry = ((y1h - y0h) / 2) * s * k;
  g.save(); g.beginPath(); for (let i = 0; i <= 28; i++) { const a = i / 28 * Math.PI * 2, j = 0.82 + 0.18 * Math.sin(i * 7.3) * Math.cos(i * 3.1); const px = cx + Math.cos(a) * rx * j, py = cy + Math.sin(a) * ry * j; i ? g.lineTo(px, py) : g.moveTo(px, py); }
  g.closePath(); g.fillStyle = 'rgba(5,13,24,0.92)'; g.fill(); g.strokeStyle = C.red; g.lineWidth = 4; g.shadowColor = C.red; g.shadowBlur = 16; g.stroke(); g.restore();
}
