import { useEffect, useMemo, useState } from 'react';
import { asset, href, load, t, useAsset, zh } from '../lib/site';
import type { ChainDetail, Column, Dataset, Site, Table, TableDetail } from '../lib/types';
import { Copy, DataTable, Empty, Heading, Input, Link, Select, Sql, Status, Value } from '../components/ui';

const options = (values: string[]) => [...new Set(values)].sort().map(value=>[value,value] as [string,string]);
const match = (value:string, query:string) => value.toLowerCase().includes(query.toLowerCase().trim());
const bq = (id:string) => {
  const [project,dataset,table] = id.split('.');
  return 'https://console.cloud.google.com/bigquery?ws=' + encodeURIComponent('!1m5!1m4!4m3!1s'+project+'!2s'+dataset+'!3s'+table);
};

export function Chains({site}: {site:Site}) {
  const [name,setName]=useState('');
  const [provider,setProvider]=useState('');
  const [family,setFamily]=useState('');
  const [network,setNetwork]=useState('');
  const [field,setField]=useState(false);
  const [native,setNative]=useState(false);
  const [independent,setIndependent]=useState(false);
  const rows = site.chains.filter(row=>match([row.name,row.id,row.ticker].join(' '),name)
    && (!provider || row.providers.includes(provider)) && (!family || row.family.includes(family))
    && (!network || row.networks.includes(network)) && (!field || row.fields)
    && (!native || row.native) && (!independent || row.independent));
  return <>
    <Heading title={t('Blockchains','公链目录')} description={t('Chain identities, datasets, and architecture documented in the public research assets. Dune coverage is reported separately as an aggregate.','公开研究资产中的公链、数据集和数据架构。Dune 覆盖范围另以汇总方式披露。')} />
    <div className="filters">
      <Input title={t('Chain name','公链名称')} value={name} onChange={setName}/>
      <Select title={t('Platform','数据平台')} value={provider} onChange={setProvider} options={options(site.chains.flatMap(row=>row.providers))}/>
      <Select title={t('Network type','网络类型')} value={network} onChange={setNetwork} options={options(site.chains.flatMap(row=>row.networks))}/>
      <Select title={t('Data model','数据模型')} value={family} onChange={setFamily} options={options(site.chains.flatMap(row=>row.family))}/>
      <label className="check"><input type="checkbox" checked={field} onChange={e=>setField(e.target.checked)}/>{t('Has fields','有字段')}</label>
      <label className="check"><input type="checkbox" checked={native} onChange={e=>setNative(e.target.checked)}/>{t('Has native model','有原生模型')}</label>
      <label className="check"><input type="checkbox" checked={independent} onChange={e=>setIndependent(e.target.checked)}/>{t('Has independent model','有独立模型')}</label>
    </div>
    <p role="status" className="muted">{rows.length} {t('chains','条公链')}</p>
    <DataTable headers={[t('Chain','公链'),t('Architecture','架构'),t('Networks','网络'),t('Datasets','数据集'),t('Field paths','字段路径')]}
      rows={rows.map(row=>[<Link to={'blockchains/'+row.id}>{row.name}</Link>,row.family.join(' / '),row.networks.join(', ') || '—',row.datasets,row.fields.toLocaleString()])}/>
  </>;
}

