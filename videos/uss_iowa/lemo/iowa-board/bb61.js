// USS Iowa (BB-61) schematic drawings for the Fleet's End scene library (STYLE_LOCK_V6).
// SCHEMATIC: proportions from published figures (887 ft 3 in overall, 108 ft beam, three 16-inch/50 turrets, barbette ~37 ft
// across, 66 ft barrels). Positions of decks, flats and hoists inside the turret are APPROXIMATE (after the Navy / GAO turret
// diagrams), drawn for explanation, not traced from a plan.
// Two themes: 'line' = glowing cyan line art on a navy drafting grid; 'paper' = navy ink on paper (#F4F1EA), no glow.
// Red #D9572B is kept for the ONE point of a shot.
export const C = { navy: '#0B1A2C', navy2: '#12304A', abyss: '#050D18', cyan: '#9FDCF0', ice: '#CFE8F2', steel: '#7FA6BA', red: '#D9572B', paper: '#F4F1EA', ink: '#0B1A2C', inkSoft: '#5a6a78' };
export const L = 887;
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

// ---------------------------------------------------------------- side profile (x ft from the stern, y ft above the waterline)
export const HULL = [[0, 22], [0, 6], [12, -12], [45, -31], [90, -37], [815, -37], [848, -30], [862, -14], [866, 0], [887, 37], [840, 35], [760, 31], [650, 28], [500, 25], [300, 23.5], [150, 22.5], [0, 22]];
export const TURRETS = [
  { n: 1, x: 662, base: 29, len: 42, h: 11, dir: 1 },
  { n: 2, x: 590, base: 41, len: 42, h: 11, dir: 1 },
  { n: 3, x: 255, base: 24, len: 42, h: 11, dir: -1 },
];
const SUPER = [
  [[320, 24], [320, 38], [345, 38], [345, 48], [405, 48], [405, 38], [440, 38], [440, 26]],                    // aft superstructure
  [[456, 25], [456, 46], [470, 46], [470, 60], [515, 60], [515, 72], [528, 72], [528, 86], [552, 86], [552, 60], [565, 60], [565, 44], [575, 44], [575, 26]], // fwd superstructure / conning tower
];
const STACKS = [[[418, 48], [420, 92], [446, 92], [446, 48]], [[478, 60], [480, 100], [508, 100], [508, 60]]];
const MASTS = [[[392, 48], [396, 118]], [[534, 86], [538, 150]], [[520, 112], [552, 112]], [[380, 104], [410, 104]]];
export function turretGeom(t) { const x0 = t.x - t.len / 2, x1 = t.x + t.len / 2; const front = t.dir > 0 ? x1 : x0; return { x0, x1, front, top: t.base + t.h, gy: t.base + t.h * 0.45 }; }

// draw the profile. (x0,y0) = stern at the waterline; s = px per ft. k = draw-on 0..1. hl = turret number to highlight (red).
// gunsHl: index 0..2 (left, centre, right as seen in plan) of the highlighted gun barrel (the profile shows one barrel line per turret).
export function profile(g, th, x0, y0, s, { k = 1, hl = 0, detail = true, water = true, a = 1, hlAlpha = 1 } = {}) {
  const P = ([x, y]) => [x0 + x * s, y0 - y * s];
  g.save(); g.globalAlpha *= a; stroke(g, th, 2.6);
  if (water) { g.save(); g.globalAlpha *= 0.5 * clamp(k * 2); g.setLineDash([10, 10]); g.lineWidth = 1.5; g.shadowBlur = 0; g.beginPath(); g.moveTo(x0 - 60, y0); g.lineTo(x0 + (L + 60) * s, y0); g.stroke(); g.restore(); }
  pline(g, HULL.map(P), k);
  if (detail && k > 0.5) {
    const d = clamp((k - 0.5) / 0.5); g.globalAlpha *= d; g.lineWidth = 2;
    for (const sp of SUPER) pline(g, sp.map(P), 1);
    for (const sp of STACKS) pline(g, sp.map(P), 1);
    for (const [a1, b1] of MASTS) { g.beginPath(); g.moveTo(...P(a1)); g.lineTo(...P(b1)); g.stroke(); }
    for (const t of TURRETS) {
      const q = turretGeom(t), red = hl === t.n; g.save(); if (red) { stroke(g, th, 3, C.red); g.globalAlpha *= hlAlpha; }
      const back = t.dir > 0 ? q.x0 : q.x1;
      pline(g, [[back, t.base], [back, q.top - 2], [back + t.dir * 6, q.top], [q.front - t.dir * 4, q.top], [q.front, q.top - 4], [q.front, t.base]].map(P), 1);
      // barbette below the gun house (dashed)
      g.save(); g.setLineDash([6, 6]); g.lineWidth = 1.4; g.beginPath(); g.moveTo(...P([t.x - 18, t.base])); g.lineTo(...P([t.x - 18, -20])); g.moveTo(...P([t.x + 18, t.base])); g.lineTo(...P([t.x + 18, -20])); g.stroke(); g.restore();
      // the 66 ft barrel
      g.lineWidth = red ? 4 : 3; g.beginPath(); g.moveTo(...P([q.front, q.gy])); g.lineTo(...P([q.front + t.dir * 60, q.gy + 1.5])); g.stroke();
      g.restore();
    }
  }
  g.restore();
}
export function turretCentre(x0, y0, s, n) { const t = TURRETS[n - 1]; const q = turretGeom(t); return [x0 + t.x * s, y0 - (t.base + t.h / 2) * s]; }

