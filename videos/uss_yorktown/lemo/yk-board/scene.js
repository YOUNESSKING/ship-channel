// Evidence board (scene library, from sbr-chokai-short r24 / cole-board): up to three source cards over a dimmed moving photo; the
// camera moves onto each card as it is read, then pulls back for the verdict. Every card names its source (small).
// Card kinds: 'quote' (document serif italic, only for real quotations), 'text' (Oswald lines: a charge, a fact, a paraphrase),
// 'number' (a big figure). A stamp lands on a card (stamp, stamp_at); stamp_red false = ink stamp (e.g. NOT GUILTY), true = red (GUILTY).
// Params (?p=json): dur, bg (image file), head, head_red, cards [{tag, at, kind, lines[], small, stamp, stamp_at, stamp_red, strike, red}],
// verdict, verdict_at, verdict_red (default true), kicker (small line under the head: ANIMATION / place / source), wide_at (no verdict:
// the camera pulls back to the whole board from this time, so every card is on screen together)
import { params, seg, eo, clamp } from './cv5.js';
// owner rule: no drawn people; the board shows paper only
const W = 1920, H = 1080, g = document.getElementById('c').getContext('2d'); const lerp = (a, b, k) => a + (b - a) * k;
const P = params({ dur: 6, bg: 'bg.jpg', head: 'THE COURT-MARTIAL, ', head_red: 'DEC 1945', cards: [], verdict: '', verdict_at: 5, verdict_red: true, kicker: '', wide_at: null });
window.DUR = P.dur;
const COL = { text: '#CFE8F2', red: '#D9572B', paper: '#F4F1EA', ink: '#1D1D1B' };
const img = await new Promise((r) => { const i = new Image(); i.onload = () => r(i); i.onerror = () => r(null); i.src = P.bg; });
await document.fonts.load('700 70px IB'); await document.fonts.load('20px JM'); await document.fonts.load('italic 40px SI');
let TX = []; const push = (id, text, x0, y0, x1, y1) => TX.push({ id, text, x0, y0, x1, y1 });
const CX = [70, 690, 1310], CW = 560, CY = 280, CH = 320;
function flash(t, a) { const k = (t - a) / 0.12; if (k < 0 || k > 1) return; g.fillStyle = `rgba(255,255,255,${(0.35 * (1 - k)).toFixed(3)})`; g.fillRect(0, 0, W, H); }
window.render = (t) => {
  TX = [];
  if (img) { const s = Math.max(W / img.width, H / img.height) * (1.04 + 0.06 * t / P.dur); g.filter = 'grayscale(1) contrast(1.1) brightness(0.9)'; g.drawImage(img, (W - img.width * s) / 2, (H - img.height * s) / 2, img.width * s, img.height * s); g.filter = 'none'; }
  else { g.fillStyle = '#0B1A2C'; g.fillRect(0, 0, W, H); }
  g.fillStyle = 'rgba(8,16,28,0.74)'; g.fillRect(0, 0, W, H);
  g.font = '700 74px IB'; { const hw = g.measureText(P.head + P.head_red).width; if (hw > 1440) g.font = `700 ${Math.floor(74 * 1440 / hw)}px IB`; } g.fillStyle = COL.text; g.fillText(P.head, 70, 150); const w1 = g.measureText(P.head).width; g.fillStyle = COL.red; g.fillText(P.head_red, 70 + w1, 150); push('h', P.head + P.head_red, 70, 90, 70 + w1 + g.measureText(P.head_red).width, 160);
  if (P.kicker) { g.font = '30px JM'; g.fillStyle = '#9FB8C8'; g.fillText(P.kicker, 72, 200); push('k', P.kicker, 72, 174, 72 + g.measureText(P.kicker).width, 206); }
  // camera: onto each card while it is read, back out for the verdict
  const K = []; P.cards.forEach((c, i) => { const nx = P.cards[i + 1] ? P.cards[i + 1].at - 0.3 : (P.verdict ? P.verdict_at - 0.35 : (P.wide_at ?? P.dur)); const cx = i ? (CX[i - 1] + CX[i] + CW) / 2 : CX[i] + CW / 2, z = i ? 1.5 : 1.55; K.push([c.at, cx, 460, z], [nx, cx, 460, z]); });   // Maine r1: from the 2nd card on, frame the previous card too (no half-cropped card)
  K.push([P.verdict ? P.verdict_at : (P.wide_at != null ? P.wide_at + 0.7 : P.dur), 960, 560, 1.0]);
  let cam = [0, K[0] ? K[0][1] : 960, 460, 1.55];
  for (let i = 0; i < K.length - 1; i++) { const [t0, x0, y0, z0] = K[i], [t1, x1, y1, z1] = K[i + 1]; if (t >= t0 && t < t1) { const k = eo(seg(t, t0, t1)); cam = [t, lerp(x0, x1, k), lerp(y0, y1, k), lerp(z0, z1, k)]; break; } if (t >= t1) cam = [t, x1, y1, z1]; }
  g.save(); g.translate(960, 560); g.scale(cam[3], cam[3]); g.translate(-cam[1], -cam[2]);
  P.cards.forEach((c, i) => { if (t < c.at) return; const a = clamp((t - c.at) / 0.1), x = CX[i];
    g.globalAlpha = a; g.fillStyle = '#7FA6BA'; g.fillRect(x, CY - 34, 8, 18); g.font = '30px JM'; g.fillStyle = '#E4E6EA'; g.fillText(c.tag.toUpperCase(), x + 18, CY - 17);
    const ch = c.kind === 'number' ? CH : Math.min(CH + 80, 78 + (c.lines.length - 1) * 60 + 40 + (c.small ? 50 : 0) + (c.stamp ? 70 : 0));
    g.fillStyle = COL.paper; g.fillRect(x, CY, CW, ch); g.fillStyle = COL.ink;
    if (c.kind === 'number') { g.font = '700 120px IB'; const nw = g.measureText(c.lines[0]).width; if (nw > CW - 64) g.font = `700 ${Math.floor(120 * (CW - 64) / nw)}px IB`; g.fillStyle = c.red ? COL.red : COL.ink; g.fillText(c.lines[0], x + 34, CY + 160); g.font = '34px JM'; g.fillStyle = '#3a3a36'; (c.lines.slice(1)).forEach((l, j) => g.fillText(l, x + 36, CY + 220 + j * 44)); }
    else if (c.kind === 'text') { g.font = '700 46px IB'; const qw = Math.max(...c.lines.map((l) => g.measureText(l).width)); if (qw > CW - 60) g.font = `700 ${Math.floor(46 * (CW - 60) / qw)}px IB`; g.fillStyle = c.red ? COL.red : COL.ink; c.lines.forEach((l, j) => g.fillText(l, x + 34, CY + 78 + j * 60)); g.fillStyle = COL.ink; }
    else { g.font = 'italic 44px SI'; const qw = Math.max(...c.lines.map((l) => g.measureText(l).width)); if (qw > CW - 60) g.font = `italic ${Math.floor(44 * (CW - 60) / qw)}px SI`; c.lines.forEach((l, j) => g.fillText(l, x + 34, CY + 78 + j * 60)); }
    if (c.small) { g.font = '28px JM'; g.fillStyle = '#5a5a55'; g.fillText(c.small, x + 36, CY + ch - 26 - (c.stamp ? 72 : 0)); }
    if (c.stamp && t >= (c.stamp_at ?? c.at)) { const k = clamp((t - (c.stamp_at ?? c.at)) / 0.12); g.globalAlpha = a * k;
      if (c.strike) { g.strokeStyle = COL.red; g.lineWidth = 5; c.lines.forEach((l, j) => { g.font = 'italic 44px SI'; const lw = g.measureText(l).width; g.beginPath(); g.moveTo(x + 30, CY + 64 + j * 60); g.lineTo(x + 38 + lw, CY + 64 + j * 60); g.stroke(); }); }
      { const sc = 1 + 0.3 * (1 - eo(seg(t, c.stamp_at ?? c.at, (c.stamp_at ?? c.at) + 0.25))); const sr = c.stamp_red !== false; g.save(); g.translate(x + 34, CY + ch - 30); g.scale(sc, sc); g.rotate(-0.04); g.font = '700 42px IB'; const sw = g.measureText(c.stamp).width;
        g.strokeStyle = sr ? COL.red : COL.ink; g.lineWidth = 4; g.strokeRect(-12, -44, sw + 24, 56); g.fillStyle = sr ? COL.red : COL.ink; g.fillText(c.stamp, 0, 0); g.restore(); } g.globalAlpha = a; push('s' + i, c.stamp, x + 34, CY + ch - 64, x + CW - 20, CY + ch - 20); }
    g.globalAlpha = 1; push('c' + i, c.tag + ': ' + c.lines.join(' '), x, CY - 40, x + CW, c.kind === 'number' ? CY + ch : CY + 96 + (c.lines.length - 1) * 60); });
  if (P.verdict && t >= P.verdict_at) { const a = clamp((t - P.verdict_at) / 0.1); g.globalAlpha = a; g.strokeStyle = P.verdict_red ? COL.red : COL.text; g.lineWidth = 3; g.setLineDash([16, 11]); g.strokeRect(460, 690, 1000, 190); g.setLineDash([]);
    g.font = '700 130px IB'; let vw = g.measureText(P.verdict).width; if (vw > 940) g.font = `700 ${Math.floor(130 * 940 / vw)}px IB`; g.fillStyle = P.verdict_red ? COL.red : COL.text; g.textAlign = 'center'; g.fillText(P.verdict, 960, 835); g.textAlign = 'left'; g.globalAlpha = 1; push('v', P.verdict, 480, 700, 1440, 850); }
  g.restore();
  P.cards.forEach((c) => flash(t, c.at)); if (P.verdict) flash(t, P.verdict_at);
};
window.TEXTS = (t) => { window.render(t); return TX; };
window.EV = P.cards.map((c) => ({ t: c.at, type: 'shutter' })).concat(P.cards.filter((c) => c.stamp).map((c) => ({ t: c.stamp_at ?? c.at, type: 'stamp' }))).concat(P.verdict ? [{ t: P.verdict_at, type: 'thump' }] : []);
window.render(0); window.READY = true;
