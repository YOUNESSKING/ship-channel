// still.mjs <scene> '<params json>' <t> <out.jpg> : one frame of a Lemo scene (for decision sheets and quick checks)
import fs from 'fs'; import path from 'path';
const LIB = process.env.LIB || '/home/user/lemomo-ai/lemo-opuscar';
const { openDemo } = await import(path.join(LIB, 'core/render/page.mjs'));
const [scene, pj, t, out] = process.argv.slice(2); const d = path.resolve(path.dirname(new URL(import.meta.url).pathname), scene);
const { browser, page } = await openDemo(d, { w: 1920, h: 1080, q: 'p=' + encodeURIComponent(pj), gl: false });
await page.evaluate((t) => window.render(+t), t); fs.writeFileSync(out, await page.screenshot({ type: 'jpeg', quality: 80 })); await browser.close(); process.exit(0);
