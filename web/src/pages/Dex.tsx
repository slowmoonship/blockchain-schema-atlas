import { useState } from 'react';
import { DataTable, Heading, Link, Select, Sql, Status, Value } from '../components/ui';
import { source, t, useAsset } from '../lib/site';

type Fact = Record<string,string|number|null>;
type Edge = { from_log_index:number; to_log_index:number; intermediate_amount_raw:string; evidence:string };
type Profile = { facts:number; fact_columns:number; by_version:Record<string,number>; route_edges:number; route_edges_by_evidence:Record<string,number> };
type DexData = {
  dictionary:{name:string; type:string; interpretation:string}[];
  synthetic:{ swap_event_fact:Fact[]; route_edges:Edge[] };
  validation:{ synthetic:Profile; live:Profile; bigquery_source_matches:number };
  sql:Record<'bigquery'|'duckdb',{ file:string; code:string }>;
  audit:{ actual_billed_bytes:number; jobs:number };
};

export function Dex() {
  const result=useAsset<DexData>('dex');
  const [version,setVersion]=useState('');
  const [engine,setEngine]=useState<'bigquery'|'duckdb'>('bigquery');
  const data=result?.data;
  if (!data) return <Status failed={result?.failed}/>;
  const {live,synthetic}=data.validation;
  const sql=data.sql[engine];
  return <>
    <Heading title={t('DEX Models','DEX 模型')}
      description={t('Independent Uniswap V2 and V3 Swap Event Fact research on Ethereum mainnet.','Ethereum 主网上的 Uniswap V2、V3 独立 Swap Event Fact 研究。')}/>
    <ul className="directory">
      <li><Link to="research/v0.4.0">{t('Research report','研究报告')}</Link></li>
      <li><Link to="research/dex-review">{t('Independent review','独立审查')}</Link></li>
      <li><Link to="research/dex-contract">{t('Model contract','模型合约')}</Link></li>
      <li><Link to="research/versions">{t('Version history','版本历史')}</Link></li>
    </ul>
    <h2>{t('ABI decoding','ABI 解码')}</h2>
    <ol className="dex-flow">
      <li><strong>{t('Verify registry','核验池注册')}</strong><span>{t('Find the emitter in the official factory registry and check that registration precedes the Swap.','在官方 Factory 注册表中确认事件发出者，并检查注册先于 Swap。')}</span></li>
      <li><strong>{t('Decode ABI words','解码 ABI 字')}</strong><span>{t('Each Swap has three topics. V2 data holds four unsigned amounts. V3 data holds two signed pool deltas and three state values.','每个 Swap 有三个 Topic。V2 数据含四个无符号数量。V3 数据含两个带符号的池子余额变化及三个状态值。')}</span></li>
      <li><strong>{t('Join historical metadata','关联历史元数据')}</strong><span>{t('Retain raw integers and apply decimals observed at the Swap block when available.','保留原始整数。仅在获取到 Swap 所在区块的 Decimals 时计算展示值。')}</span></li>
    </ol>
    <h2>{t('Validation status','验证状态')}</h2>
    <DataTable headers={[t('Input','输入'),t('Swap facts','Swap 事件事实'),'V2','V3',t('Candidate edges','候选边')]} rows={[
      [t('Selected historical sample','选定历史样本'),live.facts,live.by_version.v2,live.by_version.v3,live.route_edges],
      [t('Synthetic boundary fixture','合成边界样本'),synthetic.facts,synthetic.by_version.v2,synthetic.by_version.v3,synthetic.route_edges],
    ]}/>
    <p>{t('The engines agreed on every field for both inputs. Historical public logs and two RPC providers matched for','两个引擎对两组输入的所有字段均一致。历史公共表日志与两家 RPC 在以下数量的事件上匹配：')} {data.validation.bigquery_source_matches} {t('events.','条。')}</p>
    <p>{t('Archived BigQuery jobs','已归档 BigQuery 作业')} {data.audit.jobs} · {(data.audit.actual_billed_bytes / 1048576).toLocaleString()} MiB {t('statistical billed bytes in Sandbox','Sandbox 统计计费量')}. <a href={source('data/dex_modeling/quality_summary.json','0.4.0')}>{t('Validation evidence','验证证据')}</a></p>
    <p>{t('The historical sample covers two pools. Real multi-hop confirmation, protocol-wide coverage and USD volume remain unverified.','历史样本覆盖两个池。真实多跳、协议全量覆盖和美元交易量仍未验证。')}</p>
    <h2>{t('Synthetic Swap browser','合成 Swap 浏览器')}</h2>
    <Select title={t('Protocol version','协议版本')} value={version} options={['v2','v3'].map(v=>[v,v.toUpperCase()])} onChange={setVersion}/>
    <DataTable headers={[t('Log index','日志索引'),t('Version','协议版本'),t('Direction','方向'),t('Raw input','原始输入数量'),t('Raw output','原始输出数量')]}
      rows={data.synthetic.swap_event_fact.filter(row=>!version || row.version===version).map(row=>[
        <details><summary>{row.log_index}</summary><dl>{Object.entries(row).map(([key,value])=><div key={key}><dt>{key}</dt><dd><Value value={value}/></dd></div>)}</dl></details>,
        row.version,row.direction,<code>{row.amount_in_raw ?? '—'}</code>,<code>{row.amount_out_raw ?? '—'}</code>
      ])}/>
    <h2>{t('Synthetic candidate edges','合成候选边')}</h2>
    <p>{t('Edges show compatible events in a single transaction. Ambiguous branches retain each eligible match.','边连接同一笔交易中的兼容事件。歧义分支保留所有符合条件的匹配。')}</p>
    <ul className="dex-edges">{data.synthetic.route_edges.map(edge=><li key={edge.from_log_index+'-'+edge.to_log_index}>
      <span>{t('Log','日志')} {edge.from_log_index}</span><span aria-hidden="true">→</span>
      <span>{t('Log','日志')} {edge.to_log_index}</span>
      <strong>{edge.evidence==='direct_pool_link'?t('Direct candidate','直接候选'):t('Ambiguous candidate','歧义候选')}</strong>
      <code>{edge.intermediate_amount_raw} {t('raw units','原始单位')}</code>
    </li>)}</ul>
    <h2>{t('Swap Event Fact dictionary','Swap Event Fact 数据字典')}</h2>
    <p>{t('Primary key','主键')} <code>(chain_id, block_hash, log_index)</code></p>
    <DataTable headers={[t('Field','字段'),t('Type','类型'),t('Interpretation','含义')]} rows={data.dictionary.map(row=>[<code>{row.name}</code>,row.type,<span lang="en">{row.interpretation}</span>])}/>
    <h2>{t('Reproduction SQL','复现 SQL')}</h2>
    <div className="tabs">{(['bigquery','duckdb'] as const).map(id=><button type="button" key={id} aria-pressed={engine===id} onClick={()=>setEngine(id)}>{id==='bigquery'?'BigQuery':'DuckDB'}</button>)}</div>
    <p><a href={source(sql.file,'0.4.0')}>{t('Versioned SQL source','版本化 SQL 源文件')}</a></p>
    <Sql code={sql.code}/>
  </>;
}
