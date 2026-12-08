// USS Indianapolis (CA-35, Portland-class heavy cruiser, 1945 configuration) schematic drawings for the Fleet's End scene library
// (STYLE_LOCK_V6). SCHEMATIC: proportions from published figures (610 ft overall, 66 ft beam, ~24 ft draught); three triple 8-inch
// turrets (two forward, No. 2 superfiring, one aft), bridge and tripod foremast, two funnels amidships, aircraft catapult, crane and
// hangar abaft the funnels, single 5-inch guns on the boat deck, mainmast aft. NOT traced from a plan: shapes are simplified for
// explanation. Compartment, hit and cargo positions are APPROXIMATE, after published accounts (torpedo 1 tore away part of the
// starboard bow; torpedo 2 struck further aft, amidships-forward under the forward part of the bridge / No. 1 funnel area, near a
// fuel tank and a powder magazine; the kamikaze of 31 March 1945 struck her PORT quarter, aft, i.e. the hidden side in this view; the crate was lashed in the hangar, the
// canister bolted down in an officer's cabin).
// x = feet from the stern, y = feet above the waterline. Drawn as seen from STARBOARD (bow to the RIGHT): screen x = x0 + x * s.
// Themes: 'line' = glowing cyan line art on a navy drafting grid; 'paper' = navy ink on paper. Red #D9572B = the ONE point.
export const C = { navy: '#0B1A2C', navy2: '#12304A', abyss: '#050D18', cyan: '#9FDCF0', ice: '#CFE8F2', steel: '#7FA6BA', red: '#D9572B', paper: '#F4F1EA', ink: '#0B1A2C', inkSoft: '#5a6a78' };
export const L = 610, BEAM = 66, DRAUGHT = 24;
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

// ---------------------------------------------------------------- geometry (starboard side: bow to the RIGHT)
// hull: quarterdeck aft (freeboard ~18 ft), forecastle break at x 200, sheer up to a raked stem, flat keel at -24 ft (draught)
export const HULL = [[0, 17], [200, 18], [200, 27], [400, 28], [520, 30], [590, 33], [610, 35], [604, 10], [598, -8], [588, -20], [572, -24],
  [90, -24], [45, -21], [18, -12], [4, -2], [0, 8], [0, 17]];
const tur = (xc, base, len, h, dir) => [[xc - len / 2, base], [xc - len / 2 + (dir < 0 ? 5 : 2), base + h], [xc + len / 2 - (dir > 0 ? 5 : 2), base + h], [xc + len / 2, base]];
// turrets: n, centre x, barbette foot, barbette top (turret base), turret height, length, dir (+1 guns to the bow, -1 to the stern)
export const TURRETS = [
  { n: 1, x: 495, foot: 30, base: 33, h: 10, len: 32, dir: 1, name: 'TURRET 1' },
  { n: 2, x: 452, foot: 28, base: 42, h: 10, len: 32, dir: 1, name: 'TURRET 2' },
  { n: 3, x: 140, foot: 18, base: 22, h: 10, len: 32, dir: -1, name: 'TURRET 3' },
];
export function turretGeom(t) { const x0 = t.x - t.len / 2, x1 = t.x + t.len / 2; const front = t.dir > 0 ? x1 : x0; return { x0, x1, front, top: t.base + t.h, gy: t.base + t.h * 0.5 }; }
// parts: [id, points, closed]
const PARTS = [
  ['bridge', [[365, 28], [365, 48], [371, 48], [371, 58], [378, 58], [378, 66], [404, 66], [408, 58], [413, 48], [413, 28]], false],
  ['deckhouse', [[248, 27], [248, 40], [365, 40]], false],
  ['funnel1', [[330, 40], [327, 82], [345, 82], [348, 40]], false],
  ['funnel2', [[288, 40], [285, 80], [303, 80], [306, 40]], false],
  ['hangar', [[210, 27], [210, 45], [248, 45], [248, 40]], false],
  ['aftdh', [[168, 18], [168, 36], [176, 38], [210, 38]], false],
  ['fcs', [[383, 106], [383, 116], [397, 116], [397, 106]], true],
  ['mtop', [[199, 96], [199, 101], [207, 101], [207, 96]], true],
];
const LINES = [   // masts, crane, catapult, yards: [id, [x1,y1], [x2,y2], lw]
  ['mast', [378, 66], [390, 106], 2], ['mast', [402, 66], [390, 106], 2], ['mast', [390, 116], [390, 130], 2], ['mast', [381, 122], [399, 122], 1.6],
  ['mainmast', [196, 45], [203, 96], 2], ['mainmast', [210, 45], [203, 96], 2], ['mainmast', [203, 101], [203, 110], 2],
  ['crane', [258, 40], [258, 66], 2], ['crane', [258, 64], [234, 54], 1.6],
  ['catapult', [232, 47], [272, 49], 2.4], ['catapult', [252, 40], [252, 48], 1.6],
];
export const GUNS5 = [356, 316, 270];   // single 5-inch mounts on the boat deck (schematic: three shown on this side)
export const CARGO = { crate: { x: 228, y: 33, label: 'A WOODEN CRATE · HANGAR DECK' }, canister: { x: 385, y: 21, label: "A LEAD-LINED CANISTER · OFFICER'S CABIN" } };
// torpedo hits (APPROXIMATE): t1 at the bow (about frame 10), t2 further aft, under the forward part of the bridge (fuel tank + magazine)
export const HITS = [
  { id: 't1', x: 570, y: -8, w: 38, y0: -18, y1: 4, label: 'TORPEDO 1 · BOW' },
  { id: 't2', x: 398, y: -10, w: 30, y0: -20, y1: 0, label: 'TORPEDO 2' },
];
export const HOLE = HITS[1];
export const hit = (id) => HITS.find((h) => h.id === id) || HITS[0];

