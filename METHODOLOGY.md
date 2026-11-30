# Methodology

Public release v0.1.0 reports one metadata snapshot. Collection finished at `2026-11-26T11:47:30+00:00`. The sealed identifier is `2026-11-26-review`.

The object of study is warehouse structure: datasets, tables, views, field paths, and physical design. The snapshot does not contain blockchain transaction rows.

## Discovery

`config/discovery.json` lists public BigQuery projects and public documentation URLs. The collector extracts dataset identifiers from those pages and from the project listings it is allowed to read. A document mention is not treated as proof that the dataset can be read.

## Collection

The collector calls the BigQuery REST metadata API for dataset and table records. It stores field paths, types, modes, nesting, partitioning, clustering, and publisher descriptions. It does not download table rows.

A separate, optional SQL probe can read `INFORMATION_SCHEMA.TABLES` for datasets that were already collected. The sealed review snapshot did not use a successful SQL probe. Its acceptance record reports zero submitted SQL bytes.

## Normalization

Each field path is ordered from the API schema. A strict fingerprint includes field order. A structural fingerprint does not. Nested `RECORD` fields stay attached to their parents, so a repeated input inside a transaction is not confused with a top-level table of the same name.

## Identity

Two entrances are collapsed only with an explicit link. The published rules are a shared linked source, and a view whose SQL is an exact projection of another collected object. Everything else stays a separate entrance. Under those rules, 523 table and view entries correspond to 506 logical objects. Both counts are in `dwd_tables.csv` and `dws_object_identity.csv`.

## Similarity

Dataset and table comparisons in `dws_schema_similarity.csv` score table names, field names, field types, nesting, and physical design separately. A score of 1.000 on several of those columns does not mean the chains have the same consensus rules. It means the published warehouse objects matched on that metric.

## Modeling

The modeling study reads the sealed normalized tables and does not call BigQuery again. It assigns semantic labels, writes one model card for each chain with readable tables, and groups twelve design patterns from nineteen checked examples.

Clustering uses average linkage and a cut of 0.32. Four input variants are kept: the raw entrances, alias-deduplicated entrances, a core set with derived objects removed, and a standardized naming of that core set. Dataset names are hidden from the distance function and restored only when the clusters are labeled. The cut is a reporting choice, not a fitted label.

## Limits

- Unavailable identifiers stay in the registry. They are not evidence that a chain has no warehouse anywhere.
- Publisher descriptions and view SQL are copied from the API response. They can be incomplete or stale.
- Relationships inferred from names or from documentation were not checked against row contents. Cardinality is unknown.
- Field names that match across chains can still use different units, enums, or finality rules.
- The earlier working snapshot and the raw ACL responses are not in this repository. Recomputation starts from the published normalized tables.

Recompute the headline counts with `python -m atlas.public_stats`.