export function ChainPage({id,site}: {id:string;site:Site}) {
  const result = useAsset<ChainDetail>('chains/'+id);
  const chain=result?.data;
  if (!chain) return <Status failed={result?.failed}/>;
  return <>
    <Heading title={chain.name} description={chain.family.join(' · ')} back={['blockchains',t('Blockchains','公链目录')]}/>
    <p><Link to={'compare?'+new URLSearchParams({mode:'chains',left:chain.id})}>{t('Compare blockchain','比较公链')} →</Link></p>
    <h2>{t('BigQuery datasets','BigQuery 数据集')}</h2>
    <p className="muted">{t('The snapshot includes discovery and access gaps. Field counts reflect the structures the collector could read.','快照包含发现和访问缺口。字段数对应采集器实际可读的结构。')}</p>
    {chain.data.length ? <DataTable headers={[t('Dataset','数据集'),t('Network','网络'),t('Access','访问'),t('Tables','表'),t('Source','来源')]}
      rows={chain.data.map(row=>[<Link to={'explorer?chain='+id+'&dataset='+row.id}>{row.id}</Link>,row.network,row.accessibility,row.tables,
        row.source_url ? <a href={row.source_url}>{t('Evidence','证据')} ↗</a>:'—'])}/> : <Empty/>}
    <h2>{t('Native entities and architecture','原生实体与架构')}</h2>
    {chain.diagram && <a className="diagram" href={chain.diagram}><img loading="lazy" src={chain.diagram} alt={chain.name+' '+t('entity relationship diagram','实体关系图')}/></a>}
    {chain.model && <p><Value value={chain.model.source_scope}/></p>}
    <ul>
      {['chains','models'].filter(group=>site.documents['catalog/'+group+'/'+id+'.md']).map(group=><li key={group}><Link to={'research/'+group+'-'+id}>{group==='chains'?t('Chain evidence and table inventory','公链证据与表目录'):t('Native entities and relationship notes','原生实体和关系说明')}</Link></li>)}
      {chain.independentModels.map(model=><li key={model}><Link to={'models/'+model}>{model}</Link></li>)}
    </ul>
    <h2>Dune</h2><p>{t('The public release exposes aggregate Dune evidence. Per-chain Dune coverage is not established here.','公开发行提供 Dune 汇总证据。本站未核定逐链 Dune 覆盖。')} <Link to="providers/dune">{t('Coverage and license','覆盖与许可')}</Link></p>
  </>;
}

