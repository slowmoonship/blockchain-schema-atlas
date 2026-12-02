# Data sources

Snapshot `2026-11-26-review`, collected at `2026-11-26T11:47:30+00:00`.

The atlas records metadata about public warehouse datasets. It does not republish blockchain transaction history. Every dataset identifier, provider, source URL, and access result is in [`data/snapshots/2026-11-26-review/dwd/dwd_datasets.csv`](data/snapshots/2026-11-26-review/dwd/dwd_datasets.csv). Discovery URLs are in [`config/discovery.json`](config/discovery.json).

This project is an independent research initiative and is not affiliated with or endorsed by Google Cloud or the blockchain projects included in the atlas.

## What was collected

For each identifier the collector stored whether the BigQuery metadata API returned the dataset, and for readable datasets the table list and table schema. Field descriptions and view SQL in the normalized tables are publisher text returned by that API. SlowMoonShip does not claim copyright in those strings.

Numeric project IDs in the registry, such as Analytics Hub source projects, are public dataset identifiers. They are not credentials.

## Providers with at least one accessible dataset

| Provider | Role in this snapshot |
| --- | --- |
| Google Cloud | Google-managed blockchain analytics datasets |
| Google Public Dataset Program | Public-catalog copies and historical public datasets |
| Blockchain ETL / community | Community ETL datasets hosted for public query |
| Community (Google public catalog) | Community datasets listed in the public catalog |
| Stellar Development Foundation | Hubble ledger, view, and dbt datasets |
| Classix | Ethereum Classic publication |
| ENS Labs | ENS dataset in `web3-publicgoods` |
| Flashbots | Mempool dataset in `web3-publicgoods` |
| Hedera ETL | Hedera mainnet dataset |
| Nodely | Algorand daily public dataset |
| Solana community | Solana sandbox mirror |
| XRP Ledger community | XRP Ledger history dataset |

Other registered providers, including Base, Nansen, Tektonic Labs, Colorful Notion, and Aleo / Google Cloud, appear in the registry without a readable table list in this snapshot. Their identifiers are kept so absence is visible.

The dataset description for `nodely-data-pub.algorand_mainnet_daily` includes Nodely's own public sales contact. That sentence is publisher text. Dataset ACL entries from other responses were not published.

## Known terms

Google's public-dataset documentation allows analysis through BigQuery. It does not grant a general license to redistribute the underlying row data, and this release does not contain those rows.

https://docs.cloud.google.com/bigquery/public-data

Individual datasets are published by the providers above under their own terms. Where a provider states a license, that statement controls the provider's content. This repository does not add a license to publisher descriptions, view SQL, or schema text.

Original code in this repository is MIT. Original narrative, model diagrams, and derived measurements are CC BY 4.0. See `LICENSE`.

## Withheld

| Material | Reason |
| --- | --- |
| `datasets.get` responses | ACL entries include personal and service-account emails |
| `ods/discovery/*.gz` | Scraped documentation and Marketplace HTML; redistribution was not confirmed |
| Working snapshot `2026-11-26` | Superseded by the sealed review snapshot; its SQL job journal is an operational log |
| `publication/` duplicate tree | The same catalog, diagram, and report files are stored at the repository root |

The collection program can rebuild a private raw archive with the operator's own credentials. The public files are enough to recompute the published counts, similarity table, clusters, and model cards.

## Dune data architecture sources

The reviewed Dune snapshot is dated `2026-12-01T08:16:04Z`. The [official Data Catalog](https://docs.dune.com/data-catalog/overview) supports the documented-relation counts. The [pinned Spellbook source](https://github.com/duneanalytics/spellbook/tree/7b03f9a6c903374db96e758ede97b3ab6524cfc5) supports static model, declaration and dependency analysis. No production tables were verified.

Spellbook 3.0.0 is attributed to **Dune Analytics AS** and is source-available under **Business Source License 1.1**. The [pinned license](https://github.com/duneanalytics/spellbook/blob/7b03f9a6c903374db96e758ede97b3ab6524cfc5/LICENSE) states a 2027-03-03 Change Date and GPL-3.0-or-later Change License. Source access and reuse have separate conditions. The [publication review](reports/dune_publication_review.md) gives the attribution and scope.

The public Dune data consists of [twelve aggregate measurements](data/dune/summary.json). The [access study](reports/dune_accessibility_2026-12-01.md) cites official pricing, quota and entitlement pages checked on 2026-12-01.

## V0.3 independent modeling sources

The audited sample was drawn from the BigQuery public datasets `crypto_bitcoin`, `goog_blockchain_ethereum_mainnet_us` and `crypto_solana_mainnet_us`. Independent comparison used mempool.space for BTC, PublicNode and Blockscout for ETH, and the official Solana mainnet RPC. Dune V0.2 documentation informed conceptual comparison. None of these services supplies the public synthetic inputs. [BigQuery public datasets](https://cloud.google.com/bigquery/public-data) · [Bitcoin REST](https://mempool.space/docs/api/rest) · [PublicNode](https://ethereum.publicnode.com/) · [Blockscout](https://docs.blockscout.com/devs/blockscout-api) · [Solana RPC](https://solana.com/developers/docs/references/clusters)

V0.3 publishes original synthetic input and result examples, original code, reviewed aggregate measurements and scoped model statuses. The package excludes Dune field extracts, third-party metadata and responses, raw live transaction data and full job logs. Public access to a service or ledger does not grant redistribution rights to its publisher's database or response format. See [the public evidence scope](reports/independent_onchain_modeling.md#5-reproduction-and-limits) and [license](LICENSE).
