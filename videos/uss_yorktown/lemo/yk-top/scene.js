// ANIMATION · SCHEMATIC (chart from above, north not shown; line look, or theme 'paper'): USS Yorktown lies stopped, listing, with
// the destroyer USS Hammann tied up alongside her STARBOARD side (6 June 1942, the salvage attempt). The submarine I-168 comes in
// from the starboard side; a spread of four torpedo tracks fans out: one hits Hammann amidships, two pass under / beyond her and hit
// Yorktown's starboard side amidships, one runs on astern. Red only on the hit points. NOT TO SCALE (the real range was roughly
// 1,000-2,000 yd). Optional ring of screening destroyers (dots), optional tow line (the minesweeper Vireo ahead).
// Params: dur, theme, title, kicker, sub {x, y, at, text, sub}, spread {at, dur, n, hits:{yk:[i..], hm:[i..]}, text}, screen (bool),
// tow {at, text} | null, labels [{text, sub, x, y, at, red, align, size}], hit_text [{who:'yk'|'hm', text, sub, at, dx, dy, align}],
// hammann_sink {at, dur} (Hammann's outline fades and slips away = she sank in minutes), zoom {at, dur, k, x, y}
import { C, params, theme, sheet, T, seg, eo, eio, lerp, clamp } from './cv5.js';
const W = 1920, H = 1080, g = document.getElementById('c').getContext('2d');
const P = params({ dur: 6, theme: 'line', title: '6 JUNE 1942 · I-168', kicker: 'ANIMATION · SCHEMATIC · NOT TO SCALE',
  sub: { x: 1520, y: 930, at: 0.3, text: 'I-168', sub: 'JAPANESE SUBMARINE' }, spread: { at: 1.4, dur: 2.2, hits: { hm: [0], yk: [1, 2] }, text: '' },
  screen: true, tow: null, labels: [], hit_text: [], hammann_sink: null, zoom: null, names: true, status: 'UNDER TOW · LISTING', island_label: true });