export function Explorer({site}: {site:Site}) {
  const params = new URLSearchParams(location.search);
  const [chain,setChain]=useState(params.get('chain') ?? '');
  const [dataset,setDataset]=useState(params.get('dataset') ?? '');
  const [type,setType]=useState('');
  const [dataType,setDataType]=useState('');
  const [name,setName]=useState('');
  const [field,setField]=useState('');
  const [limit,setLimit]=useState(75);
  const [datasets,setDatasets]=useState<Dataset[]>([]);
  const [tables,setTables]=useState<Table[]>([]);
  const [paths,setPaths]=useState<Map<string,[string,string][]>>(new Map());
  const [status,setStatus]=useState<'loading'|'ready'|'failed'>('loading');

  useEffect(()=>{
    let active=true;
    const ids=site.chains.filter(row=>row.datasets && (!chain || row.id===chain)).map(row=>row.id);
    Promise.all(ids.map(id=>load<ChainDetail>('chains/'+id))).then(async resources=>{
      const known = resources.flatMap(row=>row.data);
      const selected=known.filter(row=>row.tables && (!dataset || dataset===row.id));
      const rows=(await Promise.all(selected.map(row=>load<Table[]>('datasets/'+row.id)))).flat();
      if (active) { setDatasets(known); setTables(rows); setStatus('ready'); }
    }).catch(()=>{ if (active) setStatus('failed'); });
    return ()=>{ active=false; };
  },[site,chain,dataset]);

  useEffect(()=>{
    if (!field.trim()) return;
    let active=true;
    load<Record<string,[string,string][]>>('field-search').then(rows=>{ if (active) setPaths(new Map(Object.entries(rows))); })
      .catch(()=>{ if (active) setStatus('failed'); });
    return ()=>{ active=false; };
  },[field]);

  const rows=tables.filter(row=>match(row.id,name) && (!type || row.table_type===type) && (!dataType || row.types.includes(dataType))
    && (!field.trim() || paths.get(row.id)?.some(([path,fieldType])=>match(path,field) && (!dataType || fieldType===dataType))));
  function resetFilters() {
    setType(''); setDataType(''); setLimit(75); setStatus('loading');
  }
  return <>
    <Heading title={t('Schema Explorer','Schema 浏览器')} description={t('Browse public BigQuery metadata by blockchain, dataset, table, and field.','按公链、数据集、表和字段浏览 BigQuery 公开元数据。')}/>
    <div className="filters">
      <Select title={t('Blockchain','公链')} value={chain} options={site.chains.filter(row=>row.datasets).map(row=>[row.id,row.name])}
        onChange={value=>{setChain(value);setDataset('');resetFilters();}}/>
      <Select title={t('Dataset','数据集')} value={dataset} options={options(datasets.map(row=>row.id))}
        onChange={value=>{setDataset(value);resetFilters();}}/>
      <Select title={t('Table type','表类型')} value={type} options={options(tables.map(row=>row.table_type))} onChange={value=>{setType(value);setLimit(75);}}/>
      <Select title={t('Field data type','字段数据类型')} value={dataType} options={options(tables.flatMap(row=>row.types))} onChange={value=>{setDataType(value);setLimit(75);}}/>
      <Input title={t('Table name','表名')} value={name} onChange={value=>{setName(value);setLimit(75);}}/>
      <Input title={t('Field path','字段路径')} value={field} onChange={value=>{setField(value);setLimit(75);}}/>
    </div>
    <p className="download-links"><a href={asset('downloads/columns.csv')} download>{t('Download field dictionary (CSV)','下载字段字典（CSV）')} ↓</a>
      <a href={asset('downloads/tables.csv')} download>{t('Download table dictionary (CSV)','下载表目录（CSV）')} ↓</a>
      <Link to="research/data-dictionary">{t('Dictionary guide','数据字典说明')}</Link></p>
    {status !== 'ready' || (field.trim() && !paths.size) ? <Status failed={status==='failed'}/> : <>
      <p role="status" className="muted">{rows.length} {t('matching tables and views','张匹配的表和视图')}</p>
      <DataTable headers={[t('Table','表'),t('Dataset','数据集'),t('Type','类型'),t('Field paths','字段路径')]}
        rows={rows.slice(0,limit).map(row=>[<Link to={'explorer/table/'+row.id}>{row.table_id}</Link>,row.id.split('.').slice(0,2).join('.'),row.table_type,row.fields])}/>
      {limit<rows.length && <button className="more" onClick={()=>setLimit(limit+75)}>{t('Show more','显示更多')}</button>}
    </>}
  </>;
}

function Columns({table}: {table:TableDetail}) {
  const [query,setQuery]=useState(new URLSearchParams(location.search).get('field') ?? '');
  const [dataType,setDataType]=useState('');
  const [expanded,setExpanded]=useState<Set<string>>(new Set());
  const parents = useMemo(()=>{
    const groups = new Map<string|null,Column[]>();
    for (const column of table.columns) {
      const list = groups.get(column.parent_field_path) ?? [];
      list.push(column);
      groups.set(column.parent_field_path,list);
    }
    return groups;
  },[table]);
  const filtered=query.trim() || dataType;
  const matching = table.columns.filter(column=>match(column.field_path,query) && (!dataType || column.data_type===dataType));
  function toggle(path:string) {
    setExpanded(previous=>{
      const next=new Set(previous);
      if (next.has(path)) next.delete(path); else next.add(path);
      return next;
    });
  }
  function branch(children:Column[],depth=0): [Column,number][] {
    return children.flatMap(column=>[[column,depth] as [Column,number],
      ...(expanded.has(column.field_path)?branch(parents.get(column.field_path) ?? [],depth+1):[])]);
  }
  const visible=filtered?matching.map(column=>[column,0] as [Column,number]):branch(parents.get(null) ?? []);
  return <>
    <div className="filters">
      <Input title={t('Find field','查找字段')} value={query} onChange={setQuery}/>
      <Select title={t('Field data type','字段数据类型')} value={dataType} options={options(table.types)} onChange={setDataType}/>
      <button onClick={()=>setExpanded(new Set([...parents.keys()].filter(p=>p!==null)))}>{t('Expand all','展开全部')}</button>
      <button onClick={()=>setExpanded(new Set())}>{t('Collapse all','折叠全部')}</button>
    </div>
    <DataTable headers={[t('Field path','字段路径'),t('Type','类型'),t('Mode','模式'),t('Description','说明'),t('Copy','复制')]}
      rows={visible.map(([column,depth])=>[<span className="field-name" style={{paddingInlineStart:depth*14}}>
        {!filtered && parents.has(column.field_path) && <button type="button" aria-label={t('Toggle ','展开或折叠 ')+column.field_path}
          aria-expanded={expanded.has(column.field_path)} onClick={()=>toggle(column.field_path)}>
          {expanded.has(column.field_path)?'−':'+'}</button>}<code>{column.field_path}</code></span>,
        <code>{column.data_type}</code>,<code>{column.mode}</code>,
        (zh?column.explanation_zh:column.description) || column.description || '—',<Copy text={column.field_path}/>])}/>
    {!visible.length && <Empty/>}
  </>;
}

