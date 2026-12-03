import { URLSearchParams } from "node:url";
import assert from 'node:assert/strict';
import test from 'node:test';
import { compareColumns, compareState, nesting } from '../src/lib/compare.ts';

const column=(field_path,data_type,mode='NULLABLE',parent_field_path=null)=>({field_path,data_type,mode,parent_field_path});
const table=(columns,schema_available=true)=>({columns,schema_available});
test('matches exact field paths and preserves field differences',()=>{
  const a=table([column('id','INT64'),column('left','STRING'),column('items','RECORD','REPEATED'),
    column('items.x','STRING','NULLABLE','items'),column('same','BOOL')]);
  const b=table([column('id','STRING'),column('right','STRING'),column('items','RECORD'),
    column('items.x','STRING','NULLABLE','items'),column('same','BOOL')]);
  const rows=compareColumns(a,b);
  assert.deepEqual(rows.map(row=>[row.path,row.change]),[
    ['id','type'],['items','shape'],['items.x','same'],['left','left'],['right','right'],['same','same'],
  ]);
  assert.equal(nesting(rows[2].left),1);
  assert.deepEqual(compareColumns(a,table([],false)).map(row=>row.change),Array(5).fill('unknown'));
});

test('restores URL state and tolerates unrecognized modes',()=>{
  assert.deepEqual(compareState(new URLSearchParams('mode=tables&left=x.y.a&right=x.y.b&field=items.x&diff=1')),
    {mode:'tables',left:'x.y.a',right:'x.y.b',field:'items.x',diff:true});
  assert.equal(compareState(new URLSearchParams('mode=private')).mode,'chains');
  assert.equal(compareState(new URLSearchParams('mode=platforms')).mode,'platforms');
});
