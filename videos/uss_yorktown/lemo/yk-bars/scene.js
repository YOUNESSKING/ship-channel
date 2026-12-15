// Paper timeline chart of the days in the water (bars on a day grid), on a paper sheet over a dimmed moving photo. Each item is a bar
// from day `from` to day `to` (days as numbers, 0 = the night of the sinking, 5 = end) that grows on its word; `marker` items are a
// single red tick (e.g. SPOTTED BY CHANCE); the hero item is red. Short labels sit above their bars.
// Params: dur, bg, title, kicker, days [{label, sub}] | max + ticks [values] + tick_fmt ('{v}%') for a value axis instead of days, items [{label, sub, from, to, at, dur, hero, marker,
// soft (a value from which the bar fades out to `to`: no hard edge for 'close to' / 'a few days')}], src (small source line), sheet_h (paper sheet height px, default 940)
import { params, seg, eo, clamp } from './cv5.js';
const W = 1920, H = 1080, g = document.getElementById('c').getContext('2d');
const P = params({ dur: 6, bg: 'bg.jpg', title: 'FOUR DAYS IN THE WATER', kicker: 'TIMES APPROXIMATE · SURVIVOR ACCOUNTS AND NAVY RECORDS', src: '',
  days: [{ label: 'DAY 1', sub: '30 JUL' }, { label: 'DAY 2', sub: '31 JUL' }, { label: 'DAY 3', sub: '1 AUG' }, { label: 'DAY 4', sub: '2 AUG' }, { label: 'DAY 5', sub: '3 AUG' }],
  items: [{ label: 'FUEL OIL', from: 0, to: 2, at: 0.4 }, { label: 'THIRST', from: 0.6, to: 4.2, at: 1.2 }, { label: 'LIFE JACKETS WATERLOGGED ≈48 H', from: 0, to: 2, at: 2.0 },
    { label: 'SPOTTED BY CHANCE, 2 AUG', from: 3.45, marker: true, at: 3.0, hero: true }, { label: 'RESCUE', from: 3.6, to: 5, at: 3.8 }] });