export function TablePage({id}: {id:string}) {
  const result=useAsset<TableDetail>('tables/'+id);
  const table=result?.data;
  if (!table) return <Status failed={result?.failed}/>;
  const {details}=table;
  const propertyPairs = [
    ['partition_type',t('Partition type','分区类型')],['partition_field',t('Partition field','分区字段')],
    ['partition_granularity',t('Partition granularity','分区粒度')],['partition_range',t('Range','范围')],
    ['require_partition_filter',t('Partition filter required','需分区筛选')],
    ['clustering_fields',t('Clustering fields','聚簇字段')],['collected_at',t('Collected at','采集时间')],
  ];
  return <>
    <Heading title={table.table_id} description={table.id} back={['explorer?dataset='+id.split('.').slice(0,2).join('.'),t('Schema Explorer','Schema 浏览器')]}/>
    <p><Link to={'compare?'+new URLSearchParams({mode:'tables',left:id})}>{t('Compare table','比较数据表')} →</Link></p>
    <div className="actions"><Copy text={table.id} title={t('Copy full table name','复制完整表名')}/><a href={bq(table.id)}>BigQuery ↗</a>
      {table.source && <a href={table.source}>{t('Dataset source','数据集来源')} ↗</a>}</div>
    <p className="muted">{table.table_type} · {table.fields} {t('field paths','条字段路径')}</p>
    {typeof details.description==='string' && <p>{details.description}</p>}
    <h2>{t('Partitioning and clustering','分区与聚簇')}</h2>
    <dl className="properties">{propertyPairs.map(([key,title])=><div key={key}><dt>{title}</dt><dd><Value value={details[key]}/></dd></div>)}</dl>
    <h2>{t('Fields','字段')}</h2>
    {table.schema_available ? <Columns table={table}/> : <p>{t('Field metadata was unavailable in this snapshot.','该快照未能取得字段元数据。')}</p>}
    <details className="fold"><summary>{t('Metadata SQL template','元数据 SQL 模板')}</summary>
      <p>{t('This template reads INFORMATION_SCHEMA. Check Dry Run, partition predicates for table reads, and maximum bytes billed before running paid queries.','此模板读取 INFORMATION_SCHEMA。执行可能计费的查询前，请检查 Dry Run、表查询的分区条件和最大计费字节。')}</p>
      <Sql code={'SELECT column_name, data_type, is_nullable\nFROM `'+id.split('.').slice(0,2).join('.')+'.INFORMATION_SCHEMA.COLUMNS`\nWHERE table_name = '+JSON.stringify(table.table_id)+'\nORDER BY ordinal_position;'}/>
    </details>
    <p><a href={href('research/data-dictionary')}>{t('About the field dictionary','字段字典说明')}</a></p>
  </>;
}
