// ANIMATION · SCHEMATIC (cross-section look): USS Yorktown seen from ASTERN, line art on the navy sheet, hull section + open hangar +
// flight deck + the island on her starboard side (to the RIGHT seen from astern). She rolls to port (left) to `deg` degrees on its
// word: the waterline stays level, a protractor arc with a big red number counts up the angle, an optional dashed "flight deck level"
// ghost shows where the deck was. Optional water inside the hull on the low side (flood k). Positions and shapes SCHEMATIC.
// Params: dur, theme, title, kicker, steps [{at, deg, dur}] (the roll in steps), num_at (when the number appears), unit ('°'),
// labels [{text, sub, x, y, at, red, align}], flood {at, k}, ghost (bool), side_labels (bool: PORT / STARBOARD under the hull)
import { C, params, theme, sheet, T, setHalo, seg, eo, eio, lerp, clamp, SECTION } from './cv5.js';
const W = 1920, H = 1080, g = document.getElementById('c').getContext('2d');
const P = params({ dur: 6, theme: 'line', title: 'A LIST OF 26 DEGREES', kicker: 'ANIMATION · SCHEMATIC · SEEN FROM ASTERN', steps: [{ at: 0.6, deg: 26, dur: 3 }],
  num_at: 0.6, unit: '°', labels: [], flood: null, ghost: true, side_labels: true });
