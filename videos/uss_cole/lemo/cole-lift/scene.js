// ANIMATION · SCHEMATIC: the heavy-lift ship MV Blue Marlin (about 712 ft) ballasts down until her deck is under water, USS Cole
// (505 ft) is pulled over the deck, then Blue Marlin rises and lifts her clear. Side view, both to one scale. Params: dur, theme,
// sink [at, dur], float [at, dur], rise [at, dur], labels [{text, x, y, at, red, sub}], title, kicker
import { C, L, params, theme, sheet, T, profile, seg, eo, eio, lerp } from './acr1.js';
const W = 1920, H = 1080, g = document.getElementById('c').getContext('2d');
const P = params({ dur: 6, theme: 'line', title: 'HOW YOU CARRY A DESTROYER', kicker: 'ANIMATION · SCHEMATIC · MV BLUE MARLIN AND USS COLE TO ONE SCALE', sink: [0.3, 1.5], float: [1.9, 1.6], rise: [3.7, 1.6], labels: [] });
window.DUR = P.dur; const th = theme(P.theme);
await document.fonts.load('700 60px IB'); await document.fonts.load('26px JM');
const S = 2.25, WL = 640, BX = 150; let TX = [];
function marlin(y0) {
  const P_ = ([x, y]) => [BX + x * S, y0 - y * S]; g.save(); g.strokeStyle = th.name === 'paper' ? C.ink : C.steel; g.lineWidth = 2.6;
  const hull = [[0, 12], [0, -10], [20, -24], [690, -24], [712, -10], [712, 30], [640, 30], [640, 12], [0, 12]];
  g.beginPath(); hull.map(P_).forEach(([x, y], i) => i ? g.lineTo(x, y) : g.moveTo(x, y)); g.stroke();
  const box = (a, b, c, d) => { const [x1, y1] = P_([a, d]); g.strokeRect(x1, y1, (b - a) * S, (d - c) * S); }; box(650, 705, 30, 66); box(0, 22, 12, 40);
  g.restore();
}
window.render = (t) => {
  TX = []; sheet(g, th);
  const down = eio(seg(t, P.sink[0], P.sink[0] + P.sink[1])) - eio(seg(t, P.rise[0], P.rise[0] + P.rise[1]));
  const deckY = WL - 12 * S + down * 45 * S;   // deck goes ~18 ft under water
  const fl = eio(seg(t, P.float[0], P.float[0] + P.float[1]));
  // Cole floats at the waterline until she is over the deck, then rides up with it (her keel at -18 ft sits on the deck)
  const coleX = lerp(BX + 900 * S, BX + 90 * S, fl); const keelOnDeck = deckY + 0 - 18 * S * 0; const coleY = Math.min(WL, deckY - 24 * S);
  marlin(deckY + 12 * S);
  g.save(); g.fillStyle = th.name === 'paper' ? 'rgba(60,110,150,0.18)' : 'rgba(159,220,240,0.10)'; g.fillRect(0, WL, W, H - WL); g.strokeStyle = th.name === 'paper' ? 'rgba(11,26,44,0.6)' : 'rgba(159,220,240,0.5)'; g.setLineDash([10, 10]); g.beginPath(); g.moveTo(0, WL); g.lineTo(W, WL); g.stroke(); g.restore();
  profile(g, th, coleX, t < P.rise[0] ? WL : coleY, S, { k: 1, water: false });
  if (t >= P.rise[0]) { g.save(); g.fillStyle = th.name === 'paper' ? C.ink : C.steel; for (const fx of [60, 140, 220, 300, 380, 440]) g.fillRect(coleX + (L - fx) * S - 6, deckY, 12, -6 * S); g.restore(); }
  for (const l of P.labels || []) { const a = eo(seg(t, l.at, l.at + 0.35)); if (a <= 0) continue; g.globalAlpha = a; T(g, l.text, l.x, l.y, '700 38px IB', l.red ? C.red : th.text, l.align || 'left', TX); if (l.sub) T(g, l.sub, l.x, l.y + 38, '500 26px JM', th.sub, l.align || 'left', TX); g.globalAlpha = 1; }
  { g.save(); g.font = '500 28px JM'; g.fillStyle = th.name === 'paper' ? C.inkSoft : C.steel; g.fillText('SEA LEVEL', 1700, WL - 12); g.restore(); }
  T(g, P.title, 120, 130, '700 56px IB', th.text, 'left', TX); T(g, P.kicker, 120, 178, '500 28px JM', th.sub, 'left', TX);
};
window.TEXTS = (t) => { window.render(t); return TX; };
window.EV = []; window.render(0); window.READY = true;
