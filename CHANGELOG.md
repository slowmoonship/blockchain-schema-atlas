# Changelog

Public releases use their own version numbers. Internal research labels are not public release numbers.

## 0.5.0 — Independent Token Transfer and Asset Movement

- Added one movement fact for Ethereum ERC-20, ERC-721, and ERC-1155 logs and for Solana SPL Token instructions. Token-2022 stays separate and its live extensions are unverified.
- Added four products over that fact: fungible transfers, NFT and multi-token movements, mint and burn candidates, and account-flow evidence.
- DuckDB SQL and BigQuery SQL each matched the Python decoder on 48 synthetic rows and matched the four products. Expected amounts are handwritten.
- Recent Ethereum RPC samples for ERC-20, ERC-721, and ERC-1155 TransferSingle agreed across two endpoints. A historical USDC log at block 21000000 agreed across two archive endpoints. The BigQuery dry run was over the 256 MiB cap and was not submitted.
- Solana public RPC observed Transfer, TransferChecked, an inner transfer, and one Token-2022 TransferChecked. Those Solana rows were not cross-checked on a second provider and were not checked in BigQuery.
- Published the [research report](reports/token_transfer_modeling_v0.5.md) and [review](reports/token_movement_review_v0.5.md).

## Web 0.3.0 — Schema History

- Expanded metadata monitoring from the Ethereum pilot to 53 readable datasets: 539 tables and views and 12,189 field paths.
- Recorded 16 confirmed Stellar snapshot table additions and 278 new field paths. No confirmed deletions.
- Recorded the 2026-12-08 weekly slot as not triggered because the computer was off. The 2026-12-09 collection is a separate manual recovery.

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
