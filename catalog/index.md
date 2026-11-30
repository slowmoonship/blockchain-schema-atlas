# SlowMoonShip 区块链数据结构图谱 V0.1

元数据快照 UTC **2026-11-26-review**。数量按完整 BigQuery 标识计算，候选与别名单列。

[研究报告](../reports/schema_atlas_v0.1.md) · [数据字典与主键](data_dictionary.md) · [图表索引](../diagrams/index.md)

## 0G

[0G 数据字典](chains/0g.md)

| BigQuery 数据集 | 网络 | 维护分类 | 生命周期 | 可访问性 | 验证 | 表 | 顶层字段 | 字段路径 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `bigquery-public-data.0g_mainnet` | Mainnet / mainnet | GOOGLE_CATALOG | UNKNOWN | UNAVAILABLE | DOCUMENT_OR_DISCOVERY_CANDIDATE | 0 | 0 | 0 |

## Aleo

[Aleo 数据字典](chains/aleo.md)

| BigQuery 数据集 | 网络 | 维护分类 | 生命周期 | 可访问性 | 验证 | 表 | 顶层字段 | 字段路径 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `871317139806.crypto_aleo_mainnet` | Mainnet / mainnet | THIRD_PARTY | UNKNOWN | UNAVAILABLE | DOCUMENT_OR_DISCOVERY_CANDIDATE | 0 | 0 | 0 |
| `bigquery-public-data.aleo_blockchain` | Mainnet / mainnet | GOOGLE_CATALOG | UNKNOWN | UNAVAILABLE | DOCUMENT_OR_DISCOVERY_CANDIDATE | 0 | 0 | 0 |

## Algorand

[Algorand 数据字典](chains/algorand.md)

| BigQuery 数据集 | 网络 | 维护分类 | 生命周期 | 可访问性 | 验证 | 表 | 顶层字段 | 字段路径 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `nodely-data-pub.algorand_mainnet_daily` | Mainnet / mainnet | THIRD_PARTY | UNKNOWN | ACCESSIBLE | API_CONFIRMED | 10 | 192 | 200 |

## Aptos

[Aptos 数据字典](chains/aptos.md)

| BigQuery 数据集 | 网络 | 维护分类 | 生命周期 | 可访问性 | 验证 | 表 | 顶层字段 | 字段路径 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `bigquery-public-data.crypto_aptos_mainnet_us` | Mainnet / mainnet | THIRD_PARTY_GOOGLE_HOSTED | UNKNOWN | ACCESSIBLE | API_CONFIRMED | 8 | 109 | 188 |
| `bigquery-public-data.crypto_aptos_testnet_us` | Testnet / testnet | THIRD_PARTY_GOOGLE_HOSTED | UNKNOWN | ACCESSIBLE | API_CONFIRMED | 8 | 109 | 188 |

## Arbitrum

[Arbitrum 数据字典](chains/arbitrum.md)

| BigQuery 数据集 | 网络 | 维护分类 | 生命周期 | 可访问性 | 验证 | 表 | 顶层字段 | 字段路径 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `938420344946.arbitrum_one_eu` | Mainnet / one | UNKNOWN | DEPRECATED_STOPPED | UNAVAILABLE | DOCUMENT_OR_DISCOVERY_CANDIDATE | 0 | 0 | 0 |
| `938420344946.arbitrum_one_us` | Mainnet / one | UNKNOWN | DEPRECATED_STOPPED | UNAVAILABLE | DOCUMENT_OR_DISCOVERY_CANDIDATE | 0 | 0 | 0 |
| `bigquery-public-data.goog_blockchain_arbitrum_one_us` | Mainnet / one | GOOGLE_MANAGED | ACTIVE_DOCUMENTED | ACCESSIBLE | API_CONFIRMED | 5 | 72 | 88 |
| `goog-blockchain.arbitrum_one_eu` | Mainnet / one | GOOGLE_MANAGED | DEPRECATED_STOPPED | UNAVAILABLE | HISTORICAL_IDENTIFIER_PROBE | 0 | 0 | 0 |
| `goog-blockchain.arbitrum_one_us` | Mainnet / one | GOOGLE_MANAGED | DEPRECATED_STOPPED | UNAVAILABLE | DOCUMENT_OR_DISCOVERY_CANDIDATE | 0 | 0 | 0 |

