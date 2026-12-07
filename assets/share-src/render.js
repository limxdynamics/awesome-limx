// Renders ../social-preview.png (1280 x 640, for GitHub's Social preview setting), ../../docs/og.png
// (1200 x 630) and the README banners ../banner.png, ../banner_cn.png, ../banner_ja.png, ../banner_ko.png
// (2560 x 1280).
const { chromium } = require('playwright');
const path = require('path');
const jobs = [['gh', 1280, 640, 1, '../social-preview.png'], ['og', 1200, 630, 1, '../../docs/og.png'],
  ['readme-en', 1280, 640, 2, '../banner.png'], ['readme-cn', 1280, 640, 2, '../banner_cn.png'],
  ['readme-ja', 1280, 640, 2, '../banner_ja.png'], ['readme-ko', 1280, 640, 2, '../banner_ko.png']];
(async () => {
  const b = await chromium.launch();
  for (const [tag, w, h, dpr, out] of jobs) {
    const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: dpr });
    await p.goto('file://' + path.join(__dirname, 'share.html') + '#' + tag);
    await p.evaluate(() => document.fonts.ready);
    await p.waitForTimeout(1500);
    await p.screenshot({ path: path.join(__dirname, out) });
    await p.close();
  }
  await b.close();
})();
