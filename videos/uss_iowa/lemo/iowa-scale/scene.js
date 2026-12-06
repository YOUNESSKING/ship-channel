// ANIMATION · SCHEMATIC scale sheet (scene library "scale sheet", sbr-scale): things drawn to ONE scale on a ground line, each with its
// weight. Params: dur, theme ('paper'|'line'), items [{kind:'man'|'shell'|'car'|'bag', label, sub, at, red}], ftpx (px per foot), title, kicker, big, big_at
import { C, params, theme, sheet, T, seg, eo } from './bb61.js';
const W = 1920, H = 1080, g = document.getElementById('c').getContext('2d');
const P = params({ dur: 5, theme: 'paper', ftpx: 70, items: [{ kind: 'man', label: 'A SAILOR', sub: '≈ 6 FT', at: 0.3 }, { kind: 'shell', label: 'ONE SHELL', sub: '2,700 LB', at: 1.0, red: true }, { kind: 'car', label: 'A SMALL CAR', sub: '≈ 2,700 LB', at: 2.0 }],
  title: 'ONE 16-INCH SHELL', kicker: 'ANIMATION · SCHEMATIC · TO SCALE', big: '', big_at: 9 });
window.DUR = P.dur; const th = theme(P.theme);
await document.fonts.load('700 60px IB'); await document.fonts.load('26px JM');
const GY = 740; let TX = [];
// shapes in feet, origin bottom-left, width w
const SH = {
  man: { w: 1.6, draw: (p) => { const f = P.ftpx; g.beginPath(); g.arc(p + 0.8 * f, GY - 5.55 * f, 0.42 * f, 0, 7); g.moveTo(p + 0.8 * f, GY - 5.1 * f); g.lineTo(p + 0.8 * f, GY - 2.8 * f); g.moveTo(p + 0.2 * f, GY - 4.4 * f); g.lineTo(p + 0.8 * f, GY - 4.8 * f); g.lineTo(p + 1.4 * f, GY - 4.4 * f); g.moveTo(p + 0.35 * f, GY); g.lineTo(p + 0.8 * f, GY - 2.8 * f); g.lineTo(p + 1.25 * f, GY); } },
  shell: { w: 1.34, draw: (p) => { const f = P.ftpx, w = 1.33 * f, h = 6.0 * f; g.beginPath(); g.moveTo(p, GY); g.lineTo(p, GY - h * 0.62); g.quadraticCurveTo(p, GY - h * 0.92, p + w / 2, GY - h); g.quadraticCurveTo(p + w, GY - h * 0.92, p + w, GY - h * 0.62); g.lineTo(p + w, GY); g.closePath();
    g.moveTo(p, GY - 0.6 * f); g.lineTo(p + w, GY - 0.6 * f); g.moveTo(p, GY - 0.9 * f); g.lineTo(p + w, GY - 0.9 * f); } },
  car: { w: 13.5, draw: (p) => { const f = P.ftpx; g.beginPath(); g.moveTo(p, GY - 1.2 * f); g.lineTo(p, GY - 2.4 * f); g.lineTo(p + 3 * f, GY - 2.7 * f); g.lineTo(p + 4.6 * f, GY - 4.3 * f); g.lineTo(p + 9.4 * f, GY - 4.3 * f); g.lineTo(p + 11.2 * f, GY - 2.7 * f); g.lineTo(p + 13.5 * f, GY - 2.4 * f); g.lineTo(p + 13.5 * f, GY - 1.2 * f); g.closePath();
    for (const x of [2.8, 10.6]) { g.moveTo(p + (x + 1.05) * f, GY - 1.05 * f); g.arc(p + x * f, GY - 1.05 * f, 1.05 * f, 0, 7); } } },
  bag: { w: 2.6, draw: (p) => { const f = P.ftpx, w = 2.5 * f, h = 1.35 * f; g.beginPath(); g.roundRect(p, GY - h, w, h, 0.25 * f); g.moveTo(p + 0.15 * f, GY - h); g.lineTo(p + 0.15 * f, GY); } },
};
window.render = (t) => {
  TX = []; sheet(g, th);
  g.strokeStyle = th.soft; g.lineWidth = 2; g.beginPath(); g.moveTo(120, GY); g.lineTo(W - 120, GY); g.stroke();
  // ruler (feet) along the ground
  for (let x = 0; x * P.ftpx < W - 240; x++) { g.beginPath(); g.moveTo(120 + x * P.ftpx, GY); g.lineTo(120 + x * P.ftpx, GY + (x % 5 ? 10 : 22)); g.stroke(); }
  T(g, `GRID: ONE TICK = 1 FT`, 120, GY + 66, '500 28px JM', th.sub, 'left', TX);
  const gap = P.gap ?? Math.max(2.4 * P.ftpx, 230); let x = 240; const tot = (P.items || []).reduce((s, it) => s + SH[it.kind].w * P.ftpx + gap, -gap); x = (W - tot) / 2;
  for (const it of P.items || []) { const sh = SH[it.kind], a = eo(seg(t, it.at, it.at + 0.45)); const w = sh.w * P.ftpx;
    if (a > 0) { g.save(); g.globalAlpha = a; g.translate(0, (1 - a) * 30); g.strokeStyle = it.red ? C.red : th.line; g.lineWidth = 3.2; g.lineJoin = 'round'; g.lineCap = 'round';
      if (th.glow) { g.shadowColor = g.strokeStyle; g.shadowBlur = 12; } g.fillStyle = it.red ? 'rgba(217,87,43,0.16)' : th.fillDim; sh.draw(x); g.fill(); g.stroke(); if (it.trim) { g.fillStyle = C.red; g.globalAlpha = 0.9 * a; g.fillRect(x + w - 0.32 * P.ftpx, GY - 1.35 * P.ftpx, 0.22 * P.ftpx, 1.35 * P.ftpx); } if (it.ends) { const e = eo(seg(t, it.ends_at ?? it.at, (it.ends_at ?? it.at) + 0.3)); if (e > 0) { g.fillStyle = C.red; g.globalAlpha = 0.85 * a * e; g.fillRect(x + 0.08 * P.ftpx, GY - 1.35 * P.ftpx, 0.2 * P.ftpx, 1.35 * P.ftpx); g.fillRect(x + w - 0.28 * P.ftpx, GY - 1.35 * P.ftpx, 0.2 * P.ftpx, 1.35 * P.ftpx); g.globalAlpha = a; } } if (it.wood) { g.fillStyle = th.soft; for (let q = 0; q < 26; q++) { const qx = x + 0.4 * P.ftpx + (q * 37 % 100) / 100 * 1.6 * P.ftpx, qy = GY - 0.25 * P.ftpx - (q * 53 % 100) / 100 * 0.85 * P.ftpx; g.beginPath(); g.arc(qx, qy, 4, 0, 7); g.fill(); } } g.restore();
      g.globalAlpha = a; T(g, it.label, x + w / 2, GY + 130, '700 40px IB', it.red ? C.red : th.text, 'center', TX); if (it.sub) T(g, it.sub, x + w / 2, GY + 175, '500 32px JM', th.sub, 'center', TX); g.globalAlpha = 1; }
    x += w + gap; }
  T(g, P.title, 120, 130, '700 56px IB', th.text, 'left', TX); T(g, P.kicker, 120, 178, '500 28px JM', th.sub, 'left', TX);
  if (P.big) { const a = eo(seg(t, P.big_at, P.big_at + 0.4)); if (a > 0) { g.globalAlpha = a; T(g, P.big, W - 120, 300, '700 96px IB', C.red, 'right', TX); g.globalAlpha = 1; } }
};
window.TEXTS = (t) => { window.render(t); return TX; };
window.render(0); window.READY = true;