## Avalanche

[Avalanche 数据字典](chains/avalanche.md)

| BigQuery 数据集 | 网络 | 维护分类 | 生命周期 | 可访问性 | 验证 | 表 | 顶层字段 | 字段路径 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `938420344946.avalanche_contract_chain_eu` | Mainnet / contract_chain | UNKNOWN | DEPRECATED_STOPPED | UNAVAILABLE | DOCUMENT_OR_DISCOVERY_CANDIDATE | 0 | 0 | 0 |
| `938420344946.avalanche_contract_chain_us` | Mainnet / contract_chain | UNKNOWN | DEPRECATED_STOPPED | UNAVAILABLE | DOCUMENT_OR_DISCOVERY_CANDIDATE | 0 | 0 | 0 |
| `bigquery-public-data.crypto_avalanche` | Mainnet / mainnet | GOOGLE_CATALOG | UNKNOWN | UNAVAILABLE | DOCUMENT_OR_DISCOVERY_CANDIDATE | 0 | 0 | 0 |
| `bigquery-public-data.goog_blockchain_avalanche_contract_chain_us` | Mainnet / contract_chain | GOOGLE_MANAGED | ACTIVE_DOCUMENTED | ACCESSIBLE | API_CONFIRMED | 5 | 72 | 88 |
| `goog-blockchain.avalanche_contract_chain_eu` | Mainnet / contract_chain | GOOGLE_MANAGED | DEPRECATED_STOPPED | UNAVAILABLE | HISTORICAL_IDENTIFIER_PROBE | 0 | 0 | 0 |
| `goog-blockchain.avalanche_contract_chain_us` | Mainnet / contract_chain | GOOGLE_MANAGED | DEPRECATED_STOPPED | UNAVAILABLE | DOCUMENT_OR_DISCOVERY_CANDIDATE | 0 | 0 | 0 |

## Band Protocol

[Band Protocol 数据字典](chains/band.md)

| BigQuery 数据集 | 网络 | 维护分类 | 生命周期 | 可访问性 | 验证 | 表 | 顶层字段 | 字段路径 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `bigquery-public-data.crypto_band` | Mainnet / mainnet | GOOGLE_CATALOG | STALE_METADATA_365D | ACCESSIBLE | API_CONFIRMED | 7 | 80 | 261 |
| `public-data-finance.crypto_band` | Mainnet / mainnet | THIRD_PARTY | STALE_METADATA_365D | ACCESSIBLE | API_CONFIRMED | 7 | 80 | 261 |

## Base

[Base 数据字典](chains/base.md)

| BigQuery 数据集 | 网络 | 维护分类 | 生命周期 | 可访问性 | 验证 | 表 | 顶层字段 | 字段路径 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `1035301635708.tektonic_x402` | Mainnet / mainnet | THIRD_PARTY | UNKNOWN | UNAVAILABLE | DOCUMENT_OR_DISCOVERY_CANDIDATE | 0 | 0 | 0 |
| `base-data-pdp.base_mainnet` | Mainnet / mainnet | THIRD_PARTY | UNKNOWN | UNAVAILABLE | DOCUMENT_OR_DISCOVERY_CANDIDATE | 0 | 0 | 0 |
| `web3-publicgoods.tektonic_x402` | Mainnet / mainnet | THIRD_PARTY | UNKNOWN | UNAVAILABLE | DOCUMENT_OR_DISCOVERY_CANDIDATE | 0 | 0 | 0 |

## Bitcoin

[Bitcoin 数据字典](chains/bitcoin.md)

| BigQuery 数据集 | 网络 | 维护分类 | 生命周期 | 可访问性 | 验证 | 表 | 顶层字段 | 字段路径 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `bigquery-public-data.bitcoin_blockchain` | Mainnet / mainnet | GOOGLE_CATALOG | MIGRATED_LEGACY | ACCESSIBLE | API_CONFIRMED | 2 | 22 | 49 |
| `bigquery-public-data.crypto_bitcoin` | Mainnet / mainnet | GOOGLE_MANAGED | UNKNOWN | ACCESSIBLE | API_CONFIRMED | 4 | 55 | 72 |

## Bitcoin Cash

[Bitcoin Cash 数据字典](chains/bitcoin_cash.md)

