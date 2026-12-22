// Optional browser smoke/integration test: npm install playwright (and Chromium).
// Run from directory with access to playwright; CHROMIUM_PATH may override default browser.
const {chromium}=require('playwright');
const assert=require('node:assert/strict');
const path=require('node:path');
const {pathToFileURL}=require('node:url');
(async()=>{
 const executablePath=process.env.CHROMIUM_PATH;
 const browser=await chromium.launch({headless:true,...(executablePath?{executablePath}:{}),args:['--no-sandbox']});
 const page=await browser.newPage({viewport:{width:1160,height:920}});
 const errors=[];page.on('pageerror',e=>errors.push(e.message));
 const open=async name=>page.goto(pathToFileURL(path.join(__dirname,'..','explorers',name)).href);
 await open('index.html');
 assert.equal(await page.locator('#lattice circle').count(),20);
 await page.locator('#frame').evaluate(e=>{e.value=e.max;e.dispatchEvent(new Event('input'))});
 assert.match(await page.locator('#metrics').innerText(),/28\/43/);
 assert.match(await page.locator('#events').innerText(),/8\.18/);
 await page.locator('#reset').click();assert.equal(await page.locator('#frame').inputValue(),'0');
 await page.locator('#play').click();await page.waitForTimeout(200);await page.locator('#play').click();assert.ok(+await page.locator('#frame').inputValue()>0);
 await page.selectOption('#scenario','rest');assert.match(await page.locator('#metrics').innerText(),/43\/43/);
 await open('interventions.html');
 assert.equal(await page.locator('#cut circle').count(),20);assert.match(await page.locator('#metrics').innerText(),/0\.0000/);
 await page.selectOption('#direction','right');await page.locator('#frame').evaluate(e=>{e.value=30;e.dispatchEvent(new Event('input'))});
 assert.equal(await page.locator('#response polyline').count(),2);
 await open('signatures.html');assert.ok(await page.locator('#counts rect').count()>1);assert.ok(await page.locator('#adj tr').count()>1);
 await page.selectOption('#scenario','isolated');assert.equal(await page.locator('#geoA circle').count(),20);
 await page.setViewportSize({width:390,height:844});await open('index.html');
 assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth<=window.innerWidth),true);
 assert.deepEqual(errors,[]);
 await browser.close();console.log('Explorer smoke checks passed (desktop, mobile width, controls, no page errors).');
})().catch(e=>{console.error(e);process.exit(1)});
