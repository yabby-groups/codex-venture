import assert from 'node:assert/strict';
import { chromium } from 'playwright';

const base = process.env.TEST_BASE_URL || 'http://127.0.0.1:4381';
const browser = await chromium.launch({ channel: 'chrome' });
try {
  for (const width of [360, 1280]) {
    const context = await browser.newContext({ viewport: { width, height: 800 } });
    await context.grantPermissions(['clipboard-read', 'clipboard-write'], { origin: base });
    const page = await context.newPage();
    await page.goto(base + '/');
    await page.getByRole('link', { name: /Estimate API cost/ }).click();
    await page.evaluate(() => {
      window.toolEvents = [];
      for (const name of ['venture-tool-success', 'venture-tool-copy']) {
        document.addEventListener(name, () => window.toolEvents.push(name));
      }
    });
    const calculate = page.getByRole('button', { name: /Calculate/ });
    const requests = page.locator('[name=requests]');
    await requests.fill('-1');
    await calculate.click();
    assert.equal(await requests.evaluate(input => input.validity.rangeUnderflow), true);
    assert.equal(await page.locator('#cost-result').textContent(), '');
    await requests.fill('1000');
    await calculate.click();
    assert.equal(await page.locator('#cost-result').textContent(), 'A $3 · B $6');
    await page.getByRole('button', { name: /Copy costs/ }).click();
    await page.getByText('已复制 / Copied').waitFor();
    assert.equal(await page.evaluate(() => navigator.clipboard.readText()), 'A $3 · B $6');
    assert.deepEqual(await page.evaluate(() => window.toolEvents), ['venture-tool-success', 'venture-tool-copy']);
    await requests.fill('0');
    await calculate.click();
    assert.equal(await page.locator('#cost-result').textContent(), 'A $0 · B $0');
    assert.equal(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), true);
    await context.close();
  }
} finally {
  await browser.close();
}
