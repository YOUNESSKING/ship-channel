// ANIMATION · Line-Art Cutaway (scene library "depth cutaway", from sbr-depth): a cut through the ocean on the navy drafting sheet.
// The schematic profile of USS Indianapolis (line art, NOT the wreck) sits at the surface; a dashed line runs down to a red point on
// the floor of the Philippine Sea at about 18,000 ft (5,500 m); dashed reference lines for comparisons (e.g. Titanic) draw on; a
// found / war-grave label lands. Depths to scale, ship enlarged. NO wreck imagery anywhere.
// Params: dur, title, kicker, depth_ft (18044), axis_ft (20000), depth_text, depth_sub, draw_at, drop {at, dur}, comps [{ft, text, sub, at}],
// found {at, text, sub}, floor_text, ship_x (px, centre of the surface ship)
import { C, L, params, theme, T, profile, seg, eo, eio, lerp } from './acr1.js';
const W = 1920, H = 1080, g = document.getElementById('c').getContext('2d');
const P = params({ dur: 6, title: 'FIVE KILOMETRES DOWN', kicker: 'ANIMATION · DEPTHS TO SCALE · SHIP ENLARGED · SCHEMATIC, NOT THE WRECK', depth_ft: 18044, axis_ft: 20000,
  depth_text: '≈18,000 FT', depth_sub: '5,500 M', draw_at: 0.1, drop: { at: 0.6, dur: 1.4 }, comps: [{ ft: 12500, text: 'TITANIC', sub: '12,500 FT', at: 2.6 }],
  found: { at: 3.6, text: 'FOUND AUG 2017', sub: 'WAR GRAVE, PROTECTED BY LAW' }, floor_text: 'FLOOR OF THE PHILIPPINE SEA', ship_x: 1060 });
