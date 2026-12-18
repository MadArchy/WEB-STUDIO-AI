import { createRequire } from 'module';
import fs from 'fs';
import path from 'path';

const require = createRequire(import.meta.url);
const puppeteer = require('C:\\Users\\user\\.gemini\\antigravity\\brain\\ba602a16-084b-46cb-94d1-ed462e4dc4e6\\scratch\\qa\\node_modules\\puppeteer-core');

const CHROME_PATH = 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe';
const manifestPath = process.argv[2];
const outPath = process.argv[3];

if (!manifestPath || !outPath) {
  console.error('Usage: node validator_batch.mjs <manifest.json> <out.json>');
  process.exit(1);
}

const items = JSON.parse(fs.readFileSync(manifestPath, 'utf-8'));
const results = {};

const browser = await puppeteer.launch({
  executablePath: CHROME_PATH,
  headless: true,
  args: ['--no-sandbox', '--disable-setuid-sandbox', '--disable-dev-shm-usage', '--window-size=1440,900'],
});

try {
  const page = await browser.newPage();
  for (const item of items) {
    const { slug, url, thumbPath } = item;
    fs.mkdirSync(path.dirname(thumbPath), { recursive: true });
    const entry = {
      ok: false,
      url,
      thumbnail_path: thumbPath,
      thumbnail_bytes: 0,
      console_errors: [],
      page_errors: [],
      viewports: {},
    };
    const onConsole = (msg) => { if (msg.type() === 'error') entry.console_errors.push(msg.text()); };
    const onPageErr = (err) => entry.page_errors.push(err.message);
    page.on('console', onConsole);
    page.on('pageerror', onPageErr);

    try {
      await page.setViewport({ width: 1280, height: 800, deviceScaleFactor: 1 });
      await page.goto(url, { waitUntil: 'domcontentloaded', timeout: 15000 });
      await new Promise((r) => setTimeout(r, 320));
      await page.screenshot({ path: thumbPath, type: 'png' });
      entry.thumbnail_bytes = fs.statSync(thumbPath).size;

      for (const [name, w, h] of [['desktop', 1440, 900], ['tablet', 768, 1024], ['mobile', 390, 844]]) {
        await page.setViewport({ width: w, height: h, deviceScaleFactor: 1 });
        await new Promise((r) => setTimeout(r, 90));
        const m = await page.evaluate(() => ({
          overflow_x: document.documentElement.scrollWidth > document.documentElement.clientWidth + 2,
          scroll_height: document.documentElement.scrollHeight,
          interactive_elements: document.querySelectorAll('button, a, input, select, canvas, svg').length,
        }));
        entry.viewports[name] = { width: w, height: h, ...m };
      }

      entry.ok =
        entry.console_errors.length === 0 &&
        entry.page_errors.length === 0 &&
        !entry.viewports.desktop.overflow_x &&
        !entry.viewports.tablet.overflow_x &&
        !entry.viewports.mobile.overflow_x;
    } catch (err) {
      entry.error = err.message;
      entry.ok = false;
    } finally {
      page.off('console', onConsole);
      page.off('pageerror', onPageErr);
      results[slug] = entry;
    }
  }
} finally {
  await browser.close();
}

fs.writeFileSync(outPath, JSON.stringify(results, null, 2), 'utf-8');
console.log(JSON.stringify({ validated: Object.keys(results).length, ok: Object.values(results).filter((r) => r.ok).length }));
