// Renders HTML artboards to PNG. Usage: node render.cjs jobs.json
// jobs.json: [{"html": "/abs/path.html", "png": "/abs/path.png", "w": 1080, "h": 1350}, ...]
const fs = require('fs');
const { chromium } = require(require('child_process').execSync('npm root -g').toString().trim() + '/playwright');

(async () => {
  const jobs = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  for (const j of jobs) {
    await p.setViewportSize({ width: j.w, height: j.h });
    await p.goto('file://' + j.html, { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    await p.waitForTimeout(250);
    await p.screenshot({ path: j.png });
  }
  await b.close();
  console.log('rendered', jobs.length);
})();