// a point transform with optional tilt (bow-down pitch, degrees, about pivot [px, py] in ship feet), roll (0..1 squashes heights
// as she rolls toward the viewer) and sink (feet the whole ship goes down)
export function xf(x0, y0, s, { tilt = 0, pivot = [330, 0], roll = 0, sink = 0 } = {}) {
  const a = tilt * Math.PI / 180, ca = Math.cos(a), sa = Math.sin(a), rc = 1 - 0.45 * clamp(roll);
  const px = x0 + pivot[0] * s, py = y0 - pivot[1] * s;
  return ([x, y]) => { const sx = x0 + x * s, sy = y0 - y * rc * s; const dx = sx - px, dy = sy - py; return [px + dx * ca - dy * sa, py + dx * sa + dy * ca + sink * s]; };
}
export const pt = (x0, y0, s, x, y, o) => (o ? xf(x0, y0, s, o)([x, y]) : [x0 + x * s, y0 - y * s]);   // starboard view: bow to the RIGHT

// ---------------------------------------------------------------- side profile
// hl: a part id or list ('turrets', 'turret1', 'funnels', 'hangar', 'bridge', 'catapult', 'guns5') drawn in red
export function profile(g, th, x0, y0, s, { k = 1, hl = 0, detail = true, water = true, a = 1, hlAlpha = 1, tilt = 0, pivot = [330, 0], roll = 0, sink = 0, fill = null } = {}) {
  const P = xf(x0, y0, s, { tilt, pivot, roll, sink });
  const H = new Set([].concat(hl || []).map(String));
  const red = (id) => H.has(id) || (id.startsWith('turret') && H.has('turrets')) || (id.startsWith('funnel') && H.has('funnels'));
  g.save(); g.globalAlpha *= a; stroke(g, th, 2.6);
  if (water) { g.save(); g.globalAlpha *= 0.5 * clamp(k * 2); g.setLineDash([10, 10]); g.lineWidth = 1.5; g.shadowBlur = 0; g.beginPath(); g.moveTo(x0 - 60, y0); g.lineTo(x0 + (L + 60) * s, y0); g.stroke(); g.restore(); }
  if (fill && k >= 1) { g.save(); g.shadowBlur = 0; g.fillStyle = fill; g.beginPath(); HULL.map(P).forEach(([x, y], i) => (i ? g.lineTo(x, y) : g.moveTo(x, y))); g.closePath(); g.fill(); g.restore(); }
  pline(g, HULL.map(P), k);
  if (detail && k > 0.5) {
    const d = clamp((k - 0.5) / 0.5); g.globalAlpha *= d; g.lineWidth = 2;
    const part = (id, fn) => { g.save(); if (red(id)) { stroke(g, th, 3, C.red); g.globalAlpha *= hlAlpha; } fn(); g.restore(); };
    for (const [id, pts, cl] of PARTS) part(id, () => pline(g, pts.map(P), 1, cl));
    for (const [id, a1, b1, lw] of LINES) part(id, () => { g.lineWidth = red(id) ? lw + 1 : lw; g.beginPath(); g.moveTo(...P(a1)); g.lineTo(...P(b1)); g.stroke(); });
    for (const t of TURRETS) part('turret' + t.n, () => {
      g.lineWidth = 2; pline(g, [[t.x - t.len / 2 + 4, t.foot], [t.x - t.len / 2 + 4, t.base], [t.x + t.len / 2 - 4, t.base], [t.x + t.len / 2 - 4, t.foot]].map(P), 1);
      pline(g, tur(t.x, t.base, t.len, t.h, t.dir).map(P), 1, true);
      const gx = t.x + t.dir * (t.len / 2 - 3), gy = t.base + t.h * 0.5; g.lineWidth = red('turret' + t.n) ? 3.4 : 2.6;
      for (const dy of [-1.2, 1.2]) { g.beginPath(); g.moveTo(...P([gx, gy + dy])); g.lineTo(...P([gx + t.dir * 34, gy + dy + 0.8])); g.stroke(); }
    });
    for (const x of GUNS5) part('guns5', () => { g.lineWidth = 1.8; pline(g, [[x - 5, 40], [x - 4, 45], [x + 3, 45], [x + 5, 40]].map(P), 1); g.beginPath(); g.moveTo(...P([x + 3, 43.5])); g.lineTo(...P([x + 15, 47])); g.stroke(); });
    // portholes along the forecastle (a quiet row of dots, sets the scale)
    g.save(); g.shadowBlur = 0; g.fillStyle = th.line; g.globalAlpha *= 0.55; for (let x = 215; x < 560; x += 14) { const [px, py] = P([x, 21 + (x - 215) * 0.012]); g.beginPath(); g.arc(px, py, Math.max(1.2, s * 0.6), 0, 7); g.fill(); } g.restore();
  }
  g.restore();
}
export function turretCentre(x0, y0, s, n = 1) { const t = TURRETS.find((q) => q.n === n) || TURRETS[0]; return [x0 + t.x * s, y0 - (t.base + t.h / 2) * s]; }
// filled silhouette (horizon scenes): hull polygon + boxes [x0, x1, y0, y1] + masts [x, yBase, yTop] + lines [x1, y1, x2, y2]
export const SILHOUETTE = {
  hull: [[0, 0], [0, 17], [200, 18], [200, 27], [400, 28], [520, 30], [590, 33], [610, 35], [604, 10], [603, 0]],
  boxes: [[365, 413, 27, 48], [371, 408, 48, 58], [378, 404, 58, 66], [248, 365, 27, 40], [329, 347, 40, 82], [287, 305, 40, 80], [210, 248, 27, 45],
    [168, 210, 18, 37], [482, 508, 30, 42], [442, 468, 28, 50], [127, 153, 18, 31], [383, 397, 106, 116]],
  mast: [[390, 60, 130], [203, 45, 110]],
  lines: [[378, 66, 390, 106], [402, 66, 390, 106], [196, 45, 203, 96], [210, 45, 203, 96], [507, 37.5, 543, 38.3], [467, 45.5, 503, 46.3], [127, 26.5, 93, 27.3], [258, 40, 258, 66], [258, 64, 234, 54]],
};

