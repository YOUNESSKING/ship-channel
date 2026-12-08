// ANIMATION · SCHEMATIC: the I-58 view (horizon silhouettes look, sbr-horizon / cole-eras): a dark night sea under cloud; the moon
// comes out from behind the clouds on its word, the sky near the horizon lifts, a moon path lights the water, and the Portland-class
// silhouette (acr1.js SILHOUETTE, starboard side, bow right) shows dark against it. Optional periscope view: a round field with a
// reticle, the rest dark. No people, no gunfire.
// Params: dur, title, kicker, moon {at, dur, x, y}, ship {x, s, drift, at} (x = stern position px, s = px per ft), labels [{text, sub, at, x, y, align, red}],
// periscope (bool), bob (px of periscope sway)
import { C, L, params, T, SILHOUETTE, seg, eo, eio, lerp, clamp } from './acr1.js';
const W = 1920, H = 1080, g = document.getElementById('c').getContext('2d');
const P = params({ dur: 6, title: '', kicker: 'ANIMATION · SCHEMATIC · THE VIEW FROM I-58', moon: { at: 1.0, dur: 1.6, x: 1380, y: 300 }, ship: { x: 520, s: 0.95, drift: 40, at: 0 },
  labels: [{ text: 'A DARK SHAPE ON THE HORIZON', at: 2.8, x: 120, y: 330 }], periscope: false, bob: 6 });
