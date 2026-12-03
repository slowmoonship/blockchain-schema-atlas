import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { objectId, reviewedSource } from './catalog.mjs';
import { compare, readSnapshot } from './schema-watch.mjs';

const project='bigquery-public-data';
const dataset=/^blockchain_analytics_ethereum_[a-z0-9_]+$/;
export const baseline='data/snapshots/2026-11-26-review';

export function scoped(input) {
  const matches=row=>row.project_id===project && dataset.test(row.dataset_id);
  return {...input,...Object.fromEntries(['datasets','tables','fields'].map(key=>[key,input[key].filter(matches)]))};
}

export function observeChanges(before,after) {
  const older=scoped(before), newer=scoped(after);
  const result=compare(older,newer,after.checks);
  const earlierChecks=before.checks ?? {};
  const events=[];
  const add=(type,id,change,field,beforeValue,afterValue)=>{
    const parts=id.split('.');
    assert.equal(parts[0],project);
    assert.ok(parts.length===1 || dataset.test(parts[1]));
    assert.ok(parts.length!==3 || /^[A-Za-z0-9_]+$/.test(parts[2]));
    const evidence=parts.length===1 ? `https://bigquery.googleapis.com/bigquery/v2/projects/${project}/datasets`
      : `https://bigquery.googleapis.com/bigquery/v2/projects/${project}/datasets/${parts[1]}`+
        (parts.length===3?'/tables/'+parts[2]:'');
    events.push({ type, time:after.date, blockchain:'ethereum', dataset:parts.slice(0,2).join('.'),
      object:id, change, field, before:beforeValue, after:afterValue, evidence });
  };
  const missingAncestor=(id)=>{
    const keys=id.split('.');
    return keys.length===3 && Object.hasOwn(after.checks,keys.slice(0,2).join('.'));
  };
  for (const [id,status] of Object.entries(after.checks)) {
    if (status===earlierChecks[id] || missingAncestor(id)) continue;
    add(status==='currently_inaccessible'?'ACCESS_CHANGED':'COLLECTION_FAILED',id,status,undefined,earlierChecks[id],status);
  }
  for (const [id,status] of Object.entries(earlierChecks)) {
    if (status==='currently_inaccessible' && !Object.hasOwn(after.checks,id)
      && [...newer.datasets,...newer.tables].some(row=>objectId(row)===id)) {
      add('ACCESS_CHANGED',id,'access_restored',undefined,status,'ACCESSIBLE');
    }
  }
  for (const row of result) {
    if (missingAncestor(row.id) || Object.hasOwn(after.checks,row.id)) continue;
    if (row.kind.endsWith("_added") && (Object.hasOwn(earlierChecks,row.id) || Object.hasOwn(earlierChecks,row.id.split(".").slice(0,2).join(".")))) continue;
    const {id,field,kind}=row;
    if (row.status==='unconfirmed') {
      add('COLLECTION_FAILED',id,kind,field);
      continue;
    }
    if (kind==='dataset_access_changed' && (Object.hasOwn(earlierChecks,id) || Object.hasOwn(after.checks,id))) continue;
    const type=kind.endsWith('_added')?'SCHEMA_ADDED':kind.includes('access')?'ACCESS_CHANGED':'SCHEMA_CHANGED';
    add(type,id,[kind,row.property].filter(Boolean).join('/'),field,row.before,row.after);
  }
  return events;
}

if (process.argv[1] && path.resolve(process.argv[1])===fileURLToPath(import.meta.url)) {
  const [afterFile,output,previous]=process.argv.slice(2);
  assert.ok(afterFile && output,'Usage: live-schema-watch.mjs OBSERVATION OUTPUT [PREVIOUS]');
  const after=JSON.parse(fs.readFileSync(afterFile));
  const before=previous && fs.existsSync(previous) ? JSON.parse(fs.readFileSync(previous))
    : readSnapshot(baseline,reviewedSource().read);
  const events=observeChanges(before,after);
  fs.writeFileSync(output,JSON.stringify(events,null,2)+'\n');
  console.log(JSON.stringify({observation:after.date,events:events.length}));
}
