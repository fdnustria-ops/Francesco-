// Usage: node render.js <outDir> [fps] [from] [to] [workers]   — or: node render.js --stills <outDir> t1 t2 ...
const { chromium } = require('playwright');
const path = require('path'); const fs = require('fs');
const url = 'file://' + path.join(__dirname, 'index.html') + '?render';
async function page(browser){
  const p = await browser.newPage({ viewport:{width:1080,height:1920}, deviceScaleFactor:1 });
  p.on('pageerror', e => console.error('PAGE ERROR', e.message));
  await p.goto(url); await p.evaluate(() => document.fonts.ready);
  return p;
}
(async () => {
  const a = process.argv.slice(2);
  const browser = await chromium.launch();
  if (a[0] === '--stills') {
    const out = a[1]; fs.mkdirSync(out,{recursive:true}); const p = await page(browser);
    for (const t of a.slice(2)) { await p.evaluate(t => renderAt(t), +t); await p.screenshot({ path: `${out}/t_${t}.png` }); }
  } else {
    const out = a[0], fps = +(a[1]||30); fs.mkdirSync(out,{recursive:true});
    const total = await (await page(browser)).evaluate(() => TOTAL);
    const N = Math.round(total*fps), from = +(a[2]||0), to = +(a[3]||N), W = +(a[4]||4);
    let next = from, done = 0; const t0 = Date.now();
    await Promise.all([...Array(W)].map(async () => {
      const p = await page(browser);
      while (next < to) { const f = next++; await p.evaluate(t => renderAt(t), f/fps);
        await p.screenshot({ path: `${out}/f_${String(f).padStart(5,'0')}.png` });
        if (++done % 100 === 0) console.log(done, 'frames', ((Date.now()-t0)/1000).toFixed(0)+'s'); }
    }));
  }
  await browser.close();
})();
