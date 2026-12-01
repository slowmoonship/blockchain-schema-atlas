[中文](README.zh-CN.md)

# Blockchain Schema Atlas

Independent research on blockchain data architecture, data models, and warehouse design.

**Current release: [v0.2.0](https://github.com/slowmoonship/blockchain-schema-atlas/releases/tag/v0.2.0)** · Dune Data Architecture

| Platform | Research |
| --- | --- |
| Google BigQuery | Metadata catalog and blockchain data models |
| Dune | Documentation-based and source-based data architecture research |

Browse the [platform index](catalog/platforms.md) and [data downloads](data/README.md). The two studies use different evidence and units.

## BigQuery research

The [v0.1.0 BigQuery release](https://github.com/slowmoonship/blockchain-schema-atlas/releases/tag/v0.1.0) uses the **2026-11-26** metadata snapshot, collected at `2026-11-26T11:47:30+00:00`. Recompute the figures with [`python -m atlas.public_stats`](src/atlas/public_stats.py).

| | |
| --- | ---: |
| [37 registered blockchains](catalog/index.md) | 30 modeled blockchains |
| [104 dataset identifiers](data/snapshots/2026-11-26-review/dwd/dwd_datasets.csv) | 53 accessible dataset entries |
| [523 table and view entries](data/snapshots/2026-11-26-review/dwd/dwd_tables.csv) | 506 logical objects |
| [11,911 field paths](data/snapshots/2026-11-26-review/dwd/dwd_columns.csv) | 316 strict schemas |
| [30 blockchain data models](catalog/models/index.md) | 12 warehouse design patterns |
| [19 empirical pattern examples](catalog/patterns/index.md) | |

Registration is not coverage. Seven registered chains have no readable table metadata in this snapshot: 0G, Aleo, Base, Celo, Kusama, MANTRA, and Polkadot. Forty-nine dataset identifiers are unavailable and two are metadata-only.

### BigQuery catalog

| | |
| --- | --- |
| Chain index and per-chain dictionaries | [catalog/index.md](catalog/index.md) |
| Field dictionary | [catalog/data_dictionary.md](catalog/data_dictionary.md) |
| Data models | [catalog/models/index.md](catalog/models/index.md) |
| Warehouse patterns | [catalog/patterns/index.md](catalog/patterns/index.md) |
| Diagram index | [diagrams/index.md](diagrams/index.md) |
| Schema catalog report | [reports/schema_atlas_v0.1.md](reports/schema_atlas_v0.1.md) |
| Modeling notes | [reports/blockchain_data_modeling_v0.2.md](reports/blockchain_data_modeling_v0.2.md) |

The generated research notes are in Chinese. This README is the English entry point. Model diagrams are labeled in Chinese and the table names are the published identifiers.

## Dune research

The **2026-12-01** snapshot yielded **98 discovered chain identifiers**, **79 identified blockchains**, **81 identified networks**, **837 documented relations**, **7,449 SQL model files**, and **0 production-verified tables**. The [architecture report](reports/dune_data_architecture.md) explains all twelve measures and their evidence levels. The [JSON summary](data/dune/summary.json) contains the published counts.

- Raw execution records, ABI-decoded events, and curated business facts serve different analytical needs.
- Shared SQL models and macros help align protocol and chain data. Incremental merges and views serve different update and access patterns.
- External sources affect the coverage of curated datasets. Static dependencies describe code relationships and leave production lineage unverified.

## Selected BigQuery findings

Computed from `dws_schema_similarity.csv` unless noted.

- 29 dataset pairs score 1.000 on table names, field types, nesting, and physical design.
- Bitcoin Cash, Dash, Dogecoin, Litecoin, and Zcash match one another on those four scores. Bitcoin against Zcash does not: nesting score 0.952, physical-design score 0.500.
- The Google Analytics datasets for Arbitrum, Avalanche, Cronos, Optimism, and Polygon match across chains. A second pair matches the Ethereum Goerli analytics dataset with Fantom Opera. That pair does not describe every Ethereum publication.
- Polygon is published both as `crypto_polygon` and as `goog_blockchain_polygon_mainnet_us`. Their table-name score is 0.300 and their field-type score is 0.496.
- Alias rules in `dws_object_identity.csv` reduce 523 table and view entries to 506 logical objects. Strict fingerprints on the table file distinguish 316 strict schemas.
- Twelve warehouse patterns were checked against nineteen empirical pattern examples. The clustering cut and the four feature variants are described in [METHODOLOGY.md](METHODOLOGY.md).

## Warehouse patterns

The BigQuery [pattern catalog](catalog/patterns/index.md) includes nested and flat access, event decoding, and partitioning. Dune's [architecture report](reports/dune_data_architecture.md#from-execution-records-to-business-facts) covers layered transformations, cross-chain reuse, and incremental materialization.

## Research figures

![Dune Data Architecture overview](assets/social/dune/01-dune-overview.png)

[Raw, Decoded, Curated](assets/social/dune/02-dune-architecture.png) · [Static dependency concept](assets/social/dune/03-spellbook-lineage.png) · [Dune access](assets/social/dune/04-open-data-access.png) · [BigQuery and Dune access](assets/social/dune/05-bigquery-dune-access.png)

### BigQuery figures

[BigQuery v0.1 cover](assets/cover.png)

![Cross-chain table coverage](assets/preview/coverage.png)

[SVG source](diagrams/core_table_matrix.svg) · [coverage table](data/snapshots/2026-11-26-review/dws/dws_cross_chain_table_matrix.csv)

![Schema similarity](assets/preview/similarity.png)

[SVG source](diagrams/schema_similarity.svg) · [similarity table](data/snapshots/2026-11-26-review/dws/dws_schema_similarity.csv)

| Bitcoin · UTXO | Ethereum · execution |
| --- | --- |
| ![Bitcoin data model](assets/preview/bitcoin.png) | ![Ethereum data model](assets/preview/ethereum.png) |
| [SVG](diagrams/modeling/bitcoin.svg) · [DOT](diagrams/modeling/bitcoin.dot) | [SVG](diagrams/modeling/ethereum.svg) · [DOT](diagrams/modeling/ethereum.dot) |
| Solana · instructions | Sui · objects |
| ![Solana data model](assets/preview/solana.png) | ![Sui data model](assets/preview/sui.png) |
| [SVG](diagrams/modeling/solana.svg) · [DOT](diagrams/modeling/solana.dot) | [SVG](diagrams/modeling/sui.svg) · [DOT](diagrams/modeling/sui.dot) |

Also modeled, not shown above: [Aptos](diagrams/modeling/aptos.svg) and [Stellar](diagrams/modeling/stellar.svg). The other model diagrams are indexed in [diagrams/modeling/index.md](diagrams/modeling/index.md). Entity-relationship sources are in [diagrams/index.md](diagrams/index.md).

## Research access

As verified on 2026-12-01, BigQuery Sandbox allows queries against public data within a monthly 1 TiB processed-data quota. Dune Free allows browsing after the trial. SQL execution and API access require an active trial or paid plan. The two services have no shared per-query cost unit. See [BigQuery and Dune research access](reports/dune_accessibility_2026-12-01.md) for plan details and official sources.

## Use the atlas

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -e .
python -m unittest discover -s tests -v
python -m atlas.public_stats
```

The default tests use the published BigQuery snapshot and synthetic Dune fixtures. Read the [data index](data/README.md) for downloads and [test and reproduction boundaries](METHODOLOGY.md#dune-tests-and-reproduction) for Dune.

A fresh BigQuery collection uses your own Application Default Credentials. The published snapshot is ready to read offline.

```bash
./scripts/atlas run --date "$(date -u +%F)"
```

The command reads metadata. It does not download chain history. Do not commit credentials.

## Method

Discovery starts from a fixed list of public projects and documentation URLs. Readable datasets are normalized to field paths and fingerprints. Identity collapse requires a linked source or an exact view projection. Similarity, clustering, and the chain models are computed from those tables.

The full account is in [METHODOLOGY.md](METHODOLOGY.md). Acceptance of the sealed snapshot is in [reports/acceptance_v0.1.md](reports/acceptance_v0.1.md).

## Sources and license

Providers, collection time, and redistribution limits are in [DATA_SOURCES.md](DATA_SOURCES.md).

Atlas code is MIT. Original analysis and figures are CC BY 4.0. Spellbook is attributed to Dune Analytics AS and is source-available under BSL 1.1. See [LICENSE](LICENSE) and the [publication review](reports/dune_publication_review.md).

This project is an independent research initiative and is not affiliated with or endorsed by Google Cloud or the blockchain projects included in the atlas.

The Dune study is also independent of Dune Analytics AS.

## Roadmap

- [x] Google BigQuery blockchain schema catalog
- [x] Cross-chain schema comparison
- [x] Blockchain data models
- [x] Data warehouse design patterns
- [x] Dune documentation and Spellbook architecture study
- [ ] Cross-platform schema comparison
- [ ] Historical schema evolution tracking
- [ ] Interactive schema explorer

The unchecked items are directions, not scheduled releases.
