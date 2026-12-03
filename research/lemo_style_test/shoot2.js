const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  await p.goto('file://' + __dirname + '/same_moment.html'); await p.waitForTimeout(1500);
  for (const id of ['bp', 'la', 'en', 'hd', 'km', 'vi']) { const el = await p.$('#' + id); await el.screenshot({ path: __dirname + '/../SAME_' + id + '.jpg', type: 'jpeg', quality: 85 }); }
  await b.close(); })();
