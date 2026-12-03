const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1280, height: 720 } });
  await p.goto('file://' + __dirname + '/frames.html'); await p.waitForTimeout(1500);
  for (const id of ['vi', 'lt', 'km', 'rs']) { const el = await p.$('#' + id); await el.screenshot({ path: __dirname + '/style_' + id + '.jpg', type: 'jpeg', quality: 88 }); }
  await b.close(); })();
