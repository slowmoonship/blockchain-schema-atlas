[中文](README.zh-CN.md)

# Blockchain Schema Atlas

An open atlas of blockchain data schemas, data models, and warehouse design patterns.

![Cover: 37 registered chains, 30 modeled, 523 tables and views, 316 strict schemas](assets/cover.png)

**v0.1.0** · metadata snapshot **2026-11-26** (`2026-11-26-review`, collected `2026-11-26T11:47:30+00:00`)

This repository stores warehouse metadata. It does not contain blockchain transaction history.

The figures below are computed from the published CSV tables by [`python -m atlas.public_stats`](src/atlas/public_stats.py).

## Results

| | |
| --- | ---: |
| [37 registered blockchains](catalog/index.md) | 30 modeled blockchains |
| [104 dataset identifiers](data/snapshots/2026-11-26-review/dwd/dwd_datasets.csv) | 53 accessible dataset entries |
| [523 table and view entries](data/snapshots/2026-11-26-review/dwd/dwd_tables.csv) | 506 logical objects |
| [11,911 field paths](data/snapshots/2026-11-26-review/dwd/dwd_columns.csv) | 316 strict schemas |
| [30 blockchain data models](catalog/models/index.md) | 12 warehouse design patterns |
| [19 empirical pattern examples](catalog/patterns/index.md) | |

Registration is not coverage. Seven registered chains have no readable table metadata in this snapshot: 0G, Aleo, Base, Celo, Kusama, MANTRA, and Polkadot. Forty-nine dataset identifiers are unavailable and two are metadata-only.

## Chains

Modeled chains have a data model built from readable tables: Algorand, Aptos, Arbitrum, Avalanche, Band Protocol, Bitcoin, Bitcoin Cash, Cronos, Dash, Dogecoin, Ethereum, Ethereum Classic, Fantom, Hedera, IoTeX, Klaytn / Kaia, Litecoin, MultiversX, NEAR, Optimism, Polygon, Solana, Stellar, Sui, Tezos, Theta, TRON, XRP Ledger, Zcash, and Zilliqa.

The chain index lists every registered identifier, including the ones that could not be read: [catalog/index.md](catalog/index.md).

## Catalog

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

## Figures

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

The preview PNGs use a white background so the figures stay readable on a dark page. Editable SVG and DOT files are kept beside them.

## Findings

Computed from `dws_schema_similarity.csv` unless noted.

- 29 dataset pairs score 1.000 on table names, field types, nesting, and physical design.
- Bitcoin Cash, Dash, Dogecoin, Litecoin, and Zcash match one another on those four scores. Bitcoin against Zcash does not: nesting score 0.952, physical-design score 0.500.
- The Google Analytics datasets for Arbitrum, Avalanche, Cronos, Optimism, and Polygon match across chains. A second pair matches the Ethereum Goerli analytics dataset with Fantom Opera. That pair does not describe every Ethereum publication.
- Polygon is published both as `crypto_polygon` and as `goog_blockchain_polygon_mainnet_us`. Their table-name score is 0.300 and their field-type score is 0.496.
- Alias rules in `dws_object_identity.csv` reduce 523 table and view entries to 506 logical objects. Strict fingerprints on the table file distinguish 316 strict schemas.
- Twelve warehouse patterns were checked against nineteen empirical pattern examples. The clustering cut and the four feature variants are described in [METHODOLOGY.md](METHODOLOGY.md).

## Warehouse patterns

| Pattern | What it separates or preserves |
| --- | --- |
| [parent-child](catalog/patterns/parent-child.md) | Parent transaction and child records |
| [nested-array](catalog/patterns/nested-array.md) | Repeated `ARRAY` and `STRUCT` values |
| [nested-flat](catalog/patterns/nested-flat.md) | Nested storage with a flat access table |
| [execution-separation](catalog/patterns/execution-separation.md) | Transaction and execution result |
| [decode-events](catalog/patterns/decode-events.md) | Raw logs and decoded events |
| [state-changes](catalog/patterns/state-changes.md) | Current state and changes |
| [versions](catalog/patterns/versions.md) | Parallel versions kept for readers |
| [address-access](catalog/patterns/address-access.md) | Address-oriented access tables |
| [partition-cluster](catalog/patterns/partition-cluster.md) | Time partitioning and clustering |
| [materialized-access](catalog/patterns/materialized-access.md) | Materialized access paths |
| [precise-amount](catalog/patterns/precise-amount.md) | Exact integer amounts and a scaled reading |
| [shared-schema](catalog/patterns/shared-schema.md) | One published schema reused across chains |

## Use the data

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -e .
python -m unittest discover -s tests -v
python -m atlas.public_stats
```

Table layout and the withheld files are documented in [data/README.md](data/README.md). CSV, JSON, and Parquet copies of each normalized table contain the same rows.

A fresh collection uses your own Application Default Credentials and is not required to read this snapshot:

```bash
./scripts/atlas run --date "$(date -u +%F)"
```

The command reads metadata. It does not download chain history. Do not commit credentials.

## Method

Discovery starts from a fixed list of public projects and documentation URLs. Readable datasets are normalized to field paths and fingerprints. Identity collapse requires a linked source or an exact view projection. Similarity, clustering, and the chain models are computed from those tables.

The full account is in [METHODOLOGY.md](METHODOLOGY.md). Acceptance of the sealed snapshot is in [reports/acceptance_v0.1.md](reports/acceptance_v0.1.md).

## Sources and license

Providers, collection time, and redistribution limits are in [DATA_SOURCES.md](DATA_SOURCES.md).

Code is MIT. Original writing and original diagrams are CC BY 4.0. Publisher field descriptions, dataset descriptions, and view SQL are not SlowMoonShip content. See [LICENSE](LICENSE).

This project is an independent research initiative and is not affiliated with or endorsed by Google Cloud or the blockchain projects included in the atlas.

## Roadmap

- [x] Google BigQuery blockchain schema catalog
- [x] Cross-chain schema comparison
- [x] Blockchain data models
- [x] Data warehouse design patterns
- [ ] Additional blockchain data providers
- [ ] Cross-platform schema comparison
- [ ] Historical schema evolution tracking
- [ ] Interactive schema explorer

The unchecked items are directions, not scheduled releases.

## SlowMoonShip

SlowMoonShip publishes independent data research. Blockchain Schema Atlas is one of those projects. The snapshot can be checked without a SlowMoonShip account, and corrections should cite a public dataset identifier.
