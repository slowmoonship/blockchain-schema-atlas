import type { Column, TableDetail } from './types';

export type Difference = 'same' | 'type' | 'shape' | 'left' | 'right' | 'unknown';

export function compareColumns(left: TableDetail, right: TableDetail) {
  const index = (table: TableDetail) => new Map(table.columns.map(column => [column.field_path, column]));
  const a = index(left);
  const b = index(right);
  return [...new Set([...a.keys(), ...b.keys()])].sort().map(path => {
    const first = a.get(path);
    const second = b.get(path);
    let change: Difference;
    if (!left.schema_available || !right.schema_available) change = 'unknown';
    else if (!first) change = 'right';
    else if (!second) change = 'left';
    else if (first.data_type !== second.data_type) change = 'type';
    else if (first.mode !== second.mode || first.parent_field_path !== second.parent_field_path) change = 'shape';
    else change = 'same';
    return { path, left: first ?? null, right: second ?? null, change };
  });
}

export function nesting(column: Column) {
  return column.field_path.split('.').length - 1;
}

const modes = ['chains', 'tables', 'platforms'] as const;
export type CompareMode = typeof modes[number];
export function compareState(params: URLSearchParams) {
  const mode = modes.find(value => value === params.get('mode')) ?? 'chains';
  return { mode, left: params.get('left'), right: params.get('right'),
    field: params.get('field') ?? '', diff: params.get('diff') === '1' };
}
