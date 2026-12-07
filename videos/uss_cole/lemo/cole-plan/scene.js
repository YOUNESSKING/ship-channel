// ANIMATION · SCHEMATIC: USS Cole's port side profile draws on (Arleigh Burke Flight I line art); optional callouts on their words,
// the 5-inch gun lit (hl 1), the blast hole tearing open amidships at the waterline (hole {at, dur, text}), a scale bar, a push-in.
// Params: dur, theme ('line'|'paper'), title, kicker, draw, hl, hl_at, callouts [{text, x, y, at, up, red, dx}], hole, zoom, zoom_at, fx, fy, scale {at, text}
import { C, L, params, theme, sheet, T, profile, hole, HOLE, pt, seg, eo, eio } from './acr1.js';
const W = 1920, H = 1080, g = document.getElementById('c').getContext('2d');
const P = params({ dur: 5, theme: 'line', title: 'USS COLE (DDG-67)', kicker: 'SCHEMATIC · ARLEIGH BURKE CLASS · PORT SIDE', draw: 1.2, hl: 0, hl_at: 0, callouts: [], hole: null, zoom: 1, zoom_at: 0, fx: 286, fy: 0, scale: null });
window.DUR = P.dur; const th = theme(P.theme);
await document.fonts.load('700 60px IB'); await document.fonts.load('26px JM');
const S = 1600 / L, X0 = 160, Y0 = 690; let TX = [];
window.render = (t) => {
  TX = []; sheet(g, th);
  const z = 1 + (P.zoom - 1) * eio(seg(t, P.zoom_at, P.zoom_at + 1.4)); const [fx, fy] = pt(X0, Y0, S, P.fx, P.fy); const kz = P.zoom > 1 ? (z - 1) / (P.zoom - 1) : 0;
  g.save(); g.translate(fx + (W / 2 - fx) * kz, fy + (600 - fy) * kz); g.scale(z, z); g.translate(-fx, -fy); const rec = z === 1 ? TX : null;
  profile(g, th, X0, Y0, S, { k: eo(seg(t, 0, P.draw)), hl: t >= P.hl_at ? P.hl : 0, hlAlpha: eo(seg(t, P.hl_at, P.hl_at + 0.3)) });
  if (P.hole) { const k = eio(seg(t, P.hole.at, P.hole.at + (P.hole.dur || 0.6))); hole(g, X0, Y0, S, k);
    if (P.hole.text) { const a = eo(seg(t, P.hole.at + 0.4, P.hole.at + 0.8)); if (a > 0) { const [x, y] = pt(X0, Y0, S, HOLE.x, HOLE.y0); g.globalAlpha = a; T(g, P.hole.text, x, y + 90, '700 40px IB', C.red, 'center', rec); if (P.hole.sub) T(g, P.hole.sub, x, y + 132, '500 28px JM', th.sub, 'center', rec); g.globalAlpha = 1; } } }
  for (const c of P.callouts || []) { const a = eo(seg(t, c.at, c.at + 0.35)); if (a <= 0) continue; const [x, y] = pt(X0, Y0, S, c.x, c.y); const up = c.up ?? 160, col = c.red ? C.red : th.text;
    g.save(); g.globalAlpha = a; g.strokeStyle = c.red ? C.red : th.line; g.lineWidth = 2; g.beginPath(); g.moveTo(x, y); g.lineTo(x, y - up * a); g.stroke(); g.fillStyle = c.red ? C.red : th.line; g.beginPath(); g.arc(x, y, 6, 0, 7); g.fill(); g.restore();
    g.globalAlpha = a; T(g, c.text, x + (c.dx || 0), y - up - 16, '700 36px IB', col, 'center', rec); if (c.sub) T(g, c.sub, x + (c.dx || 0), y - up + 22, '500 26px JM', th.sub, 'center', rec); g.globalAlpha = 1; }
  if (P.scale) { const a = eo(seg(t, P.scale.at, P.scale.at + 0.5)); if (a > 0) { const [xa, y] = pt(X0, Y0, S, 0, -40), [xb] = pt(X0, Y0, S, L, -40); g.save(); g.globalAlpha = a; g.strokeStyle = th.line; g.lineWidth = 2;
    g.beginPath(); g.moveTo(xa, y - 14); g.lineTo(xa, y + 14); g.moveTo(xa, y); g.lineTo(xa + (xb - xa) * a, y); g.moveTo(xb, y - 14); g.lineTo(xb, y + 14); g.stroke(); g.restore(); g.globalAlpha = a; T(g, P.scale.text, (xa + xb) / 2, y + 56, '700 40px IB', th.text, 'center', rec); g.globalAlpha = 1; } }
  g.restore();
  { const gr = g.createLinearGradient(0, 0, 0, 230); gr.addColorStop(0, th.name === 'paper' ? 'rgba(244,241,234,0.95)' : 'rgba(11,26,44,0.95)'); gr.addColorStop(1, th.name === 'paper' ? 'rgba(244,241,234,0)' : 'rgba(11,26,44,0)'); g.fillStyle = gr; g.fillRect(0, 0, W, 230); }
  T(g, P.title, 120, 130, '700 56px IB', th.text, 'left', TX); T(g, P.kicker, 120, 178, '500 28px JM', th.sub, 'left', TX);
};
window.TEXTS = (t) => { window.render(t); return TX; };
window.EV = P.hole ? [{ t: P.hole.at, type: 'hit' }] : [];
window.render(0); window.READY = true;
