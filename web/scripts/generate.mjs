import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import fs from 'node:fs';
import path from 'node:path';
import { reviewedEvents } from './events.mjs';
import MarkdownIt from 'markdown-it';
import { base, generated, reviewedSource, objectId, pick, write, page, repository, languages } from './catalog.mjs';

const { read, json, isApproved, isDirectory, approvedPaths } = reviewedSource();
const emit = (file,data) => write(file + '.json', JSON.stringify(data));
const snapshot = json('manifests/latest.json').manifest;
const dir = path.posix.dirname(snapshot);
const manifest = json(snapshot);
function snapshotRows(name) {
  const file = 'dwd/dwd_' + name + '.json';
  assert.equal(createHash('sha256').update(read(dir+'/'+file)).digest('hex'), manifest.data_files_sha256[file], file);
  return json(dir+'/'+file);
}

const datasets = snapshotRows('datasets');
const tables = snapshotRows('tables');
const fields = snapshotRows('columns');
const identities = snapshotRows('blockchains');
const native = json('data/modeling/v0.2/dwd/dwd_chain_models.json');
const patterns = json('data/modeling/v0.2/dwd/dwd_schema_design_patterns.json');
const duneFile = 'data/dune/summary.json';
const dune = json(duneFile);
const evidenceFile = 'data/cross_platform/evidence/review_summary.json';
const evidence = json(evidenceFile);
const contracts = json('catalog/cross_platform/contracts.json');
const validation = json('data/cross_platform/evidence/model_validation.json');
const common = json('catalog/cross_platform/common_models.json');
const synthetic = json('data/cross_platform/samples/synthetic_native.json');
const releases = JSON.parse(fs.readFileSync(new URL('./releases.json',import.meta.url)));
const latest = releases.at(-1);
const datasetById = new Map(datasets.map(d => [objectId(d),d]));
const tableById = new Map(tables.map(t => [objectId(t),t]));
assert.equal(datasets.length, manifest.counts.datasets);
assert.equal(tables.length, manifest.counts.tables);
assert.equal(fields.length, manifest.counts.fields);
assert.equal(datasetById.size,datasets.length);
assert.equal(tableById.size,tables.length);
assert.equal(dune.release,releases[1].version);
assert.ok(Object.keys(contracts).every(id => validation.some(row => row.model === id)));
assert.equal(validation.length,Object.keys(contracts).length);

const chainIds = new Set(identities.map(row => row.blockchain));
const byTable = Map.groupBy(fields, field => objectId(field));
for (const dataset of datasets) assert.ok(chainIds.has(dataset.blockchain),objectId(dataset));
for (const [id, columns] of byTable) {
  assert.ok(tableById.has(id),id);
  const paths = new Set(columns.map(column => column.field_path));
  assert.equal(paths.size, columns.length,id);
  for (const column of columns) assert.ok(!column.parent_field_path || paths.has(column.parent_field_path),column.field_path);
}

const dual = evidence.parity.filter(row => row.input === 'bigquery_sample' && row.differences === 0);
const groups = ['DWD_NATIVE','DWD_COMMON','DWS_ADS'].map((layer) => validation.filter(row => row.layer === layer).length);
assert.deepEqual(groups,[evidence.model_counts.native,evidence.model_counts.common,evidence.model_counts.analytical]);
assert.equal(evidence.model_counts.total,validation.length);
assert.deepEqual(dual.map(row => row.model).sort(),validation.filter(row => row.layer === 'DWS_ADS').map(row=>row.model).sort());

fs.rmSync(generated,{force:true,recursive:true});

