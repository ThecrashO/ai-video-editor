// Film overlay.html frame by frame with headless Chrome (Playwright).
//   node render.js <timeline.json> <cap|broll> <outdir> <all|range:t0,t1|times:t1,t2> [scale]
// cap   -> transparent PNGs (Cyan Glow Keywords + ending)
// broll -> JPGs (Blue 3D Motion B-roll)
// Identical consecutive frames are rendered once; list.json maps every frame to its file.
// Set CHROME=/path/to/chrome to use a system Chrome instead of Playwright's.
let playwright;
try { playwright = require('playwright'); }
catch (e) { playwright = require(require('child_process').execSync('npm root -g').toString().trim() + '/playwright'); }
const fs = require('fs');
const path = require('path');

(async () => {
  const [tlPath, mode, outdir, spec = 'all', scaleArg = '1'] = process.argv.slice(2);
  const TL = JSON.parse(fs.readFileSync(tlPath, 'utf8'));
  const scale = Number(scaleArg);
  fs.mkdirSync(outdir, { recursive: true });
  const opts = { args: ['--allow-file-access-from-files', '--disable-gpu'] };
  if (process.env.CHROME) opts.executablePath = process.env.CHROME;
  const browser = await playwright.chromium.launch(opts);
  const page = await browser.newPage({ viewport: { width: 2160, height: 3840 }, deviceScaleFactor: scale });
  await page.goto('file://' + path.join(__dirname, 'overlay.html'));
  await page.evaluate(tl => setTL(tl), TL);
  await page.evaluate(() => Promise.all(['PB', 'PX', 'MM'].map(f => document.fonts.load(`700 100px ${f}`, 'Aa ကခ'))));

  const fps = TL.fps;
  let frames = [];
  if (spec.startsWith('times:')) frames = spec.slice(6).split(',').map(Number).map(t => Math.round(t * fps));
  else {
    const [a, b] = spec === 'all' ? [0, TL.outdur] : spec.slice(6).split(',').map(Number);
    for (let f = Math.round(a * fps); f < Math.round(b * fps); f++) frames.push(f);
  }
  const ext = mode === 'cap' ? 'png' : 'jpg';
  const list = [];
  let prev = null, prevFile = null, n = 0;
  const t0 = Date.now();
  for (const f of frames) {
    const html = await page.evaluate(([m, t]) => { renderAt(m, t); return document.getElementById('root').innerHTML; }, [mode, f / fps]);
    let file;
    if (html === prev) file = prevFile;
    else if (html === '') file = null;
    else {
      file = path.join(outdir, `f${String(f).padStart(5, '0')}.${ext}`);
      if (mode === 'cap') await page.screenshot({ path: file, omitBackground: true });
      else await page.screenshot({ path: file, type: 'jpeg', quality: 92 });
      n++;
    }
    prev = html; prevFile = file; list.push([f, file]);
  }
  fs.writeFileSync(path.join(outdir, 'list.json'), JSON.stringify(list));
  console.log(`${mode}: ${n} unique frames of ${frames.length} in ${((Date.now() - t0) / 1000).toFixed(1)}s`);
  await browser.close();
})();
