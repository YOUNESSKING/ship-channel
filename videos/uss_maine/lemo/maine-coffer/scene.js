// ANIMATION · SCHEMATIC: the 1911-12 cofferdam (Army Corps of Engineers) on a paper chart. mode 'plan': seen from above, the steel
// cylinders are driven one by one in a ring around the wreck outline; mode 'side': a cut through the harbour, the cylinders stand on
// the bottom around the wreck and the water inside is pumped down, a level gauge counts the feet; the wreck comes out of the water.
// Params: dur, mode, n, drive_at, drive_dur, pump_at, pump_dur, depth (ft of water), low (ft left at the end), title, kicker,
// label, label_at, sub
import { C, L, params, theme, sheet, T, HULL, seg, eo, eio, clamp, lerp } from './acr1.js';
const W = 1920, H = 1080, g = document.getElementById('c').getContext('2d');
const P = params({ dur: 5, mode: 'side', n: 20, drive_at: 0.3, drive_dur: 2.5, pump_at: 99, pump_dur: 3, depth: 37, low: 0, title: 'THE COFFERDAM, 1911', kicker: 'ANIMATION · SCHEMATIC · NOT TO SCALE', label: '', label_at: 99, sub: '', theme: 'paper' });
window.DUR = P.dur; const th = theme(P.theme);
await document.fonts.load('700 60px IB'); await document.fonts.load('26px JM');
let TX = []; const INK = th.line, SOFT = th.soft;
function wreckPlan(cx, cy, s, a = 1) {   // hull outline seen from above (324 x 57 ft), the bow torn open
  g.save(); g.globalAlpha *= a; g.strokeStyle = INK; g.lineWidth = 3; g.beginPath();
  g.moveTo(cx - 162 * s, cy); g.quadraticCurveTo(cx - 150 * s, cy - 28 * s, cx - 100 * s, cy - 28.5 * s); g.lineTo(cx + 60 * s, cy - 28.5 * s);
  g.lineTo(cx + 85 * s, cy - 14 * s); g.lineTo(cx + 72 * s, cy - 2 * s); g.lineTo(cx + 95 * s, cy + 8 * s); g.lineTo(cx + 66 * s, cy + 28.5 * s);
  g.lineTo(cx - 100 * s, cy + 28.5 * s); g.quadraticCurveTo(cx - 150 * s, cy + 28 * s, cx - 162 * s, cy); g.stroke();
  g.setLineDash([8, 8]); g.lineWidth = 2; g.beginPath(); g.moveTo(cx + 95 * s, cy - 24 * s); g.lineTo(cx + 150 * s, cy - 10 * s); g.lineTo(cx + 162 * s, cy); g.lineTo(cx + 150 * s, cy + 10 * s); g.lineTo(cx + 92 * s, cy + 22 * s); g.stroke();
  g.restore(); }
