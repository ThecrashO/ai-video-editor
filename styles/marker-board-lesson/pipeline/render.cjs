// Film board.html:  node render.cjs <plan.json> <outdir> [t1,t2,...]
// Writes transparent PNGs, board.png (the empty board) and strokes.json (for the marker sound).
// Set CHROME=/path/to/chrome to use a system Chrome.
let playwright;
try { playwright = require('playwright'); }
catch (e) { playwright = require(require('child_process').execSync('npm root -g').toString().trim() + '/playwright'); }
const fs = require('fs'), path = require('path');
(async () => {
  const [planPath, outdir, times] = process.argv.slice(2);
  const plan = JSON.parse(fs.readFileSync(planPath, 'utf8'));
  const total = Math.round(plan.duration * plan.fps);
  const frames = times ? times.split(',').map(t => Math.min(total - 1, Math.round(t * plan.fps))) : [...Array(total).keys()];
  fs.rmSync(outdir, { recursive: true, force: true });
  fs.mkdirSync(outdir, { recursive: true });
  const opts = { args: ['--allow-file-access-from-files'] };
  if (process.env.CHROME) opts.executablePath = process.env.CHROME;
  const browser = await playwright.chromium.launch(opts);
  const open = async () => {
    const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
    page.on('pageerror', e => { console.error(e.message); process.exit(1); });
    await page.goto('file://' + path.join(__dirname, 'board.html'));
    const ok = await page.evaluate(async () => (await Promise.all([
      document.fonts.load('60px PD', 'က'), document.fonts.load('60px KL', 'A')])).every(x => x.length));
    if (!ok) { console.error('Fonts missing: run ./get_fonts.sh'); process.exit(1); }
    return [page, await page.evaluate(p => setPlan(p), plan)];
  };
  const [first, strokes] = await open();
  fs.writeFileSync(path.join(outdir, 'strokes.json'), JSON.stringify(strokes));
  await first.evaluate(() => renderAt(-1));
  await first.screenshot({ path: path.join(outdir, 'board.png') });
  const N = 2;
  await Promise.all([...Array(N).keys()].map(async k => {
    const page = k ? (await open())[0] : first;
    for (let i = k; i < frames.length; i += N) {
      await page.evaluate(t => renderAt(t), frames[i] / plan.fps);
      await page.screenshot({ path: path.join(outdir, String(frames[i]).padStart(5, '0') + '.png'), omitBackground: true });
    }
  }));
  await browser.close();
})().catch(e => { console.error(e.message); process.exit(1); });