| BigQuery 数据集 | 网络 | 维护分类 | 生命周期 | 可访问性 | 验证 | 表 | 顶层字段 | 字段路径 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `bigquery-public-data.crypto_bitcoin_cash` | Mainnet / mainnet | GOOGLE_CATALOG | STALE_METADATA_365D | ACCESSIBLE | API_CONFIRMED | 4 | 55 | 72 |

## Celo

[Celo 数据字典](chains/celo.md)

| BigQuery 数据集 | 网络 | 维护分类 | 生命周期 | 可访问性 | 验证 | 表 | 顶层字段 | 字段路径 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `nansen-public-data.crypto_celo` | Mainnet / mainnet | THIRD_PARTY | UNKNOWN | UNAVAILABLE | DOCUMENT_OR_DISCOVERY_CANDIDATE | 0 | 0 | 0 |

## Cronos

[Cronos 数据字典](chains/cronos.md)

| BigQuery 数据集 | 网络 | 维护分类 | 生命周期 | 可访问性 | 验证 | 表 | 顶层字段 | 字段路径 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `938420344946.cronos_mainnet_eu` | Mainnet / mainnet | UNKNOWN | DEPRECATED_STOPPED | UNAVAILABLE | DOCUMENT_OR_DISCOVERY_CANDIDATE | 0 | 0 | 0 |
| `938420344946.cronos_mainnet_us` | Mainnet / mainnet | UNKNOWN | DEPRECATED_STOPPED | UNAVAILABLE | DOCUMENT_OR_DISCOVERY_CANDIDATE | 0 | 0 | 0 |
| `bigquery-public-data.goog_blockchain_cronos_mainnet_us` | Mainnet / mainnet | GOOGLE_MANAGED | ACTIVE_DOCUMENTED | ACCESSIBLE | API_CONFIRMED | 5 | 72 | 88 |
| `goog-blockchain.cronos_mainnet_eu` | Mainnet / mainnet | GOOGLE_MANAGED | DEPRECATED_STOPPED | UNAVAILABLE | HISTORICAL_IDENTIFIER_PROBE | 0 | 0 | 0 |
| `goog-blockchain.cronos_mainnet_us` | Mainnet / mainnet | GOOGLE_MANAGED | DEPRECATED_STOPPED | UNAVAILABLE | DOCUMENT_OR_DISCOVERY_CANDIDATE | 0 | 0 | 0 |

## Dash

[Dash 数据字典](chains/dash.md)

| BigQuery 数据集 | 网络 | 维护分类 | 生命周期 | 可访问性 | 验证 | 表 | 顶层字段 | 字段路径 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `bigquery-public-data.crypto_dash` | Mainnet / mainnet | GOOGLE_CATALOG | STALE_METADATA_365D | ACCESSIBLE | API_CONFIRMED | 4 | 55 | 72 |

## Dogecoin

[Dogecoin 数据字典](chains/dogecoin.md)

| BigQuery 数据集 | 网络 | 维护分类 | 生命周期 | 可访问性 | 验证 | 表 | 顶层字段 | 字段路径 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `bigquery-public-data.crypto_dogecoin` | Mainnet / mainnet | GOOGLE_CATALOG | STALE_METADATA_365D | ACCESSIBLE | API_CONFIRMED | 4 | 55 | 72 |

## Ethereum

[Ethereum 数据字典](chains/ethereum.md)

