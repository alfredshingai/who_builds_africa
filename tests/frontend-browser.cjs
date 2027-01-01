// Start python3 -m http.server 8000 from the repository root.
// Install Playwright, axe-core, MapLibre GL and Chart.js in a test-only environment.
const {chromium, firefox, webkit}=require('playwright');
const assert=require('node:assert/strict');
const path=require('node:path');
const fs=require('node:fs');
const engine=process.env.BROWSER||'chromium';
const engines={chromium,firefox,webkit};
const base=process.env.BASE_URL||'http://localhost:8000';
const artifacts=process.env.ARTIFACT_DIR;
const root=path.join(__dirname,'..');
const releasePath=fs.readFileSync(path.join(root,'app/index.html'),'utf8').match(/fetch\('(\/data\/releases\/[^']+\/data\.json)'\)/)[1];
const release=JSON.parse(fs.readFileSync(path.join(root,releasePath.slice(1))));
const expected=release.projects.filter(p=>p.country_iso3==='NGA').length;
const mapDir=path.dirname(require.resolve('maplibre-gl'));
const chartDir=path.dirname(require.resolve('chart.js'));
const mapPat='**/maplibre-gl@4.7.1/**';
(async()=>{
  const browser=await engines[engine].launch({headless:true,...(engine==='chromium'?{args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']}: {})});
  try {
    const page=await browser.newPage(),errors=[];
    page.on('pageerror',e=>errors.push(e.message));
    page.setDefaultTimeout(15000);
    // Serve pinned production library versions locally: no CDN dependency in CI.
    await page.route(mapPat,r=>{
      const css=r.request().url().endsWith('.css');
      return r.fulfill({path:path.join(mapDir,css?'maplibre-gl.css':'maplibre-gl.js'),contentType:css?'text/css':'application/javascript'});
    });
    await page.route('**/chart.js@4.4.1/dist/chart.umd.min.js',r=>r.fulfill({path:path.join(chartDir,'chart.umd.js'),contentType:'application/javascript'}));
    const screenshot=async name=>{if(artifacts){fs.mkdirSync(artifacts,{recursive:true});await page.screenshot({path:path.join(artifacts,name+'.png'),animations:'disabled'})}};
    const overflow=async label=>assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),label+' horizontal overflow');
    const loaded=async()=>page.waitForFunction(()=>document.querySelector('#counts').textContent.includes(' / '));
    const axe=async name=>{
      await page.addScriptTag({path:require.resolve('axe-core/axe.min.js')});
      const result=await page.evaluate(()=>window.axe.run({runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa']}}));
      const findings=result.violations.map(v=>({id:v.id,impact:v.impact,nodes:v.nodes.map(n=>n.target)}));
      if(artifacts){fs.mkdirSync(artifacts,{recursive:true});fs.writeFileSync(path.join(artifacts,'axe-'+name+'.json'),JSON.stringify(findings,null,2))}
      console.log('AXE',name,JSON.stringify(findings.map(v=>({id:v.id,impact:v.impact,count:v.nodes.length}))));
      assert.equal(findings.filter(v=>['critical','serious'].includes(v.impact)).length,0,'serious or critical accessibility issues: '+name);
    };
    for(const width of [320,390,768,1440]){
      await page.setViewportSize({width,height:844});
      await page.goto(base+'/');
      await overflow('homepage '+width);
      if(width===390||width===1440)await screenshot('home-'+width);
      const start=Date.now();
      await page.goto(base+'/app/#mode=list&country=NGA');
      await loaded();
      const ready=Date.now()-start;
      assert.ok(ready<15000,'data readiness exceeded 15s local CI budget');
      assert.equal(await page.locator('#counts').innerText(),expected+' / '+release.projects.length+' projects');
      await overflow('explorer '+width);
      const first=page.locator('.proj-card').first();
      await first.focus();
      await first.click();
      assert.ok(await page.locator('#projectDetail').isVisible());
      assert.ok(await page.locator('.evidence').count()>0);
      if(width===390||width===1440)await screenshot('evidence-'+width);
      if(width===1440)await axe('evidence');
      await page.keyboard.press('Escape');
      assert.equal(await page.locator('#projectDetail').isVisible(),false);
      assert.equal(await first.evaluate(e=>document.activeElement===e),true);
      await page.locator('button[data-mode=table]').click();
      assert.ok(await page.locator('#tableView').isVisible());
      assert.equal(await page.locator('#tbl tbody tr').count(),expected);
      await overflow('table '+width);
      await page.locator('button[data-mode=list]').click();
      if(width===390||width===1440)await screenshot('list-'+width);
      await page.locator('#reset').click();
      assert.equal(await page.locator('#counts').innerText(),release.projects.length+' / '+release.projects.length+' projects');
      console.log('PASS',engine,width,'home/list/table/detail; local ready ms',ready);
    }
    await page.goto(base+'/');await axe('homepage');
    await page.goto(base+'/app/#mode=list&country=NGA');await loaded();await axe('explorer');
    const downloadPromise=page.waitForEvent('download');await page.locator('#exportCsv').click();
    const download=await downloadPromise;assert.match(download.suggestedFilename(),/\.csv$/);
    await page.setViewportSize({width:320,height:844});
    await page.goto(base+'/app/#view=countries');await loaded();
    await page.locator('#countrySearch').fill('Nigeria');
    assert.equal(await page.locator('.country-grid .card:visible').count(),1);
    await overflow('countries');await axe('countries');
    await page.locator('#countrySearch').fill('zzzzzz');assert.match(await page.locator('#countryMatches').innerText(),/^0 /);
    await page.goto(base+'/app/#view=orgs');await loaded();
    await page.locator('#orgSearch').fill('Sinohydro');
    assert.ok(await page.locator('#orgsView tbody tr:visible').count()>0);
    await overflow('organizations');await axe('organizations');
    await page.goto(base+'/app/#view=quality');await loaded();await overflow('quality');await axe('quality');
    await page.goto(base+'/app/#view=analytics');await loaded();
    await page.locator('#analyticsView .chart-data').first().waitFor();
    assert.ok(await page.locator('#analyticsView .chart-data').count()>=6);
    await overflow('analytics');await axe('analytics');
    await page.locator('#analyticsView .chart-data').first().locator('summary').click();
    await page.locator('#analyticsView .chart-data').first().locator('button').first().click();
    await page.waitForFunction(()=>document.querySelector('#country').value!=='');
    await page.goto(base+'/blog/');await overflow('blog index');await axe('blog-index');
    const article=await page.locator('main a.card').first().getAttribute('href');
    await page.goto(base+article);await overflow('blog article');await axe('blog');
    await page.setViewportSize({width:1440,height:900});
    await page.goto(base+'/app/');
    await loaded();
    if(engine==='chromium'){
      await page.waitForFunction(()=>window._map?.getLayer('countries-fill')&&window._map?.getLayer('pts'),{},{timeout:30000});
      await page.locator('#country').selectOption('NGA');
      assert.equal(await page.locator('#counts').innerText(),expected+' / '+release.projects.length+' projects');
      await screenshot('map');
      await page.setViewportSize({width:390,height:844});await overflow('map mobile');await screenshot('map-mobile');
      console.log('PASS real MapLibre layers and filtered map');
    } else {
      await page.waitForFunction(()=>window._map?.getLayer('countries-fill')||!document.querySelector('#mapStatus').hidden,{},{timeout:30000});
      console.log('Map status',await page.locator('#mapStatus').isVisible()?'fallback':'rendered');
    }
    await page.unroute(mapPat);await page.route(mapPat,r=>r.abort());
    await page.goto(base+'/app/?no-map=1');
    await page.locator('#mapStatus').waitFor({state:'visible'});
    assert.ok(await page.locator('.proj-card').count()>0);
    assert.deepEqual(errors,[]);
    console.log('PASS directories, charts, blog, export, blocked map fallback; no uncaught page errors.');
  } finally {await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
