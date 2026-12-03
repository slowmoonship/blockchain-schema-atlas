export interface Chain {
  id: string; name: string; ticker: string; family: string[]; providers: string[]; networks: string[];
  fields: number; datasets: number; native: boolean; independent: boolean;
}

export interface Dataset {
  id: string; network: string; network_type: string; location: string | null; accessibility: string;
  provider: string; source_url: string | null; tables: number; fields: number;
}

export interface ChainDetail extends Chain {
  data: Dataset[]; diagram: string | null; independentModels: string[];
  model: { summary: unknown; source_scope: unknown; nodes: Record<string, unknown>[] } | null;
}

export interface Table {
  id: string; table_id: string; table_type: string; schema_available: boolean; fields: number; types: string[];
}

export interface Column {
  field_path: string; parent_field_path: string | null; data_type: string; mode: string;
  description: string | null; explanation_zh: string | null; is_partitioning_column: boolean; clustering_ordinal_position: number | null;
}

export interface TableDetail extends Table {
  source: string | null; details: Record<string, unknown>; columns: Column[];
}

export interface Model { model: string; layer: string; scope: string; statuses: string[] }

export interface ModelDetail extends Model {
  contract: { fields: Record<string,string>; primary_key: string[] };
  notes: Record<string,unknown> | null;
  sql: Record<string,{file:string;code:string} | null>;
  synthetic: Record<string,unknown>[];
  parity: {input:string;bigquery_rows:number;duckdb_rows:number;differences:number}[];
  bigquery_engine: string; duckdb_engine: string; independent_evidence: string;
}

export interface Release { version: string; date: string; title: string; zh: string; stage: string; report: string }

export interface Stat {version:string; time:string; values:number[]; source:string}
export interface UpdateEvent {
  type: string; time: string; evidence: string; label?: string; zh?: string; object?: string; change?: string;
  field?: string; before?: unknown; after?: unknown; blockchain?: string; dataset?: string;
}
export interface Site {
  recentEvents: UpdateEvent[];

  chains:Chain[]; models:Model[]; releases:Release[]; documents:Record<string,string>;
  stats:Record<'bigquery'|'dune'|'independent',Stat>;
  history:{baseline:string;collected:string;source:string};
}

export type SearchEntry = [string,string,string,string,string?];