// ---------------------------------------------------------------- inboard cutaway (starboard; compartments APPROXIMATE)
// [id, label, x0, x1, y0, y1]. Positions are approximate, drawn for explanation after published descriptions, not from a plan.
export const ROOMS = [
  ['bow', 'BOW COMPARTMENTS', 540, 592, -16, 24],
  ['berth', 'FORWARD BERTHING', 445, 540, 4, 26],
  ['fuel', 'FUEL TANKS', 515, 540, -21, 2],
  ['mag', 'FORWARD MAGAZINES', 414, 515, -21, 2],
  ['fuel2', 'FUEL TANKS', 378, 414, -21, 2],
  ['boiler', 'BOILER ROOMS', 300, 378, -21, 10],
  ['engine', 'ENGINE ROOMS', 200, 300, -21, 10],
  ['magaft', 'AFTER MAGAZINE', 112, 168, -19, 2],
  ['cabin', "OFFICER'S CABIN", 375, 395, 16, 26],
  ['hangar', 'HANGAR', 210, 248, 27, 45],
];
export function cutaway(g, th, x0, y0, s, { k = 1, lit = {}, labels = {}, TX = null, fontPx = 30, flood = {}, only = null, o = null } = {}) {
  const P = o ? xf(x0, y0, s, o) : ([x, y]) => [x0 + x * s, y0 - y * s];
  g.save(); stroke(g, th, 2);
  g.save(); g.setLineDash([5, 6]); g.lineWidth = 1.4; g.beginPath(); g.moveTo(...P([20, 2])); g.lineTo(...P([590, 2])); g.stroke(); g.restore();
  for (const [id, lab, a, b, c, d] of ROOMS) {
    if (only && !only.includes(id)) continue;
    const l = lit[id] || 0, fl = flood[id] || 0; const [px, py] = P([a, d]); const w = (b - a) * s, h = (d - c) * s;
    g.save(); g.globalAlpha *= clamp(k);
    if (fl > 0) { g.shadowBlur = 0; g.fillStyle = 'rgba(159,220,240,0.32)'; g.fillRect(px, py + h * (1 - fl), w, h * fl); }
    if (l > 0) { g.shadowBlur = 0; g.fillStyle = `rgba(217,87,43,${(0.55 * l).toFixed(3)})`; g.fillRect(px, py, w, h); }
    g.strokeStyle = l > 0.5 ? C.red : th.line; g.lineWidth = l > 0.5 ? 3 : 1.8; g.strokeRect(px, py, w, h);
    g.restore();
    const lb = labels[id]; if (lb && lb.a > 0) { g.save(); g.globalAlpha = lb.a; T(g, lb.text || lab, lb.x ?? (px + w / 2), lb.y ?? (py + h + 44), `700 ${fontPx}px IB`, lb.red ? C.red : th.text, 'center', TX); g.restore(); }
  }
  g.restore();
}
// a torpedo hole: a ragged red-outlined opening that tears open with k (0..1); id 't1' | 't2' or explicit geometry
export function hole(g, x0, y0, s, k, { id = null, x = HOLE.x, w = HOLE.w, y0h = HOLE.y0, y1h = HOLE.y1, o = null } = {}) {
  if (k <= 0) return; if (id) { const h = hit(id); x = h.x; w = h.w; y0h = h.y0; y1h = h.y1; }
  const [cx, cy] = pt(x0, y0, s, x, (y0h + y1h) / 2, o); const rx = (w / 2) * s * k, ry = ((y1h - y0h) / 2) * s * k;
  g.save(); g.beginPath(); for (let i = 0; i <= 28; i++) { const a = i / 28 * Math.PI * 2, j = 0.82 + 0.18 * Math.sin(i * 7.3) * Math.cos(i * 3.1); const px = cx + Math.cos(a) * rx * j, py = cy + Math.sin(a) * ry * j; i ? g.lineTo(px, py) : g.moveTo(px, py); }
  g.closePath(); g.fillStyle = 'rgba(5,13,24,0.92)'; g.fill(); g.strokeStyle = C.red; g.lineWidth = 4; g.shadowColor = C.red; g.shadowBlur = 16; g.stroke(); g.restore();
}
// a bomb's path straight down through the hull (kamikaze, 31 Mar 1945; POSITION APPROXIMATE): a red dashed line from above the
// deck to below the keel with an arrowhead, drawn with k (0..1); an entry ring on the deck (a ring, never an X: respect rule). The hit
// was on her PORT quarter, aft: in this starboard view it is on the hidden side, so labels must say so.
export function through(g, x0, y0, s, k, { x = 80, top = 60, deck = 18, bot = -46 } = {}) {
  if (k <= 0) return; const [px, ya] = pt(x0, y0, s, x, top), [, yb] = pt(x0, y0, s, x, bot), [, yd] = pt(x0, y0, s, x, deck); const y = ya + (yb - ya) * k;
  g.save(); g.strokeStyle = C.red; g.fillStyle = C.red; g.lineWidth = 5; g.shadowColor = C.red; g.shadowBlur = 14; g.setLineDash([16, 10]);
  g.beginPath(); g.moveTo(px, ya); g.lineTo(px, y); g.stroke(); g.setLineDash([]);
  g.beginPath(); g.moveTo(px - 14, y - 22); g.lineTo(px, y); g.lineTo(px + 14, y - 22); g.stroke();
  if (y > yd) { g.lineWidth = 4; g.setLineDash([]); g.beginPath(); g.ellipse(px, yd, 18, 8, 0, 0, 7); g.stroke(); }
  g.restore();
}
