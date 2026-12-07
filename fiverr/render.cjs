// Renders each <section> of a page to a PNG at 2x, then the caller converts to JPEG.
// Usage: node render.cjs <page.html> <outdir> [scale]
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const [page_, outdir, scale = '2'] = process.argv.slice(2);
  const browser = await chromium.launch();
  const page = await browser.newPage({ deviceScaleFactor: Number(scale), viewport: { width: 2000, height: 1200 } });
  await page.goto('file://' + path.resolve(page_));
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(300);
  for (const s of await page.$$('section')) {
    const id = await s.getAttribute('id');
    await s.screenshot({ path: path.join(outdir, id + '.png') });
    console.log(id);
  }
  await browser.close();
})();
