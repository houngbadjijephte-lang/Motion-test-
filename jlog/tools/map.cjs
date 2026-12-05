// Draws the world tour map once: ../assets/tour/map.png (transparent dot matrix) and ../assets/tour/map.json
// (its size and the twelve cities in map pixels). Run: node tools/map.cjs
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
(async () => {
  const out = path.join(__dirname, '..', 'assets', 'tour');
  fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto('file://' + path.join(__dirname, 'map.html'));
  await p.waitForSelector('body[data-ready="1"]');
  const { png, info } = await p.evaluate(() => ({ png: document.getElementById('map').toDataURL('image/png'), info: window.OUT }));
  fs.writeFileSync(path.join(out, 'map.png'), Buffer.from(png.split(',')[1], 'base64'));
  fs.writeFileSync(path.join(out, 'map.json'), JSON.stringify(info, null, 1));
  console.log(JSON.stringify(info));
  await b.close();
})();
