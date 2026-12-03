import { useEffect, useState } from 'react';
import { Copy, DataTable, Empty, Heading, Input, Link, Status, Value } from '../components/ui';
import { compareColumns, compareState, nesting, type Difference } from '../lib/compare';
import { href, source, t, useAsset, zh } from '../lib/site';
import type { ChainDetail, Column, Site, TableDetail } from '../lib/types';

type Inventory = {
  tables: { id:string; chain:string; name:string; type:string; schema:boolean; types:string[]; partition:string|null; cluster:string[]|null }[];
  mappings: { tables:number; fields:number; classes:Record<string,number> };
  patterns: { id:string; name:string; nameEn:string; tables:string[] }[];
};
type Similarity = {
  left_blockchain:string; right_blockchain:string; left_dataset:string; right_dataset:string;
  table_names:number|null; field_names:number|null; field_types:number|null;
  nesting:number|null; physical_design:number|null; shared_tables:number;
};
const modes = [['chains',t('Blockchains','公链')],['tables',t('BigQuery tables','BigQuery 表')],['platforms',t('BigQuery and Dune','BigQuery 与 Dune')]];
const unknown = t('Not Available','不可用');
const leftLabel = t('Left','左侧'), rightLabel = t('Right','右侧');

function Pick({label,value,options,onChange}: {label:string;value:string;options:[string,string][];onChange:(value:string)=>void}) {
  return <label>{label}<select value={value} onChange={event=>onChange(event.target.value)}>
    <option value="">{t('Select…','请选择…')}</option>
    {options.map(([id,name])=><option key={id} value={id}>{name}</option>)}
  </select></label>;
}

function save(data: unknown) {
  const url = URL.createObjectURL(new Blob([JSON.stringify(data,null,2)+'\n'],{type:'application/json'}));
  const link = document.createElement('a');
  link.href=url;
  link.download='schema-compare.json';
  link.click();
  setTimeout(()=>URL.revokeObjectURL(url),1000);
}

const differences: Record<Difference,string> = {
  same:t('Shared path','共同字段'), type:t('Type changed','类型不同'), shape:t('Mode or nesting differs','模式或嵌套不同'),
  left:t('Left only','仅左侧'), right:t('Right only','仅右侧'), unknown,
};

function Parts({column,available}: {column:Column|null;available:boolean}) {
  if (!available && !column) return <>{unknown}</>;
  if (!column) return <>—</>;
  return <><code>{column.data_type}</code> · {column.mode || unknown}
    <br/><span className="muted">{t('Depth','层级')} {nesting(column)}</span></>;
}