window.DUR = P.dur; const th = theme('line');
await document.fonts.load('700 60px IB'); await document.fonts.load('26px JM');
const SURF = 300, FLOOR = 300 + (850 - 300) * P.depth_ft / P.axis_ft, BOT = 850, AX = 240, yOf = (ft) => SURF + (BOT - SURF) * ft / P.axis_ft;
const SS = 0.5, SX0 = P.ship_x - (L / 2) * SS;
let TX = [];
window.render = (t) => {
  TX = []; g.fillStyle = C.navy; g.fillRect(0, 0, W, H);
  const cam = 1 + 0.03 * eio(seg(t, 0, P.dur)); g.save(); g.translate(AX, FLOOR); g.scale(cam, cam); g.translate(-AX, -FLOOR);
  // water column darkening with depth, hairline surface, floor hatched
  const k0 = eo(seg(t, P.draw_at, P.draw_at + 0.6));
  const gr = g.createLinearGradient(0, SURF, 0, FLOOR); gr.addColorStop(0, C.navy2); gr.addColorStop(1, '#081525'); g.fillStyle = gr; g.fillRect(-50, SURF, W + 100, FLOOR - SURF);
  g.fillStyle = C.abyss; g.fillRect(-50, FLOOR, W + 100, H - FLOOR + 50); g.strokeStyle = 'rgba(127,166,186,0.35)'; g.lineWidth = 1;
  for (let x = -200; x < W + 100; x += 16) { g.beginPath(); g.moveTo(x, FLOOR); g.lineTo(x + 60, H + 50); g.stroke(); }
  g.save(); g.strokeStyle = C.cyan; g.lineWidth = 2; g.shadowColor = C.cyan; g.shadowBlur = 8; g.beginPath(); g.moveTo(-50, SURF); g.lineTo(lerp(-50, W + 50, k0), SURF); g.stroke();
  g.lineWidth = 2.5; g.beginPath(); g.moveTo(-50, FLOOR); g.lineTo(lerp(-50, W + 50, k0), FLOOR); g.stroke(); g.restore();
  // depth axis, ticks every 2,500 ft, labels every 5,000
  g.globalAlpha = k0; g.strokeStyle = C.steel; g.lineWidth = 1.5; g.beginPath(); g.moveTo(AX, SURF); g.lineTo(AX, FLOOR); g.stroke();
  for (let f = 0; f <= P.axis_ft && yOf(f) <= FLOOR + 1; f += 2500) { const y = yOf(f); g.beginPath(); g.moveTo(AX - (f % 5000 ? 8 : 16), y); g.lineTo(AX, y); g.stroke(); if (f % 5000 === 0) T(g, f ? f.toLocaleString('en-US') : '0 FT', AX - 26, y + 10, '500 28px JM', C.steel, 'right', TX); }
  g.globalAlpha = 1;
  // the ship at the surface (schematic line art)
  profile(g, th, SX0, SURF, SS, { k: eo(seg(t, P.draw_at, P.draw_at + 0.8)), water: false, fill: 'rgba(11,26,44,0.9)' });
  // comparisons
  for (const c of P.comps || []) { const k = eo(seg(t, c.at, c.at + 0.5)); if (k <= 0) continue; const y = yOf(c.ft); g.save(); g.strokeStyle = C.ice; g.lineWidth = 2; g.setLineDash([14, 10]); g.beginPath(); g.moveTo(AX, y); g.lineTo(lerp(AX, 1760, k), y); g.stroke(); g.restore();
    g.globalAlpha = seg(t, c.at + 0.2, c.at + 0.4); T(g, c.text, 1760, y - 18, '700 36px IB', C.ice, 'right', TX); if (c.sub) { g.font = '700 36px IB'; const w = g.measureText(c.text).width; T(g, c.sub, 1760 - w - 20, y - 18, '500 28px JM', C.steel, 'right', TX); } g.globalAlpha = 1; }
  // the drop: a dashed line from the surface to the floor point
  const fx = P.ship_x, kd = eio(seg(t, P.drop.at, P.drop.at + P.drop.dur));
  if (kd > 0) { g.save(); g.strokeStyle = C.red; g.lineWidth = 3; g.setLineDash([10, 9]); g.beginPath(); g.moveTo(fx, SURF + 40); g.lineTo(fx, lerp(SURF + 40, FLOOR, kd)); g.stroke(); g.restore(); }
  g.restore();
  // the floor point and the depth reading (screen space after the push)
  const map = (x, y) => [(x - AX) * cam + AX, (y - FLOOR) * cam + FLOOR];
  const la = eo(seg(t, P.drop.at + P.drop.dur, P.drop.at + P.drop.dur + 0.4));
  if (la > 0) { const [px, py] = map(fx, FLOOR), [ax] = map(AX, FLOOR); g.save(); g.globalAlpha = la; g.fillStyle = C.red; g.shadowColor = C.red; g.shadowBlur = 14; g.beginPath(); g.arc(px, py, 10, 0, 7); g.fill();
    g.shadowBlur = 0; g.strokeStyle = C.red; g.lineWidth = 2.5; g.beginPath(); g.moveTo(ax, py); g.lineTo(lerp(px, ax, la), py); g.stroke(); g.restore();
    g.globalAlpha = la; T(g, P.depth_text, ax + 30, py - 24, '700 56px IB', C.red, 'left', TX); g.font = '700 56px IB'; const w = g.measureText(P.depth_text).width; T(g, P.depth_sub, ax + 50 + w, py - 24, '500 34px JM', C.ice, 'left', TX); g.globalAlpha = 1; }
  if (P.floor_text) { const [, py] = map(0, FLOOR); g.globalAlpha = k0; T(g, P.floor_text, 1760, py + 50, '500 28px JM', C.steel, 'right', TX); g.globalAlpha = 1; }
  if (P.found) { const a = eo(seg(t, P.found.at, P.found.at + 0.4)); if (a > 0) { const [px, py] = map(fx, FLOOR); g.globalAlpha = a; T(g, P.found.text, px + 40, py - 100, '700 44px IB', C.ice, 'left', TX); if (P.found.sub) T(g, P.found.sub, px + 40, py - 56, '500 32px JM', C.ice, 'left', TX); g.globalAlpha = 1; } }
  T(g, P.title, 120, 130, '700 56px IB', C.ice, 'left', TX); T(g, P.kicker, 120, 178, '500 28px JM', C.steel, 'left', TX);
};
window.TEXTS = (t) => { window.render(t); return TX; };
window.EV = [{ t: P.drop.at, type: 'ping' }, { t: P.drop.at + P.drop.dur, type: 'hit' }];
window.render(0); window.READY = true;
