// ANIMATION: a quiet count over a dimmed, slowly moving real photo (memorial look). N red marks appear one by one in rows (each mark
// one man), then optional grey marks (survivors). Params: dur, bg, n, at, rate (marks per s), big, big_at, sub, n2, n2_at, n2_text, title, kicker
import { C, params, seg, eo, T } from './acr1.js';
const W = 1920, H = 1080, g = document.getElementById('c').getContext('2d');
const P = params({ dur: 5, bg: 'bg.jpg', n: 47, at: 0.3, rate: 30, big: '47', big_at: 1.9, sub: 'KILLED IN TURRET TWO', n2: 0, n2_at: 3, n2_text: 'ABOUT A DOZEN SURVIVED BELOW', hl: -1, hl_at: 9, hl_text: '', title: '', kicker: 'ANIMATION · ONE MARK PER MAN' });
window.DUR = P.dur;
const bgi = await new Promise((r) => { const i = new Image(); i.onload = () => r(i); i.onerror = () => r(null); i.src = P.bg; });
await document.fonts.load('700 60px IB'); await document.fonts.load('26px JM');
let TX = []; const BIG = P.n > 100; const COLS = BIG ? 26 : 16, MW = BIG ? 18 : 30, MH = BIG ? 36 : 62, GX = BIG ? 10 : 22, GY = BIG ? 12 : 26, X0 = BIG ? 1060 : 900, Y0 = BIG ? 300 : 330;
window.render = (t) => {
  TX = [];
  if (bgi) { const z = 1.05 + 0.05 * seg(t, 0, P.dur), s = Math.max(W / bgi.width, H / bgi.height) * z; g.filter = 'grayscale(1) brightness(0.5)'; g.drawImage(bgi, (W - bgi.width * s) / 2, (H - bgi.height * s) / 2, bgi.width * s, bgi.height * s); g.filter = 'none'; }
  else { g.fillStyle = C.navy; g.fillRect(0, 0, W, H); }
  g.fillStyle = 'rgba(8,16,28,0.72)'; g.fillRect(0, 0, W, H);
  const k = Math.floor(Math.max(0, (t - P.at) * P.rate)); 
  for (let i = 0; i < Math.min(P.n, k); i++) { const x = X0 + (i % COLS) * (MW + GX) - 300, y = Y0 + Math.floor(i / COLS) * (MH + GY); g.fillStyle = C.red; g.globalAlpha = 0.9; g.fillRect(x, y, MW, MH); }
  g.globalAlpha = 1;
  if (P.hl >= 0) { const a = eo(seg(t, P.hl_at, P.hl_at + 0.4)); if (a > 0) { const i = P.hl, x = X0 + (i % COLS) * (MW + GX) - 300, y = Y0 + Math.floor(i / COLS) * (MH + GY); g.save(); g.globalAlpha = a; g.strokeStyle = C.ice; g.lineWidth = 4; g.strokeRect(x - 8, y - 8, MW + 16, MH + 16); g.restore(); g.globalAlpha = a; T(g, P.hl_text, x + MW / 2, y - 24, '500 32px JM', C.ice, 'center', TX); g.globalAlpha = 1; } }
  if (P.n2) { const k2 = Math.floor(Math.max(0, (t - P.n2_at) * P.rate)); const yb = Y0 + Math.ceil(P.n / COLS) * (MH + GY) + 110;
    for (let i = 0; i < Math.min(P.n2, k2); i++) { const x = X0 - 300 + i * (MW + GX); g.fillStyle = C.steel; g.globalAlpha = 0.85; g.fillRect(x, yb, MW, MH); g.globalAlpha = 1; }
    const a = eo(seg(t, P.n2_at + 0.3, P.n2_at + 0.6)); if (a > 0) { g.globalAlpha = a; T(g, P.n2_text, X0 - 300, yb + MH + 54, '500 34px JM', C.ice, 'left', TX); g.globalAlpha = 1; } }
  const a = eo(seg(t, P.big_at, P.big_at + 0.4)); if (a > 0) { g.globalAlpha = a; T(g, P.big, 450, 560, '700 260px IB', C.red, 'center', TX); T(g, P.sub, 450, 630, '700 40px IB', C.ice, 'center', TX); g.globalAlpha = 1; }
  if (P.title) T(g, P.title, 120, 130, '700 56px IB', C.ice, 'left', TX);
  T(g, P.kicker, 120, P.title ? 178 : 130, '500 28px JM', C.steel, 'left', TX);
};
window.TEXTS = (t) => { window.render(t); return TX; };
window.render(0); window.READY = true;