function TableCompare({left,right,field,diff,change}: {left:string;right:string;field:string;diff:boolean;change:(value:Record<string,string>)=>void}) {
  const first=useAsset<TableDetail>(left && 'tables/'+left);
  const second=useAsset<TableDetail>(right && 'tables/'+right);
  const a=first?.data, b=second?.data;
  if (!left || !right) return <p>{t('Choose two public tables.','请选择两张公开表。')}</p>;
  if (!a || !b) return <Status failed={first?.failed || second?.failed}/>;
  const all=compareColumns(a,b);
  const rows=all.filter(row=>row.path.toLowerCase().includes(field.trim().toLowerCase()) && (!diff || row.change!=='same'));
  const counts=Object.fromEntries(Object.keys(differences).map(key=>[key,all.filter(row=>row.change===key).length]));
  const properties = [
    ['partition_type',t('Partition type','分区类型')],['partition_field',t('Partition field','分区字段')],
    ['partition_granularity',t('Partition granularity','分区粒度')],['partition_range',t('Partition range','分区范围')],
    ['require_partition_filter',t('Partition filter required','是否要求分区筛选')],['clustering_fields',t('Clustering fields','聚簇字段')],
  ];
  return <>
    <div className="compare-pair">{[a,b].map((table,i)=><article key={i}>
      <p className="muted">{i===0 ? leftLabel : rightLabel} · {table.table_type}</p>
      <h2><Link to={'explorer/table/'+table.id}>{table.id}</Link></h2>
      <Copy text={table.id} title={t('Copy table name','复制表名')}/>
    </article>)}</div>
    <details><summary>{t('Partitioning and clustering','分区和聚簇')}</summary>
      <DataTable headers={[t('Property','属性'),leftLabel,rightLabel]}
        rows={properties.map(([key,label])=>[label,a.details[key]==null ? unknown : <Value value={a.details[key]}/>,b.details[key]==null ? unknown : <Value value={b.details[key]}/>])}/>
    </details>
    <h2>{t('Field comparison','字段比较')}</h2>
    <p>{t('Matching names establish a shared field path. Semantic equivalence requires independent evidence.','名称匹配只说明字段路径相同。语义等价需要独立证据。')}</p>
    {(!a.schema_available || !b.schema_available) && <p>{t('At least one schema is unavailable. Its missing fields cannot be classified.','至少一侧 Schema 不可用，无法判定其缺失字段。')}</p>}
    <ul className="compare-counts">{Object.entries(differences).map(([key,label])=><li key={key}>{label} <strong>{counts[key]}</strong></li>)}</ul>
    <div className="filters">
      <Input title={t('Field path filter','筛选字段路径')} value={field} onChange={value=>change({field:value})}/>
      <label className="check"><input type="checkbox" checked={diff} onChange={event=>change({diff:event.target.checked?'1':''})}/>{t('Differences only','仅显示差异')}</label>
      <button type="button" onClick={()=>save({left:a.id,right:b.id,leftSchema:a.schema_available,rightSchema:b.schema_available,field,differencesOnly:diff,counts,rows})}>{t('Export JSON','导出 JSON')}</button>
    </div>
    <p role="status">{rows.length} {t('matching field paths','条匹配字段路径')}</p>
    {rows.length ? <DataTable headers={[t('Field path','字段路径'),leftLabel,rightLabel,t('Comparison','比较结果')]}
      rows={rows.map(row=>[<><Link to={'compare?'+new URLSearchParams({mode:'tables',left:a.id,right:b.id,field:row.path,...diff?{diff:'1'}:{}})}><code>{row.path}</code></Link><Copy text={row.path} title={t('Copy field','复制字段')}/></>,
        <Parts column={row.left} available={a.schema_available}/>,<Parts column={row.right} available={b.schema_available}/>,differences[row.change]])}/> : <Empty/>}
  </>;
}

