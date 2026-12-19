import { createRequire } from 'module';
import fs from 'fs';
import path from 'path';

const require = createRequire(import.meta.url);
const puppeteer = require('C:\\Users\\user\\.gemini\\antigravity\\brain\\ba602a16-084b-46cb-94d1-ed462e4dc4e6\\scratch\\qa\\node_modules\\puppeteer-core');

const CHROME_PATH = 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe';
const url = process.argv[2];
const thumbPath = process.argv[3];
const mobileThumbPath = process.argv[4] || '';

if (!url || !thumbPath) {
  console.error(JSON.stringify({ ok: false, error: 'Usage: node validator.mjs <url> <thumbPath> [mobileThumbPath]' }));
  process.exit(1);
}

fs.mkdirSync(path.dirname(thumbPath), { recursive: true });
if (mobileThumbPath) {
  fs.mkdirSync(path.dirname(mobileThumbPath), { recursive: true });
}

const result = {
  ok: true,
  url,
  thumbnail_path: thumbPath,
  thumbnail_bytes: 0,
  mobile_thumbnail_path: mobileThumbPath || null,
  mobile_thumbnail_bytes: 0,
  console_errors: [],
  page_errors: [],
  viewports: {},
};

const browser = await puppeteer.launch({
  executablePath: CHROME_PATH,
  headless: true,
  args: [
    '--no-sandbox',
    '--disable-setuid-sandbox',
    '--window-size=1440,900',
    '--use-gl=angle',
    '--use-angle=swiftshader',
    '--enable-unsafe-swiftshader',
  ],
});

try {
  const page = await browser.newPage();
  page.on('console', (msg) => {
    if (msg.type() === 'error') result.console_errors.push(msg.text());
  });
  page.on('pageerror', (err) => result.page_errors.push(err.message));

  await page.setViewport({ width: 1280, height: 800, deviceScaleFactor: 1 });
  await page.goto(url, { waitUntil: 'networkidle0', timeout: 20000 });
  await new Promise((r) => setTimeout(r, 700));

  await page.screenshot({ path: thumbPath, type: 'png' });
  result.thumbnail_bytes = fs.statSync(thumbPath).size;

  for (const [name, w, h] of [
    ['desktop', 1440, 900],
    ['tablet', 768, 1024],
    ['mobile', 390, 844],
  ]) {
    await page.setViewport({ width: w, height: h, deviceScaleFactor: 1 });
    await new Promise((r) => setTimeout(r, 250));
    const metrics = await page.evaluate(() => ({
      overflow_x: document.documentElement.scrollWidth > document.documentElement.clientWidth + 2,
      scroll_height: document.documentElement.scrollHeight,
      interactive_elements: document.querySelectorAll('button, a, input, select, canvas, svg').length,
      title: document.title || '',
    }));
    result.viewports[name] = { width: w, height: h, ...metrics };
    if (name === 'mobile' && mobileThumbPath) {
      await page.screenshot({ path: mobileThumbPath, type: 'png' });
      result.mobile_thumbnail_bytes = fs.statSync(mobileThumbPath).size;
    }
  }

  result.ok =
    result.console_errors.length === 0 &&
    result.page_errors.length === 0 &&
    !result.viewports.desktop.overflow_x &&
    !result.viewports.tablet.overflow_x &&
    !result.viewports.mobile.overflow_x;

  console.log(JSON.stringify(result));
} catch (err) {
  result.ok = false;
  result.error = err.message;
  console.log(JSON.stringify(result));
  process.exitCode = 1;
} finally {
  await browser.close();
}
