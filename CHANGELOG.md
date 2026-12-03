# Changelog

Public releases use their own version numbers. Internal research labels are not public release numbers.

## 0.4.0 — Independent DEX Data Modeling

- Published Uniswap V2/V3 Ethereum mainnet Swap Event Fact and candidate route edges.
- Added BigQuery and DuckDB SQL, synthetic input, archived synthetic output and offline replay.
- Verified exact rows and fields across two engines for the bounded historical sample and synthetic fixture.
- Published the [research report](https://github.com/slowmoonship/blockchain-schema-atlas/blob/v0.4.0/reports/independent_dex_modeling_v0.4.md) and [independent review](https://github.com/slowmoonship/blockchain-schema-atlas/blob/v0.4.0/reports/dex_review_v0.4.md).

## 0.3.0 — Independent Onchain Data Modeling

- Added 13 native models, five common models and three analytical products for Bitcoin, Ethereum and Solana.
- Reviewed 27 table-level and 55 field-level mapping candidates, with no whole-table equivalence established.
- Added reproducible DuckDB SQL and paired GoogleSQL fixtures, full-field comparisons against archived synthetic BigQuery results, and six executed boundary checks.
- Published aggregate evidence for 18 models or products backed by live samples or derived inputs. Both engines matched across all three products on the evaluated synthetic and live inputs.
- Published model contracts, a public research report and editable figures. Live rows, third-party extracts and full operational logs remain withheld.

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