| BigQuery 数据集 | 网络 | 维护分类 | 生命周期 | 可访问性 | 验证 | 表 | 顶层字段 | 字段路径 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `938420344946.ethereum_goerli_eu` | Testnet / goerli | UNKNOWN | DEPRECATED_STOPPED | UNAVAILABLE | DOCUMENT_OR_DISCOVERY_CANDIDATE | 0 | 0 | 0 |
| `938420344946.ethereum_goerli_us` | Testnet / goerli | UNKNOWN | DEPRECATED_STOPPED | UNAVAILABLE | DOCUMENT_OR_DISCOVERY_CANDIDATE | 0 | 0 | 0 |
| `938420344946.ethereum_mainnet_eu` | Mainnet / mainnet | UNKNOWN | DEPRECATED_STOPPED | UNAVAILABLE | DOCUMENT_OR_DISCOVERY_CANDIDATE | 0 | 0 | 0 |
| `938420344946.ethereum_mainnet_us` | Mainnet / mainnet | UNKNOWN | DEPRECATED_STOPPED | UNAVAILABLE | DOCUMENT_OR_DISCOVERY_CANDIDATE | 0 | 0 | 0 |
| `bigquery-public-data.blockchain_analytics_ethereum_mainnet_us` | Mainnet / mainnet | GOOGLE_MANAGED | UNKNOWN | ACCESSIBLE | API_CONFIRMED | 12 | 178 | 207 |
| `bigquery-public-data.crypto_ethereum` | Mainnet / mainnet | GOOGLE_MANAGED | UNKNOWN | ACCESSIBLE | API_CONFIRMED | 11 | 145 | 149 |
| `bigquery-public-data.ethereum_blockchain` | Mainnet / mainnet | GOOGLE_CATALOG | MIGRATED_LEGACY | ACCESSIBLE | API_CONFIRMED | 14 | 176 | 176 |
| `bigquery-public-data.goog_blockchain_ethereum_goerli_us` | Testnet / goerli | GOOGLE_MANAGED | DEPRECATED_NO_REPLACEMENT | ACCESSIBLE | API_CONFIRMED | 5 | 72 | 88 |
| `bigquery-public-data.goog_blockchain_ethereum_mainnet_us` | Mainnet / mainnet | GOOGLE_MANAGED | ACTIVE_DOCUMENTED | ACCESSIBLE | API_CONFIRMED | 12 | 178 | 207 |
| `goog-blockchain.ethereum_goerli_eu` | Testnet / goerli | GOOGLE_MANAGED | DEPRECATED_STOPPED | UNAVAILABLE | HISTORICAL_IDENTIFIER_PROBE | 0 | 0 | 0 |
| `goog-blockchain.ethereum_goerli_us` | Testnet / goerli | GOOGLE_MANAGED | DEPRECATED_STOPPED | UNAVAILABLE | DOCUMENT_OR_DISCOVERY_CANDIDATE | 0 | 0 | 0 |
| `goog-blockchain.ethereum_mainnet_eu` | Mainnet / mainnet | GOOGLE_MANAGED | DEPRECATED_STOPPED | UNAVAILABLE | HISTORICAL_IDENTIFIER_PROBE | 0 | 0 | 0 |
| `goog-blockchain.ethereum_mainnet_us` | Mainnet / mainnet | GOOGLE_MANAGED | DEPRECATED_STOPPED | UNAVAILABLE | DOCUMENT_OR_DISCOVERY_CANDIDATE | 0 | 0 | 0 |
| `lakehouse-public-data.crypto_ethereum` | Mainnet / mainnet | GOOGLE_CATALOG | UNKNOWN | UNAVAILABLE | DOCUMENT_OR_DISCOVERY_CANDIDATE | 0 | 0 | 0 |
| `public-data-finance.crypto_ethereum2` | Mainnet / mainnet | THIRD_PARTY | UNKNOWN | ACCESSIBLE | API_CONFIRMED | 5 | 61 | 107 |
| `public-data-finance.crypto_ethereum2_medalla` | Testnet / medalla | THIRD_PARTY | STALE_METADATA_365D | ACCESSIBLE | API_CONFIRMED | 3 | 35 | 81 |
| `public-data-finance.crypto_ethereum_kovan` | Testnet / kovan | THIRD_PARTY | STALE_METADATA_365D | ACCESSIBLE | API_CONFIRMED | 8 | 96 | 96 |
| `web3-publicgoods.ens` | Mainnet / mainnet | THIRD_PARTY | UNKNOWN | ACCESSIBLE | API_CONFIRMED | 72 | 624 | 646 |
| `web3-publicgoods.mempool_dumpster` | Mainnet / mainnet | THIRD_PARTY | UNKNOWN | ACCESSIBLE | API_CONFIRMED | 1 | 18 | 18 |

## Ethereum Classic

[Ethereum Classic 数据字典](chains/ethereum_classic.md)