window.DUR = P.dur;
await document.fonts.load('700 60px IB'); await document.fonts.load('26px JM');
const HZ = 700; let TX = [];
const CLOUDS = [[-200, 240, 520, 90], [300, 330, 600, 70], [900, 200, 700, 110], [1500, 360, 560, 80], [1100, 420, 640, 60], [-100, 470, 800, 55], [600, 560, 900, 45], [1600, 560, 700, 50]];
function world(t) {
  const M = P.moon, ml = eo(seg(t, M.at, M.at + M.dur));
  const sky = g.createLinearGradient(0, 0, 0, HZ); sky.addColorStop(0, C.abyss); sky.addColorStop(0.55, '#0a1828'); sky.addColorStop(1, `rgb(${Math.round(lerp(18, 74, ml))},${Math.round(lerp(40, 104, ml))},${Math.round(lerp(62, 124, ml))})`);
  g.fillStyle = sky; g.fillRect(-100, -100, W + 200, HZ + 100);
  // moon with a soft halo
  const mx = M.x ?? 1380, my = M.y ?? 300; const halo = g.createRadialGradient(mx, my, 20, mx, my, 360); halo.addColorStop(0, `rgba(207,232,242,${(0.35 * ml + 0.04).toFixed(3)})`); halo.addColorStop(1, 'rgba(207,232,242,0)'); g.fillStyle = halo; g.fillRect(mx - 360, my - 360, 720, 720);
  g.save(); g.fillStyle = '#E4EFF4'; g.globalAlpha = 0.25 + 0.75 * ml; g.shadowColor = '#CFE8F2'; g.shadowBlur = 30; g.beginPath(); g.arc(mx, my, 44, 0, 7); g.fill(); g.restore();
  // clouds drift left; the one over the moon slides off with the moon cue
  const drift = 18 * t;
  CLOUDS.forEach(([x, y, w, h], i) => { const cx = x - drift * (0.6 + 0.2 * (i % 3)); const gr = g.createRadialGradient(0, 0, 0, 0, 0, 1); gr.addColorStop(0, 'rgba(6,14,24,0.92)'); gr.addColorStop(1, 'rgba(6,14,24,0)');
    g.save(); g.translate(cx + w / 2, y); g.scale(w / 2, h); g.fillStyle = gr; g.beginPath(); g.arc(0, 0, 1, 0, 7); g.fill(); g.restore(); });
  { const k = eio(seg(t, M.at - 0.4, M.at + M.dur)); const cx = lerp(mx, mx - 620, k), gr = g.createRadialGradient(0, 0, 0, 0, 0, 1); gr.addColorStop(0, 'rgba(6,14,24,0.97)'); gr.addColorStop(0.6, 'rgba(6,14,24,0.85)'); gr.addColorStop(1, 'rgba(6,14,24,0)');
    g.save(); g.translate(cx, my + 10); g.scale(300, 120); g.fillStyle = gr; g.beginPath(); g.arc(0, 0, 1, 0, 7); g.fill(); g.restore(); }
  // sea
  const sea = g.createLinearGradient(0, HZ, 0, H); sea.addColorStop(0, `rgb(${Math.round(lerp(14, 34, ml))},${Math.round(lerp(30, 56, ml))},${Math.round(lerp(46, 74, ml))})`); sea.addColorStop(0.3, '#0a1828'); sea.addColorStop(1, C.abyss); g.fillStyle = sea; g.fillRect(-100, HZ, W + 200, H - HZ + 100);
  g.strokeStyle = 'rgba(159,220,240,0.05)'; g.lineWidth = 1; for (let k = 0; k < 24; k++) { const y = HZ + 6 + k * k * 0.75; g.beginPath(); g.moveTo(-100, y); g.lineTo(W + 100, y); g.stroke(); }
  // moon path on the water
  if (ml > 0) { g.save(); g.fillStyle = '#CFE8F2'; let sd = 3; for (let k = 0; k < 90; k++) { sd = (sd * 16807) % 2147483647; const yy = HZ + 4 + (sd % 1000) / 1000 * (H - HZ); const spread = 20 + (yy - HZ) * 0.35; sd = (sd * 16807) % 2147483647; const xx = mx + ((sd % 1000) / 500 - 1) * spread + Math.sin(t * 2 + k) * 6;
      g.globalAlpha = ml * 0.5 * (1 - (yy - HZ) / (H - HZ) * 0.6); g.fillRect(xx, yy, 10 + (yy - HZ) * 0.06, 2); } g.restore(); }
  // the ship on the horizon
  const S = P.ship, s = S.s, x0 = S.x - S.drift * eio(seg(t, 0, P.dur)), sa = eo(seg(t, S.at || 0, (S.at || 0) + 0.6));
  const p = ([x, y]) => [x0 + x * s, HZ - y * s];
  g.save(); g.globalAlpha = sa; g.fillStyle = '#040b14'; g.strokeStyle = `rgba(159,220,240,${(0.1 + 0.3 * ml).toFixed(3)})`; g.lineWidth = 1.5; g.lineJoin = 'round';
  g.beginPath(); SILHOUETTE.hull.map(p).forEach(([x, y], i) => (i ? g.lineTo(x, y) : g.moveTo(x, y))); g.closePath(); g.fill(); g.stroke();
  for (const [a, b, c, d] of SILHOUETTE.boxes) { const [x1, y1] = p([a, d]); g.fillRect(x1, y1, (b - a) * s, (d - c) * s); g.strokeRect(x1, y1, (b - a) * s, (d - c) * s); }
  g.strokeStyle = '#040b14'; g.lineWidth = 3; for (const [x, yb, yt] of SILHOUETTE.mast) { g.beginPath(); g.moveTo(...p([x, yb])); g.lineTo(...p([x, yt])); g.stroke(); }
  g.lineWidth = 2.5; for (const [a, b, c, d] of SILHOUETTE.lines) { g.beginPath(); g.moveTo(...p([a, b])); g.lineTo(...p([c, d])); g.stroke(); }
  g.restore();
  // a faint haze on the horizon in front of the hull
  const hz = g.createLinearGradient(0, HZ - 30, 0, HZ + 6); hz.addColorStop(0, 'rgba(120,150,170,0)'); hz.addColorStop(1, `rgba(120,150,170,${(0.12 + 0.12 * ml).toFixed(3)})`); g.fillStyle = hz; g.fillRect(-100, HZ - 30, W + 200, 36);
}
window.render = (t) => {
  TX = [];
  const cam = 1 + 0.035 * eio(seg(t, 0, P.dur)), bob = P.periscope ? P.bob * Math.sin(t * 1.7) : 0;
  g.save(); g.translate(W / 2, HZ); g.scale(cam, cam); g.translate(-W / 2, -HZ + bob); world(t); g.restore();
  if (P.periscope) { const R = 450, cx = 960, cy = 590; g.save(); g.fillStyle = C.abyss; g.beginPath(); g.rect(0, 0, W, H); g.moveTo(cx + R, cy); g.arc(cx, cy, R, 0, Math.PI * 2, true); g.closePath(); g.fill('evenodd');
    const v = g.createRadialGradient(cx, cy, R * 0.7, cx, cy, R); v.addColorStop(0, 'rgba(5,13,24,0)'); v.addColorStop(1, 'rgba(5,13,24,0.85)'); g.fillStyle = v; g.beginPath(); g.arc(cx, cy, R, 0, 7); g.fill();
    g.strokeStyle = 'rgba(159,220,240,0.55)'; g.lineWidth = 2; g.beginPath(); g.arc(cx, cy, R, 0, 7); g.stroke();
    g.lineWidth = 1.5; g.beginPath(); g.moveTo(cx - R, cy); g.lineTo(cx + R, cy); g.moveTo(cx, cy - R); g.lineTo(cx, cy + R); g.stroke();
    for (let i = -8; i <= 8; i++) { if (!i) continue; const x = cx + i * 48; g.beginPath(); g.moveTo(x, cy - (i % 2 ? 8 : 16)); g.lineTo(x, cy + (i % 2 ? 8 : 16)); g.stroke(); }
    for (let i = -8; i <= 8; i++) { if (!i) continue; const y = cy + i * 48; g.beginPath(); g.moveTo(cx - (i % 2 ? 8 : 16), y); g.lineTo(cx + (i % 2 ? 8 : 16), y); g.stroke(); }
    g.restore(); }
  for (const l of P.labels || []) { const a = eo(seg(t, l.at, l.at + 0.4)); if (a <= 0) continue; g.globalAlpha = a; const dy = (1 - a) * 16;
    g.save(); g.shadowColor = 'rgba(0,0,0,0.9)'; g.shadowBlur = 16; T(g, l.text, l.x ?? 120, (l.y ?? 330) + dy, `700 ${l.size || 56}px IB`, l.red ? C.red : C.ice, l.align || 'left', TX); if (l.sub) T(g, l.sub, l.x ?? 120, (l.y ?? 330) + 48 + dy, '500 30px JM', C.steel, l.align || 'left', TX); g.restore(); g.globalAlpha = 1; }
  if (P.title) T(g, P.title, 120, 130, '700 56px IB', C.ice, 'left', TX);
  T(g, P.kicker, 120, P.title ? 178 : 130, '500 28px JM', C.steel, 'left', TX);
};
window.TEXTS = (t) => { window.render(t); return TX; };
window.EV = [];
window.render(0); window.READY = true;
