// Renders ../social-preview.png (1280 x 640, for GitHub's Social preview setting) and ../../docs/og.png (1200 x 630).
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  for (const [tag, w, h, out] of [['gh', 1280, 640, '../social-preview.png'], ['og', 1200, 630, '../../docs/og.png']]) {
    const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: tag === 'gh' ? 1 : 1 });
    await p.goto('file://' + path.join(__dirname, 'share.html') + '#' + tag);
    await p.evaluate(() => document.fonts.ready);
    await p.waitForTimeout(1200);
    await p.screenshot({ path: path.join(__dirname, out) });
    await p.close();
  }
  await b.close();
})();
