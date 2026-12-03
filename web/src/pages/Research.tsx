import { Updates } from './Updates';
import { useState } from 'react';
import { asset, href, label, modelLayer, source, t, typeLabel, useAsset, zh } from '../lib/site';
import type { ModelDetail, SearchEntry, Site } from '../lib/types';
import { DataTable, Empty, Heading, Link, Select, Sql, Status, Value } from '../components/ui';
import { SearchForm } from './Home';

export function Search() {
  const query = new URLSearchParams(location.search).get('q')?.trim() ?? '';
  const result=useAsset<SearchEntry[]>(query?'search':'');
  const words=query.toLowerCase().split(/\s+/);
  const hits=result?.data?.filter(row=>words.every(word=>row.slice(0,3).join(' ').toLowerCase().includes(word)));
  const types = ['Blockchain','Dataset','Table','Field','Model','Pattern','Research'];
  return <>
    <Heading title={t('Search','搜索')}/>
    <SearchForm value={query}/>
    {query && !hits && <Status failed={result?.failed}/>}
    {hits?.length===0 && <Empty/>}
    {hits?.length ? <p role="status">{hits.length} {t('results','个结果')}</p> : null}
    {types.map(type=>{
      const rows=hits?.filter(row=>row[0]===type);
      if (!rows?.length) return null;
      return <section key={type}><h2>{typeLabel(type)} <small>{rows.length}</small></h2><ol className="search-results">
        {rows.slice(0,rows.length>20?20:rows.length).map(([,title,detail,route,field])=><li key={route+(field ?? '')}>
          <a href={href(route)+(field?'?field='+encodeURIComponent(field):'')}>{title}</a><span>{detail}</span>
        </li>)}</ol>{rows.length>20 && <p className="muted">{t('First 20 matches. Add a more specific term to narrow results.','显示前 20 项。请添加关键词缩小搜索范围。')}</p>}</section>;
    })}
  </>;
}

export function Models({site}: {site:Site}) {
  return <>
    <Heading title={t('Data Models','数据模型')} description={t('Public model contracts and validation evidence from the independent modeling research.','独立数据建模研究的公开模型合约与验证证据。')}/>
    <p><Link to="models/dex">{t("DEX Models","DEX 模型")} →</Link></p>
    {['DWS_ADS','DWD_NATIVE','DWD_COMMON'].map(layer=>{
      const group=site.models.filter(row=>row.layer===layer);
      return <section key={layer}><h2>{modelLayer(layer)} <small>{group.length}</small></h2>
        <DataTable headers={[t('Model','模型'),t('Verified scope','验证范围')]} rows={group.map(row=>[
          <Link to={'models/'+row.model}>{label(row.model)}</Link>,row.scope,
        ])}/></section>;
    })}
  </>;
}

export function ModelPage({id}: {id:string}) {
  const result=useAsset<ModelDetail>('models/'+id);
  const [engine,setEngine]=useState('bigquery');
  const [chain,setChain]=useState('');
  const model=result?.data;
  if (!model) return <Status failed={result?.failed}/>;
  const code=model.sql[engine];
  const rows=model.synthetic.filter(row=>!chain || row.blockchain===chain);
  const chains=[...new Set(model.synthetic.map(row=>row.blockchain).filter((name):name is string=>typeof name==='string'))];
  const columns=Object.keys(model.synthetic[0] ?? {});
  const definitions: [string,unknown][] = [
    [t('Grain','粒度'),model.notes?.grain ?? model.contract.primary_key.join(' + ')],
    [t('Primary key','主键'),model.contract.primary_key.join(', ')],
    [t('Inputs','输入'),model.notes?.sources ?? (model.layer==='DWS_ADS' ? t('Common model views, defined in the SQL below.','公共模型视图，具体见下方 SQL。') : t('Native source objects, defined in GoogleSQL.','原生来源对象，具体见 GoogleSQL。'))],
    [t('Amount units','金额单位'),model.notes?.amount_precision_and_unit ?? t('Native units where applicable. See the model guide.','适用时使用原生单位，详见模型指南。')],
    [t('Transformation','计算逻辑'),model.notes?.transformation ?? t('See the public SQL and model guide.','见公开 SQL 与模型指南。')],
    [t('Limits','限制'),model.notes?.completeness_and_not_applicable ?? t('Evidence applies to the evaluated scope shown on this page.','证据适用于本页所列验证范围。')],
  ];
  return <>
    <Heading title={label(id)} description={modelLayer(model.layer)+' · '+model.scope} back={['models',t('Data Models','数据模型')]}/>
    <dl className="properties">{definitions.map(([key,value])=><div key={key}><dt>{key}</dt><dd><Value value={value}/></dd></div>)}</dl>
    <h2>{t('Contract fields','合约字段')}</h2>
    <DataTable headers={[t('Field','字段'),t('Type','类型')]} rows={Object.entries(model.contract.fields).map(([field,type])=>[<code>{field}</code>,<code>{type}</code>])}/>
    <h2>{t('SQL','SQL')}</h2>
    <div className="tabs" role="group" aria-label={t('SQL engine','SQL 引擎')}>
      {['bigquery','duckdb'].map(key=><button aria-pressed={engine===key} key={key} onClick={()=>setEngine(key)}>{key==='bigquery'?'BigQuery':'DuckDB'}</button>)}
    </div>
    {code ? <Sql code={code.code} file={code.file}/> : <p>{t('The public release does not include standalone SQL for this model on this engine.','该公开版本未提供此模型在该引擎上的独立 SQL。')} <Link to="research/model-guide">{t('Reproduction guide','复现指南')}</Link></p>}
    <h2>{t('Validation evidence','验证证据')}</h2>
    <p><strong>BigQuery</strong> · {model.bigquery_engine} &nbsp; <strong>DuckDB</strong> · {model.duckdb_engine}</p>
    <ul>{model.statuses.map(status=><li key={status}><code>{status}</code></li>)}</ul>
    {model.parity.length>0 && <DataTable headers={[t('Input scope','输入范围'),'BigQuery', 'DuckDB',t('Differences','差异')]}
      rows={model.parity.map(row=>[row.input==='synthetic'?t('Synthetic','合成'):t('Historical sample (aggregate)','历史样本（汇总）'),row.bigquery_rows,row.duckdb_rows,row.differences])}/>}
    <h2>{t('Synthetic example','合成示例')}</h2>
    {columns.length ? <>
      {chains.length>0 && <Select title={t('Blockchain','公链')} value={chain} options={chains.map(name=>[name,name.toUpperCase()])} onChange={setChain}/>}
      <DataTable headers={columns} rows={rows.map(row=>columns.map(column=><Value value={row[column]}/>))}/>
    </> : <p><Link to="research/model-guide">{t('See shared reproduction fixtures','查看共用复现样本')}</Link></p>}
    <p><Link to="research/v0.3.0">{t('Independent modeling report','独立数据建模报告')}</Link> · <Link to="research/model-guide">{t('Reproduction guide','复现指南')}</Link></p>
  </>;
}

