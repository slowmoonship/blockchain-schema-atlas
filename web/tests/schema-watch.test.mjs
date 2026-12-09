import test from 'node:test';
import assert from 'node:assert/strict';
import { compare } from '../scripts/schema-watch.mjs';

const a={project_id:'public',dataset_id:'chain',table_id:'tx',schema_available:true,clustering_fields:['hash']};
const d={project_id:'public',dataset_id:'chain',accessibility:'SUCCESS'};
const field=(field_path,data_type='STRING',mode='NULLABLE',parent_field_path=null)=>({...a,field_path,data_type,mode,parent_field_path});
const snap=(datasets=[d],tables=[a],fields=[])=>({datasets,tables,fields});
test('a missing table cannot prove deletion',()=>{
  const before=snap(), after=snap([{...d,accessibility:'UNAVAILABLE'}],[]);
  const id='public.chain.tx';
  for (const status of ['currently_inaccessible','permission_change','collection_failure','unconfirmed','confirmed_deleted']) {
    const changes=compare(before,after,{[id]:status});
    assert.deepEqual(changes.find(row=>row.id===id),{kind:status==='confirmed_deleted'?'table_deleted':'table_missing',id,status});
  }
  assert.equal(compare(before,after).find(row=>row.id===id).status,'currently_inaccessible');
  assert.equal(compare(before,snap([],[])).find(row=>row.id===id).status,'unconfirmed');
});
test('detects table layout and nested field changes',()=>{
  const before=snap([d],[a],[field('event','RECORD'),field('event.code'),field('event.removed')]);
  const after=snap([d],[{...a,partition_field:'time',clustering_fields:[]}],
    [field('event','RECORD'),field('event.code','INTEGER','REQUIRED','event'),field('event.new','BOOL','NULLABLE','event')]);
  assert.deepEqual(new Set(compare(before,after).map(row=>row.kind)),new Set([
    'partition_changed','clustering_changed','field_added','field_removed','field_type_changed','field_mode_changed','nesting_changed',
  ]));
});
test('a complete collection can add a table without inventing deletions',()=>{
  const before=snap([d],[a],[field('hash')]);
  const added={...a,table_id:'new_table'};
  const changes=compare(before,snap([d],[a,added],[field('hash')]));
  assert.deepEqual(changes,[{kind:'table_added',id:'public.chain.new_table',status:'observed'}]);
  assert.deepEqual(compare(before,before),[]);
});
test('schema acquisition failure does not imply field deletion',()=>{
  assert.deepEqual(compare(snap([d],[a],[field('hash')]),snap([d],[{...a,schema_available:false}]),{'public.chain.tx':'collection_failure'}),
    [{id:'public.chain.tx',kind:'schema_unavailable',status:'collection_failure'}]);
});
