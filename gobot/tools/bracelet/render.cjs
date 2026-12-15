// Renders the three bracelets of the film (bracelet.html), for each palette (or those named as arguments), to transparent PNGs in
// assets/bracelet/<palette>-<set>.png.
// Run from the gobot folder after npm install: node tools/bracelet/render.cjs   (or npm run bracelet)
const http = require('http');
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');

const ROOT = path.resolve(__dirname, '..', '..');
const OUT = path.join(ROOT, 'assets', 'bracelet');
const TYPES = { '.html': 'text/html', '.js': 'text/javascript', '.png': 'image/png', '.woff2': 'font/woff2' };
const SHOTS = [];
for (const pal of (process.argv[2] ? process.argv.slice(2) : ['original', 'soleil', 'pop'])) for (const [set, w, h] of [['trois', 2400, 1000], ['standard', 1400, 1000], ['premium', 1400, 1000], ['vip', 1400, 1000]]) SHOTS.push([pal, set, w, h]);

const server = http.createServer((req, res) => {
  const f = path.join(ROOT, decodeURIComponent(req.url.split('?')[0].split('#')[0]));
  if (!f.startsWith(ROOT) || !fs.existsSync(f) || fs.statSync(f).isDirectory()) { res.writeHead(404); return res.end(); }
  res.writeHead(200, { 'Content-Type': TYPES[path.extname(f)] || 'application/octet-stream' });
  fs.createReadStream(f).pipe(res);
});

server.listen(0, '127.0.0.1', async () => {
  const port = server.address().port;
  fs.mkdirSync(OUT, { recursive: true });
  const browser = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
  try {
    for (const [pal, set, w, h] of SHOTS) {
      const page = await browser.newPage({ viewport: { width: w, height: h } });
      const errors = [];
      page.on('pageerror', (e) => errors.push(e.message));
      page.on('console', (m) => { if (m.type() === 'error') errors.push(m.text()); });
      await page.goto(`http://127.0.0.1:${port}/tools/bracelet/bracelet.html#palette=${pal}&set=${set}&w=${w}&h=${h}`);
      try { await page.waitForSelector('body[data-ready="1"]', { timeout: 60000 }); }
      catch (e) { throw new Error(`${pal}-${set}: not ready. ${errors.join(' | ')}`); }
      const file = path.join(OUT, `${pal}-${set}.png`);
      await page.locator('canvas').screenshot({ path: file, omitBackground: true });
      console.log(`${pal}-${set}.png ${w}x${h} ${Math.round(fs.statSync(file).size / 1024)} KB`);
      await page.close();
    }
  } finally {
    await browser.close();
    server.close();
  }
});
