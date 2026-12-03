import assert from 'node:assert/strict';

export const types = new Set([
  'RESEARCH_RELEASE','WEB_RELEASE','SCHEMA_ADDED','SCHEMA_CHANGED',
  'ACCESS_CHANGED','COLLECTION_FAILED','VALIDATION_UPDATED',
]);

export function reviewedEvents(rows) {
  const keys=new Set();
  for (const event of rows) {
    assert.ok(types.has(event.type),'Unknown update type');
    assert.match(event.time,/^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:Z|\+00:00)$/);
    assert.ok(Number.isFinite(Date.parse(event.time)));
    const evidence=new URL(event.evidence);
    assert.equal(evidence.protocol,'https:');
    assert.ok(['github.com','bigquery.googleapis.com'].includes(evidence.hostname));
    assert.ok(event.label && event.zh || event.object && event.change,'Missing event subject');
    const key=JSON.stringify([event.type,event.time,event.object,event.change,event.field,event.evidence,event.label]);
    assert.ok(!keys.has(key),'Duplicate update event');
    keys.add(key);
  }
  return [...rows].sort((a,b)=>Date.parse(b.time)-Date.parse(a.time));
}