const providers = [
  {id:'bigquery',title:'Google BigQuery',
    intro:t('Public data warehouse metadata, chain models and recurring schema design patterns.','公开数仓元数据、公链模型与常见结构设计模式。'),
    items:[['explorer',t('Explore public metadata','浏览公开元数据')],['blockchains',t('Browse covered chains','浏览覆盖公链')],['research/v0.1.0',t('Read the BigQuery schema study','阅读 BigQuery Schema 研究')],['research/partition-cluster',t('Partition and cluster design pattern','分区与聚簇设计模式')],['research/platforms',t('Access methods','访问方式')]]},
  {id:'dune',title:'Dune',
    intro:t('The architecture study covers raw, decoded and curated layers, Spellbook, cross-chain abstractions, incremental computation and static lineage. Public coverage is aggregate.','研究涵盖 Raw、Decoded 和 Curated 层、Spellbook、跨链业务抽象、增量计算和静态血缘。公开覆盖采用汇总口径。'),
    items:[['research/v0.2.0',t('Read the Dune architecture study','阅读 Dune 架构研究')],['research/dune_publication_review',t('Attribution and license boundaries','归属与许可边界')],['research/dune_accessibility_2026-12-01',t('Historical access review · 2026-12-01','历史访问核验 · 2026-12-01')]]},
  {id:'duckdb',title:'DuckDB',
    intro:t('Local compute engine for offline reproduction, SQL portability and checking synthetic fixtures against archived BigQuery outputs.','本地计算引擎，用于离线复现、SQL 移植，并将合成样本与归档 BigQuery 输出对账。'),
    items:[['research/model-guide',t('Reproduce the results offline','离线复现结果')],['models',t('Inspect public SQL and synthetic rows','检查公开 SQL 与合成数据行')],['research/v0.3.0',t('Read the dual-engine evidence','阅读双引擎证据')]]},
];
export function Providers({id}: {id?:string}) {
  const provider=providers.find(row=>row.id===id);
  if (provider) return <>
    <Heading title={provider.title} description={provider.intro} back={['providers',t('Providers & engines','平台与引擎')]}/>
    <ul className="directory">{provider.items.map(([path,label])=><li key={path}><Link to={path}>{label} →</Link></li>)}</ul>
  </>;
  return <><Heading title={t('Providers & engines','平台与引擎')}/>
    {providers.map(row=><section key={row.id} className="provider"><h2><Link to={'providers/'+row.id}>{row.title} →</Link></h2><p>{row.intro}</p></section>)}
  </>;
}

