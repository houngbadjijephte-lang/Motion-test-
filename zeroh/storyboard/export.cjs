// Renders each storyboard frame (1080 x 1920) to PNG and writes the screen boxes of the marked elements.
// Usage: node export.cjs marks.json <png output folder>
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const OUT = process.argv[3];
const MARKS = JSON.parse(fs.readFileSync(process.argv[2], 'utf8')); // {f1: [[selector, index], ...], ...}
(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 3400, height: 2000 } });
  await p.goto('file://' + path.join(__dirname, 'frames.html'));
  await p.waitForSelector('body[data-ready="1"]', { timeout: 30000 });
  await p.waitForTimeout(300);
  const boxes = await p.evaluate((M) => {
    const out = {};
    for (const [f, list] of Object.entries(M)) {
      const st = document.getElementById(f), s = st.getBoundingClientRect();
      out[f] = list.map(([sel, i]) => {
        const e = st.querySelectorAll(sel)[i || 0];
        if (!e) return null;
        const r = e.getBoundingClientRect();
        return [r.left - s.left, r.top - s.top, r.width, r.height].map(v => Math.round(v));
      });
    }
    return out;
  }, MARKS);
  for (const st of await p.$$('.stage')) await st.screenshot({ path: `${OUT}/${await st.getAttribute('id')}.png` });
  console.log(JSON.stringify(boxes));
  await b.close();
})();