function ChainCompare({left,right,inventory,site}: {left:string;right:string;inventory:Inventory;site:Site}) {
  const first=useAsset<ChainDetail>(left && 'chains/'+left);
  const second=useAsset<ChainDetail>(right && 'chains/'+right);
  const similarity=useAsset<Similarity[]>(left && right && 'compare-similarity');
  const a=first?.data, b=second?.data;
  if (!left || !right) return <p>{t('Choose two chains from the directory.','请选择目录中的两条公链。')}</p>;
  if (!a || !b) return <Status failed={first?.failed || second?.failed}/>;
  const side=(chain:ChainDetail)=>inventory.tables.filter(row=>row.chain===chain.id);
  const sides=[side(a),side(b)];
  const names=[...new Set(sides.flatMap(rows=>rows.map(row=>row.name)))].sort();
  const scores=(similarity?.data ?? []).flatMap(row=>{
    if (row.left_blockchain===left && row.right_blockchain===right) return [row];
    if (row.left_blockchain===right && row.right_blockchain===left) {
      return [{...row,left_dataset:row.right_dataset,right_dataset:row.left_dataset}];
    }
    return [];
  });
  const score=(value:number|null)=>value===null?unknown:new Intl.NumberFormat(zh?'zh-CN':'en',{style:'percent',maximumFractionDigits:1}).format(value);
  const cells = (chain: ChainDetail, tables: Inventory['tables']) => [
    chain.family.join(' · ') || unknown, chain.networks.join(' · ') || unknown,
    chain.data.length || unknown, tables.length || unknown,
    <Value value={chain.model?.nodes.map(node=>node.id).join(', ') || unknown}/>,
    [...new Set(tables.flatMap(row=>row.types))].sort().join(', ') || unknown,
    tables.some(row=>row.types.includes('RECORD')) ? t('RECORD present','含 RECORD') : tables.some(row=>row.schema) ? t('No RECORD observed','未观察到 RECORD') : unknown,
    tables.filter(row=>row.partition).length+'/'+(tables.filter(row=>row.schema).length || '—'),
    tables.filter(row=>row.cluster?.length).length+'/'+(tables.filter(row=>row.schema).length || '—'),
  ];
  const [valuesA,valuesB]=[cells(a,sides[0]),cells(b,sides[1])];
  return <>
    <h2>{t('Architecture and native entities','架构与原生实体')}</h2>
    <DataTable headers={[t('Attribute','属性'),a.name,b.name]} rows={[
      t('Architecture','架构'),t('Networks','网络'),t('Datasets','数据集'),t('Tables and views','表与视图'),
      t('Native entities','原生实体'),t('Field types','字段类型'),t('Nested structures','嵌套结构'),
      t('Partitioned / available schemas','分区表 / 可用 Schema'),t('Clustered / available schemas','聚簇表 / 可用 Schema'),
    ].map((name,index)=>[name,valuesA[index],valuesB[index]])}/>
    <div className="compare-pair">{[a,b].map((chain,i)=><article key={i}>
      <h3><Link to={'blockchains/'+chain.id}>{chain.name}</Link></h3>
      {chain.data.length ? <ul>{chain.data.map(dataset=><li key={dataset.id}>
        <Link to={'explorer?'+new URLSearchParams({chain:chain.id,dataset:dataset.id})}>{dataset.id}</Link>
        <br/><span className="muted">{dataset.accessibility} · {dataset.tables} {t('objects','个对象')}</span>
      </li>)}</ul>:<p>{unknown}</p>}
    </article>)}</div>
    <h2>{t('Table coverage matrix','数据表覆盖矩阵')}</h2>
    <p className="muted">{t('Rows group observed objects by short table name. Coverage is limited to the archived catalog.','按观测对象的表短名分组。覆盖范围以归档目录为准。')}</p>
    {names.length ? <DataTable headers={[t('Short name','表短名'),a.name,b.name]} rows={names.map(name=>[name,...sides.map(rows=>{
      const tables=rows.filter(row=>row.name===name);
      return tables.length ? <ul>{tables.map(row=><li key={row.id}>
        <Link to={'explorer/table/'+row.id}>{row.id}</Link> <span className="muted">{row.type}</span>
      </li>)}</ul> : unknown;
    })])}/> : <Empty/>}
    <h2>{t('Archived dataset similarity','归档数据集相似度')}</h2>
    <p>{t('The scores compare warehouse schemas. They describe matching names, types, nesting and physical design in the archived research.','分数比较的是数仓 Schema，反映归档研究中的名称、类型、嵌套及物理设计匹配度。')} <Link to="research/methodology">{t('Methodology','研究方法')}</Link></p>
    {!similarity?.data ? <Status failed={similarity?.failed}/> : scores.length ?
      <DataTable headers={[leftLabel,rightLabel,t('Shared tables','同名表'),t('Table names','表名'),t('Field names','字段名'),t('Types','类型'),t('Nesting','嵌套'),t('Physical design','物理设计')]}
        rows={scores.map(row=>[row.left_dataset,row.right_dataset,row.shared_tables,score(row.table_names),score(row.field_names),score(row.field_types),score(row.nesting),score(row.physical_design)])}/> : <p>{unknown}</p>}
    <h2>{t('Warehouse design patterns','数仓设计模式')}</h2>
    <DataTable headers={[t('Pattern','模式'),a.name,b.name]} rows={inventory.patterns.filter(pattern=>site.documents['catalog/patterns/'+pattern.id+'.md']).map(pattern=>[
      <Link to={'research/'+pattern.id}>{zh?pattern.name:pattern.nameEn}</Link>,
      ...sides.map(tables=>{
        const related=tables.filter(row=>pattern.tables.includes(row.id));
        return related.length ? <ul>{related.map(row=><li key={row.id}><Link to={'explorer/table/'+row.id}>{row.id}</Link></li>)}</ul> : unknown;
      }),
    ])}/>
  </>;
}

