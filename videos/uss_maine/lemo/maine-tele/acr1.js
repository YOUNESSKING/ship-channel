// USS Maine (1889, ACR-1 / second-class battleship) schematic drawings for the Fleet's End scene library (STYLE_LOCK_V6).
// SCHEMATIC: proportions from published figures (324 ft overall, 57 ft beam, ~21.5 ft draught; two twin 10-inch turrets en echelon,
// forward turret to starboard, after turret to port; two funnels; two military masts with fighting tops; ram bow). Positions of
// magazines, coal bunkers, boilers and engines are APPROXIMATE (after the 1898/1911 board plans and Rickover 1976), drawn for
// explanation, not traced from a plan. x = feet from the stern, y = feet above the waterline.
// Themes: 'line' = glowing cyan line art on a navy drafting grid; 'paper' = navy ink on paper. Red #D9572B = the ONE point.
export const C = { navy: '#0B1A2C', navy2: '#12304A', abyss: '#050D18', cyan: '#9FDCF0', ice: '#CFE8F2', steel: '#7FA6BA', red: '#D9572B', paper: '#F4F1EA', ink: '#0B1A2C', inkSoft: '#5a6a78' };
export const L = 324;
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


// ---------------------------------------------------------------- side profile
export const HULL = [[0, 13], [0, 4], [8, -9], [30, -19], [60, -21.5], [296, -21.5], [314, -18], [325, -10], [321, 0], [316, 17], [230, 17], [222, 14], [0, 13]];
export const TURRETS = [
  { n: 1, x: 196, base: 14, len: 26, h: 9, dir: 1, name: 'FORWARD TURRET' },
  { n: 2, x: 118, base: 13, len: 26, h: 9, dir: -1, name: 'AFTER TURRET' },
];
const SUPER = [
  [[100, 13], [100, 22], [214, 22], [214, 14]],                                  // midships superstructure / flying deck
  [[238, 17], [238, 26], [246, 26], [246, 31], [260, 31], [260, 26], [266, 26], [266, 17]],   // bridge and conning tower
  [[40, 13], [40, 19], [70, 19], [70, 13]],                                       // after deckhouse
];
const STACKS = [[[140, 22], [141, 60], [152, 60], [153, 22]], [[168, 22], [169, 60], [180, 60], [181, 22]]];
const MASTS = [[[252, 31], [254, 100]], [[80, 19], [82, 92]], [[240, 68], [266, 68]], [[70, 62], [92, 62]]];
const TOPS = [[[244, 62], [244, 70], [264, 70], [264, 62], [244, 62]], [[73, 56], [73, 64], [91, 64], [91, 56], [73, 56]]];
export function turretGeom(t) { const x0 = t.x - t.len / 2, x1 = t.x + t.len / 2; const front = t.dir > 0 ? x1 : x0; return { x0, x1, front, top: t.base + t.h, gy: t.base + t.h * 0.5 }; }
export function profile(g, th, x0, y0, s, { k = 1, hl = 0, detail = true, water = true, a = 1, hlAlpha = 1, cutFrom = null } = {}) {
  const P = ([x, y]) => [x0 + x * s, y0 - y * s];
  g.save(); g.globalAlpha *= a; stroke(g, th, 2.6);
  if (water) { g.save(); g.globalAlpha *= 0.5 * clamp(k * 2); g.setLineDash([10, 10]); g.lineWidth = 1.5; g.shadowBlur = 0; g.beginPath(); g.moveTo(x0 - 60, y0); g.lineTo(x0 + (L + 60) * s, y0); g.stroke(); g.restore(); }
  pline(g, HULL.map(P), k);
  if (detail && k > 0.5) {
    const d = clamp((k - 0.5) / 0.5); g.globalAlpha *= d; g.lineWidth = 2;
    for (const sp of SUPER) pline(g, sp.map(P), 1);
    for (const sp of STACKS) pline(g, sp.map(P), 1);
    for (const sp of TOPS) pline(g, sp.map(P), 1);
    for (const [a1, b1] of MASTS) { g.beginPath(); g.moveTo(...P(a1)); g.lineTo(...P(b1)); g.stroke(); }
    for (const t of TURRETS) {
      const q = turretGeom(t), red = hl === t.n; g.save(); if (red) { stroke(g, th, 3, C.red); g.globalAlpha *= hlAlpha; }
      pline(g, [[q.x0, t.base], [q.x0, q.top - 2], [q.x0 + 3, q.top], [q.x1 - 3, q.top], [q.x1, q.top - 2], [q.x1, t.base]].map(P), 1);
      g.lineWidth = red ? 4 : 3; for (const dy of [-1.2, 1.2]) { g.beginPath(); g.moveTo(...P([q.front, q.gy + dy])); g.lineTo(...P([q.front + t.dir * 30, q.gy + dy])); g.stroke(); }
      g.restore();
    }
  }
  g.restore();
}
export function turretCentre(x0, y0, s, n) { const t = TURRETS[n - 1]; return [x0 + t.x * s, y0 - (t.base + t.h / 2) * s]; }
export const pt = (x0, y0, s, x, y) => [x0 + x * s, y0 - y * s];

// ---------------------------------------------------------------- inboard cutaway (below the waterline, forward half matters)
// compartments [id, label, x0, x1, y0, y1]; APPROXIMATE after Rickover 1976 (coal bunker A-16 against the reserve 6-inch magazine).
export const ROOMS = [
  ['mag10', '10-INCH MAGAZINE', 222, 262, -20, -6],
  ['mag6', '6-INCH RESERVE MAGAZINE', 200, 222, -20, -6],
  ['a16', 'COAL BUNKER A-16', 184, 200, -20, 8],
  ['boil', 'BOILER ROOMS', 120, 184, -20, 8],
  ['eng', 'ENGINE ROOMS', 62, 120, -20, 8],
  ['aft', 'AFTER MAGAZINES', 30, 62, -18, -4],
];
// frames are numbered from the bow, about 4 ft apart: frame 18 ~ x 252, frames 28-31 ~ x 200-212 (1898 / 1911 boards)
export function cutaway(g, th, x0, y0, s, { k = 1, lit = {}, labels = {}, TX = null, fontPx = 30 } = {}) {
  const P = ([x, y]) => [x0 + x * s, y0 - y * s];
  g.save(); stroke(g, th, 2);
  g.save(); g.setLineDash([5, 6]); g.lineWidth = 1.4; g.beginPath(); g.moveTo(...P([20, -6])); g.lineTo(...P([300, -6])); g.stroke(); g.restore();   // a deck line
  for (const [id, lab, a, b, c, d] of ROOMS) {
    const l = lit[id] || 0; const [px, py] = P([a, d]); const w = (b - a) * s, h = (d - c) * s;
    g.save(); g.globalAlpha *= clamp(k);
    if (l > 0) { g.shadowBlur = 0; g.fillStyle = `rgba(217,87,43,${(0.55 * l).toFixed(3)})`; g.fillRect(px, py, w, h); }
    g.strokeStyle = l > 0.5 ? C.red : th.line; g.lineWidth = l > 0.5 ? 3 : 1.8; g.strokeRect(px, py, w, h);
    g.restore();
    const lb = labels[id]; if (lb && lb.a > 0) { g.save(); g.globalAlpha = lb.a; T(g, lb.text || lab, lb.x ?? (px + w / 2), lb.y ?? (py + h + 44), `700 ${fontPx}px IB`, lb.red ? C.red : th.text, 'center', TX); g.restore(); }
  }
  g.restore();
}
