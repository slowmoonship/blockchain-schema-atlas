import { useState } from 'react';
import { DataTable, Empty, Select, Status } from '../components/ui';
import { t, useAsset, zh } from '../lib/site';
import type { UpdateEvent } from '../lib/types';

const types:Record<string,string> = {
  RESEARCH_RELEASE:t('Research release','研究发行'), WEB_RELEASE:t('Web release','网站发行'),
  SCHEMA_ADDED:t('Schema addition','结构新增'), SCHEMA_CHANGED:t('Schema change','结构变更'),
  ACCESS_CHANGED:t('Access change','访问变更'), COLLECTION_FAILED:t('Collection failure','采集失败'),
  VALIDATION_UPDATED:t('Validation update','验证更新'),
};
const options=(values: (string|undefined)[])=>[...new Set(values.filter((value):value is string=>Boolean(value)))].sort().map(value=>[value,value] as [string,string]);
const label=(event:UpdateEvent)=> (zh?event.zh:event.label) ??
  [event.object,event.field,event.change].filter(Boolean).join(' · ');

export function Updates({recent}: {recent?:UpdateEvent[]}) {
  const feed=useAsset<UpdateEvent[]>(recent?'':'events');
  const [chain,setChain]=useState('');
  const [dataset,setDataset]=useState('');
  const [type,setType]=useState('');
  const events=recent ?? feed?.data;
  if (!events) return <Status failed={feed?.failed}/>;
  const rows=recent ?? events.filter(event=>
    (!chain || event.blockchain===chain) && (!dataset || event.dataset===dataset) && (!type || event.type===type));
  return <>
    {!recent && <div className="filters">
      <Select title={t('Blockchain','公链')} value={chain} onChange={value=>{setChain(value);setDataset('');}} options={options(events.map(row=>row.blockchain))}/>
      <Select title={t('Dataset','数据集')} value={dataset} onChange={setDataset} options={options(events.filter(row=>!chain || row.blockchain===chain).map(row=>row.dataset))}/>
      <Select title={t('Event type','事件类型')} value={type} onChange={setType} options={Object.entries(types)}/>
    </div>}
    {rows.length ? <DataTable headers={[t('Observed at (UTC)','时间（UTC）'),t('Event','事件'),t('Evidence','证据')]} rows={rows.map(event=>[
      <time dateTime={event.time}>{event.time.slice(0,16).replace('T',' ')}</time>,types[event.type] ?? event.type,
      <><a href={event.evidence}>{label(event)}</a>
        {(event.before!==undefined || event.after!==undefined) && <div><code>{JSON.stringify(event.before) ?? '—'} → {JSON.stringify(event.after) ?? '—'}</code></div>}</>,
    ])}/> : <Empty/>}
  </>;
}
