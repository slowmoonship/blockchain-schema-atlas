import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { gzipSync } from 'node:zlib';
import { base, languages, page } from './catalog.mjs';

const dist='dist';
const files = fs.readdirSync(dist,{recursive:true}).filter(file=>fs.statSync(path.join(dist,file)).isFile());
const paths = new Set(files);
const read = file=>fs.readFileSync(path.join(dist,file),'utf8');
const json = key=>JSON.parse(read('generated/'+key+'.json'));
const routes = json('routes');
const site=json('site');
const problems = new Set();
const ids = new Map();
const documents=files.filter(file=>file.startsWith('generated/documents/'));
for (const file of documents) {
  const doc=JSON.parse(read(file));
  const route=file.replace(/^generated\/documents\/([^/]+)\/(.+)\.json$/,'$1/research/$2/');
  ids.set(route.replace(/^en\//,''),new Set([...doc.html.matchAll(/\sid="([^"]+)"/g)].map(match=>match[1])));
}

function internal(link,current) {
  if (!link.startsWith(base) && !link.startsWith('#')) return;
  const url = new URL(link,'https://example.invalid'+current);
  const relative=decodeURIComponent(url.pathname.slice(base.length));
  const target=relative.endsWith('/') || relative==='' ? relative+'index.html' : relative;
  if (!paths.has(target)) problems.add(current+' → '+link);
  if (url.hash && !ids.get(relative)?.has(decodeURIComponent(url.hash.slice(1)))) problems.add(current+' → '+link);
}

for (const language of languages) for (const route of routes) internal(page(route,language),base);
for (const file of documents) {
  const lang=file.split('/')[2];
  const doc=JSON.parse(read(file));
  const route='research/'+path.basename(file,'.json');
  for (const match of doc.html.matchAll(/\b(?:href|src)="([^"]+)"/g)) internal(match[1],page(route,lang));
}
for (const [, , ,route] of json('search')) for (const language of languages) {
  const [key,query]=route.split('?');
  internal(page(key,language)+(query?'?'+query:''),base);
}
for (const name of ['404.html','.nojekyll','generated/history.json','generated/downloads/LICENSE','generated/downloads/tables.csv','generated/downloads/columns.csv']) {
  assert.ok(paths.has(name),name);
}
for (const chain of site.chains) {
  const detail=json('chains/'+chain.id);
  if (detail.diagram) internal(detail.diagram,base);
  for (const dataset of detail.data) {
    const tables=json('datasets/'+dataset.id);
    assert.equal(tables.length,dataset.tables);
    for (const row of tables) assert.equal(json('tables/'+row.id).columns.length,row.fields);
  }
}
for (const model of site.models) json('models/'+model.model);
const compare=json('compare');
assert.equal(compare.tables.length,new Set(compare.tables.map(row=>row.id)).size);
assert.equal(compare.tables.length,files.filter(file=>file.startsWith('generated/tables/')).length);
for (const row of compare.tables) {
  const original=json('tables/'+row.id);
  assert.deepEqual([row.types,row.schema,row.type],[original.types,original.schema_available,original.table_type]);
}
assert.equal(json('dex').dictionary.length,json('dex').validation.synthetic.fact_columns);
assert.ok(json('events').some(row=>row.type==='RESEARCH_RELEASE'));
for (const match of read('index.html').matchAll(/\b(?:href|src)="([^"]+)"/g)) internal(match[1],base);
assert.deepEqual([...problems],[],'Broken internal links');

const prohibited = [
  /-----BEGIN (?:RSA |OPENSSH |EC )?PRIVATE KEY-----/,
  /"(?:private_key_id|client_secret|access_token|refresh_token|jobId|job_id)"\s*:/,
  /\b(?:ghp|gho|ghs|ghu|github_pat)_[A-Za-z0-9_]{24,}\b/,
  /\bAIza[\w-]{35}\b/,
  /https?:\/\/[^/\s":]+:[^/\s"@]+@/,
  /(?:file:\/\/\/|\/home\/alex\/|application_(?:default)_credentials\.json|(?:cross_platform_review|dex_modeling)\/internal\/)/,
];
let bytes=0, bootGzip=0;
for (const file of files) {
  const content=fs.readFileSync(path.join(dist,file));
  bytes+=content.length;
  if (/^assets\//.test(file) || ['generated/site.json','generated/routes.json','index.html'].includes(file)) bootGzip+=gzipSync(content).length;
  assert.ok(!/\.map$|(?:credential|job_audit|live_native_inputs|dune\/catalog)/i.test(file),file);
  if (/\.(html|js|json|svg|csv|css)$/.test(file)) {
    const value=content.toString('utf8');
    for (const pattern of prohibited) assert.ok(!pattern.test(value),'Prohibited material pattern in '+file);
    if (/\.svg$/.test(file)) assert.ok(!/<script\b|\son[a-z]+\s*=|<foreignObject\b/i.test(value),'Active content in '+file);
  }
}
assert.ok(bytes < 24*1024*1024,'Static artifact exceeds 24 MiB');
assert.ok(bootGzip < 120*1024,'Initial payload exceeds 120 KiB gzip');
assert.ok(gzipSync(read('generated/search.json')).length < 180*1024,'Search index exceeds 180 KiB gzip');
console.log(`${routes.length*2} routes · ${files.length} files · ${(bytes/1048576).toFixed(2)} MiB total · ${(bootGzip/1024).toFixed(1)} KiB initial gzip payload`);