| BigQuery 数据集 | 网络 | 维护分类 | 生命周期 | 可访问性 | 验证 | 表 | 顶层字段 | 字段路径 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `bigquery-public-data.crypto_ethereum_classic` | Mainnet / mainnet | GOOGLE_CATALOG | STALE_METADATA_365D | ACCESSIBLE | API_CONFIRMED | 8 | 91 | 91 |
| `classix-etc-data.crypto_ethereum_classic` | Mainnet / mainnet | THIRD_PARTY | UNKNOWN | ACCESSIBLE | API_CONFIRMED | 8 | 104 | 108 |

## Fantom

[Fantom 数据字典](chains/fantom.md)

| BigQuery 数据集 | 网络 | 维护分类 | 生命周期 | 可访问性 | 验证 | 表 | 顶层字段 | 字段路径 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `938420344946.fantom_opera_eu` | Mainnet / opera | UNKNOWN | DEPRECATED_STOPPED | UNAVAILABLE | DOCUMENT_OR_DISCOVERY_CANDIDATE | 0 | 0 | 0 |
| `938420344946.fantom_opera_us` | Mainnet / opera | UNKNOWN | DEPRECATED_STOPPED | UNAVAILABLE | DOCUMENT_OR_DISCOVERY_CANDIDATE | 0 | 0 | 0 |
| `bigquery-public-data.goog_blockchain_fantom_opera_us` | Mainnet / opera | GOOGLE_MANAGED | DEPRECATED_NO_REPLACEMENT | ACCESSIBLE | API_CONFIRMED | 5 | 72 | 88 |
| `goog-blockchain.fantom_opera_eu` | Mainnet / opera | GOOGLE_MANAGED | DEPRECATED_STOPPED | UNAVAILABLE | HISTORICAL_IDENTIFIER_PROBE | 0 | 0 | 0 |
| `goog-blockchain.fantom_opera_us` | Mainnet / opera | GOOGLE_MANAGED | DEPRECATED_STOPPED | UNAVAILABLE | HISTORICAL_IDENTIFIER_PROBE | 0 | 0 | 0 |
| `nansen-public-data.crypto_fantom` | Mainnet / mainnet | THIRD_PARTY | UNKNOWN | UNAVAILABLE | DOCUMENT_OR_DISCOVERY_CANDIDATE | 0 | 0 | 0 |

## Hedera

[Hedera 数据字典](chains/hedera.md)

| BigQuery 数据集 | 网络 | 维护分类 | 生命周期 | 可访问性 | 验证 | 表 | 顶层字段 | 字段路径 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `hedera-etl.mainnet` | Mainnet / mainnet | THIRD_PARTY | STALE_METADATA_365D | ACCESSIBLE | API_CONFIRMED | 4 | 14 | 91 |

## IoTeX

[IoTeX 数据字典](chains/iotex.md)

| BigQuery 数据集 | 网络 | 维护分类 | 生命周期 | 可访问性 | 验证 | 表 | 顶层字段 | 字段路径 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `bigquery-public-data.crypto_iotex` | Mainnet / mainnet | GOOGLE_CATALOG | STALE_METADATA_365D | ACCESSIBLE | API_CONFIRMED | 6 | 72 | 176 |
| `public-data-finance.crypto_iotex` | Mainnet / mainnet | THIRD_PARTY | STALE_METADATA_365D | ACCESSIBLE | API_CONFIRMED | 6 | 72 | 176 |

## Klaytn / Kaia

[Klaytn / Kaia 数据字典](chains/klaytn.md)

| BigQuery 数据集 | 网络 | 维护分类 | 生命周期 | 可访问性 | 验证 | 表 | 顶层字段 | 字段路径 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `public-data-finance.crypto_klaytn` | Mainnet / mainnet | THIRD_PARTY | STALE_METADATA_365D | ACCESSIBLE | API_CONFIRMED | 8 | 160 | 187 |

## Kusama

[Kusama 数据字典](chains/kusama.md)

| BigQuery 数据集 | 网络 | 维护分类 | 生命周期 | 可访问性 | 验证 | 表 | 顶层字段 | 字段路径 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `bigquery-public-data.crypto_kusama` | Other / canary | THIRD_PARTY_GOOGLE_HOSTED | UNKNOWN | METADATA_ONLY | API_CONFIRMED | 0 | 0 | 0 |

## Litecoin

[Litecoin 数据字典](chains/litecoin.md)