window.DUR = P.dur;
const bgi = await new Promise((r) => { const i = new Image(); i.onload = () => r(i); i.onerror = () => r(null); i.src = P.bg; });
await document.fonts.load('700 60px IB'); await document.fonts.load('26px JM');
const INK = '#0B1A2C', GREY = '#5a6a78', RED = '#D9572B', BAR = '#1f3d58';
const SX = 90, SY = 70, SW = W - 180, SH = P.sheet_h || H - 140, GB = Math.min(900, SY + SH - 50), XA = 170, XB = 1730, ND = P.max || P.days.length, DX = (d) => XA + (XB - XA) * d / ND;
let TX = []; const push = (id, text, x0, y0, x1, y1) => TX.push({ id, text, x0, y0, x1, y1 });
function txt(id, s, x, y, font, col, align = 'left') { if (!s) return; g.font = font; g.fillStyle = col; g.textAlign = align; g.fillText(s, x, y); const w = g.measureText(s).width, h = parseInt(font.match(/(\d+)px/)[1]); const x0 = align === 'center' ? x - w / 2 : align === 'right' ? x - w : x; push(id, s, x0, y - h * 0.85, x0 + w, y + h * 0.15); g.textAlign = 'left'; }
window.render = (t) => {
  TX = [];
  if (bgi) { const z = 1.06 + 0.06 * seg(t, 0, P.dur), s = Math.max(W / bgi.width, H / bgi.height) * z; g.filter = 'grayscale(1) brightness(0.55)'; g.drawImage(bgi, (W - bgi.width * s) / 2, (H - bgi.height * s) / 2, bgi.width * s, bgi.height * s); g.filter = 'none'; }
  else { g.fillStyle = INK; g.fillRect(0, 0, W, H); }
  g.fillStyle = 'rgba(11,26,44,0.35)'; g.fillRect(0, 0, W, H);
  g.save(); g.shadowColor = 'rgba(0,0,0,0.5)'; g.shadowBlur = 40; g.fillStyle = '#F4F1EA'; g.fillRect(SX, SY, SW, SH); g.restore();
  txt('t', P.title, XA, 175, '700 64px IB', INK); txt('k', P.kicker, XA, 225, '500 30px JM', GREY);
  g.fillStyle = '#7FA6BA'; g.fillRect(XA, 250, XB - XA, 4);
  // day grid
  const ga = eo(seg(t, 0, 0.5));
  if (P.max) (P.ticks || []).forEach((v, i) => { const x = DX(v); g.globalAlpha = ga; g.strokeStyle = 'rgba(11,26,44,0.18)'; g.lineWidth = 2; g.beginPath(); g.moveTo(x, 330); g.lineTo(x, GB); g.stroke();
    txt('d' + i, (P.tick_fmt || '{v}').replace('{v}', v.toLocaleString('en-US')), x, 322, '700 34px IB', INK, i === 0 ? 'left' : 'center'); g.globalAlpha = 1; });
  else P.days.forEach((d, i) => { const x = DX(i); g.globalAlpha = ga; g.strokeStyle = 'rgba(11,26,44,0.18)'; g.lineWidth = 2; g.beginPath(); g.moveTo(x, 290); g.lineTo(x, GB); g.stroke();
    txt('d' + i, d.label, x + (XB - XA) / ND / 2, 322, '700 36px IB', INK, 'center'); txt('ds' + i, d.sub, x + (XB - XA) / ND / 2, 360, '500 28px JM', GREY, 'center'); g.globalAlpha = 1; });
  if (!P.max) { g.globalAlpha = ga; g.strokeStyle = 'rgba(11,26,44,0.18)'; g.beginPath(); g.moveTo(XB, 290); g.lineTo(XB, GB); g.stroke(); g.globalAlpha = 1; }
  const n = P.items.length, gap = Math.min(100, 500 / Math.max(1, n - 1)), y0 = 440;
  P.items.forEach((it, i) => { const a = eo(seg(t, it.at - 0.15, it.at + 0.1)); if (a <= 0) return; const y = y0 + i * gap, col = it.hero ? RED : INK; g.globalAlpha = a;
    if (it.marker) { const x = DX(it.from), k = eo(seg(t, it.at, it.at + 0.4)); g.strokeStyle = col; g.lineWidth = 5; g.beginPath(); g.moveTo(x, y + 18); g.lineTo(x, y + 18 + 40 * k); g.stroke(); g.fillStyle = col; g.beginPath(); g.arc(x, y + 58, 10 * k, 0, 7); g.fill();
      const right = x > (XA + XB) / 2; txt('l' + i, it.label, right ? x - 20 : x + 20, y + 50, '700 36px IB', col, right ? 'right' : 'left'); }
    else { const xa = DX(it.from), xb = DX(it.to), k = eo(seg(t, it.at, it.at + (it.dur || 0.9))); const bw = Math.max(3, (xb - xa) * k); if (it.soft != null) { const xs = DX(it.soft), gr = g.createLinearGradient(xs, 0, xb, 0); gr.addColorStop(0, it.hero ? RED : BAR); gr.addColorStop(1, it.hero ? 'rgba(217,87,43,0)' : 'rgba(31,61,88,0)'); g.fillStyle = gr; }
      else g.fillStyle = it.hero ? RED : BAR; g.fillRect(xa, y + 18, bw, 40);
      const right = xa > (XA + XB) / 2; txt('l' + i, it.label, right ? xb : xa, y + 2, '700 36px IB', col, right ? 'right' : 'left');
      if (it.sub) { g.font = '700 36px IB'; const lw = g.measureText(it.label).width; txt('s' + i, it.sub, right ? xb - lw - 18 : xa + lw + 18, y + 2, '500 28px JM', GREY, right ? 'right' : 'left'); } }
    g.globalAlpha = 1; });
  if (P.src) txt('src', P.src, XA, 948, '500 28px JM', GREY);
};
window.TEXTS = (t) => { window.render(t); return TX; };
window.EV = P.items.map((it) => ({ t: it.at, type: it.hero ? 'hit' : 'tick' }));
window.render(0); window.READY = true;
