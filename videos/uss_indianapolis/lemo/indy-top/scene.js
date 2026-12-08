// ANIMATION · SCHEMATIC (night chart, line look; theme 'paper' for a paper chart): seen from above, north up. USS Indianapolis steams
// west (right to left) on a straight dashed track; the submarine I-58 lies ahead on her starboard (north) side; a spread of six
// torpedo tracks fans out (all tracks steel/ice); two reach her starboard side forward: red only on the two hit points (the bow, and
// further aft under the forward part of the bridge), the rest run on past. spread.hit_text labels the hits under the moving hull. Optional dashed ghost zigzag along her track. NOT TO SCALE (the real firing range was about 1,500 m).
// Params: dur, theme, title, kicker, ship {x0, x1, at, dur} (centre x in px, moving left), sub {x, y, at, text, sub},
// spread {at, dur, fan [u ft along her hull at the crossing, relative to the stern; >610 = ahead], hits [indices], text, hit_text [{text, at, dx, dy, align}] per hit},
// zigzag {at, text} | null, labels [{text, sub, x, y, at, red, align, size}], track_at
import { C, params, theme, sheet, T, seg, eo, eio, lerp } from './acr1.js';
const W = 1920, H = 1080, g = document.getElementById('c').getContext('2d');
const P = params({ dur: 6, theme: 'line', title: '30 JULY 1945 · JUST AFTER MIDNIGHT', kicker: 'ANIMATION · SCHEMATIC · NOT TO SCALE', track_at: 0,
  ship: { x0: 1560, x1: 1060, at: 0, dur: 6 }, sub: { x: 720, y: 330, at: 0.3, text: 'I-58', sub: 'JAPANESE SUBMARINE' },
  spread: { at: 1.6, dur: 2.4, fan: [1010, 880, 750, 570, 398, -140], hits: [3, 4], text: '' }, zigzag: null, labels: [] });