| BigQuery 数据集 | 网络 | 维护分类 | 生命周期 | 可访问性 | 验证 | 表 | 顶层字段 | 字段路径 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `bigquery-public-data.crypto_litecoin` | Mainnet / mainnet | GOOGLE_CATALOG | UNKNOWN | ACCESSIBLE | API_CONFIRMED | 4 | 55 | 72 |

## MANTRA

[MANTRA 数据字典](chains/mantra.md)

| BigQuery 数据集 | 网络 | 维护分类 | 生命周期 | 可访问性 | 验证 | 表 | 顶层字段 | 字段路径 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `bigquery-public-data.mantra_mainnet` | Mainnet / mainnet | GOOGLE_CATALOG | UNKNOWN | UNAVAILABLE | DOCUMENT_OR_DISCOVERY_CANDIDATE | 0 | 0 | 0 |

## MultiversX

[MultiversX 数据字典](chains/multiversx.md)

| BigQuery 数据集 | 网络 | 维护分类 | 生命周期 | 可访问性 | 验证 | 表 | 顶层字段 | 字段路径 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `bigquery-public-data.crypto_multiversx_mainnet_eu` | Mainnet / mainnet | GOOGLE_CATALOG | UNKNOWN | ACCESSIBLE | API_CONFIRMED | 18 | 365 | 484 |

## NEAR

[NEAR 数据字典](chains/near.md)

| BigQuery 数据集 | 网络 | 维护分类 | 生命周期 | 可访问性 | 验证 | 表 | 顶层字段 | 字段路径 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `bigquery-public-data.crypto_near_mainnet` | Mainnet / mainnet | GOOGLE_CATALOG | UNKNOWN | UNAVAILABLE | DOCUMENT_OR_DISCOVERY_CANDIDATE | 0 | 0 | 0 |
| `bigquery-public-data.crypto_near_mainnet_us` | Mainnet / mainnet | GOOGLE_CATALOG | UNKNOWN | ACCESSIBLE | API_CONFIRMED | 16 | 191 | 195 |

## Optimism

[Optimism 数据字典](chains/optimism.md)

| BigQuery 数据集 | 网络 | 维护分类 | 生命周期 | 可访问性 | 验证 | 表 | 顶层字段 | 字段路径 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `938420344946.optimism_mainnet_eu` | Mainnet / mainnet | UNKNOWN | DEPRECATED_STOPPED | UNAVAILABLE | DOCUMENT_OR_DISCOVERY_CANDIDATE | 0 | 0 | 0 |
| `938420344946.optimism_mainnet_us` | Mainnet / mainnet | UNKNOWN | DEPRECATED_STOPPED | UNAVAILABLE | DOCUMENT_OR_DISCOVERY_CANDIDATE | 0 | 0 | 0 |
| `bigquery-public-data.goog_blockchain_optimism_mainnet_us` | Mainnet / mainnet | GOOGLE_MANAGED | ACTIVE_DOCUMENTED | ACCESSIBLE | API_CONFIRMED | 5 | 72 | 88 |
| `goog-blockchain.optimism_mainnet_eu` | Mainnet / mainnet | GOOGLE_MANAGED | DEPRECATED_STOPPED | UNAVAILABLE | HISTORICAL_IDENTIFIER_PROBE | 0 | 0 | 0 |
| `goog-blockchain.optimism_mainnet_us` | Mainnet / mainnet | GOOGLE_MANAGED | DEPRECATED_STOPPED | UNAVAILABLE | DOCUMENT_OR_DISCOVERY_CANDIDATE | 0 | 0 | 0 |

## Polkadot

[Polkadot 数据字典](chains/polkadot.md)

| BigQuery 数据集 | 网络 | 维护分类 | 生命周期 | 可访问性 | 验证 | 表 | 顶层字段 | 字段路径 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `bigquery-public-data.crypto_polkadot` | Mainnet / mainnet | THIRD_PARTY_GOOGLE_HOSTED | UNKNOWN | METADATA_ONLY | API_CONFIRMED | 0 | 0 | 0 |

## Polygon

[Polygon 数据字典](chains/polygon.md)