export function Research({site,history}: {site:Site;history?:boolean}) {
  return <>
    <Heading title={history?t('Research versions','研究版本历史'):t('Research','研究')}
      description={t('Open reports, source methods, and reproducible evidence from the public releases.','公开发行的研究报告、数据来源方法和可复现证据。')}/>
    {site.releases.slice().reverse().map(release=><section className="provider" key={release.version}>
      <p className="timestamp">v{release.version} · {release.date}</p>
      <h2><Link to={'research/v'+release.version}>{zh?release.zh:release.title} →</Link></h2>
    </section>)}
    <ul className="directory">
      {[[history?'research/changelog':'research/versions',history?t('Release changelog','发行变更日志'):t('Research version history','研究版本历史')],
        ['research/blockchain_data_modeling_v0.2',t('Blockchain warehouse modeling','公链数仓建模')],
        ['research/data_sources',t('Data sources','数据来源')],['research/methodology',t('Methodology','研究方法')],
      ].map(([path,label])=><li key={path}><Link to={path}>{label}</Link></li>)}
    </ul>
  </>;
}

interface Document {title:string; file:string; html:string; localized:string|null; originLanguage:string; toc:{label:string;anchor:string;level:number}[]}
export function Report({id,site}: {id:string;site:Site}) {
  const result=useAsset<Document>('documents/'+(zh?'zh-CN':'en')+'/'+id);
  const doc=result?.data;
  const version=id.startsWith('dex-') ? '0.4.0' : site.releases.find(row=>'v'+row.version===id)?.version;
  if (!doc) return <Status failed={result?.failed}/>;
  return <>
    <div className="article-links"><Link to="research">← {t('Research','研究')}</Link><a href={source(doc.file,version)}>{t('Original on GitHub','GitHub 原文')} ↗</a></div>
    <div className="article-layout">
      {doc.toc.length>0 && <nav className="toc" aria-label={t('On this page','本文目录')}>
        <strong>{t('On this page','本文目录')}</strong>
        <ul>{doc.toc.map(row=><li key={row.anchor} className={'level-'+row.level}><a href={'#'+row.anchor}>{row.label}</a></li>)}</ul>
      </nav>}
      <div className="markdown">
        {doc.localized && <><article dangerouslySetInnerHTML={{__html:doc.localized}}/><h2>{t('Archived original','归档原文')}</h2></>}
        <article lang={doc.originLanguage} dangerouslySetInnerHTML={{__html:doc.html}}/>
      </div>
    </div>
    <section><h2>{t('Related research','相关研究')}</h2><ul>{site.releases.filter(row=>'v'+row.version!==id).map(release=><li key={release.version}><Link to={'research/v'+release.version}>{zh?release.zh:release.title}</Link></li>)}</ul></section>
  </>;
}

interface History {
  before:string; after:string; checkedAt:string; changes:{kind:string;id:string;field?:string;status:string}[];
}
export function HistoryPage({site}: {site:Site}) {
  const watch=useAsset<{comparison:History|null;pilot:{observed:string;datasets:number;tables:number;fields:number;changes:number;queryJobs:number}}>('history')?.data;
  const report=watch?.comparison;
  const [query,setQuery]=useState('');
  const history=site.history;
  return <>
    <Heading title={t('Schema History','Schema 历史')} description={t('Public metadata snapshots and offline schema comparisons.','公开元数据快照与离线结构对比。')}/>
    <h2>{t('Current baseline','当前基准')}</h2>
    <p><a href={source(history.source)}>{history.baseline}</a> · <time>{history.collected}</time></p>
    <p>{t('Collection status','采集状态')} · {t('Archived public snapshot','已归档的公开快照')}</p>
    {watch?.pilot && <section><h2>{t('BigQuery metadata pilot','BigQuery 元数据试点')}</h2>
      <p><time>{watch.pilot.observed}</time> · {watch.pilot.datasets} {t('dataset','个数据集')} · {watch.pilot.tables} {t('tables and views','张表和视图')} · {watch.pilot.fields} {t('field paths','条字段路径')} · {watch.pilot.changes} {t('observed changes','项观测变更')} · {watch.pilot.queryJobs} {t('query jobs','个查询作业')}</p></section>}
    {!report && <p>{t('History begins with this baseline. No reviewed change records are available yet.','历史追踪从此基准开始，目前尚无已审查的变更记录。')}</p>}
    {report && <>
      <h2>{t('Offline comparison','离线对比')}</h2>
      <p>{report.before} → {report.after} · {t('Checked','检查时间')} {report.checkedAt}</p>
      <label>{t('Filter dataset or table','筛选数据集或表')}<input type="search" value={query} onChange={e=>setQuery(e.target.value)}/></label>
      <DataTable headers={[t('Change','变更'),t('Object','对象'),t('Field','字段'),t('Evidence status','证据状态')]}
        rows={report.changes.filter(row=>row.id.toLowerCase().includes(query.toLowerCase())).map(row=>[row.kind,row.id,row.field ?? '—',row.status])}/>
    </>}
    <h2>{t('Update history','更新历史')}</h2><Updates/>
    <p><a href={asset('downloads/tables.csv')} download>{t('Download baseline table dictionary','下载基准表目录')}</a></p>
  </>;
}
