// Cost comparison bars (horizontal, to scale): each bar grows on its word with a dollar counter at its tip; the hero bar is red;
// an optional big line lands at the end. Faint ship plan behind. Params: dur, title, kicker, items [{label, sub, value, at, dur, hero, text}], max, big, big_at
import { sheet, params, seg, eo, L } from './acr1.js';
const W = 1920, H = 1080, g = document.getElementById('c').getContext('2d');
const P = params({ dur: 5, bg: 'bg.jpg', ph: '', title: 'TO BUILD HER vs TO THROW HER AWAY', kicker: '', items: [{ label: 'BUILT, 1961', sub: '', value: 451, at: 0.5, text: '$451M' }, { label: 'DISPOSAL', value: 1300, at: 2.0, hero: true, text: '$1.3B' }], max: 0, big: '', big_at: 4 });
window.DUR = P.dur;
const bgi = await new Promise((r) => { const i = new Image(); i.onload = () => r(i); i.onerror = () => r(null); i.src = P.bg; });
await document.fonts.load('700 60px IB'); await document.fonts.load('26px JM');
const mx = P.max || Math.max(...P.items.map((i) => i.value)), XA = 160, BW = 1040, BH = 120;
let TX = []; const push = (id, text, x0, y0, x1, y1) => TX.push({ id, text, x0, y0, x1, y1 });
window.render = (t) => {
  TX = []; const INK = '#0B1A2C', GREY = '#5a6a78';
  if (bgi) { const z = 1.06 + 0.06 * seg(t, 0, P.dur), s = Math.max(W / bgi.width, H / bgi.height) * z; g.filter = 'grayscale(1) brightness(0.55)'; g.drawImage(bgi, (W - bgi.width * s) / 2, (H - bgi.height * s) / 2, bgi.width * s, bgi.height * s); g.filter = 'none'; }
  else { g.fillStyle = '#0B1A2C'; g.fillRect(0, 0, W, H); }
  g.fillStyle = 'rgba(11,26,44,0.35)'; g.fillRect(0, 0, W, H);
  const SX = 90, SY = 70, SW = W - 180, SH = H - 140; g.save(); g.shadowColor = 'rgba(0,0,0,0.5)'; g.shadowBlur = 40; g.fillStyle = '#F4F1EA'; g.fillRect(SX, SY, SW, SH); g.restore();
  g.font = '700 64px IB'; g.fillStyle = INK; g.fillText(P.title, XA, 175); push('t', P.title, XA, 118, XA + g.measureText(P.title).width, 182);
  if (P.kicker) { g.font = '30px JM'; g.fillStyle = GREY; g.fillText(P.kicker, XA, 225); push('k', P.kicker, XA, 197, XA + g.measureText(P.kicker).width, 231); }
  g.fillStyle = '#D9572B'; g.fillRect(XA, 250, SW - 2 * (XA - SX), 4);
  const n = P.items.length, gap = n > 2 ? 185 : 240, y0 = n > 2 ? 345 : 390;
  P.items.forEach((it, i) => { const a = seg(t, it.at - 0.2, it.at); if (a <= 0) return; const y = y0 + i * gap, k = eo(seg(t, it.at, it.at + (it.dur || 0.9))), w = BW * it.value / mx * k;
    g.globalAlpha = a; g.font = '700 44px IB'; g.fillStyle = it.hero ? '#D9572B' : INK; g.fillText(it.label, XA, y); push('l' + i, it.label, XA, y - 40, XA + 700, y + 4);
    if (it.sub) { g.font = '30px JM'; g.fillStyle = GREY; g.fillText(it.sub, XA + g.measureText(it.label).width + 24, y); }
    g.fillStyle = it.hero ? '#D9572B' : '#1f3d58'; g.fillRect(XA, y + 20, Math.max(3, w), BH - 10);
    g.font = '700 96px IB'; g.fillStyle = it.hero ? '#D9572B' : INK; const lbl = (k >= 1 || it.nocount || !String(it.text || '').startsWith('$')) ? it.text : '$' + Math.round(it.value * k).toLocaleString('en-US') + 'M'; g.fillText(lbl, XA + Math.max(3, w) + 28, y + 112); push('v' + i, it.text, XA + w + 28, y + 30, XA + w + 520, y + 118); g.globalAlpha = 1; });
  const ba = seg(t, P.big_at, P.big_at + 0.2); if (P.big && ba > 0) { g.globalAlpha = ba; g.font = '700 110px IB'; g.fillStyle = '#D9572B'; g.textAlign = 'right'; g.fillText(P.big, SX + SW - 70, 950); g.textAlign = 'left'; g.globalAlpha = 1; push('big', P.big, 1000, 850, SX + SW - 70, 955); }
  if (P.ph) { g.font = '22px JM'; g.fillStyle = '#CFE8F2'; g.fillText(P.ph, SX, H - 30); }
};
window.TEXTS = (t) => { window.render(t); return TX; };
window.EV = P.items.map((it) => ({ t: it.at + (it.dur || 0.9), type: it.hero ? 'hit' : 'tick' }));
window.render(0); window.READY = true;