| BigQuery 数据集 | 网络 | 维护分类 | 生命周期 | 可访问性 | 验证 | 表 | 顶层字段 | 字段路径 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `938420344946.polygon_mainnet_eu` | Mainnet / mainnet | UNKNOWN | DEPRECATED_STOPPED | UNAVAILABLE | DOCUMENT_OR_DISCOVERY_CANDIDATE | 0 | 0 | 0 |
| `938420344946.polygon_mainnet_us` | Mainnet / mainnet | UNKNOWN | DEPRECATED_STOPPED | UNAVAILABLE | DOCUMENT_OR_DISCOVERY_CANDIDATE | 0 | 0 | 0 |
| `bigquery-public-data.crypto_polygon` | Mainnet / mainnet | GOOGLE_CATALOG | STALE_METADATA_365D | ACCESSIBLE | API_CONFIRMED | 8 | 99 | 99 |
| `bigquery-public-data.crypto_polygon_mumbai` | Testnet / mumbai | GOOGLE_CATALOG | UNKNOWN | UNAVAILABLE | DOCUMENT_OR_DISCOVERY_CANDIDATE | 0 | 0 | 0 |
| `bigquery-public-data.goog_blockchain_polygon_mainnet_us` | Mainnet / mainnet | GOOGLE_MANAGED | ACTIVE_DOCUMENTED | ACCESSIBLE | API_CONFIRMED | 5 | 72 | 88 |
| `goog-blockchain.polygon_mainnet_eu` | Mainnet / mainnet | GOOGLE_MANAGED | DEPRECATED_STOPPED | UNAVAILABLE | HISTORICAL_IDENTIFIER_PROBE | 0 | 0 | 0 |
| `goog-blockchain.polygon_mainnet_us` | Mainnet / mainnet | GOOGLE_MANAGED | DEPRECATED_STOPPED | UNAVAILABLE | DOCUMENT_OR_DISCOVERY_CANDIDATE | 0 | 0 | 0 |
| `public-data-finance.crypto_polygon` | Mainnet / mainnet | THIRD_PARTY | DEPRECATED | ACCESSIBLE | API_CONFIRMED | 8 | 99 | 99 |

## Solana

[Solana 数据字典](chains/solana.md)

| BigQuery 数据集 | 网络 | 维护分类 | 生命周期 | 可访问性 | 验证 | 表 | 顶层字段 | 字段路径 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `bigquery-public-data.crypto_solana_mainnet_us` | Mainnet / mainnet | THIRD_PARTY_GOOGLE_HOSTED | UNKNOWN | ACCESSIBLE | API_CONFIRMED | 8 | 106 | 141 |
| `solana-data-sandbox.crypto_solana_mainnet_us` | Mainnet / mainnet | THIRD_PARTY | UNKNOWN | ACCESSIBLE | API_CONFIRMED | 8 | 106 | 141 |

## Stellar

[Stellar 数据字典](chains/stellar.md)

| BigQuery 数据集 | 网络 | 维护分类 | 生命周期 | 可访问性 | 验证 | 表 | 顶层字段 | 字段路径 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `crypto-stellar.crypto_stellar` | Mainnet / mainnet | THIRD_PARTY | UNKNOWN | ACCESSIBLE | API_CONFIRMED | 40 | 1107 | 2115 |
| `crypto-stellar.crypto_stellar_dbt` | Mainnet / mainnet | THIRD_PARTY | UNKNOWN | ACCESSIBLE | API_CONFIRMED | 25 | 782 | 969 |
| `crypto-stellar.crypto_stellar_views` | Mainnet / mainnet | THIRD_PARTY | UNKNOWN | ACCESSIBLE | API_CONFIRMED | 21 | 623 | 1173 |
| `crypto-stellar.snapshots` | Mainnet / mainnet | THIRD_PARTY | UNKNOWN | ACCESSIBLE | API_CONFIRMED | 9 | 167 | 167 |

## Sui

[Sui 数据字典](chains/sui.md)

| BigQuery 数据集 | 网络 | 维护分类 | 生命周期 | 可访问性 | 验证 | 表 | 顶层字段 | 字段路径 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `bigquery-public-data.crypto_sui_mainnet_us` | Mainnet / mainnet | THIRD_PARTY_GOOGLE_HOSTED | UNKNOWN | ACCESSIBLE | API_CONFIRMED | 19 | 333 | 333 |

## Tezos

[Tezos 数据字典](chains/tezos.md)

