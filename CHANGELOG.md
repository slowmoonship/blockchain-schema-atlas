# Changelog

Public releases use their own version numbers. Internal research labels are not public release numbers.

## 0.2.0 — 2026-12-01

- Added Dune documentation and Spellbook-based architecture research, including cross-chain models, incremental computation, and evidence levels for static dependencies.
- Published a minimal aggregate and five original figures. Production-verified Dune tables total zero.
- Added a dated access comparison and publication review that documents Spellbook attribution, BSL 1.1, and scope.
- Added offline parser tests with synthetic inputs and a separate single-file check for legally obtained local inputs.
- Continued distributing the BigQuery catalog, data and models from v0.1.0.

## 0.1.0 — 2026-11-30

First public release of Blockchain Schema Atlas.

The release packages two sealed research products from one metadata snapshot, collected at `2026-11-26T11:47:30+00:00` and archived as `2026-11-26-review`:

- a BigQuery blockchain schema catalog
- an offline warehouse modeling study of that catalog

The public version is v0.1.0. The modeling tables remain under `data/modeling/v0.2` because that directory is the internal research label referenced by the offline checks.

Raw dataset ACL responses and scraped documentation pages are not included. `DATA_SOURCES.md` lists the boundary.
