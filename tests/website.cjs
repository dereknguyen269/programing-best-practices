const assert = require('node:assert/strict');
const { chromium } = require('playwright');
(async () => {
  const browser=await chromium.launch({headless:true});
  try {
    const page=await browser.newPage({viewport:{width:1280,height:900}});
    const errors=[]; page.on('pageerror', e=>errors.push(e.message));
    await page.goto('http://127.0.0.1:8767');
    const count=require('../data/catalog.json').manifest.count;
    await page.waitForFunction(count=>document.querySelector('#status').textContent.includes('of '+count),count);
    await page.locator('#query').fill('python style guide');
    await page.waitForFunction(()=>document.querySelector('#results').textContent.includes('PEP 8'));
    await page.locator('#query').fill('');
    await page.selectOption('#topic','Rust');
    const rustCount=require('../data/catalog.json').resources.filter(r=>r.language_or_topic==='Rust').length;
    assert.equal(await page.locator('#results li').count(),rustCount);
    await page.locator('button[type=reset]').click();
    await page.waitForFunction(count=>document.querySelector('#status').textContent.includes('of '+count),count);
    await page.locator('#more').click();
    assert.equal(await page.locator('#results li').count(),80);
    await page.setViewportSize({width:390,height:844});
    assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth),false);
    assert.deepEqual(errors,[]);
    console.log('Website desktop and mobile search, filter, reset and pagination passed.');
  } finally { await browser.close(); }
})().catch(e=>{console.error(e);process.exitCode=1});