| BigQuery 数据集 | 网络 | 维护分类 | 生命周期 | 可访问性 | 验证 | 表 | 顶层字段 | 字段路径 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `bigquery-public-data.crypto_tezos` | Mainnet / mainnet | GOOGLE_CATALOG | STALE_METADATA_365D | ACCESSIBLE | API_CONFIRMED | 19 | 316 | 316 |
| `public-data-finance.crypto_tezos` | Mainnet / mainnet | THIRD_PARTY | STALE_METADATA_365D | ACCESSIBLE | API_CONFIRMED | 21 | 345 | 345 |

## Theta

[Theta 数据字典](chains/theta.md)

| BigQuery 数据集 | 网络 | 维护分类 | 生命周期 | 可访问性 | 验证 | 表 | 顶层字段 | 字段路径 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `bigquery-public-data.crypto_theta` | Mainnet / mainnet | GOOGLE_CATALOG | STALE_METADATA_365D | ACCESSIBLE | API_CONFIRMED | 2 | 21 | 142 |
| `public-data-finance.crypto_theta` | Mainnet / mainnet | THIRD_PARTY | STALE_METADATA_365D | ACCESSIBLE | API_CONFIRMED | 2 | 21 | 142 |

## TRON

[TRON 数据字典](chains/tron.md)

| BigQuery 数据集 | 网络 | 维护分类 | 生命周期 | 可访问性 | 验证 | 表 | 顶层字段 | 字段路径 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `938420344946.tron_mainnet_eu` | Mainnet / mainnet | UNKNOWN | DEPRECATED_STOPPED | UNAVAILABLE | DOCUMENT_OR_DISCOVERY_CANDIDATE | 0 | 0 | 0 |
| `938420344946.tron_mainnet_us` | Mainnet / mainnet | UNKNOWN | DEPRECATED_STOPPED | UNAVAILABLE | DOCUMENT_OR_DISCOVERY_CANDIDATE | 0 | 0 | 0 |
| `bigquery-public-data.goog_blockchain_tron_mainnet_us` | Mainnet / mainnet | GOOGLE_MANAGED | ACTIVE_DOCUMENTED | ACCESSIBLE | API_CONFIRMED | 6 | 84 | 102 |
| `goog-blockchain.tron_mainnet_eu` | Mainnet / mainnet | GOOGLE_MANAGED | DEPRECATED_STOPPED | UNAVAILABLE | HISTORICAL_IDENTIFIER_PROBE | 0 | 0 | 0 |
| `goog-blockchain.tron_mainnet_us` | Mainnet / mainnet | GOOGLE_MANAGED | DEPRECATED_STOPPED | UNAVAILABLE | DOCUMENT_OR_DISCOVERY_CANDIDATE | 0 | 0 | 0 |

## XRP Ledger

[XRP Ledger 数据字典](chains/xrp.md)

| BigQuery 数据集 | 网络 | 维护分类 | 生命周期 | 可访问性 | 验证 | 表 | 顶层字段 | 字段路径 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `xrpledgerdata.fullhistory` | Mainnet / mainnet | THIRD_PARTY | STALE_METADATA_365D | ACCESSIBLE | API_CONFIRMED | 2 | 71 | 103 |

## Zcash

[Zcash 数据字典](chains/zcash.md)

| BigQuery 数据集 | 网络 | 维护分类 | 生命周期 | 可访问性 | 验证 | 表 | 顶层字段 | 字段路径 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `bigquery-public-data.crypto_zcash` | Mainnet / mainnet | GOOGLE_CATALOG | STALE_METADATA_365D | ACCESSIBLE | API_CONFIRMED | 4 | 55 | 72 |

## Zilliqa

[Zilliqa 数据字典](chains/zilliqa.md)

| BigQuery 数据集 | 网络 | 维护分类 | 生命周期 | 可访问性 | 验证 | 表 | 顶层字段 | 字段路径 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `bigquery-public-data.crypto_zilliqa` | Mainnet / mainnet | GOOGLE_CATALOG | STALE_METADATA_365D | ACCESSIBLE | API_CONFIRMED | 6 | 67 | 67 |
| `public-data-finance.crypto_zilliqa` | Mainnet / mainnet | THIRD_PARTY | STALE_METADATA_365D | ACCESSIBLE | API_CONFIRMED | 6 | 67 | 67 |
