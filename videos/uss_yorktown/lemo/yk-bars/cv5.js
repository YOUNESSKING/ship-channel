// USS Yorktown (CV-5, Yorktown-class aircraft carrier, 1942 configuration) schematic drawings for the Fleet's End scene library
// (STYLE_LOCK_V6). SCHEMATIC: proportions from published figures (809 ft 6 in overall, 770 ft waterline, ~83 ft waterline beam,
// ~26 ft draught, flight deck about 56 ft above the waterline); open hangar under the flight deck, island on the STARBOARD side
// (bridge, tripod mast, big funnel), three elevators, single 5-inch guns on sponsons fore and aft. NOT traced from a plan: shapes
// are simplified for explanation. Hit positions are APPROXIMATE, after the war damage reports (Coral Sea, 8 May 1942: one bomb
// through the flight deck inboard of the island, exploding deep inside; Midway, 4 June 1942: three bombs (flight deck aft, the
// funnel uptakes, the forward elevator), then two aerial torpedoes on the PORT side amidships; 6 June 1942: I-168's torpedoes on the
// STARBOARD side amidships, USS Hammann alongside to starboard).
// x = feet from the stern, y = feet above the waterline. Default view from STARBOARD (bow to the RIGHT): screen x = x0 + x * s.
// setSide('port') mirrors every drawing (bow to the LEFT; the view from PORT: the island is then on the far side).
export const C = { navy: '#0B1A2C', navy2: '#12304A', abyss: '#050D18', cyan: '#9FDCF0', ice: '#CFE8F2', steel: '#7FA6BA', red: '#D9572B', paper: '#F4F1EA', ink: '#0B1A2C', inkSoft: '#5a6a78' };
export const L = 809, BEAM = 83, DRAUGHT = 26, FD = 56;
let SIDE = 'starboard';
export function setSide(s) { SIDE = s === 'port' ? 'port' : 'starboard'; }
export const side = () => SIDE;
const MX = (x) => (SIDE === 'port' ? L - x : x);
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
let HALO = null;   // optional soft halo behind labels drawn over line art (setHalo(theme.bg))
export function setHalo(c) { HALO = c; }
export function T(g, s, x, y, font, col, align = 'left', TX = null) {
  if (s === undefined || s === null || s === '') return;
  g.save(); g.font = font; g.fillStyle = col; g.textAlign = align; if (HALO) { g.shadowColor = HALO; g.shadowBlur = 14; g.fillText(s, x, y); g.fillText(s, x, y); g.shadowBlur = 0; } g.fillText(s, x, y);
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

// ---------------------------------------------------------------- geometry (x = feet from the stern; y = feet above the waterline)
// hull: counter stern, hull side up to the hangar deck (~30 ft), enclosed bow rising to the flight deck, flat keel at -26 ft
export const HULL = [[4, 30], [2, 20], [12, 6], [34, -6], [64, -21], [96, -26], [716, -26], [758, -18], [784, -2], [798, 22], [806, 44], [809, 56],
  [728, 56], [722, 30], [4, 30]];
export const DECK = [[14, 56], [809, 56], [809, 60], [14, 60], [14, 56]];   // flight deck (about 4 ft deep)
export const TURRETS = [];   // a carrier: no turrets (kept for scene compatibility)
export function turretGeom(t) { return { x0: 0, x1: 0, front: 0, top: 0, gy: 0 }; }
// parts: [id, points, closed]
const PARTS = [
  ['island', [[452, 60], [452, 78], [470, 78], [470, 72], [500, 72], [500, 84], [506, 84], [506, 92], [538, 92], [542, 84], [546, 72], [546, 60]], false],
  ['funnel', [[456, 78], [458, 114], [494, 114], [496, 72]], false],
  ['bridge', [[506, 92], [506, 98], [534, 98], [538, 92]], false],
  ['sponsonA', [[96, 46], [96, 52], [142, 52], [142, 46]], false],
  ['sponsonF', [[650, 46], [650, 52], [698, 52], [698, 46]], false],
  ['fcs', [[512, 132], [512, 140], [528, 140], [528, 132]], true],
];
const LINES = [   // masts, yards, hangar stanchions: [id, [x1,y1], [x2,y2], lw]
  ['mast', [508, 98], [520, 132], 2], ['mast', [532, 98], [520, 132], 2], ['mast', [520, 140], [520, 156], 2], ['mast', [508, 148], [532, 148], 1.6],
  ['crane', [552, 60], [552, 74], 1.6],
];
export const STANCH = []; for (let x = 30; x <= 715; x += 34) STANCH.push(x);   // open hangar side: stanchions between the hangar deck and the flight deck
export const ELEV = [{ n: 1, x: 640, w: 46 }, { n: 2, x: 430, w: 46 }, { n: 3, x: 250, w: 46 }];   // elevators (APPROXIMATE positions)
export const GUNS5 = [104, 132, 660, 690];   // single 5-inch mounts on the near-side sponsons (schematic)
export const CARGO = {};
// hits (APPROXIMATE). Bombs: entry point on the flight deck, burst point inside (y). Torpedoes: below the waterline.
export const HITS = [
  { id: 'c1', x: 505, y: 6, w: 0, y0: -8, y1: 8, deck: true, label: 'BOMB · 8 MAY 1942', side: 'any' },
  { id: 'b1', x: 395, y: 52, w: 0, y0: 46, y1: 58, deck: true, label: 'BOMB 1 · FLIGHT DECK AFT', side: 'any' },
  { id: 'b2', x: 476, y: 40, w: 0, y0: 34, y1: 46, deck: true, label: 'BOMB 2 · FUNNEL UPTAKES', side: 'any' },
  { id: 'b3', x: 640, y: -4, w: 0, y0: -10, y1: 2, deck: true, label: 'BOMB 3 · FORWARD ELEVATOR', side: 'any' },
  { id: 't1', x: 420, y: -10, w: 34, y0: -20, y1: 0, label: 'TORPEDO 1 · PORT SIDE', side: 'port' },
  { id: 't2', x: 470, y: -10, w: 34, y0: -20, y1: 0, label: 'TORPEDO 2 · PORT SIDE', side: 'port' },
  { id: 's1', x: 440, y: -12, w: 36, y0: -22, y1: -2, label: 'TORPEDO · STARBOARD', side: 'starboard' },
  { id: 's2', x: 490, y: -12, w: 36, y0: -22, y1: -2, label: 'TORPEDO · STARBOARD', side: 'starboard' },
];
export const HOLE = HITS[4];
export const hit = (id) => HITS.find((h) => h.id === id) || HITS[0];

// a point transform with optional tilt (bow-down pitch, degrees, about pivot [px, py] in ship feet), roll (0..1 squashes heights
// as she rolls toward the viewer) and sink (feet the whole ship goes down). Mirrored for the port view.
export function xf(x0, y0, s, { tilt = 0, pivot = [400, 0], roll = 0, sink = 0 } = {}) {
  const dir = SIDE === 'port' ? -1 : 1;
  const a = dir * tilt * Math.PI / 180, ca = Math.cos(a), sa = Math.sin(a), rc = 1 - 0.45 * clamp(roll);
  const px = x0 + MX(pivot[0]) * s, py = y0 - pivot[1] * s;
  return ([x, y]) => { const sx = x0 + MX(x) * s, sy = y0 - y * rc * s; const dx = sx - px, dy = sy - py; return [px + dx * ca - dy * sa, py + dx * sa + dy * ca + sink * s]; };
}
export const pt = (x0, y0, s, x, y, o) => (o ? xf(x0, y0, s, o)([x, y]) : [x0 + MX(x) * s, y0 - y * s]);
export const sx = (x0, s, x) => x0 + MX(x) * s;   // screen x of ship x (honours the side)

// ---------------------------------------------------------------- side profile
// hl: a part id or list ('island', 'funnel', 'bridge', 'deck', 'elev1..3', 'hangar', 'guns5') drawn in red
export function profile(g, th, x0, y0, s, { k = 1, hl = 0, detail = true, water = true, a = 1, hlAlpha = 1, tilt = 0, pivot = [400, 0], roll = 0, sink = 0, fill = null } = {}) {
  const P = xf(x0, y0, s, { tilt, pivot, roll, sink });
  const H = new Set([].concat(hl || []).map(String));
  const red = (id) => H.has(id) || (id.startsWith('elev') && H.has('elevs'));
  g.save(); g.globalAlpha *= a; stroke(g, th, 2.6);
  if (water) { g.save(); g.globalAlpha *= 0.5 * clamp(k * 2); g.setLineDash([10, 10]); g.lineWidth = 1.5; g.shadowBlur = 0; g.beginPath(); g.moveTo(x0 - 60, y0); g.lineTo(x0 + (L + 60) * s, y0); g.stroke(); g.restore(); }
  if (fill && k >= 1) { g.save(); g.shadowBlur = 0; g.fillStyle = fill; for (const poly of [HULL, DECK]) { g.beginPath(); poly.map(P).forEach(([x, y], i) => (i ? g.lineTo(x, y) : g.moveTo(x, y))); g.closePath(); g.fill(); } g.restore(); }
  pline(g, HULL.map(P), k);
  g.save(); if (red('deck')) { stroke(g, th, 3.2, C.red); g.globalAlpha *= hlAlpha; } pline(g, DECK.map(P), clamp(k * 1.25), false); g.restore();
  if (detail && k > 0.5) {
    const d = clamp((k - 0.5) / 0.5); g.globalAlpha *= d; g.lineWidth = 2;
    const part = (id, fn) => { g.save(); if (red(id)) { stroke(g, th, 3, C.red); g.globalAlpha *= hlAlpha; } fn(); g.restore(); };
    for (const [id, pts, cl] of PARTS) part(id, () => pline(g, pts.map(P), 1, cl));
    for (const [id, a1, b1, lw] of LINES) part(id, () => { g.lineWidth = red(id) ? lw + 1 : lw; g.beginPath(); g.moveTo(...P(a1)); g.lineTo(...P(b1)); g.stroke(); });
    part('hangar', () => { g.lineWidth = red('hangar') ? 2.4 : 1.2; g.globalAlpha *= red('hangar') ? 1 : 0.55; for (const x of STANCH) { g.beginPath(); g.moveTo(...P([x, 30])); g.lineTo(...P([x, 56])); g.stroke(); } });
    for (const e of ELEV) part('elev' + e.n, () => { g.lineWidth = red('elev' + e.n) ? 3.4 : 1.6; g.beginPath(); g.moveTo(...P([e.x - e.w / 2, 63])); g.lineTo(...P([e.x + e.w / 2, 63])); g.stroke(); });
    for (const x of GUNS5) part('guns5', () => { g.lineWidth = 1.8; pline(g, [[x - 6, 52], [x - 5, 57], [x + 4, 57], [x + 6, 52]].map(P), 1); g.beginPath(); g.moveTo(...P([x + 4, 55.5])); g.lineTo(...P([x + (x > 400 ? 18 : -18) + 4, 58])); g.stroke(); });
    g.save(); g.shadowBlur = 0; g.fillStyle = th.line; g.globalAlpha *= 0.55; for (let x = 60; x < 700; x += 16) { const [px, py] = P([x, 22]); g.beginPath(); g.arc(px, py, Math.max(1.2, s * 0.5), 0, 7); g.fill(); } g.restore();
  }
  g.restore();
}
export function turretCentre(x0, y0, s) { return pt(x0, y0, s, 520, 90); }
// filled silhouette (horizon scenes): hull polygon + boxes [x0, x1, y0, y1] + masts [x, yBase, yTop] + lines [x1, y1, x2, y2]
export const SILHOUETTE = {
  hull: [[0, 0], [2, 20], [4, 30], [14, 56], [809, 60], [809, 56], [806, 44], [798, 22], [790, 0]],
  boxes: [[14, 809, 56, 60], [452, 546, 60, 72], [452, 470, 72, 78], [500, 542, 72, 92], [506, 534, 92, 98], [456, 495, 72, 114], [512, 528, 132, 140], [96, 142, 46, 52], [650, 698, 46, 52]],
  mast: [[520, 98, 156]],
  lines: [[508, 98, 520, 132], [532, 98, 520, 132], [508, 148, 532, 148]],
};

// ---------------------------------------------------------------- inboard cutaway (compartments APPROXIMATE, for explanation only)
export const ROOMS = [
  ['hangar', 'HANGAR', 30, 716, 30, 56],
  ['fwdmag', 'FORWARD MAGAZINES', 600, 690, -22, 4],
  ['avgas', 'AVIATION FUEL', 690, 730, -22, 4],
  ['boiler', 'BOILER ROOMS', 410, 520, -22, 12],
  ['engine', 'ENGINE ROOMS', 300, 410, -22, 12],
  ['aftmag', 'AFTER MAGAZINES', 150, 230, -22, 4],
  ['uptake', 'UPTAKES', 462, 492, 12, 56],
  ['berth', 'BERTHING / MESS DECKS', 230, 600, 12, 30],
];
export function cutaway(g, th, x0, y0, s, { k = 1, lit = {}, labels = {}, TX = null, fontPx = 30, flood = {}, only = null, o = null } = {}) {
  const P = xf(x0, y0, s, o || {});
  g.save(); stroke(g, th, 2);
  g.save(); g.setLineDash([5, 6]); g.lineWidth = 1.4; g.beginPath(); g.moveTo(...P([30, 4])); g.lineTo(...P([760, 4])); g.stroke(); g.restore();
  for (const [id, lab, a, b, c, d] of ROOMS) {
    if (only && !only.includes(id)) continue;
    const l = lit[id] || 0, fl = flood[id] || 0; const pa = P([a, d]), pb = P([b, c]); const px = Math.min(pa[0], pb[0]), py = Math.min(pa[1], pb[1]); const w = Math.abs(pb[0] - pa[0]), h = Math.abs(pb[1] - pa[1]);
    g.save(); g.globalAlpha *= clamp(k);
    if (fl > 0) { g.shadowBlur = 0; g.fillStyle = 'rgba(159,220,240,0.32)'; g.fillRect(px, py + h * (1 - fl), w, h * fl); }
    if (l > 0) { g.shadowBlur = 0; g.fillStyle = `rgba(217,87,43,${(0.55 * l).toFixed(3)})`; g.fillRect(px, py, w, h); }
    g.strokeStyle = l > 0.5 ? C.red : th.line; g.lineWidth = l > 0.5 ? 3 : 1.8; g.strokeRect(px, py, w, h);
    g.restore();
    const lb = labels[id]; if (lb && lb.a > 0) { g.save(); g.globalAlpha = lb.a; T(g, lb.text || lab, lb.x ?? (px + w / 2), lb.y ?? (py + h + 44), `700 ${fontPx}px IB`, lb.red ? C.red : th.text, 'center', TX); g.restore(); }
  }
  g.restore();
}
// a torpedo hole: a ragged red-outlined opening that tears open with k (0..1); id or explicit geometry
export function hole(g, x0, y0, s, k, { id = null, x = HOLE.x, w = HOLE.w, y0h = HOLE.y0, y1h = HOLE.y1, o = null } = {}) {
  if (k <= 0) return; if (id) { const h = hit(id); x = h.x; w = h.w || 30; y0h = h.y0; y1h = h.y1; }
  const [cx, cy] = pt(x0, y0, s, x, (y0h + y1h) / 2, o); const rx = (w / 2) * s * k, ry = ((y1h - y0h) / 2) * s * k;
  g.save(); g.beginPath(); for (let i = 0; i <= 28; i++) { const a = i / 28 * Math.PI * 2, j = 0.82 + 0.18 * Math.sin(i * 7.3) * Math.cos(i * 3.1); const px = cx + Math.cos(a) * rx * j, py = cy + Math.sin(a) * ry * j; i ? g.lineTo(px, py) : g.moveTo(px, py); }
  g.closePath(); g.fillStyle = 'rgba(5,13,24,0.92)'; g.fill(); g.strokeStyle = C.red; g.lineWidth = 4; g.shadowColor = C.red; g.shadowBlur = 16; g.stroke(); g.restore();
}
// a bomb's path from above the flight deck down to its burst point (red dashed line with an arrowhead, drawn with k 0..1), an entry
// ring on the flight deck (a ring, never an X) and a red burst at the end. id: a bomb hit ('c1', 'b1', 'b2', 'b3') or explicit x / bot.
export function through(g, x0, y0, s, k, { id = null, x = 476, top = 110, deck = 60, bot = 40, o = null, decks = null } = {}) {
  if (k <= 0) return; if (id) { const h = hit(id); x = h.x; bot = h.y; }
  const P = (yy) => pt(x0, y0, s, x, yy, o); const [px, ya] = P(top), [qx, yb] = P(bot), [, yd] = P(deck); const y = ya + (yb - ya) * k, xx = px + (qx - px) * k;
  g.save(); g.strokeStyle = C.red; g.fillStyle = C.red; g.lineWidth = 5; g.shadowColor = C.red; g.shadowBlur = 14; g.setLineDash([16, 10]);
  g.beginPath(); g.moveTo(px, ya); g.lineTo(xx, y); g.stroke(); g.setLineDash([]);
  if (k < 1) { g.beginPath(); g.moveTo(xx - 14, y - 22); g.lineTo(xx, y); g.lineTo(xx + 14, y - 22); g.stroke(); }
  if (y > yd) { g.lineWidth = 4; g.beginPath(); g.ellipse(px, yd, 18, 8, 0, 0, 7); g.stroke(); }
  if (decks) { g.setLineDash([]); g.shadowBlur = 0; decks.forEach((dy, i) => { const [, yy] = P(dy); if (y < yy) return; g.strokeStyle = '#CFE8F2'; g.lineWidth = 3; g.beginPath(); g.moveTo(px - 46, yy); g.lineTo(px - 18, yy); g.stroke(); g.fillStyle = '#CFE8F2'; g.font = '700 26px IB'; g.textAlign = 'right'; g.fillText(String(i + 1), px - 54, yy + 9); g.textAlign = 'left'; }); g.strokeStyle = C.red; g.fillStyle = C.red; g.lineWidth = 5; g.shadowBlur = 14; }
  if (k >= 1) { g.beginPath(); for (let i = 0; i <= 16; i++) { const a = i / 16 * Math.PI * 2, r = (i % 2 ? 9 : 20); const ex = qx + Math.cos(a) * r, ey = yb + Math.sin(a) * r; i ? g.lineTo(ex, ey) : g.moveTo(ex, ey); } g.closePath(); g.fillStyle = 'rgba(217,87,43,0.85)'; g.fill(); }
  g.restore();
}
// cross-section seen from astern (for the list): hull section, hangar, flight deck, island on the starboard (right-hand) side.
// Units in feet: z = feet from the centreline (+ = starboard, to the right when seen from astern), y = feet above the waterline.
export const SECTION = {
  hull: [[-41.5, 30], [-41.5, 4], [-40, -12], [-34, -22], [-22, -26], [22, -26], [34, -22], [40, -12], [41.5, 4], [41.5, 30]],
  deck: [[-54, 56], [54, 56], [54, 60], [-54, 60], [-54, 56]],
  hangar: [[-41.5, 30], [-41.5, 56], [41.5, 56], [41.5, 30]],
  island: [[34, 60], [34, 92], [50, 92], [50, 60]],
  stack: [[36, 92], [36, 114], [48, 114], [48, 92]],
  mast: [[42, 114], [42, 156]],
};
