// ANIMATION · SCHEMATIC: USS Indianapolis (CA-35) starboard profile draws on (Portland-class line art, 1945); callouts land on their
// words (cargo: 'crate' | 'canister' place the dot at CARGO positions), red torpedo hit points / holes at HITS (t1 bow, t2 forward),
// optional red highlight of a part (hl), a scale bar, a push-in toward fx/fy (ship feet).
// Params: dur, theme ('line'|'paper'), title, kicker, draw, hl, hl_at, callouts [{text, sub, x, y | cargo, at, up, red, dx, elbow (px above the point where
// the leader turns toward dx; keeps it clear of masts)}],
// hits [{id:'t1'|'t2', at, text, sub, hole}], through {x, at, dur, text, sub, dx, dy, align} (a bomb straight through the hull), zoom, zoom_at, fx, fy, scale {at, text}
import { C, L, params, theme, sheet, T, setHalo, setSide, pline, profile, hole, hit, through, CARGO, pt, seg, eo, eio } from './cv5.js';
const W = 1920, H = 1080, g = document.getElementById('c').getContext('2d');
const P = params({ dur: 5, theme: 'line', title: 'USS YORKTOWN (CV-5)', kicker: 'SCHEMATIC · YORKTOWN CLASS · STARBOARD SIDE · 1942', draw: 1.2, hl: 0, hl_at: 0,
  side: 'starboard', callouts: [], hits: [], bombs: [], through: null, zoom: 1, zoom_at: 0, fx: 400, fy: 0, scale: null });
