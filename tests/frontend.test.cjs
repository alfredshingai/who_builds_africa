const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const root = path.resolve(__dirname, '..');
const read = f => fs.readFileSync(path.join(root, f), 'utf8');
const app = read('app/index.html');
const home = read('index.html');
const template = read('scripts/site_templates/home.html');
const script = app.match(/<script>\s*([\s\S]*?)<\/script>/)[1];
const release = app.match(/fetch\('(\/data\/releases\/[^']+\/data\.json)'\)/)[1];
const data = JSON.parse(read(release.slice(1)));

function fixture() {
  const nodes = new Map();
  const el = id => {
    if (!nodes.has(id)) nodes.set(id, {
      id, value: '', style: {}, dataset: {}, hidden: false, open: false, scrollTop: 0,
      textContent: '', innerHTML: '', isConnected: true,
      classList: { toggle() {}, remove() {}, add() {} },
      addEventListener() {}, setAttribute() {}, removeAttribute() {},
      querySelectorAll: () => [], querySelector: () => el('dialogClose'),
      focus() {}, scrollIntoView() {}, showModal() { this.open = true }, close() { this.open = false },
    });
    return nodes.get(id);
  };
  const location = { hash: '', pathname: '/app/', search: '' };
  const modeButtons = ['map','list','table'].map(mode=>Object.assign(el('mode-'+mode),{dataset:{mode}}));
  const document = {
    getElementById:el, querySelector:sel=>el(sel), querySelectorAll: sel=>sel==='button[data-mode]'?modeButtons:[],
    addEventListener(){}, activeElement:el('q'), documentElement:{}, createElement:()=>el('created')
  };
  const window = { addEventListener(){}, matchMedia:()=>({matches:false}) };
  const context = vm.createContext({
    document, window, location, URLSearchParams, localStorage:{ getItem:()=>null, setItem(){} },
    history: { pushState(_a,_b,url){location.hash=url.slice(url.indexOf('#'))}, replaceState(_a,_b,url){location.hash=url.slice(url.indexOf('#'))} },
    setTimeout:()=>0, clearTimeout(){}, console, data: structuredClone(data)
  });
  // Execute the real inline script without its final asynchronous network load.
  vm.runInContext(script.slice(0,script.lastIndexOf('load().catch(')),context);
  const run = code=>vm.runInContext(code,context);
  run(`DATA=data;DATA._orgById=Object.fromEntries(DATA.organizations.map(o=>[o.id,o]));
  DATA._projById=Object.fromEntries(DATA.projects.map(p=>[p.id,p]));
  DATA._parByProject={};for(const p of DATA.participation_records)(DATA._parByProject[p.project_id]??=[]).push(p);
  DATA._claimsByProject={};for(const c of DATA.claims)(DATA._claimsByProject[c.project_id]??=[]).push(c);
  DATA._eventsByProject={};for(const e of DATA.events)(DATA._eventsByProject[e.project_id]??=[]).push(e);
  DATA._countryByOrg=DATA.organization_countries;
  DATA._cName={NGA:{name_en:'Nigeria'}};`);
  return {run, el, location};
}
test('homepage template, generated output, shared CSS and static counts', () => {
  for(const f of ['assets/design-system.css','assets/home.css','assets/explorer.css']) assert.ok(read(f).length>100);
  for(const source of [home,template]) {
    assert.match(source,/href="\/assets\/design-system.css"/);
    assert.match(source,/href="\/assets\/home.css"/);
    assert.match(source,/class="skip-link" href="#main"/);
    for(const route of ['/app/','/app/#view=countries','/app/#view=analytics','/blog/','#data']) assert.ok(source.includes(route),route);
  }
  assert.ok(!/__HERO_SVG__|__STATS_CARDS__|__LATEST_PROJECTS__|__LATEST_POSTS__/.test(home));
  const countValues=[...home.matchAll(/data-count="(\d+)">(\d+)<\/b>/g)];
  assert.equal(countValues.length,4);
  for(const m of countValues) assert.equal(m[1],m[2]);
  assert.equal(Number(countValues[0][1]),data.projects.length);
});
test('map, list, table retain filters, source records, and exports',()=>{
  const f=fixture(); f.run("setResultMode('list',false);render()");
  assert.equal(f.run('filtered.length'),data.projects.length);
  f.el('country').value='NGA';f.run('render()');
  const expected=data.projects.filter(p=>p.country_iso3==='NGA').length;
  assert.equal(f.run('filtered.length'),expected);
  assert.equal(f.el('counts').textContent,expected+' / '+data.projects.length+' projects');
  assert.equal(f.run('buildFilteredCsv().split("\\n").length'),expected+1);
  f.run("setResultMode('table',false)");
  assert.equal(f.el('tableView').hidden,false);assert.equal(f.el('resultsPanel').hidden,true);
  f.el('q').value='not-a-real-record-123';f.run('render()');assert.equal(f.run('filtered.length'),0);
  assert.match(f.el('list').innerHTML,/No matching projects/);
});
test('advanced filters retain exact release semantics and map geometry',()=>{
  const f=fixture(), project=data.projects.find(p=>p.country_iso3==='NGA'&&p.sectors);
  f.el('country').value=project.country_iso3;f.el('sector').value=project.sectors.split('|')[0];f.el('status').value=project.status;f.el('precision').value=project.location_precision;
  f.run('render()');
  assert.ok(f.run('filtered.length')>0);assert.ok(f.run('filtered.every(matches)'));
  const par=data.participation_records.find(p=>p.project_id===project.id);
  if(par){f.el('role').value=par.role;f.run('render()');assert.ok(f.run('filtered.length')>0)}
  assert.equal(f.run("projectGeometry({lat:'',lon:'',geom_wkt:'',location_precision:'country'})"),null);
});
test('URL deep link restores filters and evidence; absent filters reset; unavailable map falls back',()=>{
  const f=fixture(), project=data.projects.find(p=>p.country_iso3==='NGA'&&data.claims.some(c=>c.project_id===p.id));
  f.location.hash='#mode=list&country=NGA&project='+project.id;
  f.run('applyHash(true)');
  assert.equal(f.run('openProjectId'),project.id);assert.ok(f.el('projectDetail').open);
  assert.match(f.el('projectDetail').innerHTML,/Organizations &amp; roles/);assert.match(f.el('projectDetail').innerHTML,/Contracts/);assert.match(f.el('projectDetail').innerHTML,/Timeline/);assert.match(f.el('projectDetail').innerHTML,/<blockquote>/);assert.match(f.el('projectDetail').innerHTML,/Original source/);
  f.location.hash='#mode=table';f.run('applyHash(false)');assert.equal(f.el('country').value,'');assert.equal(f.el('projectDetail').open,false);assert.equal(f.run('filtered.length'),data.projects.length);
  f.run("setResultMode('map',false)");assert.equal(f.run('resultMode'),'list');assert.equal(f.el('mapStatus').hidden,false);
  assert.equal(f.run("safeUrl('javascript:alert(1)')"),'');
  assert.equal(f.run("safeUrl('https://example.com/?a=1&b=2')"),'https://example.com/?a=1&amp;b=2');
});

test('record markup escapes nontrusted text and skip-to-content preserves state',()=>{
  const f=fixture();
  f.run("DATA.projects[0].canonical_name='<img src=x onerror=alert(1)>';DATA.projects[0].summary='<script>test</script>';setResultMode('table',false);render();openProject(DATA.projects[0].id)");
  assert.match(f.el('#tbl tbody').innerHTML,/&lt;img/);
  assert.match(f.el('projectDetail').innerHTML,/&lt;script&gt;test&lt;\/script&gt;/);
  assert.doesNotMatch(f.el('projectDetail').innerHTML,/<script>/);
  f.el('country').value='NGA'; f.location.hash='#main'; f.run('applyHash(false)');
  assert.equal(f.el('country').value,'NGA');
});
test('blog pages use shared design tokens and generated release matches explorer',()=>{
  for(const f of ['scripts/site_templates/blog_index.html','scripts/site_templates/post.html','blog/index.html']){
    const markup=read(f);assert.match(markup,/href="\/assets\/editorial.css"/);assert.match(markup,/id="main"/);
  }
  const version=release.split('/')[3];
  assert.equal(home.includes('/data/releases/'+version+'/data.json'),true);
  assert.ok(app.includes('>'+version+'</span>'));
});