window.DUR = P.dur; const th = theme(P.theme);
await document.fonts.load('700 60px IB'); await document.fonts.load('26px JM');
const TY = 680, SC = 0.82; let TX = [];   // SC px per ft for the hull outline
const HALF = [[0, 25], [40, 30], [150, 33], [450, 33], [540, 26], [590, 12], [610, 0]];
const shipX = (t) => lerp(P.ship.x0, P.ship.x1, seg(t, P.ship.at, P.ship.at + P.ship.dur));   // centre of the hull, px
const U = (cx, u) => cx + (305 - u) * SC;   // hull feet from the stern -> screen x (bow to the LEFT, heading west)
function ship(cx, hitk) {
  const pp = (u, v) => [U(cx, u), TY - v * SC]; const ink = th.line;
  g.save(); g.strokeStyle = ink; g.lineWidth = 3; g.lineJoin = 'round'; if (th.glow) { g.shadowColor = ink; g.shadowBlur = 12; }
  g.fillStyle = th.name === 'paper' ? 'rgba(11,26,44,0.10)' : 'rgba(159,220,240,0.10)';
  g.beginPath(); HALF.forEach(([u, v], i) => (i ? g.lineTo(...pp(u, v)) : g.moveTo(...pp(u, v)))); for (const [u, v] of HALF.slice().reverse()) g.lineTo(...pp(u, -v)); g.closePath(); g.fill(); g.stroke();
  g.lineWidth = 1.8; for (const u of [495, 452, 140]) { g.beginPath(); g.arc(...pp(u, 0), 13 * SC, 0, 7); g.stroke(); }
  for (const u of [339, 297]) { g.beginPath(); g.ellipse(...pp(u, 0), 9 * SC, 7 * SC, 0, 0, 7); g.stroke(); }
  { const [x1, y1] = pp(413, 14); g.strokeRect(x1, y1, (413 - 365) * SC, 28 * SC); }
  g.restore();
}
window.render = (t) => {
  TX = []; sheet(g, th);
  if (th.name !== 'paper') { const v = g.createRadialGradient(960, 600, 300, 960, 600, 1200); v.addColorStop(0, 'rgba(5,13,24,0)'); v.addColorStop(1, 'rgba(5,13,24,0.7)'); g.fillStyle = v; g.fillRect(0, 0, W, H); }
  // her track: dashed line behind and ahead
  const ka = eo(seg(t, P.track_at, P.track_at + 0.6)); g.save(); g.globalAlpha = ka; g.strokeStyle = th.soft; g.lineWidth = 2; g.setLineDash([14, 12]); g.beginPath(); g.moveTo(1880, TY); g.lineTo(lerp(1880, 60, ka), TY); g.stroke(); g.restore();
  if (P.zigzag) { const a = eo(seg(t, P.zigzag.at, P.zigzag.at + 1.0)); if (a > 0) { const pts = []; for (let x = 1880; x >= 60; x -= 150) pts.push([x, TY + (((1880 - x) / 150) % 2 ? -70 : 70) * (x === 1880 ? 0 : 1)]);
      g.save(); g.strokeStyle = th.name === 'paper' ? C.ink : th.soft; g.globalAlpha = 1; g.lineWidth = 5; g.setLineDash([10, 10]); g.beginPath(); const n = Math.max(1, Math.round((pts.length - 1) * a)); pts.slice(0, n + 1).forEach((p, i) => (i ? g.lineTo(...p) : g.moveTo(...p))); g.stroke(); g.restore();
      g.globalAlpha = a; T(g, P.zigzag.text || 'ZIGZAG (NOT IN USE THAT NIGHT)', P.zigzag.x ?? 1820, P.zigzag.y ?? 800, '700 38px IB', th.text, P.zigzag.align || 'right', TX); g.globalAlpha = 1; } }
  const cx = shipX(t); ship(cx);
  // submarine (top view), bow toward the fan
  const sb = P.sub; if (sb) { const a = eo(seg(t, sb.at, sb.at + 0.4)); if (a > 0) { g.save(); g.globalAlpha = a; g.translate(sb.x, sb.y); g.rotate(Math.atan2(TY - sb.y, U(shipX(P.spread.at + P.spread.dur), 700) - sb.x));
      g.strokeStyle = th.line; g.lineWidth = 3; if (th.glow) { g.shadowColor = th.line; g.shadowBlur = 10; } g.beginPath(); g.ellipse(0, 0, 70, 11, 0, 0, 7); g.stroke(); g.strokeRect(-12, -6, 22, 12); g.restore();
      g.globalAlpha = a; T(g, sb.text, sb.x - 100, sb.y - 40, '700 44px IB', th.text, 'right', TX); if (sb.sub) T(g, sb.sub, sb.x - 100, sb.y + 2, '500 28px JM', th.sub, 'right', TX); g.globalAlpha = 1; } }
  // torpedo spread
  const sp = P.spread; if (sp && sb) { const th_ = sp.at + sp.dur, cxh = shipX(th_);
    sp.fan.forEach((u, i) => { const isHit = (sp.hits || []).includes(i), t0 = sp.at + i * 0.08, k = seg(t, t0, th_); if (k <= 0) return;
      const tx = U(cxh, u), ty = TY - 33 * SC; const ex = isHit ? tx : sb.x + (tx - sb.x) * 1.45, ey = isHit ? ty : sb.y + (ty - sb.y) * 1.45;
      const kk = isHit ? k : seg(t, t0, t0 + (th_ - t0) * 1.45); const hx = lerp(sb.x, ex, kk), hy = lerp(sb.y, ey, kk);
      g.save(); g.strokeStyle = isHit ? th.text : th.soft; g.lineWidth = isHit ? 4 : 2.5; g.setLineDash(isHit ? [] : [10, 9]); g.globalAlpha = isHit ? 1 : 0.85; g.beginPath(); g.moveTo(sb.x, sb.y); g.lineTo(hx, hy); g.stroke(); g.setLineDash([]);
      g.fillStyle = th.text; g.beginPath(); g.arc(hx, hy, 6, 0, 7); g.fill(); g.restore();
      if (isHit && t >= th_) { const r = eo(seg(t, th_, th_ + 0.5)); const [x, y] = [U(shipX(t), u), TY - 33 * SC]; g.save(); g.strokeStyle = C.red; g.lineWidth = 4; g.globalAlpha = 1 - 0.5 * r; g.beginPath(); g.arc(x, y, 12 + 34 * r, 0, 7); g.stroke(); g.fillStyle = C.red; g.globalAlpha = 1; g.beginPath(); g.arc(x, y, 10, 0, 7); g.fill(); g.restore();
        const hi = (sp.hits || []).indexOf(i), ht = (sp.hit_text || [])[hi]; if (ht) { const la = eo(seg(t, ht.at ?? th_ + 0.2, (ht.at ?? th_ + 0.2) + 0.35)); if (la > 0) {
          const pr = eo(seg(t, ht.at ?? th_, (ht.at ?? th_) + 0.6)); if (pr < 1) { g.save(); g.strokeStyle = C.red; g.lineWidth = 3; g.globalAlpha = 1 - pr; g.beginPath(); g.arc(x, y, 14 + 50 * pr, 0, 7); g.stroke(); g.restore(); }
          g.save(); g.globalAlpha = la * 0.8; g.strokeStyle = th.text; g.lineWidth = 2; g.beginPath(); g.moveTo(x, y + 16); g.lineTo(x, TY + 60 + (ht.dy || 0) - 34); g.stroke(); g.restore();
          g.globalAlpha = la; T(g, ht.text, x + (ht.dx || 0), TY + 60 + (ht.dy || 0), '700 36px IB', th.text, ht.align || 'center', TX); if (ht.sub) T(g, ht.sub, x + (ht.dx || 0), TY + 96 + (ht.dy || 0), '500 28px JM', th.sub, ht.align || 'center', TX); g.globalAlpha = 1; } } } });
    if (sp.text) { const a = eo(seg(t, sp.at + 0.2, sp.at + 0.6)); g.globalAlpha = a; T(g, sp.text, sb.x + 120, sb.y - 40, '700 40px IB', th.text, 'left', TX); g.globalAlpha = 1; } }
  for (const l of P.labels || []) { const a = eo(seg(t, l.at, l.at + 0.35)); if (a <= 0) continue; g.globalAlpha = a; T(g, l.text, l.x, l.y, `700 ${l.size || 38}px IB`, l.red ? C.red : th.text, l.align || 'center', TX); if (l.sub) T(g, l.sub, l.x, l.y + 40, '500 28px JM', th.sub, l.align || 'center', TX); g.globalAlpha = 1; }
  T(g, P.title, 120, 130, '700 56px IB', th.text, 'left', TX); T(g, P.kicker, 120, 178, '500 28px JM', th.sub, 'left', TX);
};
window.TEXTS = (t) => { window.render(t); return TX; };
window.EV = P.spread ? [{ t: P.spread.at, type: 'launch' }, { t: P.spread.at + P.spread.dur, type: 'hit' }] : [];
window.render(0); window.READY = true;