// ---------------------------------------------------------------- turret cross-section (one gun's slice, gun pointing right)
// Coordinates in ft about the barbette axis: x right, y up from the main deck (0). Levels are APPROXIMATE.
export const LEVELS = [
  { id: 'house', name: 'GUN ROOM', y0: 0, y1: 12 },
  { id: 'pan', name: 'ELECTRICAL DECK', y0: -8, y1: 0 },
  { id: 'upper', name: 'UPPER SHELL DECK', y0: -16, y1: -8 },
  { id: 'lower', name: 'LOWER SHELL DECK', y0: -24, y1: -16 },
  { id: 'annular', name: 'POWDER FLAT', y0: -34, y1: -24 },
  { id: 'mag', name: 'POWDER MAGAZINES', y0: -46, y1: -34 },
];
export const R = 18.5;   // barbette radius (ft)
// draw. (cx, deckY) = barbette axis at main-deck level on screen; s = px/ft. lit: {levelId: alpha 0..1} red fill; k = draw-on.
// gun: barrel elevation in degrees; breechOpen 0..1; hoist: 0..1 position of a powder car on the hoist path (or -1)
export function turretSection(g, th, cx, deckY, s, { k = 1, lit = {}, labels = 1, gun = 2, hoist = -1, TX = null, labelSide = 'left', hoistPath = 1 } = {}) {
  const P = ([x, y]) => [cx + x * s, deckY - y * s];
  g.save(); stroke(g, th, 2.4);
  // lit levels first (fills)
  for (const lv of LEVELS) {
    const a = lit[lv.id] || 0; if (a <= 0) continue;
    g.save(); g.shadowBlur = 0; g.fillStyle = th.litFill || C.red; g.globalAlpha = (th.litFill ? 0.35 : 0.22) * a;
    if (lv.id === 'house') { const [x, y] = P([-26, 12]); g.fillRect(x, y, 56 * s, 12 * s); }
    else if (lv.id === 'mag') { let [x, y] = P([-R - 22, lv.y1]); g.fillRect(x, y, 22 * s, 12 * s); [x, y] = P([R, lv.y1]); g.fillRect(x, y, 22 * s, 12 * s); }
    else if (lv.id === 'annular') { let [x, y] = P([-R - 8, lv.y1]); g.fillRect(x, y, (2 * R + 16) * s, 10 * s); }
    else { const [x, y] = P([-R + 2, lv.y1]); g.fillRect(x, y, (2 * R - 4) * s, 8 * s); }
    g.restore();
  }
  // main deck line and hull side
  pline(g, [P([-46, 0]), P([-26, 0])], k); pline(g, [P([30, 0]), P([60, 0])], k);
  // gun house (armoured box, sloped face toward the muzzle)
  pline(g, [P([-26, 0]), P([-26, 10]), P([-22, 12]), P([22, 12]), P([30, 6.5]), P([30, 0]), P([-26, 0])], k);
  // barbette walls and the rotating structure (inner)
  pline(g, [P([-R, 0]), P([-R, -34])], k); pline(g, [P([R, 0]), P([R, -34])], k);
  g.save(); g.lineWidth = 1.5; g.globalAlpha *= 0.8;
  pline(g, [P([-R + 2, 0]), P([-R + 2, -24])], k); pline(g, [P([R - 2, 0]), P([R - 2, -24])], k);
  for (const y of [-8, -16, -24]) pline(g, [P([-R + 2, y]), P([R - 2, y])], k);
  pline(g, [P([-R - 8, -34]), P([R + 8, -34])], k); pline(g, [P([-R - 8, -24]), P([-R, -24])], k); pline(g, [P([R, -24]), P([R + 8, -24])], k);
  // magazines either side
  g.strokeRect(...P([-R - 22, -34]), 22 * s, 12 * s); g.strokeRect(...P([R, -34]), 22 * s, 12 * s);
  // powder bags in the magazines (small rounded rects)
  g.lineWidth = 1.1;
  for (const sx of [-R - 20, R + 2]) for (let r = 0; r < 2; r++) for (let c = 0; c < 4; c++) { const [x, y] = P([sx + c * 4.8 + 0.4, -36 - r * 5]); g.strokeRect(x, y, 4 * s, 3.4 * s); }
  // shells standing on the shell decks
  for (const y of [-16, -24]) for (let i = 0; i < 6; i++) { const xx = -R + 4 + i * 2.2; const [x, yy] = P([xx, y + 6.5]); g.strokeRect(x, yy, 1.4 * s, 6 * s); }
  g.restore();
  // the gun: trunnion at (6, 6); breech end inside the house at (-14); barrel out to the right
  const el = gun * Math.PI / 180, tx = 6, ty = 6.2;
  const bp = (u, v) => P([tx + u * Math.cos(el) - v * Math.sin(el), ty + u * Math.sin(el) + v * Math.cos(el)]);
  g.save(); g.lineWidth = 2.6;
  pline(g, [bp(-20, 1.9), bp(-20, -1.9), bp(24, -1.9), bp(90, -1.0), bp(90, 1.0), bp(24, 1.9), bp(-20, 1.9)], k);
  g.restore();
  // hoist paths (powder: centre, from the powder flat up to the breech)
  if (hoistPath > 0) {
    g.save(); g.setLineDash([8, 8]); g.lineWidth = 1.6; g.globalAlpha *= hoistPath * clamp((k - 0.5) * 2);
    pline(g, [P([-6, -29]), P([-6, -2]), P([-14, 3])], 1); g.restore();
  }
  if (hoist >= 0) { const path = [[-6, -29], [-6, -2], [-14, 3]]; const q = hoist * 2; const i = Math.min(1, Math.floor(q)); const f = q - i; const p = [lerp(path[i][0], path[i + 1][0], f), lerp(path[i][1], path[i + 1][1], f)];
    const [x, y] = P(p); g.save(); g.fillStyle = C.red; g.shadowColor = C.red; g.shadowBlur = th.glow ? 18 : 0; g.fillRect(x - 2.6 * s, y - 2 * s, 5.2 * s, 4 * s); g.restore(); }
  // labels
  if (labels > 0) {
    g.save(); g.globalAlpha *= labels; g.shadowBlur = 0;
    for (const lv of LEVELS) {
      const ym = (lv.y0 + lv.y1) / 2, red = (lit[lv.id] || 0) > 0.5; const lx = labelSide === 'left' ? -R - 26 : R + 26;
      const [x, y] = P([lv.id === 'mag' ? (labelSide === 'left' ? -R - 24 : R + 24) : lx, ym]);
      g.strokeStyle = red ? C.red : th.soft; g.lineWidth = 1.2; g.beginPath(); g.moveTo(x, y); g.lineTo(...P([labelSide === 'left' ? -R : R, ym])); g.stroke();
      T(g, lv.name, labelSide === 'left' ? x - 12 : x + 12, y + 10, '500 30px JM', red ? C.red : th.text, labelSide === 'left' ? 'right' : 'left', TX);
    }
    g.restore();
  }
  g.restore();
}