window.DUR = P.dur; const th = theme(P.theme);
await document.fonts.load('700 60px IB'); await document.fonts.load('26px JM');
let TX = [];
// Yorktown top view: bow to the LEFT, starboard side = the lower side of the screen (she faces left; her right-hand side is toward the viewer's bottom)
const YC = [860, 470], SC = 1.25;        // px per ft (not to scale with the submarine range)
const YK_HULL = [[0, 0], [30, 26], [120, 41], [690, 41], [770, 30], [805, 8], [809, 0]];   // half-breadth of the hull (ft) vs feet from the stern
const yk = (u, v) => [YC[0] + (404 - u) * SC, YC[1] + v * SC];   // u ft from stern, v ft to starboard (+ = down on screen)
const HM_Y = 41 + 22 + 6;   // Hammann's centreline: alongside, 6 ft gap
const hm = (u, v, off = 0) => [YC[0] + (404 - (u + 330)) * SC, YC[1] + (HM_Y + v + off) * SC];   // destroyer (341 ft) alongside, amidships
const HM_HULL = [[0, 0], [12, 14], [60, 17.5], [260, 17.5], [320, 9], [341, 0]];
function outline(f, half, fillA, a, col) {
  g.save(); g.globalAlpha *= a; g.strokeStyle = col || th.line; g.lineWidth = 3; g.lineJoin = 'round'; if (th.glow) { g.shadowColor = col || th.line; g.shadowBlur = 12; }
  g.fillStyle = th.name === 'paper' ? `rgba(11,26,44,${fillA})` : `rgba(159,220,240,${fillA})`;
  g.beginPath(); half.forEach(([u, v], i) => (i ? g.lineTo(...f(u, v)) : g.moveTo(...f(u, v)))); for (const [u, v] of half.slice().reverse()) g.lineTo(...f(u, -v)); g.closePath(); g.fill(); g.stroke(); g.restore();
}
function yorktown() {
  outline(yk, YK_HULL, 0.08, 1);
  // flight deck (wider than the hull) + island on the starboard edge + elevators
  g.save(); g.strokeStyle = th.line; g.lineWidth = 2; if (th.glow) { g.shadowColor = th.line; g.shadowBlur = 8; }
  const [a0, b0] = yk(14, -48), [a1, b1] = yk(805, 48); g.strokeRect(Math.min(a0, a1), b0, Math.abs(a1 - a0), b1 - b0);
  const [i0, j0] = yk(452, 30), [i1, j1] = yk(546, 52); g.fillStyle = th.name === 'paper' ? 'rgba(11,26,44,0.6)' : 'rgba(159,220,240,0.62)'; g.fillRect(Math.min(i0, i1), j0, Math.abs(i1 - i0), j1 - j0); g.strokeRect(Math.min(i0, i1), j0, Math.abs(i1 - i0), j1 - j0);
  if (P.island_label) { g.save(); g.shadowBlur = 0; g.globalAlpha = 0.9; const [lx, ly] = yk(499, 41); T(g, 'ISLAND', lx, ly + 8, '500 22px JM', th.name === 'paper' ? '#F4F1EA' : '#0B1A2C', 'center', []); g.restore(); }
  g.globalAlpha = 0.6; for (const e of [640, 430, 250]) { const [e0, f0] = yk(e - 22, -20), [e1, f1] = yk(e + 22, 20); g.strokeRect(Math.min(e0, e1), f0, Math.abs(e1 - e0), f1 - f0); }
  g.restore();
}
function hammann(t) {
  const hs = P.hammann_sink; const k = hs ? eio(seg(t, hs.at, hs.at + (hs.dur || 1.2))) : 0; if (k >= 1) return;
  outline((u, v) => hm(u, v, k * 30), HM_HULL, 0.12 * (1 - k), 1 - k);
  g.save(); g.globalAlpha = 1 - k; g.strokeStyle = th.line; g.lineWidth = 1.8; for (const u of [210, 170]) { g.beginPath(); g.ellipse(...hm(u, 0, k * 30), 6 * SC, 4.5 * SC, 0, 0, 7); g.stroke(); } g.restore();
}
// torpedo targets in screen px: Hammann amidships (her outer side), Yorktown starboard side amidships (two points)
const TGT = () => ({ hm: [hm(175, 17.5)], yk: [yk(445, 41), yk(495, 41)] });
window.render = (t) => {
  TX = []; sheet(g, th);
  if (th.name !== 'paper') { const v = g.createRadialGradient(960, 560, 300, 960, 560, 1200); v.addColorStop(0, 'rgba(5,13,24,0)'); v.addColorStop(1, 'rgba(5,13,24,0.7)'); g.fillStyle = v; g.fillRect(0, 0, W, H); }
  const z = P.zoom ? eio(seg(t, P.zoom.at, P.zoom.at + (P.zoom.dur || 1.5))) : 0; const zk = P.zoom ? 1 + (P.zoom.k - 1) * z : 1;
  g.save(); if (P.zoom) { const zx = P.zoom.x ?? 960, zy = P.zoom.y ?? 540; g.translate(zx, zy); g.scale(zk, zk); g.translate(-zx + (960 - zx) * z * 0, -zy); }
  // screening destroyers: small dots on a wide ring
  if (P.screen) { g.save(); g.globalAlpha = 0.7; g.fillStyle = th.soft; for (let i = 0; i < 6; i++) { const a = i / 6 * Math.PI * 2 + 0.4; const x = YC[0] + Math.cos(a) * 760, y = YC[1] + Math.sin(a) * 330; if (y < 230 || y > 1000 || x < 40 || x > 1880) continue; g.beginPath(); g.ellipse(x, y, 14, 5, 0, 0, 7); g.fill(); } g.restore(); }
  if (P.tow) { const a = eo(seg(t, P.tow.at, P.tow.at + 0.6)); if (a > 0) { const [bx, by] = yk(809, 0); g.save(); g.globalAlpha = a; g.strokeStyle = th.soft; g.lineWidth = 2; g.setLineDash([6, 8]); g.beginPath(); g.moveTo(bx, by); g.lineTo(bx - 150 * a, by); g.stroke(); g.setLineDash([]);
    g.fillStyle = th.soft; g.beginPath(); g.ellipse(bx - 150 - 30, by, 30, 8, 0, 0, 7); g.fill(); g.restore(); g.globalAlpha = a; T(g, P.tow.text || 'UNDER TOW', bx - 180, by - 30, '500 28px JM', th.sub, 'center', TX); g.globalAlpha = 1; } }
  yorktown(); hammann(t);
  const sb = P.sub, sp = P.spread, tg = TGT();
  if (sb) { const a = eo(seg(t, sb.at, sb.at + 0.4)); if (a > 0) { const aim = tg.yk[0]; g.save(); g.globalAlpha = a; g.translate(sb.x, sb.y); g.rotate(Math.atan2(aim[1] - sb.y, aim[0] - sb.x));
      g.strokeStyle = th.line; g.lineWidth = 3; if (th.glow) { g.shadowColor = th.line; g.shadowBlur = 10; } g.beginPath(); g.ellipse(0, 0, 70, 11, 0, 0, 7); g.stroke(); g.strokeRect(-12, -6, 22, 12); g.restore();
      g.globalAlpha = a; T(g, sb.text, sb.x + 90, sb.y - 10, '700 44px IB', th.text, 'left', TX); if (sb.sub) T(g, sb.sub, sb.x + 90, sb.y + 30, '500 28px JM', th.sub, 'left', TX); g.globalAlpha = 1; } }
  if (sp && sb) { const te = sp.at + sp.dur; const ends = [tg.hm[0], tg.yk[0], tg.yk[1], yk(-60, 70)]; const isHit = (i) => (sp.hits.hm || []).includes(i) || (sp.hits.yk || []).includes(i);
    ends.forEach((e, i) => { const t0 = sp.at + i * 0.1, hitI = isHit(i); let ex = e[0], ey = e[1]; if (!hitI) { ex = sb.x + (e[0] - sb.x) * 1.5; ey = sb.y + (e[1] - sb.y) * 1.5; }
      const k = hitI ? seg(t, t0, te) : seg(t, t0, t0 + (te - t0) * 1.5); if (k <= 0) return; const hx = lerp(sb.x, ex, k), hy = lerp(sb.y, ey, k);
      g.save(); g.strokeStyle = hitI ? th.text : th.soft; g.lineWidth = hitI ? 4 : 2.5; g.setLineDash(hitI ? [] : [10, 9]); g.beginPath(); g.moveTo(sb.x, sb.y); g.lineTo(hx, hy); g.stroke(); g.setLineDash([]); g.fillStyle = th.text; g.beginPath(); g.arc(hx, hy, 6, 0, 7); g.fill(); g.restore();
      if (hitI && t >= te) { const r = eo(seg(t, te, te + 0.5)), hc = (sp.hits.hm || []).includes(i) ? th.text : C.red; g.save(); g.strokeStyle = hc; g.lineWidth = 4; g.globalAlpha = 1 - 0.5 * r; g.beginPath(); g.arc(e[0], e[1], 12 + 34 * r, 0, 7); g.stroke(); g.fillStyle = hc; g.globalAlpha = 1; g.beginPath(); g.arc(e[0], e[1], 10, 0, 7); g.fill(); g.restore(); } });
    if (sp.text) { const a = eo(seg(t, sp.at + 0.2, sp.at + 0.6)); g.globalAlpha = a; T(g, sp.text, sb.x + 90, sb.y - 70, '700 40px IB', th.text, 'left', TX); g.globalAlpha = 1; } }
  g.restore();
  if (P.names) { const a = eo(seg(t, 0, 0.5)); g.globalAlpha = a; const [nx, ny] = yk(700, -60); T(g, 'USS YORKTOWN', nx, ny - 64, '700 40px IB', th.text, 'center', TX); T(g, P.status, nx, ny - 26, '500 28px JM', th.sub, 'center', TX);
    const hk = P.hammann_sink ? 1 - seg(t, P.hammann_sink.at, P.hammann_sink.at + 0.5) : 1; if (hk > 0) { const [mx, my] = hm(500 - 330 + 330, 0); g.globalAlpha = a * hk; T(g, 'USS HAMMANN', 500, YC[1] + (HM_Y + 4) * SC, '700 34px IB', th.text, 'right', TX); T(g, 'ALONGSIDE, STARBOARD', 500, YC[1] + (HM_Y + 4) * SC + 36, '500 28px JM', th.sub, 'right', TX); } g.globalAlpha = 1; }
  for (const ht of P.hit_text || []) { const a = eo(seg(t, ht.at, ht.at + 0.35)); if (a <= 0) continue; const p = ht.who === 'hm' ? tg.hm[0] : tg.yk[ht.i || 0]; g.globalAlpha = a; T(g, ht.text, p[0] + (ht.dx || 0), p[1] + (ht.dy ?? 80), '700 36px IB', ht.who === 'hm' ? th.text : C.red, ht.align || 'center', TX); if (ht.sub) T(g, ht.sub, p[0] + (ht.dx || 0), p[1] + (ht.dy ?? 80) + 36, '500 28px JM', th.sub, ht.align || 'center', TX); g.globalAlpha = 1; }
  for (const l of P.labels || []) { const a = eo(seg(t, l.at, l.at + 0.35)); if (a <= 0) continue; g.globalAlpha = a; T(g, l.text, l.x, l.y, `700 ${l.size || 38}px IB`, l.red ? C.red : th.text, l.align || 'center', TX); if (l.sub) T(g, l.sub, l.x, l.y + 40, '500 28px JM', th.sub, l.align || 'center', TX); g.globalAlpha = 1; }
  { const gr = g.createLinearGradient(0, 0, 0, 230); gr.addColorStop(0, th.name === 'paper' ? 'rgba(244,241,234,0.95)' : 'rgba(11,26,44,0.95)'); gr.addColorStop(1, 'rgba(11,26,44,0)'); g.fillStyle = gr; g.fillRect(0, 0, W, 230); }
  T(g, P.title, 120, 130, '700 56px IB', th.text, 'left', TX); T(g, P.kicker, 120, 178, '500 28px JM', th.sub, 'left', TX);
};
window.TEXTS = (t) => { window.render(t); return TX; };
window.EV = P.spread ? [{ t: P.spread.at, type: 'launch' }, { t: P.spread.at + P.spread.dur, type: 'hit' }] : [];
window.render(0); window.READY = true;