window.DUR = P.dur; const th = theme(P.theme); setHalo(th.bg);
await document.fonts.load('700 60px IB'); await document.fonts.load('26px JM');
const S = 5.0, CX = 1000, WY = 700; let TX = [];
const ang = (t) => { let d = 0; for (const s of P.steps) d = lerp(d, s.deg, eio(seg(t, s.at, s.at + (s.dur || 1.5)))); return d; };
const ROLL_C = [0, 4];   // roll centre (feet): on the centreline near the waterline
window.render = (t) => {
  TX = []; sheet(g, th);
  const d = ang(t), a = d * Math.PI / 180;   // roll to port = counter-clockwise on screen (port is LEFT seen from astern)
  const P_ = ([z, y]) => { const x = z - ROLL_C[0], yy = y - ROLL_C[1]; const rx = x * Math.cos(a) - yy * Math.sin(a), ry = x * Math.sin(a) + yy * Math.cos(a); return [CX + rx * S, WY - (ry + ROLL_C[1]) * S]; };
  // sea: level water line + a faint water body under it
  g.save(); g.fillStyle = th.name === 'paper' ? 'rgba(11,26,44,0.06)' : 'rgba(5,13,24,0.45)'; g.fillRect(0, WY, W, H - WY); g.restore();
  const ln = (pts, close, lw = 2.6, col) => { g.save(); g.strokeStyle = col || th.line; g.lineWidth = lw; g.lineJoin = 'round'; if (th.glow) { g.shadowColor = col || th.line; g.shadowBlur = th.glow; } g.beginPath(); pts.map(P_).forEach((p, i) => (i ? g.lineTo(...p) : g.moveTo(...p))); if (close) g.closePath(); g.stroke(); g.restore(); };
  if (P.ghost && d > 1) { g.save(); g.globalAlpha = 0.5 * clamp(d / 6); g.strokeStyle = th.soft; g.lineWidth = 2; g.setLineDash([10, 10]); g.beginPath(); g.moveTo(CX - 54 * S - 40, WY - 58 * S); g.lineTo(CX + 54 * S + 40, WY - 58 * S); g.stroke(); g.restore();
    g.globalAlpha = 0.8 * clamp(d / 6); T(g, 'FLIGHT DECK LEVEL', CX + 54 * S + 40, WY - 58 * S - 16, '500 28px JM', th.sub, 'right', TX); g.globalAlpha = 1; }
  // flooding on the low (port) side inside the hull, kept level
  if (P.flood) { const k = eo(seg(t, P.flood.at, P.flood.at + 1.2)) * (P.flood.k ?? 0.5); if (k > 0) { g.save(); g.beginPath(); SECTION.hull.map(P_).forEach((p, i) => (i ? g.lineTo(...p) : g.moveTo(...p))); g.closePath(); g.clip();
    const lowY = Math.max(...SECTION.hull.map(P_).map((p) => p[1])); g.fillStyle = 'rgba(159,220,240,0.30)'; g.fillRect(0, lowY - k * 26 * S, W, H); g.restore(); } }
  g.save(); g.fillStyle = th.name === 'paper' ? 'rgba(11,26,44,0.06)' : 'rgba(159,220,240,0.06)'; g.beginPath(); SECTION.hull.map(P_).forEach((p, i) => (i ? g.lineTo(...p) : g.moveTo(...p))); g.closePath(); g.fill(); g.restore();
  ln(SECTION.hull, false); ln(SECTION.deck, true); ln(SECTION.island, false, 2.2); ln(SECTION.stack, false, 2.2); ln(SECTION.mast, false, 2);
  for (const z of [-41.5, -20, 0, 20, 41.5]) ln([[z, 30], [z, 56]], false, 1.2);
  ln([[-41.5, 30], [41.5, 30]], false, 1.6);
  // water line on top (level)
  g.save(); g.strokeStyle = th.line; g.globalAlpha = 0.7; g.lineWidth = 1.6; g.setLineDash([12, 10]); g.beginPath(); g.moveTo(80, WY); g.lineTo(W - 80, WY); g.stroke(); g.restore();
  // protractor: vertical reference + the mast line, arc between, number
  if (d > 0.3) { const top = P_([0, 70]), base = [CX, WY - 4 * S]; const r = 66 * S - 4 * S; g.save(); g.strokeStyle = th.soft; g.lineWidth = 2; g.setLineDash([8, 8]); g.beginPath(); g.moveTo(base[0], base[1]); g.lineTo(base[0], base[1] - r - 30); g.stroke(); g.setLineDash([]);
    g.strokeStyle = P.arc_red === false ? C.ice : C.red; g.lineWidth = 4; g.shadowColor = P.arc_red === false ? C.ice : C.red; g.shadowBlur = 10; g.beginPath(); g.arc(base[0], base[1], r * 0.9, -Math.PI / 2 - a, -Math.PI / 2, false); g.stroke(); g.restore(); }
  { const na = eo(seg(t, P.num_at, P.num_at + 0.4)); if (na > 0) { g.globalAlpha = na; T(g, `${Math.round(d)}${P.unit}`, 400, 470, '700 150px IB', C.red, 'center', TX); T(g, 'LIST TO PORT', 400, 526, '500 30px JM', th.sub, 'center', TX); g.globalAlpha = 1; } }
  if (P.side_labels) { T(g, 'PORT', CX - 48 * S, WY + 190, '500 30px JM', th.sub, 'center', TX); T(g, 'STARBOARD', CX + 48 * S, WY + 190, '500 30px JM', th.sub, 'center', TX); }
  for (const l of P.labels || []) { const la = eo(seg(t, l.at, l.at + 0.35)); if (la <= 0) continue; g.globalAlpha = la; T(g, l.text, l.x ?? 400, l.y ?? 600, '700 38px IB', l.red ? C.red : th.text, l.align || 'center', TX); if (l.sub) T(g, l.sub, l.x ?? 400, (l.y ?? 600) + 40, '500 28px JM', th.sub, l.align || 'center', TX); g.globalAlpha = 1; }
  { const gr = g.createLinearGradient(0, 0, 0, 230); gr.addColorStop(0, th.name === 'paper' ? 'rgba(244,241,234,0.95)' : 'rgba(11,26,44,0.95)'); gr.addColorStop(1, 'rgba(11,26,44,0)'); g.fillStyle = gr; g.fillRect(0, 0, W, 230); }
  T(g, P.title, 120, 130, '700 56px IB', th.text, 'left', TX); T(g, P.kicker, 120, 178, '500 28px JM', th.sub, 'left', TX);
};
window.TEXTS = (t) => { window.render(t); return TX; };
window.EV = P.steps.map((s) => ({ t: s.at, type: 'groan' }));
window.render(0); window.READY = true;