// ---------------------------------------------------------------- the breech, close-up (gun bore horizontal, muzzle to the right)
// x in inches from the breech face (0) toward the muzzle; screen: x0 + x * s. Bag/shell sizes from the Navy 16-inch figures (approx.).
export function breech(g, th, x0, yc, s, { shellAt = 74, bags = 5, bagLen = 30, bagGap = 0, bagPush = 0, ramX = -60, open = 1, k = 1, flash = 0, TX = null } = {}) {
  const P = (x, y) => [x0 + x * s, yc - y * s];
  g.save(); stroke(g, th, 2.6);
  // chamber (wider) then the bore (16 in) to the right edge
  const ch = 10.5, bore = 8; const xEnd = (1920 - x0) / s + 10;
  pline(g, [P(0, ch), P(205, ch), P(215, bore), P(xEnd, bore)], k); pline(g, [P(0, -ch), P(205, -ch), P(215, -bore), P(xEnd, -bore)], k);
  // gun body outline
  g.save(); g.lineWidth = 1.6; g.globalAlpha *= 0.7; pline(g, [P(0, 28), P(260, 28), P(xEnd, 20)], k); pline(g, [P(0, -28), P(260, -28), P(xEnd, -20)], k); pline(g, [P(0, -28), P(0, -ch)], k); pline(g, [P(0, 28), P(0, ch)], k); g.restore();
  // breech plug (swings down when open)
  g.save(); g.lineWidth = 2.2; if (open > 0.5) { const [px, py] = P(-20, -30); g.strokeRect(px, py, 18 * s, 2 * ch * s); g.setLineDash([5, 6]); g.beginPath(); g.moveTo(...P(-2, -ch)); g.lineTo(px + 18 * s, py); g.stroke(); } else { const [px, py] = P(-18, ch); g.strokeRect(px, py, 18 * s, 2 * ch * s); } g.restore();
  // shell: base at shellAt, length 72 in, nose to the right
  const sb = shellAt, sl = 72;
  pline(g, [P(sb, -bore + 0.4), P(sb + sl * 0.62, -bore + 0.4), P(sb + sl, 0), P(sb + sl * 0.62, bore - 0.4), P(sb, bore - 0.4), P(sb, -bore + 0.4)], k);
  { const [lx, ly] = P(sb + sl * 0.5, 0); g.save(); g.strokeStyle = th.soft; g.lineWidth = 1.5; g.beginPath(); g.moveTo(lx, ly - 4 * s); g.lineTo(lx, ly - 36 * s); g.stroke(); g.restore(); T(g, 'SHELL', lx, ly - 40 * s, '500 32px JM', th.text, 'center', TX); }
  // powder bags: 5 cylinders behind the shell; bagPush moves them (and the rammer) forward
  for (let i = 0; i < bags; i++) {
    const xb = sb - (i + 1) * (bagLen + bagGap) + bagPush; const r = 7.6;
    g.save(); g.fillStyle = th.name === 'paper' ? 'rgba(11,26,44,0.08)' : 'rgba(159,220,240,0.10)'; g.lineWidth = 2;
    const [ax, ay] = P(xb, r); g.fillRect(ax, ay, bagLen * s, 2 * r * s); g.strokeRect(ax, ay, bagLen * s, 2 * r * s);
    // red igniter pad on the aft end of each bag
    g.fillStyle = C.red; g.shadowBlur = 0; const [ix, iy] = P(xb, r * 0.55); g.fillRect(ix, iy, 2.2 * s, r * 1.1 * s); g.restore();
  }
  // rammer head + chain
  const rx = ramX; g.save(); g.lineWidth = 2.4; const [rhx, rhy] = P(rx - 6, 6); g.strokeRect(rhx, rhy, 6 * s, 12 * s);
  g.setLineDash([4, 5]); g.beginPath(); g.moveTo(...P(rx - 6, 0)); g.lineTo(...P(-400, 0)); g.stroke(); g.restore();
  if (flash > 0) { const fx = sb - 4; const [cx, cy] = P(fx, 0); const gr = g.createRadialGradient(cx, cy, 0, cx, cy, 380 * flash); gr.addColorStop(0, 'rgba(244,241,234,0.95)'); gr.addColorStop(0.25, 'rgba(217,87,43,0.85)'); gr.addColorStop(1, 'rgba(217,87,43,0)'); g.save(); g.shadowBlur = 0; g.fillStyle = gr; g.fillRect(0, 0, 1920, 1080); g.restore(); }
  g.restore();
}
