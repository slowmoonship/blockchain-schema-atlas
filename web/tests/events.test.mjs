import assert from 'node:assert/strict';
import test from 'node:test';
import { reviewedEvents } from '../scripts/events.mjs';
import { observeChanges } from '../scripts/live-schema-watch.mjs';

const dataset={project_id:'bigquery-public-data',dataset_id:'blockchain_analytics_ethereum_mainnet_us'};
const table={...dataset,table_id:'blocks',schema_available:true,table_type:'TABLE'};
const id='bigquery-public-data.blockchain_analytics_ethereum_mainnet_us';
const snapshot={date:'2026-12-03T02:00:00Z',datasets:[{...dataset,accessibility:'ACCESSIBLE'}],tables:[table],fields:[],checks:{}};

test('an unchanged scope emits no update and a permission loss emits an access event',()=>{
  assert.deepEqual(observeChanges(snapshot,snapshot),[]);
  const blocked={...snapshot,datasets:[],tables:[],checks:{[id]:'currently_inaccessible'}};
  assert.deepEqual(observeChanges(snapshot,blocked).map(({type,object})=>[type,object]),[['ACCESS_CHANGED',id]]);
  assert.deepEqual(observeChanges(blocked,blocked),[]);
  assert.deepEqual(observeChanges(blocked,snapshot).map(({type,change})=>[type,change]),[['ACCESS_CHANGED','access_restored']]);
});

test('publishes scoped field observations with an evidence link and rejects duplicate records',()=>{
  const after={...snapshot,fields:[{...table,field_path:'test_field',data_type:'STRING'}]};
  const updates=reviewedEvents(observeChanges(snapshot,after));
  assert.equal(updates[0].type,'SCHEMA_ADDED');
  assert.equal(updates[0].field,'test_field');
  assert.match(updates[0].evidence,/bigquery.googleapis.com.*\/tables\/blocks/);
  assert.throws(()=>reviewedEvents([...updates,...updates]),/Duplicate update/);
});
