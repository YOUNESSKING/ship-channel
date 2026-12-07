// ANIMATION · SCHEMATIC: the Iowa's side profile draws on; one turret lights red; optional callouts and a push-in on that turret.
// Params: dur, theme ('line'|'paper'), hl (turret 1-3, 0 none), hl_at, title, kicker, callouts [{text, n|x, at}], zoom (push-in factor at end), zoom_at
import { C, L, params, theme, sheet, T, profile, turretCentre, seg, eo, eio } from './acr1.js';
const W = 1920, H = 1080, g = document.getElementById('c').getContext('2d');
const P = params({ dur: 5, theme: 'line', hl: 2, hl_at: 1.2, title: 'USS IOWA (BB-61)', kicker: 'SCHEMATIC · SIDE VIEW', callouts: [{ text: 'TURRET TWO', n: 2, at: 1.4 }], zoom: 1, zoom_at: 2.5, big: '', big_at: 9 });
window.DUR = P.dur; const th = theme(P.theme);
await document.fonts.load('700 60px IB'); await document.fonts.load('26px JM');
const S = 1680 / L, X0 = 120, Y0 = 660; let TX = [];
// top view (view:'top'): bow to the right, starboard below. Turrets en echelon: forward turret to starboard, after turret to port.
const PRM = P;
function topView(t) {
  const s = 4.6, x0 = 200, yc = 600, P = (x, y) => [x0 + x * s, yc + y * s], k = eo(seg(t, 0, 1.0));
  const half = (x) => x < 20 ? 18 + x * 0.5 : x > 260 ? 28.5 * Math.max(0, (324 - x) / 64) ** 0.7 : 28.5;
  const top = [], bot = []; for (let x = 0; x <= 324; x += 4) { top.push(P(x, -half(x))); bot.push(P(x, half(x))); }
  const pts = top.concat(bot.reverse()).concat([top[0]]);
  g.save(); g.strokeStyle = th.line; g.lineWidth = 2.6; g.shadowColor = th.line; g.shadowBlur = th.glow; let tot = 0; const Ls = [];
  for (let i = 0; i < pts.length - 1; i++) { const d = Math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1]); Ls.push(d); tot += d; }
  let left = tot * k; g.beginPath(); g.moveTo(...pts[0]); for (let i = 0; i < Ls.length && left > 0; i++) { const f = Math.min(1, left / Ls[i]); g.lineTo(pts[i][0] + (pts[i + 1][0] - pts[i][0]) * f, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * f); left -= Ls[i]; } g.stroke();
  if (k > 0.6) { g.globalAlpha = eo(seg(t, 0.6, 1.0)); g.lineWidth = 2; g.strokeRect(...P(100, -14), 114 * s, 28 * s); for (const fx of [146, 174]) { g.beginPath(); g.ellipse(...P(fx, 0), 6 * s, 5 * s, 0, 0, 7); g.stroke(); } }
  const turrets = [{ n: 1, x: 196, y: 22, dir: 1 }, { n: 2, x: 118, y: -22, dir: -1 }];
  for (const tu of turrets) { const a = eo(seg(t, 0.7, 1.1)); if (a <= 0) continue; const red = t >= PRM.hl_at && (PRM.hl === tu.n || PRM.hl === 3);
    g.globalAlpha = a; g.strokeStyle = red ? C.red : th.line; g.shadowColor = g.strokeStyle; g.lineWidth = red ? 3.5 : 2.4; g.beginPath(); g.arc(...P(tu.x, tu.y), 11 * s, 0, 7); g.stroke();
    for (const dy of [-4, 4]) { g.beginPath(); g.moveTo(...P(tu.x + tu.dir * 11, tu.y + dy)); g.lineTo(...P(tu.x + tu.dir * 42, tu.y + dy)); g.stroke(); } }
  if (PRM.zone) { const a = eo(seg(t, PRM.zone.at, PRM.zone.at + 0.4)); if (a > 0) { const zt = [], zb = []; for (let x = PRM.zone.x0; x <= PRM.zone.x1; x += 2) { zt.push(P(x, -half(x))); zb.push(P(x, half(x))); }
    g.globalAlpha = 0.45 * a; g.fillStyle = C.red; g.shadowBlur = 0; g.beginPath(); g.moveTo(...zt[0]); for (const q of zt.concat(zb.reverse())) g.lineTo(...q); g.closePath(); g.fill();
    g.globalAlpha = a; g.strokeStyle = C.red; g.lineWidth = 3; g.stroke(); } }
  g.restore(); g.globalAlpha = 1;
  T(g, 'BOW', ...P(334, 8), '500 28px JM', th.sub, 'left', TX);
  return P;
}
window.render = (t) => {
  TX = []; sheet(g, th);
  if (P.view === 'top') { const Pt = topView(t);
    for (const c of P.callouts || []) { const a = eo(seg(t, c.at, c.at + 0.35)); if (a <= 0) continue; const [tx, ty] = Pt(c.x, c.y);
      g.globalAlpha = a; T(g, c.text, tx, ty + (c.y > 0 ? 130 : -100), '700 44px IB', c.red === false ? th.text : C.red, 'center', TX); g.globalAlpha = 1; }
    T(g, P.title, 120, 130, '700 56px IB', th.text, 'left', TX); T(g, P.kicker, 120, 178, '500 28px JM', th.sub, 'left', TX); return; }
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
  if (P.big) { const a = eo(seg(t, P.big_at, P.big_at + 0.4)); if (a > 0) { g.globalAlpha = a; T(g, P.big, W - 120, 880, '700 110px IB', C.red, 'right', TX); g.globalAlpha = 1; } }
};
window.TEXTS = (t) => { window.render(t); return TX; };
window.render(0); window.READY = true;
