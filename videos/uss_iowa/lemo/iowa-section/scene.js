// ANIMATION · SCHEMATIC: a 16-inch turret cut open, magazines to gun room. Levels light up in turn (seq), a powder car rides the hoist
// (hoist_at), and a count can be written per level (counts). Params: dur, theme, seq [{id, at}], hoist_at, hoist_dur, counts [{id, text, at, red}],
// title, kicker, gun (elevation deg), zoom, zoom_at, fx, fy
import { C, params, theme, sheet, T, turretSection, LEVELS, R, seg, eo, eio } from './bb61.js';
const W = 1920, H = 1080, g = document.getElementById('c').getContext('2d');
const P = params({ dur: 5, theme: 'line', seq: [{ id: 'mag', at: 0.8 }, { id: 'annular', at: 1.4 }, { id: 'house', at: 2.2 }], hoist_at: 1.6, hoist_dur: 1.6, counts: [],
  title: 'INSIDE A 16-INCH TURRET', kicker: 'ANIMATION · SCHEMATIC · LEVELS APPROX.', gun: 2, zoom: 1, zoom_at: 3, fx: 0.5, fy: 0.4 });
window.DUR = P.dur; const th = theme(P.theme); if (P.lit_steel) th.litFill = '#7FA6BA';
await document.fonts.load('700 60px IB'); await document.fonts.load('26px JM');
const S = 12.5, CX = 1000, DY = 360; let TX = [];
window.render = (t) => {
  TX = []; sheet(g, th);
  const z = 1 + (P.zoom - 1) * eio(seg(t, P.zoom_at, P.dur)); const fx = P.fx * W, fy = P.fy * H;
  g.save(); g.translate(fx, fy); g.scale(z, z); g.translate(-fx, -fy);
  const lit = {}; for (const q of P.seq || []) lit[q.id] = Math.max(lit[q.id] || 0, eo(seg(t, q.at, q.at + 0.35)) * (q.off ? 1 - eo(seg(t, q.off, q.off + 0.3)) : 1));
  const hk = P.hoist_at >= 0 ? seg(t, P.hoist_at, P.hoist_at + P.hoist_dur) : -1;
  turretSection(g, th, CX, DY, S, { k: eo(seg(t, 0, 1.0)), lit, labels: eo(seg(t, 0.5, 0.9)), gun: P.gun, hoist: hk > 0 && hk < 1 ? hk : -1, TX: z === 1 ? TX : null });
  for (const c of P.counts || []) { const a = eo(seg(t, c.at, c.at + 0.3)); if (a <= 0) continue; const lv = LEVELS.find((l) => l.id === c.id); const y = DY - ((lv.y0 + lv.y1) / 2) * S;
    g.globalAlpha = a; T(g, c.text, CX + (R + 30) * S, y + 10, '700 84px IB', c.red ? C.red : th.text, 'left', z === 1 ? TX : null); if (c.sub) T(g, c.sub, CX + (R + 30) * S, y + 52, '500 32px JM', c.red ? C.red : th.sub, 'left', z === 1 ? TX : null); g.globalAlpha = 1; }
  g.restore();
  T(g, P.title, 120, 130, '700 56px IB', th.text, 'left', TX); T(g, P.kicker, 120, 178, '500 28px JM', th.sub, 'left', TX);
};
window.TEXTS = (t) => { window.render(t); return TX; };
window.render(0); window.READY = true;
