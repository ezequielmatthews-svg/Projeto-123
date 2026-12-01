// gera os 9 slides (1080x1920) a partir de slides.html
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + __dirname + '/slides.html'); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(1800);
  for (let i = 0; i < 9; i++) await (await p.$('#p' + i)).screenshot({ path: __dirname + `/vende-se-casa-${String(i + 1).padStart(2, '0')}.png` });
  await b.close();
})();
