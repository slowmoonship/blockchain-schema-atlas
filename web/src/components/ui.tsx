import { useState, type ReactNode } from 'react';
import { href, source, t } from '../lib/site';

export function Link({to,children}: {to:string;children:ReactNode}) {
  return <a href={href(to)}>{children}</a>;
}
export function Heading({title,description,back}: {title:string;description?:string;back?:[string,string]}) {
  return <header className="page-heading">
    {back && <Link to={back[0]}>← {back[1]}</Link>}
    <h1>{title}</h1>{description && <p>{description}</p>}
  </header>;
}
export function Status({failed = false}: {failed?:boolean}) {
  return <p role="status">{failed ? t('Could not load this resource. Refresh to retry.','资源加载失败，请刷新重试。') : t('Loading…','正在加载…')}</p>;
}
export function Empty() {
  return <p role="status">{t('No matches found.','未找到匹配项。')}</p>;
}
export function Select({title,value,options,onChange}: {title:string;value:string;options:[string,string][];onChange:(value:string)=>void}) {
  return <label>{title}<select value={value} onChange={e=>onChange(e.target.value)}>
    <option value="">{t('All','全部')}</option>
    {options.map(([id,name])=><option value={id} key={id}>{name}</option>)}
  </select></label>;
}
export function Input({title,value,onChange,placeholder}: {title:string;value:string;onChange:(value:string)=>void;placeholder?:string}) {
  return <label>{title}<input type="search" value={value} placeholder={placeholder} onChange={e=>onChange(e.target.value)} /></label>;
}
export function Copy({text,title}: {text:string;title?:string}) {
  const [status,setStatus] = useState('');
  return <span className="copy"><button type="button" onClick={async()=>{
    try { await navigator.clipboard.writeText(text); setStatus(t('Copied','已复制')); }
    catch { setStatus(t('Clipboard unavailable','无法访问剪贴板')); }
  }}>{title ?? t('Copy','复制')}</button><span role="status">{status}</span></span>;
}

const sqlTokens = /(--[^\n]*|'(?:''|[^'])*'|\b(?:SELECT|FROM|WHERE|JOIN|ON|AS|WITH|GROUP BY|ORDER BY|CASE|WHEN|THEN|ELSE|END|UNION ALL|CREATE|VIEW|TABLE|CAST|LIMIT|AND|OR|NULL|LEFT|INNER|OVER|PARTITION BY|UNNEST|SAFE_CAST)\b)/gi;
export function Sql({code,file}: {code:string;file?:string}) {
  return <div className="sql"><div className="sql-tools"><Copy text={code} title={t('Copy SQL','复制 SQL')} />
    {file && <a href={source(file)}>{t('Source file','源文件')} ↗</a>}</div>
    <pre><code>{code.split(sqlTokens).map((part,index)=>index%2 ? <span key={index} className={part.startsWith('--')?'comment':part.startsWith("'")?'string':'keyword'}>{part}</span> : part)}</code></pre>
  </div>;
}

export function DataTable({headers,rows}: {headers:string[];rows:ReactNode[][]}) {
  return <div className="table-box"><table><thead><tr>{headers.map(header=><th key={header} scope="col">{header}</th>)}</tr></thead>
    <tbody>{rows.map((row,i)=><tr key={i}>{row.map((cell,j)=><td key={j}>{cell}</td>)}</tr>)}</tbody></table></div>;
}

export function Value({value}: {value:unknown}) {
  if (value === null || value === undefined) return <span className="muted">—</span>;
  return typeof value === 'object' ? <code>{JSON.stringify(value)}</code> : <>{String(value)}</>;
}
