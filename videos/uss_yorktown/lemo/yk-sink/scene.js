// ANIMATION · SCHEMATIC: the sinking as a 12-minute timeline. The starboard profile (bow right) sits on a dark sea; two torpedo holes
// open at minute 0; a clock bar 0 -> 12 MIN fills along the bottom while she settles, rolls (heights squash toward the viewer), goes
// bow-down with the stern rising, and slides under; at 12 MIN she is gone. Captions land on their minutes. No people, no wreckage.
// Params: dur, theme ('line'|'paper'), title, kicker, t0, t1 (seconds: the 12 minutes run from t0 to t1), minutes (12), clock0 ('00:14', the clock at minute 0,
// or '' for none), labels [{min, text, sub, red, short (a small label over its dot on the clock bar)}], holes (true), pose [[min, tiltDeg, roll 0..1, sinkFt], ...] (optional override)
import { C, L, params, theme, sheet, T, profile, hole, seg, eo, eio, lerp, clamp, xf, setSide } from './cv5.js';
const W = 1920, H = 1080, g = document.getElementById('c').getContext('2d');
const P = params({ dur: 6, title: 'TWELVE MINUTES', kicker: 'ANIMATION · SCHEMATIC · TIMES APPROXIMATE', t0: 0.4, t1: 5.4, minutes: 12, clock0: '00:14',
  labels: [{ min: 0, text: '00:14 · TWO TORPEDO HITS', red: true }, { min: 4, text: 'LISTING TO STARBOARD' }, { min: 9, text: 'BOW DOWN, STERN RISING' }, { min: 12, text: '≈12 MIN · GONE', red: true }],
  holes: true, hole_ids: ['s1', 's2'], unit: 'MIN', side: 'starboard', scale: 1.36, x0: 380, pivot: 400, pose: null });
setSide(P.side);
window.DUR = P.dur; const th = theme(P.theme || 'line'), PA = th.name === 'paper';
const TXT = PA ? C.ink : C.ice, SUBC = PA ? C.inkSoft : C.steel, LINE = PA ? C.ink : C.cyan;
await document.fonts.load('700 60px IB'); await document.fonts.load('26px JM');
const S = P.scale, X0 = P.x0, Y0 = 640, PIV = [P.pivot, 0]; let TX = [];
const POSE = P.pose || [[0, 0, 0, 0], [3, 1, 0.3, 1], [6, 3, 0.7, 3], [8, 8, 1, 6], [10, 22, 1, 14], [11, 36, 1, 30], [11.5, 46, 1, 70], [11.85, 54, 1, 260], [12, 56, 1, 420]];
function pose(m) { const M = m * 12 / P.minutes; let i = 0; while (i < POSE.length - 2 && M > POSE[i + 1][0]) i++; const a = POSE[i], b = POSE[i + 1], k = eio(seg(M, a[0], b[0]));
  return { tilt: lerp(a[1], b[1], k), roll: lerp(a[2], b[2], k), sink: lerp(a[3], b[3], k), pivot: PIV }; }
