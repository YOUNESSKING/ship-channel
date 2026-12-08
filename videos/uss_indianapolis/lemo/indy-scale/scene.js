// ANIMATION · SCHEMATIC scale sheet (scene library "scale sheet", from sbr-scale / cole-scale): things drawn to ONE scale on a ground
// line with a foot ruler. No drawn people (owner rule for this video): the human-scale reference is a ship's door.
// Kinds: 'box' (a crate: w x h ft, slats), 'canister' (an upright cylinder w x h ft), 'shell8' (an 8-inch shell, ~3 ft), 'door' (a
// watertight door, 2.2 x 5.5 ft), 'car' (a small car, 13.5 ft). Sizes of the cargo are APPROXIMATE (published accounts vary).
// Params: dur, theme ('paper'|'line'), items [{kind, w, h, label, sub, at, red}], ftpx (px per foot), gap, title, kicker, big, big_at
import { C, params, theme, sheet, T, seg, eo } from './acr1.js';
const W = 1920, H = 1080, g = document.getElementById('c').getContext('2d');
const P = params({ dur: 5, theme: 'paper', ftpx: 46, items: [{ kind: 'door', label: "A SHIP'S DOOR", sub: '≈5.5 FT', at: 0.3 }, { kind: 'canister', w: 1.7, h: 2, label: 'THE CANISTER', sub: 'ABOUT 2 FT · APPROX.', at: 1.0, red: true },
  { kind: 'box', w: 15, h: 5, label: 'THE CRATE', sub: 'ABOUT 15 FT LONG · APPROX.', at: 1.8 }], title: 'THE CARGO', kicker: 'ANIMATION · SCHEMATIC · TO SCALE · SIZES APPROXIMATE', big: '', big_at: 9 });
window.DUR = P.dur; const th = theme(P.theme);
await document.fonts.load('700 60px IB'); await document.fonts.load('26px JM');
const GY = 720; let TX = [];
const SH = {
  box: { w: (it) => it.w || 6, draw: (p, it) => { const f = P.ftpx, w = (it.w || 6) * f, h = (it.h || 4) * f; g.beginPath(); g.rect(p, GY - h, w, h); for (let x = 1; x < (it.w || 6) / 1.2; x++) { g.moveTo(p + x * 1.2 * f, GY - h); g.lineTo(p + x * 1.2 * f, GY); } g.moveTo(p, GY - h); g.lineTo(p + w, GY); } },
  canister: { w: (it) => it.w || 1.7, draw: (p, it) => { const f = P.ftpx, w = (it.w || 1.7) * f, h = (it.h || 2) * f, e = w * 0.16; g.beginPath(); g.moveTo(p, GY - h + e); g.lineTo(p, GY - e); g.ellipse(p + w / 2, GY - e, w / 2, e, 0, Math.PI, 0, true); g.lineTo(p + w, GY - h + e); g.ellipse(p + w / 2, GY - h + e, w / 2, e, 0, 0, Math.PI * 2); } },
  shell8: { w: () => 0.67, draw: (p) => { const f = P.ftpx, w = 0.67 * f, h = 3.1 * f; g.beginPath(); g.moveTo(p, GY); g.lineTo(p, GY - h * 0.62); g.quadraticCurveTo(p, GY - h * 0.92, p + w / 2, GY - h); g.quadraticCurveTo(p + w, GY - h * 0.92, p + w, GY - h * 0.62); g.lineTo(p + w, GY); g.closePath(); } },
  door: { w: () => 2.2, draw: (p) => { const f = P.ftpx, w = 2.2 * f, h = 5.5 * f, r = 0.5 * f; g.beginPath(); g.roundRect(p, GY - h, w, h, r); g.moveTo(p + w - 0.35 * f, GY - h * 0.5 - 0.4 * f); g.lineTo(p + w - 0.35 * f, GY - h * 0.5 + 0.4 * f); for (const y of [0.18, 0.82]) { g.moveTo(p - 0.12 * f, GY - h * y); g.lineTo(p + 0.25 * f, GY - h * y); } } },
  car: { w: () => 13.5, draw: (p) => { const f = P.ftpx; g.beginPath(); g.moveTo(p, GY - 1.2 * f); g.lineTo(p, GY - 2.4 * f); g.lineTo(p + 3 * f, GY - 2.7 * f); g.lineTo(p + 4.6 * f, GY - 4.3 * f); g.lineTo(p + 9.4 * f, GY - 4.3 * f); g.lineTo(p + 11.2 * f, GY - 2.7 * f); g.lineTo(p + 13.5 * f, GY - 2.4 * f); g.lineTo(p + 13.5 * f, GY - 1.2 * f); g.closePath();
    for (const x of [2.8, 10.6]) { g.moveTo(p + (x + 1.05) * f, GY - 1.05 * f); g.arc(p + x * f, GY - 1.05 * f, 1.05 * f, 0, 7); } } },
};
window.render = (t) => {
  TX = []; sheet(g, th);
  g.strokeStyle = th.soft; g.lineWidth = 2; g.beginPath(); g.moveTo(120, GY); g.lineTo(W - 120, GY); g.stroke();
  for (let x = 0; x * P.ftpx < W - 240; x++) { g.beginPath(); g.moveTo(120 + x * P.ftpx, GY); g.lineTo(120 + x * P.ftpx, GY + (x % 5 ? 10 : 22)); g.stroke(); }
  T(g, 'ONE TICK = 1 FT', 120, GY + 62, '500 28px JM', th.sub, 'left', TX);
  const gap = P.gap ?? 200; const items = P.items || []; const tot = items.reduce((s, it) => s + SH[it.kind].w(it) * P.ftpx + gap, -gap); let x = (W - tot) / 2;
  for (const it of items) { const sh = SH[it.kind], a = eo(seg(t, it.at, it.at + 0.45)); const w = sh.w(it) * P.ftpx;
    if (a > 0) { g.save(); g.globalAlpha = a; g.translate(0, (1 - a) * 30); g.strokeStyle = it.red ? C.red : th.line; g.lineWidth = 3.2; g.lineJoin = 'round'; g.lineCap = 'round';
      if (th.glow) { g.shadowColor = g.strokeStyle; g.shadowBlur = 12; } g.fillStyle = it.red ? 'rgba(217,87,43,0.16)' : th.fillDim; sh.draw(x, it); g.fill(); g.stroke(); g.restore();
      g.globalAlpha = a; T(g, it.label, x + w / 2, GY + 130, '700 40px IB', it.red ? C.red : th.text, 'center', TX); if (it.sub) T(g, it.sub, x + w / 2, GY + 175, '500 30px JM', th.sub, 'center', TX); g.globalAlpha = 1; }
    x += w + gap; }
  T(g, P.title, 120, 130, '700 56px IB', th.text, 'left', TX); T(g, P.kicker, 120, 178, '500 28px JM', th.sub, 'left', TX);
  if (P.big) { const a = eo(seg(t, P.big_at, P.big_at + 0.4)); if (a > 0) { g.globalAlpha = a; T(g, P.big, W - 120, 330, '700 96px IB', C.red, 'right', TX); g.globalAlpha = 1; } }
};
window.TEXTS = (t) => { window.render(t); return TX; };
window.EV = (P.items || []).map((it) => ({ t: it.at, type: 'pen' }));
window.render(0); window.READY = true;
