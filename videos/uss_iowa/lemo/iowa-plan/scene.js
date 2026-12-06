// ANIMATION · SCHEMATIC: the Iowa's side profile draws on; one turret lights red; optional callouts and a push-in on that turret.
// Params: dur, theme ('line'|'paper'), hl (turret 1-3, 0 none), hl_at, title, kicker, callouts [{text, n|x, at}], zoom (push-in factor at end), zoom_at
import { C, L, params, theme, sheet, T, profile, turretCentre, seg, eo, eio } from './bb61.js';
const W = 1920, H = 1080, g = document.getElementById('c').getContext('2d');
const P = params({ dur: 5, theme: 'line', hl: 2, hl_at: 1.2, title: 'USS IOWA (BB-61)', kicker: 'SCHEMATIC · SIDE VIEW', callouts: [{ text: 'TURRET TWO', n: 2, at: 1.4 }], zoom: 1, zoom_at: 2.5, big: '', big_at: 9 });
window.DUR = P.dur; const th = theme(P.theme);
await document.fonts.load('700 60px IB'); await document.fonts.load('26px JM');
const S = 1680 / L, X0 = 120, Y0 = 660; let TX = [];
window.render = (t) => {
  TX = []; sheet(g, th);
  const z = 1 + (P.zoom - 1) * eio(seg(t, P.zoom_at, P.dur)); const [fx, fy] = P.hl ? turretCentre(X0, Y0, S, P.hl) : [W / 2, Y0];
  g.save(); g.translate(fx, fy); g.scale(z, z); g.translate(-fx, -fy);
  profile(g, th, X0, Y0, S, { k: eo(seg(t, 0, 1.1)), hl: t >= P.hl_at ? P.hl : 0, hlAlpha: eo(seg(t, P.hl_at, P.hl_at + 0.3)) });
  for (const c of P.callouts || []) { const a = eo(seg(t, c.at, c.at + 0.35)); if (a <= 0) continue;
    const [tx, ty] = c.n ? turretCentre(X0, Y0, S, c.n) : [X0 + c.x * S, Y0 - (c.y || 40) * S]; const up = c.up ?? 150;
    g.save(); g.globalAlpha = a; g.strokeStyle = c.red === false ? th.soft : C.red; g.lineWidth = 2.5; g.beginPath(); g.moveTo(tx, ty - 14); g.lineTo(tx, ty - up * a); g.stroke();
    g.beginPath(); g.arc(tx, ty, 7, 0, 7); g.fillStyle = c.red === false ? th.soft : C.red; g.fill();
    g.save(); g.shadowBlur = 0; g.fillStyle = th.bg; g.globalAlpha *= 0.85; g.font = '700 44px IB'; const tw = g.measureText(c.text).width; g.fillRect(tx - tw / 2 - 12, ty - up - 62, tw + 24, 60); g.restore(); T(g, c.text, tx, ty - up - 14, '700 44px IB', c.red === false ? th.text : C.red, 'center', z === 1 ? TX : null); if (c.sub) T(g, c.sub, tx, ty - up + 24, '500 28px JM', th.sub, 'center', z === 1 ? TX : null); g.restore(); }
  g.restore();
  T(g, P.title, 120, 130, '700 56px IB', th.text, 'left', TX); T(g, P.kicker, 120, 178, '500 28px JM', th.sub, 'left', TX);
  if (P.big) { const a = eo(seg(t, P.big_at, P.big_at + 0.4)); if (a > 0) { g.globalAlpha = a; T(g, P.big, W - 120, 960, '700 110px IB', C.red, 'right', TX); g.globalAlpha = 1; } }
};
window.TEXTS = (t) => { window.render(t); return TX; };
window.render(0); window.READY = true;