const dexContract = 'catalog/dex_modeling/README.md';
const dexReview = 'reports/dex_review_v0.4.md';
const dexSynthetic = json('data/dex_modeling/synthetic_bigquery_results.json');
const dexValidation = json('data/dex_modeling/quality_summary.json');
const dexAudit = json('data/dex_modeling/query_evidence.json');
const fieldGroups = read(dexContract).toString().split('## Swap Event Fact')[1].split('## Route Edge')[0];
const dexDictionary = fieldGroups.split('\n').filter(line=>line.startsWith('| `')).flatMap(line=>{
  const [,fields,type,interpretation]=line.split('|').map(value=>value.trim());
  return [...fields.matchAll(/`([\w]+)`/g)].map(([,name])=>({name,type:type.replaceAll('`',''),interpretation:interpretation.replaceAll('`','')}));
});
assert.deepEqual(dexDictionary.map(row=>row.name).sort(),Object.keys(dexSynthetic.swap_event_fact[0]).sort());
assert.equal(dexSynthetic.swap_event_fact.length,dexValidation.synthetic.facts);
assert.equal(dexSynthetic.route_edges.length,dexValidation.synthetic.route_edges);
assert.ok(dexSynthetic.swap_event_fact.every(row=>Object.keys(row).length===dexDictionary.length));
emit('dex',{
  dictionary:dexDictionary, synthetic:dexSynthetic, validation:dexValidation,
  sql:Object.fromEntries(['bigquery','duckdb'].map(engine=>{
    const file='sql/dex_modeling/'+engine+'_synthetic.sql';
    return [engine,{file,code:read(file).toString()}];
  })),
  audit:{actual_billed_bytes:dexAudit.actual_billed_bytes,jobs:Object.keys(dexAudit.jobs).length},
});

const tokenSummary = json('data/token_movements/quality_summary.json');
const tokenSynthetic = json('data/token_movements/synthetic_movements.json');
assert.equal(tokenSynthetic.length, tokenSummary.synthetic_movement_rows);
emit('token-movements', {
  summary: tokenSummary,
  synthetic: tokenSynthetic,
  dictionary: json('catalog/token_movements/dictionary.json'),
  sql: Object.fromEntries(['bigquery','duckdb'].map(engine => {
    const file = 'sql/'+engine+'/token_movements/decode.sql';
    return [engine, {file, code: read(file).toString()}];
  })),
});

const documents = new Map([
  [dexContract,'dex-contract'], [dexReview,'dex-review'],
  ['reports/token_transfer_modeling_v0.5.md','v0.5.0'],
  ['reports/token_movement_review_v0.5.md','token-review'],
  ['catalog/token_movements/README.md','token-contract'],
  ...['DATA_SOURCES','METHODOLOGY','CHANGELOG'].map(id => [id+'.md',id.toLowerCase()]),
  ['catalog/platforms.md','platforms'], ['catalog/data_dictionary.md','data-dictionary'],
  ['catalog/cross_platform/README.md','model-guide'], ['diagrams/cross_platform/index.md','model-diagrams'],
  ...releases.map(row => [row.report,'v'+row.version]),
  ...['blockchain_data_modeling_v0.2','dune_accessibility_2026-12-01','dune_publication_review',
    'dune_release_inventory','review_v0.1','acceptance_v0.1'].map(id => ['reports/'+id+'.md',id]),
  ...patterns.map(row => ['catalog/patterns/'+row.pattern_id+'.md',row.pattern_id]),
  ...identities.flatMap(row => ['chains','models'].flatMap(group => {
    const file = 'catalog/'+group+'/'+row.blockchain+'.md';
    return isApproved(file) ? [[file,group+'-'+row.blockchain]] : [];
  })),
]);
const routes = new Set(['','blockchains','explorer','providers','providers/bigquery','providers/dune','providers/duckdb','models','research','research/versions','history','search','models/dex','models/token-movements','compare']);
const mkSearch = (kind,label,detail,route,field) => [kind,label,detail,route,field];
const search = [mkSearch('Research','Schema Compare','BigQuery tables · blockchains · Dune','compare'), mkSearch('Model','DEX Models','Uniswap V2 V3 · Swap Event Fact','models/dex'), mkSearch('Model','Token movements','ERC-20 ERC-721 ERC-1155 SPL Token','models/token-movements')];
const asset = (file) => {
  assert.match(file,/^(assets\/|diagrams\/)[\w./-]+\.(svg|png|webp|jpg)$/);
  write('media/'+file,read(file));
  return base+'generated/media/'+file;
};

