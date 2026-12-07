// Print the booklet HTML to an A4 PDF with Chromium (Playwright).
//   node print.js            -> ../Yr10_Transition_Christmas_Revision_Booklet_Equations.pdf
//   node print.js --png DIR  -> also saves a PNG of every page into DIR (for checking the layout)
const path = require('path');
const fs = require('fs');
const { chromium } = require('playwright');

const STEM = 'Yr10_Transition_Christmas_Revision_Booklet_Equations';

(async () => {
  const src = path.join(__dirname, `${STEM}.html`);
  const out = path.join(__dirname, '..', `${STEM}.pdf`);
  const pngDir = process.argv.includes('--png') ? process.argv[process.argv.indexOf('--png') + 1] : null;
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 794, height: 1123 } });
  await page.goto('file://' + src, { waitUntil: 'load' });
  await page.evaluate(() => document.fonts.ready);

  // Report anything that spills out of its box, so overflow is caught before printing.
  const overflow = await page.evaluate(() => {
    const issues = [];
    document.querySelectorAll('.page').forEach((pg, i) => {
      const pr = pg.getBoundingClientRect();
      pg.querySelectorAll('.qc, .mc, .puz, .howto, .ex, .mcell, .ecard, .lcard, .ablock, .grid').forEach(el => {
        if (el.scrollHeight > el.clientHeight + 1 || el.scrollWidth > el.clientWidth + 1) {
          issues.push(`page ${i + 1}: ${el.className} overflows (${el.scrollWidth}x${el.scrollHeight} > ${el.clientWidth}x${el.clientHeight})`);
        }
      });
      const foot = pg.querySelector('.foot').getBoundingClientRect();
      pg.querySelectorAll(':scope > *:not(.foot):not(.candy):not(svg.lights)').forEach(el => {
        const r = el.getBoundingClientRect();
        if (r.bottom > foot.top - 2) issues.push(`page ${i + 1}: ${el.className || el.tagName} reaches the footer (${Math.round(r.bottom - pr.top)}px)`);
      });
    });
    return issues;
  });
  if (overflow.length) console.log('LAYOUT WARNINGS:\n  ' + overflow.join('\n  '));
  else console.log('layout: nothing overflows');

  await page.pdf({ path: out, format: 'A4', printBackground: true, preferCSSPageSize: true });
  console.log('wrote', out, (fs.statSync(out).size / 1024).toFixed(0) + ' KB');

  if (pngDir) {
    fs.mkdirSync(pngDir, { recursive: true });
    const n = await page.evaluate(() => document.querySelectorAll('.page').length);
    await page.setViewportSize({ width: 794, height: 1123 });
    for (let i = 0; i < n; i++) {
      const el = (await page.$$('.page'))[i];
      await el.screenshot({ path: path.join(pngDir, `p${i + 1}.png`) });
    }
    console.log('saved', n, 'page images to', pngDir);
  }
  await browser.close();
})();
