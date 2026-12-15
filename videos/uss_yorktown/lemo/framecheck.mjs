// Frame check for the Indianapolis scene library (QUALITY_SYSTEM 2a point 10, after videos/uss_cole/full/build/framecheck.mjs):
// for every job in framecheck/jobs.json, at start (0.15 s), middle and last frame: read window.TEXTS and flag overlapping text boxes,
// text outside the frame, text in the bottom 10 % or the top-right corner; save the 3 stills to framecheck/<name>_<0|1|2>.jpg.
// usage: node framecheck.mjs [job names...]   (LIB = lemo-opuscar; assets: {"bg.jpg": "/abs/or/relative-to-this-dir.jpg"})
import fs from 'fs'; import path from 'path';
const LIB = process.env.LIB || '/home/user/lemomo-ai/lemo-opuscar';
const { openDemo, closeServer } = await import(path.join(LIB, 'core/render/page.mjs'));
const HERE = path.dirname(new URL(import.meta.url).pathname), OUT = path.join(HERE, 'framecheck');
const jobs = JSON.parse(fs.readFileSync(path.join(OUT, process.env.JOBS || 'jobs.json'))).filter((j) => process.argv.length < 3 || process.argv.slice(2).includes(j.name));
const ov = (a, b) => Math.min(a.x1, b.x1) - Math.max(a.x0, b.x0) > 4 && Math.min(a.y1, b.y1) - Math.max(a.y0, b.y0) > 4;
let nbad = 0; const report = [];
for (const j of jobs) {
  const d = path.join(HERE, j.scene);
  for (const [k, v] of Object.entries(j.assets || {})) { const src = path.isAbsolute(v) ? v : path.join(HERE, v); if (fs.existsSync(src)) fs.copyFileSync(src, path.join(d, k)); }
  const dur = j.p.dur, ts = j.ts || [0.15, dur / 2, Math.max(0.2, dur - 1 / 30)];
  const { browser, page } = await openDemo(d, { w: 1920, h: 1080, q: 'p=' + encodeURIComponent(JSON.stringify(j.p)), gl: false });
  const probs = [];
  for (const [n, t] of ts.entries()) {
    const tx = await page.evaluate((t) => { window.render(t); return (window.TEXTS ? window.TEXTS(t) : []).filter((b) => b.text && String(b.text).trim()); }, t);
    for (const b of tx) {
      if (b.x0 < -2 || b.x1 > 1922 || b.y0 < -2 || b.y1 > 1082) probs.push(`t${t.toFixed(2)} off-frame "${b.text}"`);
      else if (b.y1 > 972) probs.push(`t${t.toFixed(2)} bottom 10% "${b.text}"`);
      else if (b.x1 > 1560 && b.y0 < 150) probs.push(`t${t.toFixed(2)} top-right "${b.text}"`);
    }
    for (let a = 0; a < tx.length; a++) for (let b = a + 1; b < tx.length; b++) if (ov(tx[a], tx[b])) probs.push(`t${t.toFixed(2)} overlap "${tx[a].text}" / "${tx[b].text}"`);
    fs.writeFileSync(path.join(OUT, `${j.name}_${n}.jpg`), await page.screenshot({ type: 'jpeg', quality: 70 }));
  }
  await browser.close();
  if (probs.length) { nbad++; report.push(`${j.name} (${j.scene}): ` + [...new Set(probs)].join(' | ')); }
}
await closeServer?.();
fs.writeFileSync(path.join(OUT, 'REPORT.txt'), report.join('\n') + `\n${jobs.length} jobs, ${nbad} with problems\n`);
console.log(report.join('\n')); console.log(`${jobs.length} jobs, ${nbad} with problems`); process.exit(0);