function PlatformCompare({inventory}: {inventory:Inventory}) {
  return <>
    <h2>{t('Platform concepts','平台概念')}</h2>
    <DataTable headers={[t('Dimension','维度'),'BigQuery','Dune']} rows={[
      [t('Catalog structure','目录结构'),t('Project → dataset → table or view','项目 → 数据集 → 表或视图'),t('Chain namespaces and curated cross-chain models','公链命名空间与跨链精选模型')],
      [t('Observed research evidence','观测证据'),t('Public warehouse metadata and bounded validation','公开数仓元数据与有界样本验证'),t('Public documentation and static source analysis','公开文档与静态源码分析')],
      [t('Field-level comparison','逐字段比较'),<Link to="compare?mode=tables">{t('Available in BigQuery table mode','可在 BigQuery 表模式使用')}</Link>,unknown],
    ]}/>
    <h2>{t('Research v0.3 mapping candidates','Research v0.3 映射候选')}</h2>
    <p>{inventory.mappings.tables} {t('table-level and','个表级候选与')} {inventory.mappings.fields} {t('field-level candidates','个字段级候选')} · <a href={source('data/cross_platform/evidence/review_summary.json')}>{t('Published evidence','公开证据')}</a></p>
    <DataTable headers={[t('Table mapping class','表映射分类'),t('Count','数量')]} rows={Object.entries(inventory.mappings.classes).map(([name,count])=>[name,count])}/>
    <p><Link to="providers/dune">{t('Dune coverage and publication terms','Dune 覆盖与发行许可')}</Link></p>
  </>;
}

export function Compare({site}: {site:Site}) {
  const index=useAsset<Inventory>('compare');
  const [params,setParams]=useState(()=>new URLSearchParams(location.search));
  useEffect(()=>{
    const read=()=>setParams(new URLSearchParams(location.search));
    addEventListener('popstate',read);
    return ()=>removeEventListener('popstate',read);
  },[]);
  const {mode,left,right,field,diff}=compareState(params);
  function change(values: Record<string,string>) {
    const next=new URLSearchParams(params);
    for (const [key,value] of Object.entries(values)) {
      if (value || key==="left" || key==="right") next.set(key,value);
      else next.delete(key);
    }
    next.set('mode',mode);
    history.replaceState(null,'',href('compare?'+next));
    setParams(next);
  }
  const options: [string,string][] = mode==='chains' ? site.chains.map(row=>[row.id,row.name]) : (index?.data?.tables ?? []).map(row=>[row.id,row.id]);
  const selected=(value:string|null,fallback:string)=>value===null?fallback:options.some(([id])=>id===value)?value:'';
  const a=selected(left,mode==='chains'?'bitcoin':''), b=selected(right,mode==='chains'?'ethereum':'');
  const share=new URLSearchParams({mode});
  if (mode!=='platforms') { share.set('left',a); share.set('right',b); }
  if (mode==='tables' && field) share.set('field',field);
  if (mode==='tables' && diff) share.set('diff','1');
  return <>
    <Heading title={t('Schema Compare','Schema 比较')} description={t('Compare public warehouse structures side by side.','并排比较公开数仓结构。')}/>
    <nav className="tabs compare-tabs" aria-label={t('Comparison mode','比较模式')}>{modes.map(([key,name])=>
      <a key={key} href={href('compare?mode='+key)} aria-current={key===mode?'page':undefined}>{name}</a>)}</nav>
    {mode!=='platforms' && <div className="filters compare-filters">
      <Pick label={mode==='chains'?t('Left blockchain','左侧公链'):t('Left table','左侧数据表')} value={a} options={options} onChange={value=>change({left:value})}/>
      <Pick label={mode==='chains'?t('Right blockchain','右侧公链'):t('Right table','右侧数据表')} value={b} options={options} onChange={value=>change({right:value})}/>
    </div>}
    <Copy text={new URL(href('compare?'+share),location.origin).href} title={t('Copy share link','复制分享链接')}/>
    {!index?.data ? <Status failed={index?.failed}/> :
      mode==='tables' ? <TableCompare left={a} right={b} field={field} diff={diff} change={change}/> :
      mode==='chains' ? <ChainCompare left={a} right={b} inventory={index.data} site={site}/> :
      <PlatformCompare inventory={index.data}/>}
  </>;
}