window.render = (t) => {
  TX = []; sheet(g, th);
  if (P.mode === 'plan') {
    const cx = 960, cy = 600, s = 3.0, rx = 222 * s, ry = 96 * s, R = 25 * s;
    // harbour water
    g.fillStyle = 'rgba(18,48,74,0.10)'; g.fillRect(0, 230, W, H - 230);
    wreckPlan(cx, cy, s);
    const ring = []; let per = 0, prev = [cx + rx, cy]; for (let q = 1; q <= 720; q++) { const a = q / 720 * Math.PI * 2, p2 = [cx + Math.cos(a) * rx, cy + Math.sin(a) * ry]; per += Math.hypot(p2[0] - prev[0], p2[1] - prev[1]); ring.push([per, p2]); prev = p2; }
    for (let i = 0; i < P.n; i++) { const want = per * i / P.n, hit = ring.find((r) => r[0] >= want) || ring[0], x = i ? hit[1][0] : cx + rx, y = i ? hit[1][1] : cy;
      const ti = P.drive_at + P.drive_dur * i / P.n, k = eo(seg(t, ti, ti + 0.25)); if (k <= 0) continue;
      g.save(); g.globalAlpha = k; g.beginPath(); g.arc(x, y, R * (0.6 + 0.4 * k), 0, 7); g.fillStyle = 'rgba(11,26,44,0.18)'; g.fill(); g.strokeStyle = INK; g.lineWidth = 3; g.stroke(); g.restore(); }
    const kk = Math.min(P.n, Math.max(0, Math.floor((t - P.drive_at) / P.drive_dur * P.n) + 1));
    if (t >= P.drive_at) T(g, String(kk), 1780, 900, '700 120px IB', kk >= P.n ? C.red : INK, 'right', TX), T(g, 'STEEL CYLINDERS', 1780, 950, '500 30px JM', SOFT, 'right', TX);
  } else {
    const SURF = 380, BOT = 820, X0 = 330, s = 4.0, ft = (BOT - SURF) / (P.depth + 8);
    const kp = eio(seg(t, P.pump_at, P.pump_at + P.pump_dur)), lvl = P.refill ? lerp(P.low, P.depth, kp) : lerp(P.depth, P.low, kp), wy = BOT - lvl * ft;
    // outside water, mud
    g.fillStyle = 'rgba(18,48,74,0.30)'; g.fillRect(0, SURF, 250, BOT - SURF); g.fillRect(W - 250, SURF, 250, BOT - SURF);
    g.fillStyle = 'rgba(11,26,44,0.22)'; g.fillRect(0, BOT, W, H - BOT); g.strokeStyle = INK; g.lineWidth = 2; g.beginPath(); g.moveTo(0, BOT); g.lineTo(W, BOT); g.stroke();
    // inside water
    g.fillStyle = 'rgba(18,48,74,0.30)'; g.fillRect(250, wy, W - 500, BOT - wy);
    g.strokeStyle = SOFT; g.setLineDash([12, 10]); g.beginPath(); g.moveTo(0, SURF); g.lineTo(250, SURF); g.moveTo(W - 250, SURF); g.lineTo(W, SURF); g.stroke();
    g.strokeStyle = INK; g.beginPath(); g.moveTo(250, wy); g.lineTo(W - 250, wy); g.stroke(); g.setLineDash([]);
    // the wreck on the bottom: hull settled into the mud, the bow a tangle
    const P_ = ([x, y]) => [X0 + x * s * 1.0, BOT + 30 - (y + 21.5) * s * 0.9];
    g.save(); g.strokeStyle = INK; g.lineWidth = 3; g.beginPath(); HULL.slice(0, 7).map(P_).forEach(([x, y], i) => (i ? g.lineTo(x, y) : g.moveTo(x, y)));
    g.lineTo(...P_([250, -14])); g.lineTo(...P_([262, 2])); g.lineTo(...P_([240, 12])); g.lineTo(...P_([214, 14])); g.lineTo(...P_([0, 13])); g.closePath(); g.stroke();
    g.setLineDash([6, 7]); g.lineWidth = 2; g.beginPath(); g.moveTo(...P_([262, 2])); g.lineTo(...P_([290, 25])); g.lineTo(...P_([300, -5])); g.lineTo(...P_([318, 10])); g.stroke(); g.restore();
    // cylinders (cut): two walls, driven down from above
    for (const x of [205, W - 255]) { const k = eo(seg(t, P.drive_at, P.drive_at + P.drive_dur)); const top = SURF - 40, bot = lerp(SURF - 160, BOT + 120, k);
      g.fillStyle = 'rgba(11,26,44,0.30)'; g.fillRect(x, top - (BOT + 120 - bot), 50, bot - top + (BOT + 120 - bot) * 0); g.strokeStyle = INK; g.lineWidth = 3; g.strokeRect(x, top, 50, bot - top); }
    // level gauge
    if (t >= P.pump_at - 0.2) { const v = Math.round(lvl); T(g, v + ' FT', 1600, 300, '700 90px IB', (!P.refill && lvl <= P.low + 0.5) ? C.red : INK, 'right', TX); T(g, 'OF WATER OVER THE BOTTOM', 1600, 344, '500 28px JM', SOFT, 'right', TX); }
  }
  if (P.label) { const a = eo(seg(t, P.label_at, P.label_at + 0.35)); if (a > 0) { g.globalAlpha = a; T(g, P.label, 960, 1000 - 40, '700 54px IB', C.red, 'center', TX); g.globalAlpha = 1; } }
  T(g, P.title, 120, 130, '700 56px IB', th.text, 'left', TX); T(g, P.kicker, 120, 178, '500 28px JM', th.sub, 'left', TX);
};
window.TEXTS = (t) => { window.render(t); return TX; };
window.render(0); window.READY = true;