window.DUR = P.dur; setSide(P.side); const th = theme(P.theme); setHalo(th.bg);
await document.fonts.load('700 60px IB'); await document.fonts.load('26px JM');
const S = 1600 / L, X0 = 160, Y0 = 700; let TX = [];
window.render = (t) => {
  TX = []; sheet(g, th);
  const z = 1 + (P.zoom - 1) * eio(seg(t, P.zoom_at, P.zoom_at + 1.4)); const [fx, fy] = pt(X0, Y0, S, P.fx, P.fy); const kz = P.zoom > 1 ? (z - 1) / (P.zoom - 1) : 0;
  g.save(); g.translate(fx + (W / 2 - fx) * kz, fy + (620 - fy) * kz); g.scale(z, z); g.translate(-fx, -fy);
  const map = ([x, y]) => [(x - fx) * z + fx + (W / 2 - fx) * kz, (y - fy) * z + fy + (620 - fy) * kz];   // labels drawn unscaled at the zoomed position
  profile(g, th, X0, Y0, S, { k: eo(seg(t, 0, P.draw)), hl: t >= P.hl_at ? P.hl : 0, hlAlpha: eo(seg(t, P.hl_at, P.hl_at + 0.3)) });
  for (const h of P.hits || []) { const q = hit(h.id), k = eo(seg(t, h.at, h.at + 0.4)); if (k <= 0) continue;
    if (h.hole) hole(g, X0, Y0, S, eio(seg(t, h.at, h.at + 0.6)), { id: h.id });
    else { const [x, y] = pt(X0, Y0, S, q.x, q.y); g.save(); g.fillStyle = C.red; g.strokeStyle = C.red; g.lineWidth = 3; g.shadowColor = C.red; g.shadowBlur = 12; g.beginPath(); g.arc(x, y, 9, 0, 7); g.fill();
      g.globalAlpha = 1 - k * 0.6; g.beginPath(); g.arc(x, y, 12 + 40 * k, 0, 7); g.stroke(); g.restore(); } }
  for (const b of P.bombs || []) through(g, X0, Y0, S, eio(seg(t, b.at, b.at + (b.dur || 0.7))), { id: b.id, decks: b.decks || null });
  if (P.through) through(g, X0, Y0, S, eio(seg(t, P.through.at, P.through.at + (P.through.dur || 0.8))), { x: P.through.x ?? 80 });
  // callout leaders in the zoomed space
  const CO = (P.callouts || []).map((c) => { const q = c.cargo ? CARGO[c.cargo] : c; return Object.assign({ text: c.cargo ? q.label : '' }, c, { x: q.x, y: q.y }); });
  // leaders stop BELOW the label block (title + sub), so they never cut through the sub-label; with dx they turn (elbow) toward the label
  for (const c of CO) { const a = eo(seg(t, c.at, c.at + 0.35)); if (a <= 0) continue; const [x, y] = pt(X0, Y0, S, c.x, c.y); const top = ((c.up ?? 200) - (c.sub ? 40 : 4)) / z, dx = (c.dx || 0) / z;
    const el = c.elbow != null ? c.elbow / z : top, pts = Math.abs(dx) > 1 ? [[x, y], [x, y - el], [x + dx, y - el], [x + dx, y - top]] : [[x, y], [x, y - top]];
    g.save(); g.globalAlpha = Math.min(1, a * 3); g.strokeStyle = c.red ? C.red : th.line; g.lineWidth = 2.4 / z; g.shadowBlur = 0; pline(g, pts, a); g.fillStyle = c.red ? C.red : th.line; g.beginPath(); g.arc(x, y, 6 / z, 0, 7); g.fill(); g.restore(); }
  if (P.scale) { const a = eo(seg(t, P.scale.at, P.scale.at + 0.5)); if (a > 0) { const [xa, y] = pt(X0, Y0, S, 0, -72), [xb] = pt(X0, Y0, S, L, -72); g.save(); g.globalAlpha = a; g.strokeStyle = th.line; g.lineWidth = 2;
    g.beginPath(); g.moveTo(xa, y - 14); g.lineTo(xa, y + 14); g.moveTo(xa, y); g.lineTo(xa + (xb - xa) * a, y); g.moveTo(xb, y - 14); g.lineTo(xb, y + 14); g.stroke(); g.restore(); } }
  g.restore();
  for (const c of CO) { const a = eo(seg(t, c.at, c.at + 0.35)); if (a <= 0) continue; const [x, y] = map(pt(X0, Y0, S, c.x, c.y)); const up = c.up ?? 200, col = c.red ? C.red : th.text;
    g.globalAlpha = a; T(g, c.text, x + (c.dx || 0), y - up - 16, '700 36px IB', col, 'center', TX); if (c.sub) T(g, c.sub, x + (c.dx || 0), y - up + 24, '500 28px JM', th.sub, 'center', TX); g.globalAlpha = 1; }
  for (const h of P.hits || []) { const q = hit(h.id), a = eo(seg(t, h.at + 0.2, h.at + 0.6)); if (a <= 0 || h.text === '') continue; const [x] = map(pt(X0, Y0, S, q.x, q.y)), [, yk] = map(pt(X0, Y0, S, q.x, -24));
    g.globalAlpha = a; T(g, h.text ?? q.label, x + (h.dx || 0), yk + 64, '700 40px IB', C.red, 'center', TX); if (h.sub) T(g, h.sub, x + (h.dx || 0), yk + 106, '500 28px JM', th.sub, 'center', TX); g.globalAlpha = 1; }
  for (const b of P.bombs || []) { const q = hit(b.id), a = eo(seg(t, b.at + 0.5, b.at + 0.9)); if (a <= 0 || b.text === '') continue; const [x, y] = map(pt(X0, Y0, S, q.x, 110));
    g.globalAlpha = a; T(g, b.text ?? q.label, x + (b.dx || 0), y - 40 - (b.dy || 0), '700 36px IB', C.red, 'center', TX); if (b.sub) T(g, b.sub, x + (b.dx || 0), y - 4 - (b.dy || 0), '500 28px JM', th.sub, 'center', TX); g.globalAlpha = 1; }
  if (P.through && P.through.text) { const a = eo(seg(t, P.through.at + 0.5, P.through.at + 0.9)); if (a > 0) { const [x, y] = map(pt(X0, Y0, S, P.through.x ?? 80, 60)); g.globalAlpha = a; T(g, P.through.text, x + (P.through.dx ?? 0), y - 40 + (P.through.dy ?? 0), '700 40px IB', C.red, P.through.align || 'left', TX); if (P.through.sub) T(g, P.through.sub, x + (P.through.dx ?? 0), y + 4 + (P.through.dy ?? 0), '500 30px JM', th.sub, P.through.align || 'left', TX); g.globalAlpha = 1; } }
  if (P.scale) { const a = eo(seg(t, P.scale.at, P.scale.at + 0.5)); if (a > 0) { const [xa, y] = map(pt(X0, Y0, S, 0, -72)), [xb] = map(pt(X0, Y0, S, L, -72)); g.globalAlpha = a; T(g, P.scale.text, (xa + xb) / 2, y + 58, '700 40px IB', th.text, 'center', TX); g.globalAlpha = 1; } }
  { const gr = g.createLinearGradient(0, 0, 0, 230); gr.addColorStop(0, th.name === 'paper' ? 'rgba(244,241,234,0.95)' : 'rgba(11,26,44,0.95)'); gr.addColorStop(1, th.name === 'paper' ? 'rgba(244,241,234,0)' : 'rgba(11,26,44,0)'); g.fillStyle = gr; g.fillRect(0, 0, W, 230); }
  T(g, P.title, 120, 130, '700 56px IB', th.text, 'left', TX); T(g, P.kicker, 120, 178, '500 28px JM', th.sub, 'left', TX);
};
window.TEXTS = (t) => { window.render(t); return TX; };
window.EV = (P.hits || []).concat(P.bombs || []).map((h) => ({ t: h.at, type: 'hit' })).concat((P.callouts || []).map((c) => ({ t: c.at, type: 'pen' })));
window.render(0); window.READY = true;
