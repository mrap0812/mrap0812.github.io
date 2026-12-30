const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1280, height: 800 } });
  await p.route('**/data.json*', r => r.abort());           // prerender from the seed only
  await p.goto('http://localhost:8790/v2/index.html', { waitUntil: 'load' });
  const ids = ['heroH', 'heroLead', 'stats', 'journal', 'log', 'tlItems', 'skills', 'shelf', 'avail', 'clinks'];
  const out = await p.evaluate(ids => Object.fromEntries(ids.map(i => [i, document.getElementById(i).innerHTML])), ids);
  console.log(JSON.stringify(out)); await b.close();
})();
