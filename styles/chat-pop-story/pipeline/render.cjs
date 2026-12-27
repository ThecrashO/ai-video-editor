// Film overlay.html frame by frame:  node render.cjs <plan.json> <outdir> [t1,t2,...]
// Transparent PNGs. Set CHROME=/path/to/chrome to use a system Chrome.
let playwright;
try { playwright = require('playwright'); }
catch (e) { playwright = require(require('child_process').execSync('npm root -g').toString().trim() + '/playwright'); }
const fs = require('fs'), path = require('path');
(async () => {
  const [planPath, outdir, times] = process.argv.slice(2);
  const plan = JSON.parse(fs.readFileSync(planPath, 'utf8'));
  const total = Math.round(plan.duration * plan.fps);
  const frames = times ? times.split(',').map(t => Math.min(total - 1, Math.round(t * plan.fps))) : [...Array(total).keys()];
  fs.rmSync(outdir, { recursive: true, force: true });   // never mix in frames of an earlier edit
  fs.mkdirSync(outdir, { recursive: true });
  const opts = { args: ['--allow-file-access-from-files'] };
  if (process.env.CHROME) opts.executablePath = process.env.CHROME;
  const browser = await playwright.chromium.launch(opts);
  const N = 2;
  await Promise.all([...Array(N).keys()].map(async k => {
    const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
    page.on('pageerror', e => { console.error(e.message); process.exit(1); });
    await page.goto('file://' + path.join(__dirname, 'overlay.html'));
    const fonts = await page.evaluate(async p => { return (await Promise.all([
      document.fonts.load('60px MM', 'က'), document.fonts.load('60px PX', 'A')])).every(x => x.length); }, plan);
    if (!fonts) { console.error('Fonts missing: run ./get_fonts.sh'); process.exit(1); }
    const long = await page.evaluate(p => setPlan(p), plan);   // needs the fonts, to measure each message
    if (long.length) { console.error('Too long for one bubble, split it: ' + long.join(' | ')); process.exit(1); }
    for (let i = k; i < frames.length; i += N) {
      await page.evaluate(t => renderAt(t), frames[i] / plan.fps);
      await page.screenshot({ path: path.join(outdir, String(frames[i]).padStart(5, '0') + '.png'), omitBackground: true });
    }
  }));
  await browser.close();
})().catch(e => { console.error(e.message); process.exit(1); });
