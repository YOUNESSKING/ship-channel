// ANIMATION · SCHEMATIC: the breech of a 16-inch gun, close up. The rammer pushes the powder bags in behind the shell (ram_at, ram_dur);
// in mode 'overram' it keeps going and squeezes the bags 'over' inches past where they belong (red ruler), then an optional glow
// (glow_at, -1 = none). Params: dur, theme, mode ('normal'|'overram'), ram_at, ram_dur, over, over_dur, bags, label, label_at, title, kicker, ruler_text
import { C, params, theme, sheet, T, breech, seg, eo, eio, lerp } from './bb61.js';
const W = 1920, H = 1080, g = document.getElementById('c').getContext('2d');
const P = params({ dur: 5, theme: 'line', mode: 'overram', ram_at: 0.6, ram_dur: 1.4, over: 21, over_dur: 0.9, bags: 5, glow_at: -1, label: '', label_at: 3.2,
  device_at: -1, device_text: "THE NAVY'S THEORY: A DEVICE HERE", title: 'THE CENTRE GUN, TURRET TWO', kicker: 'ANIMATION · SCHEMATIC · NOT TO SCALE', ruler_text: 'ABOUT 2 FT TOO FAR', open_label: 'BREECH OPEN', stop_label: 'WHERE THE BAGS SHOULD STOP' });
window.DUR = P.dur; const th = theme(P.theme);
await document.fonts.load('700 60px IB'); await document.fonts.load('26px JM');
const X0 = 860, YC = 500, S = 5.2, SB = 74, BL = 30, OUT = 70; let TX = [];
window.render = (t) => {
  TX = []; sheet(g, th);
  const r = eio(seg(t, P.ram_at, P.ram_at + P.ram_dur)), o = P.mode === 'overram' ? eio(seg(t, P.ram_at + P.ram_dur, P.ram_at + P.ram_dur + P.over_dur)) : 0;
  const push = lerp(-OUT, 0, r), D = P.over * o, bl = BL - D / P.bags;
  const rear = SB - P.bags * bl + push;
  breech(g, th, X0, YC, S, { shellAt: SB, bags: P.bags, bagLen: bl, bagPush: push, ramX: rear, open: 1, k: eo(seg(t, 0, 0.6)), TX,
    flash: P.glow_at >= 0 ? 0.6 * eo(seg(t, P.glow_at, P.glow_at + 0.5)) : 0 });
  // labels: powder bags, rammer
  const la = eo(seg(t, 0.3, 0.7)); g.globalAlpha = la;
  T(g, `${P.bags} POWDER BAGS`, X0 + (rear + P.bags * bl / 2) * S, YC - 15 * S, '500 32px JM', th.text, 'center', TX);
  T(g, 'RAMMER', Math.max(170, X0 + (rear - 30) * S), YC - 70, '500 30px JM', th.sub, 'center', TX);
  T(g, P.open_label, X0 - 10 * S, YC + 30 * S + 2 * 10.5 * S + 44, '500 30px JM', th.sub, 'center', TX); g.globalAlpha = 1;
  if (P.mode === 'overram' && o > 0) { // red ruler: where the last bag should have stopped vs where it went
    const xs = X0 + (SB - P.bags * BL) * S, xe = X0 + rear * S, y = YC - 170; g.save(); g.strokeStyle = C.red; g.fillStyle = C.red; g.lineWidth = 4;
    g.save(); g.setLineDash([8, 8]); g.lineWidth = 2; g.strokeStyle = th.soft; g.beginPath(); g.moveTo(xs, y - 22); g.lineTo(xs, YC + 30 * S); g.stroke(); g.restore(); T(g, P.stop_label, xs, YC + 30 * S + 40, '500 28px JM', th.sub, 'center', TX);
    g.beginPath(); g.moveTo(xs, y - 22); g.lineTo(xs, y + 22); g.moveTo(xs, y); g.lineTo(xe, y); g.moveTo(xe, y - 22); g.lineTo(xe, y + 22); g.stroke(); g.restore();
    g.globalAlpha = eo(seg(t, P.ram_at + P.ram_dur + 0.2, P.ram_at + P.ram_dur + 0.5)); T(g, P.ruler_text, (xs + xe) / 2, y - 40, '700 52px IB', C.red, 'center', TX); g.globalAlpha = 1; }
  if (P.device_at >= 0) { const a = eo(seg(t, P.device_at, P.device_at + 0.4)); if (a > 0) { const xd = X0 + (rear + 2 * bl) * S; g.save(); g.globalAlpha = a; g.strokeStyle = C.red; g.lineWidth = 4; g.setLineDash([10, 8]);
    g.strokeRect(xd - 26, YC - 9 * S, 52, 18 * S); g.setLineDash([]); g.beginPath(); g.moveTo(xd, YC - 9 * S); g.lineTo(xd, YC - 150); g.stroke(); g.restore(); g.globalAlpha = a; T(g, P.device_text, xd, YC - 170, '700 46px IB', C.red, 'center', TX); g.globalAlpha = 1; } }
  if (P.label) { const a = eo(seg(t, P.label_at, P.label_at + 0.35)); if (a > 0) { g.globalAlpha = a; T(g, P.label, W / 2, 930, '700 64px IB', P.mode === 'overram' ? C.red : th.text, 'center', TX); g.globalAlpha = 1; } }
  T(g, P.title, 120, 130, '700 56px IB', th.text, 'left', TX); T(g, P.kicker, 120, 178, '500 28px JM', th.sub, 'left', TX);
};
window.TEXTS = (t) => { window.render(t); return TX; };
window.render(0); window.READY = true;