for (const [file,id] of documents) {
  const route = 'research/'+id;
  routes.add(route);
  for (const language of languages) {
    const md = new MarkdownIt({html:false,linkify:false});
    const tokens = md.parse(read(file).toString(),{});
    const toc = [];
    const existing = new Map();
    const resolve = (href, image) => {
      if (/^(https?:|mailto:|#)/i.test(href)) return href;
      const [relative, fragment] = href.split('#');
      const target = path.posix.normalize(path.posix.join(path.posix.dirname(file),decodeURIComponent(relative))).replace(/\/$/,'');
      if (image) return asset(target);
      const suffix = fragment ? '#'+fragment : '';
      if (documents.has(target)) return page('research/'+documents.get(target),language)+suffix;
      if (isApproved(target)) return repository+'/blob/v'+latest.version+'/'+target+suffix;
      if (isDirectory(target)) return repository+'/tree/v'+latest.version+'/'+target+suffix;
      throw new Error('Unresolved Markdown link in '+file+': '+href);
    };
    for (const [i,token] of tokens.entries()) {
      if (token.type === 'heading_open') {
        const label = tokens[i+1].content;
        const slug = label.toLowerCase().replace(/[^\p{L}\p{N}_ -]/gu,'').replace(/ /g,'-') || 'section';
        const count = existing.get(slug) ?? 0;
        existing.set(slug,count+1);
        const anchor = count ? slug+'-'+count : slug;
        token.attrSet('id',anchor);
        toc.push({label,anchor,level:Number(token.tag.slice(1))});
      }
      for (const child of token.children ?? []) {
        if (child.type === 'image') {
          child.attrSet('src',resolve(child.attrGet('src'),true));
          child.attrSet('loading','lazy');
        }
        if (child.type === 'link_open') child.attrSet('href',resolve(child.attrGet('href'),false));
      }
    }
    const localizedFile = new URL('../content/'+id+'.'+language+'.md',import.meta.url);
    const localized = fs.existsSync(localizedFile) ? md.render(fs.readFileSync(localizedFile,'utf8')) : null;
    const originLanguage = /[\p{Script=Han}]/u.test(tokens.filter(token=>token.type==='inline').slice(0,3).map(token=>token.content).join(''))?'zh-CN':'en';
    emit('documents/'+language+'/'+id,{title:toc[0]?.label || id,toc:toc.filter(row=>row.level>1 && row.level<4),file,
      localized,originLanguage,html:localized ? md.renderer.render(tokens,md.options,{}).replace(/<(\/?)h1\b/g,'<$1h2') : md.renderer.render(tokens,md.options,{})});
    if (language === 'en') search.push(mkSearch(patterns.some(x=>x.pattern_id===id)?'Pattern':'Research',toc[0]?.label || id,id,route));
  }
}

const datasetTables = Map.groupBy(tables, t=>t.project_id+'.'+t.dataset_id);
const aliases = { bitcoin:'BTC',ethereum:'ETH',solana:'SOL',sui:'SUI',aptos:'APT',avalanche:'AVAX',near:'NEAR',polygon:'POL',stellar:'XLM' };
const modelPrefixes = {bitcoin:'btc_',ethereum:'eth_',solana:'sol_'};
const datasetGroups = Map.groupBy(datasets,d=>d.blockchain);
const chains = identities.map(row => {
  const id = row.blockchain;
  const chainDatasets = datasetGroups.get(id) ?? [];
  const data = chainDatasets.map(dataset => {
    const key = objectId(dataset);
    const members = datasetTables.get(key) ?? [];
    search.push(mkSearch('Dataset',key,row.display_name,'explorer?dataset='+key));
    const items = members.map(table => {
      const name = objectId(table);
      const route = 'explorer/table/'+name;
      routes.add(route);
      const columns = byTable.get(name) ?? [];
      search.push(mkSearch('Table',name,row.display_name,route));
      for (const field of columns) search.push(mkSearch('Field',field.field_path,name,route,field.field_path));
      const summary = {...pick(table,'table_id table_type schema_available'),id:name,fields:columns.length,
        types:[...new Set(columns.map(x=>x.data_type))].sort()};
      emit('tables/'+name,{...summary, source:dataset.source_url,
        details:pick(table,'description table_grain grain_basis partition_type partition_field partition_granularity partition_range require_partition_filter clustering_fields collected_at'),
        columns:columns.map(field=>pick(field,'field_path parent_field_path data_type mode ordinal_position description explanation_zh is_partitioning_column clustering_ordinal_position'))});
      return summary;
    });
    emit('datasets/'+key,items);
    return {...pick(dataset,'network network_type location accessibility provider source_url'),id:key,
      tables:items.length,fields:items.reduce((sum,t)=>sum+t.fields,0)};
  });
  const model = native.find(x=>x.blockchain===id);
  const independent = validation.filter(x=>modelPrefixes[id] && x.model.startsWith(modelPrefixes[id])).map(x=>x.model);
  const diagram = 'diagrams/modeling/'+id+'.svg';
  const summary = {id,name:row.display_name,ticker:aliases[id] ?? '',family:row.blockchain_family,
    providers:data.length?['BigQuery']:[],networks:[...new Set(data.map(x=>x.network_type))].filter(Boolean),
    fields:data.reduce((sum,d)=>sum+d.fields,0),datasets:data.length,native:Boolean(model),independent:independent.length>0};
  routes.add('blockchains/'+id);
  search.push(mkSearch('Blockchain',row.display_name,summary.ticker+' '+id,'blockchains/'+id));
  emit('chains/'+id,{...summary,data,diagram:isApproved(diagram)?asset(diagram):null,
    model:model ? pick(model,'nodes summary source_scope'):null,independentModels:independent});
  return summary;
});

const productNames = {dws_network_activity:'Network Activity',dws_transaction_fees:'Transaction Fee Model',
  dws_native_asset_movements:'Native Asset Movement'};
const modelList = validation.map(row => {
  const id = row.model;
  const info = common.find(model=>model.model===id);
  const product = row.layer==='DWS_ADS';
  const sql = (engine) => {
    const candidates = engine==='bigquery'
      ? ['sql/bigquery/cross_platform/fixtures/'+id+'.sql','sql/bigquery/cross_platform/native/'+id+'.sql']
      : ['sql/duckdb/cross_platform/fixtures/'+id+'.sql','sql/cross_platform/'+id+'.sql',...(info?['sql/cross_platform/common.sql']:[])];
    const file = candidates.find(isApproved);
    return file ? {file,code:read(file).toString()} : null;
  };
  const route = 'models/'+id;
  routes.add(route);
  search.push(mkSearch('Model',productNames[id] ?? id,id+' · '+row.scope,route));
  emit('models/'+id,{...row,contract:contracts[id],notes:info,
    sql:{bigquery:sql('bigquery'),duckdb:sql('duckdb')},
    synthetic:product?json('data/cross_platform/products/'+id+'.json'):synthetic[id]??[],
    parity:evidence.parity.filter(x=>x.model===id)});
  return pick(row,'model layer scope statuses');
});

write('downloads/columns.csv',read(dir+'/dwd/dwd_columns.csv'));
write('downloads/tables.csv',read(dir+'/dwd/dwd_tables.csv'));
write('downloads/LICENSE',read('LICENSE'));
const eventFiles=approvedPaths.filter(file=>/^data\/schema_watch\/(events|[0-9TZ-]+-events)\.json$/.test(file));
const events=reviewedEvents(eventFiles.flatMap(json));
emit('site',{
  recentEvents:events.slice(0,5),
  chains, models:modelList, releases, documents:Object.fromEntries(documents),
  history:{baseline:manifest.snapshot_date,collected:manifest.collected_at,source:snapshot},
  stats:{
    bigquery:{version:releases[0].version,time:manifest.collected_at,values:[native.length,tables.length,fields.length],source:snapshot},
    dune:{version:dune.release,time:dune.snapshot_utc,values:[dune.identified_blockchains,dune.sql_model_files,dune.static_dependency_edges],source:duneFile},
    independent:{version:releases[2].version,time:releases[2].date,values:[validation.length,Object.keys(evidence.samples.transactions).length,dual.length],source:evidenceFile},
  },
});
const compareTables = tables.map(table => {
  const id=objectId(table);
  const dataset=datasetById.get(table.project_id+'.'+table.dataset_id);
  assert.ok(dataset,id);
  return {id,chain:dataset.blockchain,name:table.table_id,type:table.table_type,schema:table.schema_available,
    types:[...new Set((byTable.get(id) ?? []).map(field=>field.data_type))].sort(),
    partition:table.partition_type,cluster:table.clustering_fields};
});
const patternNames = {
  'address-access':'Address-oriented access', 'decode-events':'Raw and decoded events',
  'execution-separation':'Transactions and execution results', 'materialized-access':'Materialized access',
  'nested-array':'ARRAY and STRUCT nesting', 'nested-flat':'Nested records and flat access',
  'parent-child':'Parent and child entities', 'partition-cluster':'Time partitioning and clustering',
  'precise-amount':'Exact amount representation', 'shared-schema':'Shared schemas across chains',
  'state-changes':'State and change layers', versions:'Parallel versions and compatibility',
};
const examples=json('data/modeling/v0.2/dwd/dwd_schema_pattern_examples.json');
emit('compare',{
  tables:compareTables,
  mappings:{tables:evidence.table_mappings,fields:evidence.field_mappings,classes:evidence.table_mapping_classes},
  patterns:patterns.map(row=>({id:row.pattern_id,name:row.name,nameEn:patternNames[row.pattern_id],
    tables:[...new Set(examples.filter(example=>example.pattern_id===row.pattern_id).flatMap(example=>example.tables))].filter(id=>tableById.has(id))})),
});
const similarityFile='dws/dws_schema_similarity.json';
assert.equal(createHash('sha256').update(read(dir+'/'+similarityFile)).digest('hex'), manifest.data_files_sha256[similarityFile]);
const scores=json(dir+'/'+similarityFile).filter(row=>row.comparison_type==='DATASET');
for (const row of scores) {
  assert.ok(datasetById.has(row.left_dataset) && datasetById.has(row.right_dataset));
  for (const key of ['table_names','field_names','field_types','nesting','physical_design']) {
    assert.ok(row[key]===null || (Number.isFinite(row[key]) && row[key]>=0 && row[key]<=1));
  }
}
emit('compare-similarity',scores);
emit('search',search);
emit('field-search',Object.fromEntries([...byTable].map(([id,columns])=>[id,columns.map(column=>[column.field_path,column.data_type])])));
emit('routes',[...routes]);
const history = JSON.parse(fs.readFileSync(new URL('./history.json',import.meta.url)));
emit('history',{comparison:history.reviewedComparison?json(history.reviewedComparison):null,
  pilot:json('data/schema_watch/pilot-2026-12-03.json'),
  monitoring:json('data/schema_watch/coverage-2026-12-09.json'),
  diff:json('data/schema_watch/changes-2026-12-09.json'),
  schedule:json('data/schema_watch/schedule-audit-2026-12-08.json')});
emit('events',events);