const BX0 = 330, BX1 = 1640, BY = 900;   // clock bar low, on a light see-through plate, so the hull going under stays visible
window.render = (t) => {
  TX = []; sheet(g, th);
  const m = P.minutes * seg(t, P.t0, P.t1), o = pose(m), gone = seg(m, P.minutes * 0.975, P.minutes);
  // sea: opaque below the surface line
  const sea = g.createLinearGradient(0, Y0, 0, H); sea.addColorStop(0, PA ? '#dfe3e2' : '#0d2438'); sea.addColorStop(1, PA ? '#c9d0d2' : C.abyss); g.fillStyle = sea; g.fillRect(0, Y0, W, H - Y0);
  g.strokeStyle = PA ? 'rgba(11,26,44,0.07)' : 'rgba(159,220,240,0.06)'; g.lineWidth = 1; for (let y = Y0 + 18; y < H; y += 24) { g.beginPath(); g.moveTo(0, y); g.lineTo(W, y); g.stroke(); }
  // the ship: below the surface a faint ghost, above it the full line art
  const draw = (alpha) => { profile(g, th, X0, Y0, S, Object.assign({ k: 1, water: false, a: alpha, fill: PA ? 'rgba(244,241,234,0.9)' : 'rgba(11,26,44,0.85)' }, o));
    if (P.holes) for (const id of P.hole_ids) { g.save(); g.globalAlpha = alpha; hole(g, X0, Y0, S, eo(seg(t, P.t0, P.t0 + 0.4)), { id, o }); g.restore(); } };
  g.save(); g.beginPath(); g.rect(0, Y0, W, BY - 66 - Y0); g.clip(); draw(0.22 * (1 - gone)); g.restore();   // ghost stops above the clock plate (no hull through the labels)
  g.save(); g.beginPath(); g.rect(0, 0, W, Y0); g.clip(); draw(1); g.restore();
  // surface line + rings where she went down
  g.save(); g.strokeStyle = LINE; g.globalAlpha = 0.7; g.lineWidth = 2; g.shadowColor = LINE; g.shadowBlur = PA ? 0 : 10; g.beginPath(); g.moveTo(0, Y0); g.lineTo(W, Y0); g.stroke(); g.restore();
  if (gone > 0) { const [cx] = xf(X0, Y0, S, o)([P.pivot, 0]); g.save(); g.strokeStyle = TXT; for (let i = 0; i < 3; i++) { const r = 40 + 120 * gone + i * 50; g.globalAlpha = 0.5 * (1 - i * 0.3); g.lineWidth = 2; g.beginPath(); g.ellipse(cx, Y0, r, r * 0.12, 0, 0, 7); g.stroke(); } g.restore(); }
  // clock bar (above the bottom 10 %)
  g.save(); g.fillStyle = PA ? 'rgba(244,241,234,0.45)' : 'rgba(18,48,74,0.30)'; g.fillRect(90, BY - 62, W - 180, 128); g.restore();
  g.save(); g.strokeStyle = 'rgba(127,166,186,0.6)'; g.lineWidth = 2; g.beginPath(); g.moveTo(BX0, BY); g.lineTo(BX1, BY); g.stroke();
  g.strokeStyle = LINE; g.lineWidth = 8; g.lineCap = 'round'; g.shadowColor = LINE; g.shadowBlur = PA ? 0 : 10; g.beginPath(); g.moveTo(BX0, BY); g.lineTo(lerp(BX0, BX1, m / P.minutes), BY); g.stroke(); g.restore();
  const step = P.minutes > 8 ? 2 : 1;
  for (let i = 0; i <= P.minutes; i++) { const x = lerp(BX0, BX1, i / P.minutes); g.save(); g.strokeStyle = C.steel; g.lineWidth = 2; g.beginPath(); g.moveTo(x, BY - (i % step ? 8 : 14)); g.lineTo(x, BY + (i % step ? 8 : 14)); g.stroke(); g.restore();
    if (i % step === 0) T(g, i === P.minutes ? `${i} ${P.unit}` : String(i), x, BY + 50, '500 28px JM', m >= i ? TXT : SUBC, 'center', TX); }
  for (const l of P.labels || []) { if (m < l.min) continue; const x = lerp(BX0, BX1, l.min / P.minutes); g.save(); g.fillStyle = l.red ? C.red : TXT; g.beginPath(); g.arc(x, BY, 9, 0, 7); g.fill(); g.restore();
    if (l.short) T(g, l.short, x, BY - 24, '500 28px JM', l.red ? C.red : TXT, 'center', TX); }
  if (P.clock0) { const [hh, mm] = P.clock0.split(':').map(Number); const tot = hh * 60 + mm + Math.floor(m); const s = String(Math.floor(tot / 60) % 24).padStart(2, '0') + ':' + String(tot % 60).padStart(2, '0'); T(g, s, 120, BY + 22, '700 64px IB', TXT, 'left', TX); }
  // the current caption
  let cur = null; for (const l of P.labels || []) if (m >= l.min) cur = l;
  if (cur) { const tl = P.t0 + (P.t1 - P.t0) * cur.min / P.minutes, a = eo(seg(t, tl, tl + 0.3)); g.globalAlpha = a; const dy = (1 - a) * 16; T(g, cur.text, 1800, 320 + dy, '700 64px IB', cur.red ? C.red : TXT, 'right', TX); if (cur.sub) T(g, cur.sub, 1800, 370 + dy, '500 32px JM', SUBC, 'right', TX); g.globalAlpha = 1; }
  { const gr = g.createLinearGradient(0, 0, 0, 220); gr.addColorStop(0, PA ? 'rgba(244,241,234,0.95)' : 'rgba(11,26,44,0.95)'); gr.addColorStop(1, PA ? 'rgba(244,241,234,0)' : 'rgba(11,26,44,0)'); g.fillStyle = gr; g.fillRect(0, 0, W, 220); }
  T(g, P.title, 120, 130, '700 56px IB', TXT, 'left', TX); T(g, P.kicker, 120, 178, '500 28px JM', SUBC, 'left', TX);
};
window.TEXTS = (t) => { window.render(t); return TX; };
window.EV = [{ t: P.t0, type: 'hit' }];
window.render(0); window.READY = true;
