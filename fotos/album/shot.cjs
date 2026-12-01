const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + __dirname + '/album.html'); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(1500);
  for (let i = 0; i < 9; i++) await (await p.$('#p' + i)).screenshot({ path: __dirname + `/album-${String(i + 1).padStart(2, '0')}.png` });
  await b.close(); })();
