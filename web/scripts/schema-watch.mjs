import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import { isDeepStrictEqual } from 'node:util';
import { fileURLToPath } from 'node:url';
import { objectId, root, reviewedSource } from './catalog.mjs';

const observedStatuses = new Set(['confirmed_deleted','currently_inaccessible','permission_change','collection_failure','unconfirmed']);
const layout = ['partition_type','partition_field','partition_granularity','partition_range','require_partition_filter','clustering_fields'];
const index = (rows, id = objectId) => {
  const map = new Map(rows.map(row=>[id(row),row]));
  assert.equal(rows.length,map.size,'Duplicate identifier in metadata snapshot');
  return map;
};

export function compare(before,after,checks={}) {
  const changes = [];
  const record = (kind,id,status,extra={}) => changes.push({kind,id,status,...extra});
  function disappearance(id) {
    const status = checks[id];
    if (status !== undefined && !observedStatuses.has(status)) throw new Error('Invalid reviewed observation for '+id);
    return status ?? 'unconfirmed';
  }
  const oldDatasets=index(before.datasets), newDatasets=index(after.datasets);
  for (const [id,row] of newDatasets) {
    const old=oldDatasets.get(id);
    if (!old) record('dataset_added',id,'observed');
    else if (old.accessibility!==row.accessibility) record('dataset_access_changed',id,
      row.accessibility==='UNAVAILABLE' ? 'currently_inaccessible' : 'observed',{before:old.accessibility,after:row.accessibility});
  }
  for (const id of oldDatasets.keys()) {
    if (!newDatasets.has(id)) record('dataset_missing',id,disappearance(id));
  }
  const oldTables=index(before.tables), newTables=index(after.tables);
  const oldFields=Map.groupBy(before.fields,objectId), newFields=Map.groupBy(after.fields,objectId);
  for (const id of oldTables.keys()) {
    if (!newTables.has(id)) {
      const parent=id.split('.').slice(0,2).join('.');
      const dataset=newDatasets.get(parent);
      const status=checks[id] ? disappearance(id) :
        checks[parent] ? disappearance(parent)==='confirmed_deleted'?'unconfirmed':disappearance(parent) :
          dataset?.accessibility==='UNAVAILABLE'?'currently_inaccessible':'unconfirmed';
      record(status==='confirmed_deleted'?'table_deleted':'table_missing',id,status);
    }
  }
  for (const [id,row] of newTables) {
    const old=oldTables.get(id);
    if (!old) { record('table_added',id,'observed'); continue; }
    if (!row.schema_available || !old.schema_available) {
      if (old.schema_available && !row.schema_available) {
        const status=disappearance(id);
        record('schema_unavailable',id,status==='confirmed_deleted'?'unconfirmed':status);
      }
      continue;
    }
    if (old.table_type && row.table_type && old.table_type!==row.table_type) {
      record('table_type_changed',id,'observed',{before:old.table_type,after:row.table_type});
    }
    for (const key of layout) {
      if (!isDeepStrictEqual(old[key],row[key])) record(key==='clustering_fields'?'clustering_changed':'partition_changed',
        id,'observed',{property:key,before:old[key]??null,after:row[key]??null});
    }
    const older=index(oldFields.get(id) ?? [], column=>column.field_path);
    const newer=index(newFields.get(id) ?? [], column=>column.field_path);
    for (const [field,b] of newer) {
      const a=older.get(field);
      if (!a) { record('field_added',id,'observed',{field,after:b.data_type}); continue; }
      for (const [key,kind] of [['data_type','field_type_changed'],['mode','field_mode_changed'],['parent_field_path','nesting_changed']]) {
        if (!isDeepStrictEqual(a[key], b[key])) record(kind,id,'observed',{field,before:a[key]??null,after:b[key]??null});
      }
    }
    for (const [field,a] of older) if (!newer.has(field)) record('field_removed',id,'observed',{field,before:a.data_type});
  }
  return changes.sort((a,b)=>a.id.localeCompare(b.id) || a.kind.localeCompare(b.kind) || (a.field ?? '').localeCompare(b.field ?? ''));
}

export function readSnapshot(dir,read) {
  assert.match(dir,/^data\/snapshots\/[\w-]+$/,'Use a snapshot directory in the public repository');
  const manifest=JSON.parse(read(dir+'/manifest.json'));
  const datasets=JSON.parse(read(dir+'/dwd/dwd_datasets.json'));
  const tables=JSON.parse(read(dir+'/dwd/dwd_tables.json'));
  const fields=JSON.parse(read(dir+'/dwd/dwd_columns.json'));
  assert.deepEqual([datasets.length,tables.length,fields.length],
    [manifest.counts.datasets,manifest.counts.tables,manifest.counts.fields]);
  return {date:manifest.collected_at,datasets,tables,fields};
}

if (process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  const [beforeDir,afterDir,output,observationFile]=process.argv.slice(2);
  assert.ok(beforeDir && afterDir && output,'Usage: node scripts/schema-watch.mjs BEFORE_DIR AFTER_DIR OUTPUT [reviewed observations JSON]');
  const {read}=reviewedSource();
  const before=readSnapshot(beforeDir,read);
  const after=readSnapshot(afterDir,read);
  const checks=observationFile?JSON.parse(read(observationFile)):{};
  fs.writeFileSync(path.resolve(root,'web',output),JSON.stringify({
    before:before.date,after:after.date,checkedAt:new Date().toISOString(),changes:compare(before,after,checks),
  },null,2)+'\n');
}
