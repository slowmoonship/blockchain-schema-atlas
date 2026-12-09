import { useState } from 'react';
import { DataTable, Heading, Link, Select, Sql, Status } from '../components/ui';
import { source, t, useAsset } from '../lib/site';

type Row = Record<string, string | number | null>;
type TokenData = {
  summary: {
    synthetic_movement_rows: number;
    products: Record<string, number>;
    engines: { duckdb_field_mismatches: number; bigquery_field_mismatches: number };
    rpc: { ethereum_recent_observed: string[]; solana_observed: string[]; token2022_extensions_verified: boolean };
    bigquery_public_logs: { state: string };
    query: { actual_billed_bytes: number; invoice_checked: boolean };
  };
  synthetic: Row[];
  dictionary: { name: string; type: string; interpretation: string }[];
  sql: Record<'bigquery' | 'duckdb', { file: string; code: string }>;
};

export function TokenMovements() {
  const result = useAsset<TokenData>('token-movements');
  const [standard, setStandard] = useState('');
  const [engine, setEngine] = useState<'bigquery' | 'duckdb'>('bigquery');
  const data = result?.data;
  if (!data) return <Status failed={result?.failed}/>;
  const rows = data.synthetic.filter(row => !standard || row.asset_standard === standard);
  const sql = data.sql[engine];
  return <>
    <Heading title={t('Token movements','代币流动')}
      description={t('Event and instruction evidence for Ethereum and Solana token transfers. A row is not a complete balance or a sale.','Ethereum 与 Solana 代币转移的事件和指令证据。一行记录不是完整余额，也不是成交。')}/>
    <ul className="directory">
      <li><Link to="research/v0.5.0">{t('Research report','研究报告')}</Link></li>
      <li><Link to="research/token-review">{t('Review','审查')}</Link></li>
      <li><Link to="research/versions">{t('Version history','版本历史')}</Link></li>
    </ul>
    <h2>{t('Validation','验证')}</h2>
    <DataTable headers={[t('Check','检查'), t('Result','结果')]} rows={[
      [t('Synthetic movement rows','合成流动行'), data.summary.synthetic_movement_rows],
      [t('DuckDB field differences','DuckDB 字段差异'), data.summary.engines.duckdb_field_mismatches],
      [t('BigQuery field differences','BigQuery 字段差异'), data.summary.engines.bigquery_field_mismatches],
      [t('Recent Ethereum RPC cases','近期 Ethereum RPC 样本'), data.summary.rpc.ethereum_recent_observed.join(', ')],
      [t('Recent Solana RPC cases','近期 Solana RPC 样本'), data.summary.rpc.solana_observed.join(', ')],
      [t('Public BigQuery log query','公共 BigQuery 日志查询'), data.summary.bigquery_public_logs.state],
    ]}/>
    <p>{t('Token-2022 extensions in the live sample are unverified.','真实样本中的 Token-2022 扩展未验证。')} {data.summary.query.actual_billed_bytes.toLocaleString()} {t('billed bytes in the Sandbox statistic. No invoice was checked.','字节为 Sandbox 计费统计。未核验发票。')}</p>
    <h2>{t('Synthetic browser','合成样本')}</h2>
    <Select title={t('Asset standard','资产标准')} value={standard} onChange={setStandard}
      options={['ERC20','ERC721','ERC1155','SPL_TOKEN','TOKEN2022','AMBIGUOUS','UNKNOWN'].map(item => [item, item])}/>
    <DataTable headers={[t('Case','样本'), t('Standard','标准'), t('Movement','流动'), t('Raw amount','原始数量'), t('Token id','Token ID')]}
      rows={rows.map(row => [
        <details key={String(row.case_id) + String(row.event_reference)}><summary>{row.case_id}</summary>
          <dl>{Object.entries(row).map(([key, value]) => <div key={key}><dt>{key}</dt><dd><code>{value ?? '—'}</code></dd></div>)}</dl>
        </details>,
        row.asset_standard, row.movement_type, <code>{row.amount_raw ?? '—'}</code>, <code>{row.token_id ?? '—'}</code>,
      ])}/>
    <h2>{t('Field dictionary','字段字典')}</h2>
    <DataTable headers={[t('Field','字段'), t('Type','类型'), t('Interpretation','含义')]}
      rows={data.dictionary.map(row => [<code key={row.name}>{row.name}</code>, row.type, <span lang="en">{row.interpretation}</span>])}/>
    <h2>{t('Reproduction SQL','复现 SQL')}</h2>
    <div className="tabs">{(['bigquery','duckdb'] as const).map(id =>
      <button type="button" key={id} aria-pressed={engine === id} onClick={() => setEngine(id)}>{id === 'bigquery' ? 'BigQuery' : 'DuckDB'}</button>)}</div>
    <p><a href={source(sql.file, '0.5.0')}>{t('Versioned SQL source','版本化 SQL 源文件')}</a></p>
    <Sql code={sql.code}/>
  </>;
}
