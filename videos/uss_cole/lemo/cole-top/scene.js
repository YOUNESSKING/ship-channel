// ANIMATION · SCHEMATIC (paper chart look): USS Cole seen from above at her mooring, bow to the right, port side up. Dolphins and
// lines draw on; a small boat runs in along a dashed track to her port side; a red ring marks the blast point; labels on their words.
// Params: dur, theme ('paper'|'line'), title, kicker, moor_at, boat {from:[x,y], at, dur, text}, blast {at, text}, labels [{text, x, y, at, red}],
// clock {text, at}, boat.stop (0..1: the boat stops short, e.g. founders), tugs [{at}] (two harbour tugs pull her off), zoom, zoom_at
import { C, params, theme, sheet, T, seg, eo, eio, lerp } from './acr1.js';
const W = 1920, H = 1080, g = document.getElementById('c').getContext('2d');
const P = params({ dur: 5, theme: 'paper', title: 'ADEN HARBOUR, 12 OCT 2000', kicker: 'ANIMATION · SCHEMATIC · NOT TO SCALE', moor_at: 0.2, boat: null, blast: null, labels: [], clock: null, zoom: 1, zoom_at: 0 });
window.DUR = P.dur; const th = theme(P.theme);
await document.fonts.load('700 60px IB'); await document.fonts.load('26px JM');
const S = 2.3, X0 = 380, Y0 = 640; let TX = [];   // 505 ft -> ~1160 px
const HALF = [[0, 25], [30, 28], [120, 31], [300, 32], [400, 28], [460, 18], [505, 0]];
const P_ = (x, y) => [X0 + x * S, Y0 - y * S];
function ship(k) {
  g.save(); g.strokeStyle = th.line; g.lineWidth = 3; g.fillStyle = th.name === 'paper' ? 'rgba(11,26,44,0.08)' : 'rgba(159,220,240,0.08)';
  g.beginPath(); HALF.forEach(([x, y], i) => i ? g.lineTo(...P_(x, y)) : g.moveTo(...P_(x, y))); for (const [x, y] of HALF.slice().reverse()) g.lineTo(...P_(x, -y)); g.closePath(); g.fill(); g.stroke();
  g.lineWidth = 1.6; const box = (a, b, c, d) => { const [x1, y1] = P_(a, d); g.strokeRect(x1, y1, (b - a) * S, (d - c) * S); };
  box(300, 372, -24, 24); box(152, 236, -20, 20); box(272, 292, -8, 8); box(232, 250, -8, 8); g.beginPath(); g.arc(...P_(448, 0), 7 * S, 0, 7); g.stroke();
  g.setLineDash([6, 6]); g.beginPath(); g.arc(...P_(36, 0), 18 * S, 0, 7); g.stroke(); g.restore();
}
window.render = (t) => {
  TX = []; sheet(g, th);
  const z = 1 + ((P.zoom || 1) - 1) * eio(seg(t, P.zoom_at, P.zoom_at + 1.4)); const [fx, fy] = P_(286, 32);
  g.save(); g.translate(fx, fy); g.scale(z, z); g.translate(-fx, -fy);
  ship(1);
  const km = eo(seg(t, P.moor_at, P.moor_at + 0.8));
  if (km > 0) { g.save(); g.globalAlpha = km; g.strokeStyle = th.line; g.lineWidth = 3; for (const x of [-70, 575]) { const [cx, cy] = P_(x, -60); g.strokeRect(cx - 22, cy - 22, 44, 44); }
    g.lineWidth = 1.6; for (const [a, b] of [[[-70, -60], [10, -22]], [[-70, -60], [60, -30]], [[575, -60], [480, -15]], [[575, -60], [420, -26]]]) { g.beginPath(); g.moveTo(...P_(...a)); g.lineTo(...P_(...b)); g.stroke(); }
    g.restore(); }
  if (P.boat) { const b = P.boat, k = eio(seg(t, b.at, b.at + (b.dur || 2.5))) * (b.stop || 1); if (k > 0) { const [sx, sy] = P_(...(b.from || [430, 150])), [ex, ey] = P_(286, 38); const x = lerp(sx, ex, k), y = lerp(sy, ey, k);
      g.save(); g.strokeStyle = C.red; g.lineWidth = 3; g.setLineDash([12, 10]); g.beginPath(); g.moveTo(sx, sy); g.lineTo(x, y); g.stroke(); g.setLineDash([]);
      const a = Math.atan2(ey - sy, ex - sx); g.translate(x, y); g.rotate(a); g.fillStyle = C.red; g.beginPath(); g.moveTo(30, 0); g.lineTo(-20, -13); g.lineTo(-26, 0); g.lineTo(-20, 13); g.closePath(); g.fill(); g.restore();
      if (b.text) { g.globalAlpha = eo(seg(t, b.at, b.at + 0.4)); T(g, b.text, sx + 20, sy - 30, '700 38px IB', C.red, 'left', TX); if (b.sub) T(g, b.sub, sx + 20, sy + 8, '500 28px JM', th.sub, 'left', TX); g.globalAlpha = 1; } } }
  if (P.blast) { const k = eo(seg(t, P.blast.at, P.blast.at + 0.5)); if (k > 0) { const [x, y] = P_(286, 32); g.save(); g.strokeStyle = C.red; g.lineWidth = 5; g.beginPath(); g.arc(x, y, 20 + 70 * k, 0, 7); g.stroke(); g.fillStyle = 'rgba(217,87,43,0.35)'; g.beginPath(); g.arc(x, y, 20 + 40 * k, 0, 7); g.fill(); g.restore();
      if (P.blast.text) { g.globalAlpha = k; T(g, P.blast.text, x, y - 120, '700 44px IB', C.red, 'center', TX); g.globalAlpha = 1; } } }
  for (const l of P.labels || []) { const a = eo(seg(t, l.at, l.at + 0.35)); if (a <= 0) continue; g.globalAlpha = a; T(g, l.text, l.x, l.y, `700 ${l.size || 34}px IB`, l.red ? C.red : th.text, l.align || 'center', TX); if (l.sub) T(g, l.sub, l.x, l.y + 38, '500 26px JM', th.sub, l.align || 'center', TX); g.globalAlpha = 1; }
  g.restore();
  if (P.clock) { const a = eo(seg(t, P.clock.at, P.clock.at + 0.4)); if (a > 0) { g.globalAlpha = a; T(g, P.clock.text, 1800, 300, '700 110px IB', P.clock.red ? C.red : th.text, 'right', TX); if (P.clock.sub) T(g, P.clock.sub, 1800, 350, '500 30px JM', th.sub, 'right', TX); g.globalAlpha = 1; } }
  T(g, P.title, 120, 130, '700 56px IB', th.text, 'left', TX); T(g, P.kicker, 120, 178, '500 28px JM', th.sub, 'left', TX);
};
window.TEXTS = (t) => { window.render(t); return TX; };
window.EV = P.blast ? [{ t: P.blast.at, type: 'hit' }] : [];
window.render(0); window.READY = true;
