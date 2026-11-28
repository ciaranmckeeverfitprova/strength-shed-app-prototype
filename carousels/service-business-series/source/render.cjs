// Renders every slide HTML in this folder to PNG at 1080x1350.
// Usage: node render.cjs [outDir] [filter...]   e.g. node render.cjs out a01 b
const fs = require('fs');
const path = require('path');
const { chromium } = require(require('child_process').execSync('npm root -g').toString().trim() + '/playwright');

(async () => {
  const outDir = path.resolve(process.argv[2] || path.join(__dirname, 'out'));
  const filters = process.argv.slice(3);
  fs.mkdirSync(outDir, { recursive: true });
  const files = fs.readdirSync(__dirname)
    .filter(f => /^[a-z]\d\d\.html$/.test(f))
    .filter(f => !filters.length || filters.some(x => f.startsWith(x)))
    .sort();
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  for (const f of files) {
    await p.goto('file://' + path.join(__dirname, f), { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    await p.waitForTimeout(250);
    await p.screenshot({ path: path.join(outDir, f.replace('.html', '.png')) });
  }
  await b.close();
  console.log('rendered', files.length);
})();
