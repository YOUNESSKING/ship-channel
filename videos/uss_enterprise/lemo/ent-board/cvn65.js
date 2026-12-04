// USS Enterprise (CVN-65) schematic drawings for the Fleet's End scene library (glowing cyan line art on navy).
// SCHEMATIC: proportions from published figures (1,123 ft overall, ~257 ft flight-deck width, angled deck to port,
// small island to starboard); positions of the 8 reactor plants are APPROXIMATE (drawn as 4 pairs along the centreline).
// Coordinates in feet: x = 0 at the stern, 1123 at the bow; y < 0 = port (up on screen), y > 0 = starboard.
export const L = 1123;
export const DECK = [[0, -78], [120, -92], [260, -122], [430, -136], [560, -128], [700, -104], [840, -82], [960, -70], [1060, -48], [1123, -12],
  [1123, 12], [1060, 46], [960, 68], [820, 84], [650, 96], [590, 124], [455, 124], [420, 100], [260, 102], [110, 96], [0, 82]];
export const ANGLED = [[[30, 40], [560, -92]], [[60, 75], [600, -60]]];            // angled landing deck edges
export const CATS = [[[1095, -26], [860, -40]], [[1095, 16], [860, 26]], [[640, -112], [440, -78]], [[650, -82], [450, -48]]];
export const ISLAND = [470, 100, 90, 22];                                              // x, y, w, h (starboard edge)
export const ELEV = [[[700, 96], [60, 22]], [[380, 100], [60, 22]], [[290, 100], [60, 22]], [[140, -118], [60, 22]]];
export const REACTORS = [[330, -22], [330, 22], [450, -22], [450, 22], [570, -22], [570, 22], [690, -22], [690, 22]];

// draw the plan view. g: 2D context; (x0, y0) = stern-centre point on screen; s = px per foot; k = draw-on progress 0..1
export function plan(g, x0, y0, s, { k = 1, color = '#9FDCF0', glow = true, lw = 2.5, detail = true } = {}) {
  const P = ([x, y]) => [x0 + x * s, y0 + y * s];
  g.save(); g.strokeStyle = color; g.lineWidth = lw; g.lineJoin = 'round'; g.lineCap = 'round';
  if (glow) { g.shadowColor = color; g.shadowBlur = 14; }
  // the outline draws on along its perimeter
  const pts = DECK.concat([DECK[0]]); let tot = 0; const seg = [];
  for (let i = 0; i < pts.length - 1; i++) { const [a, b] = [P(pts[i]), P(pts[i + 1])]; const d = Math.hypot(b[0] - a[0], b[1] - a[1]); seg.push([a, b, d]); tot += d; }
  let left = tot * k; g.beginPath(); g.moveTo(...seg[0][0]);
  for (const [a, b, d] of seg) { if (left <= 0) break; const f = Math.min(1, left / d); g.lineTo(a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f); left -= d; }
  g.stroke();
  if (detail && k > 0.6) {
    g.globalAlpha *= Math.min(1, (k - 0.6) / 0.4); g.lineWidth = lw * 0.6; g.shadowBlur = glow ? 8 : 0;
    for (const [a, b] of ANGLED) { g.beginPath(); g.moveTo(...P(a)); g.lineTo(...P(b)); g.stroke(); }
    for (const [a, b] of CATS) { g.beginPath(); g.moveTo(...P(a)); g.lineTo(...P(b)); g.stroke(); }
    const [ix, iy, iw, ih] = ISLAND; g.strokeRect(...P([ix, iy]), iw * s, ih * s);
    for (const [[ex, ey], [ew, eh]] of ELEV) g.strokeRect(...P([ex, ey]), ew * s, eh * s);
  }
  g.restore();
}

// one reactor marker (a ring with a core); a = 0..1 lit amount
export function reactor(g, x0, y0, s, i, a, color = '#D9572B') {
  if (a <= 0) return; const [x, y] = REACTORS[i]; const cx = x0 + x * s, cy = y0 + y * s, r = 15 * s * 1.6;
  g.save(); g.globalAlpha = Math.min(1, a); g.strokeStyle = color; g.fillStyle = color; g.shadowColor = color; g.shadowBlur = 22 * a;
  g.lineWidth = 2.5; g.beginPath(); g.arc(cx, cy, r * (1.6 - 0.6 * Math.min(1, a)), 0, Math.PI * 2); g.stroke();
  g.beginPath(); g.arc(cx, cy, r * 0.42, 0, Math.PI * 2); g.fill(); g.restore();
}

// navy drafting background with a faint 40 px grid
export function sheet(g, W = 1920, H = 1080) {
  const gr = g.createRadialGradient(W * 0.42, H * 0.45, 100, W * 0.47, H * 0.5, W * 0.7); gr.addColorStop(0, '#12304A'); gr.addColorStop(1, '#0B1A2C');
  g.fillStyle = gr; g.fillRect(0, 0, W, H); g.strokeStyle = 'rgba(159,220,240,0.07)'; g.lineWidth = 1;
  for (let x = 0; x < W; x += 40) { g.beginPath(); g.moveTo(x, 0); g.lineTo(x, H); g.stroke(); }
  for (let y = 0; y < H; y += 40) { g.beginPath(); g.moveTo(0, y); g.lineTo(W, y); g.stroke(); }
}

// query params: ?p=<json> (dur, timings, labels) so one page serves several shots
export function params(def) { try { return Object.assign({}, def, JSON.parse(new URLSearchParams(location.search).get('p') || '{}')); } catch (e) { return def; } }
export const clamp = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
export const seg = (t, a, b) => clamp((t - a) / (b - a));
export const eo = (x) => 1 - Math.pow(1 - x, 3);
