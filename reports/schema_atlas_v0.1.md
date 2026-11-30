# SlowMoonShip Blockchain Schema Atlas V0.1

采集完成于 2026-11-26T11:47:30+00:00。数据时点按 UTC 快照日 2026-11-26-review 登记。

**发现 37 条公链、44 个链与网络组合，登记 104 个数据集标识。** 55 个经 API 确证，53 个完整读取。 取得 **523 张表和视图、11911 条字段路径**，其中顶层 8420、嵌套 3491，最深 6 层（顶层 0）。

网络分类 Mainnet 38、Other 1、Testnet 5。具备表证据的公链 30 条。可访问性 ACCESSIBLE 53, UNAVAILABLE 49, METADATA_ONLY 2。管理分类 GOOGLE_MANAGED 30、THIRD_PARTY 27、GOOGLE_CATALOG 23、UNKNOWN 18、THIRD_PARTY_GOOGLE_HOSTED 6。已发现数量取样本范围，包含第三方和历史候选，数据集别名独立计数。

同一来源只在得到明确关联证据时合并。可读数据集入口对应 52 个已识别资源，523 个表和视图入口归为 506 个对象。严格 Schema 316 种，结构 Schema 314 种。

[全局目录](../catalog/index.md) · [跨链覆盖矩阵](../diagrams/core_table_matrix.svg) · [相似度热力图](../diagrams/schema_similarity.svg) · [数据字典](../catalog/data_dictionary.md) · [验收报告](acceptance_v0.1.md)

## 公链与覆盖

| 公链 | 网络 | 注册标识 | 完整可读 | 表和视图 | 字段路径 |
| --- | --- | --- | --- | --- | --- |
| [0G](../catalog/chains/0g.md) | 1 | 1 | 0 | 0 | 0 |
| [Aleo](../catalog/chains/aleo.md) | 1 | 2 | 0 | 0 | 0 |
| [Algorand](../catalog/chains/algorand.md) | 1 | 1 | 1 | 10 | 200 |
| [Aptos](../catalog/chains/aptos.md) | 2 | 2 | 2 | 16 | 376 |
| [Arbitrum](../catalog/chains/arbitrum.md) | 1 | 5 | 1 | 5 | 88 |
| [Avalanche](../catalog/chains/avalanche.md) | 2 | 6 | 1 | 5 | 88 |
| [Band Protocol](../catalog/chains/band.md) | 1 | 2 | 2 | 14 | 522 |
| [Base](../catalog/chains/base.md) | 1 | 3 | 0 | 0 | 0 |
| [Bitcoin](../catalog/chains/bitcoin.md) | 1 | 2 | 2 | 6 | 121 |
| [Bitcoin Cash](../catalog/chains/bitcoin_cash.md) | 1 | 1 | 1 | 4 | 72 |
| [Celo](../catalog/chains/celo.md) | 1 | 1 | 0 | 0 | 0 |
| [Cronos](../catalog/chains/cronos.md) | 1 | 5 | 1 | 5 | 88 |
| [Dash](../catalog/chains/dash.md) | 1 | 1 | 1 | 4 | 72 |
| [Dogecoin](../catalog/chains/dogecoin.md) | 1 | 1 | 1 | 4 | 72 |
| [Ethereum](../catalog/chains/ethereum.md) | 4 | 19 | 10 | 143 | 1775 |
| [Ethereum Classic](../catalog/chains/ethereum_classic.md) | 1 | 2 | 2 | 16 | 199 |
| [Fantom](../catalog/chains/fantom.md) | 2 | 6 | 1 | 5 | 88 |
| [Hedera](../catalog/chains/hedera.md) | 1 | 1 | 1 | 4 | 91 |
| [IoTeX](../catalog/chains/iotex.md) | 1 | 2 | 2 | 12 | 352 |
| [Klaytn / Kaia](../catalog/chains/klaytn.md) | 1 | 1 | 1 | 8 | 187 |
| [Kusama](../catalog/chains/kusama.md) | 1 | 1 | 0 | 0 | 0 |
| [Litecoin](../catalog/chains/litecoin.md) | 1 | 1 | 1 | 4 | 72 |
| [MANTRA](../catalog/chains/mantra.md) | 1 | 1 | 0 | 0 | 0 |
| [MultiversX](../catalog/chains/multiversx.md) | 1 | 1 | 1 | 18 | 484 |
| [NEAR](../catalog/chains/near.md) | 1 | 2 | 1 | 16 | 195 |
| [Optimism](../catalog/chains/optimism.md) | 1 | 5 | 1 | 5 | 88 |
| [Polkadot](../catalog/chains/polkadot.md) | 1 | 1 | 0 | 0 | 0 |
| [Polygon](../catalog/chains/polygon.md) | 2 | 8 | 3 | 21 | 286 |
| [Solana](../catalog/chains/solana.md) | 1 | 2 | 2 | 16 | 282 |
| [Stellar](../catalog/chains/stellar.md) | 1 | 4 | 4 | 95 | 4424 |
| [Sui](../catalog/chains/sui.md) | 1 | 1 | 1 | 19 | 333 |
| [Tezos](../catalog/chains/tezos.md) | 1 | 2 | 2 | 40 | 661 |
| [Theta](../catalog/chains/theta.md) | 1 | 2 | 2 | 4 | 284 |
| [TRON](../catalog/chains/tron.md) | 1 | 5 | 1 | 6 | 102 |
| [XRP Ledger](../catalog/chains/xrp.md) | 1 | 1 | 1 | 2 | 103 |
| [Zcash](../catalog/chains/zcash.md) | 1 | 1 | 1 | 4 | 72 |
| [Zilliqa](../catalog/chains/zilliqa.md) | 1 | 2 | 2 | 12 | 134 |

## 建模策略与结构观察

- Bitcoin 交易嵌入输入和输出结构，同时提供独立的 inputs、outputs 入口。证据 `bigquery-public-data.crypto_bitcoin.transactions` 的 `inputs` (RECORD REPEATED)、`outputs` (RECORD REPEATED)。
- Ethereum Analytics 将 transactions、receipts、logs、traces 与 decoded_events 分开暴露。证据 `bigquery-public-data.goog_blockchain_ethereum_mainnet_us.transactions` 的 `block_number` (INTEGER NULLABLE)、`transaction_hash` (STRING NULLABLE)。
- Solana 交易保留账户及余额变动结构，同时暴露单独的 Instructions 表。证据 `bigquery-public-data.crypto_solana_mainnet_us.Transactions` 的 `accounts` (RECORD REPEATED)、`balance_changes` (RECORD REPEATED)。
- Aptos 通过独立的 changes、modules、resources、table_items 和 signatures 表表达 Move 状态。证据 `bigquery-public-data.crypto_aptos_mainnet_us.transactions` 的 `tx_version` (INTEGER REQUIRED)。
- Stellar Hubble 将 claimable balance 条件树展开为可寻址字段路径，达到本次最深层级。证据 `crypto-stellar.crypto_stellar.history_operations` 的 `details.claimants.predicate.and.or.or.abs_before` (STRING NULLABLE)。
- Sui 将 TRANSACTION、OBJECT 和 TRANSACTION_OBJECT 分开，并暴露按对象查询的派生表。证据 `bigquery-public-data.crypto_sui_mainnet_us.TRANSACTION_OBJECT`。

核心概念映射 NOT_DISCOVERED 289、UNVERIFIABLE 248、NATIVE 145、NOT_APPLICABLE 18、DERIVABLE 3。原生代表实际暴露对象，表型仍由 API 区分。派生概念基于可展开或投影的字段，未运行派生查询。

## 跨链相似与 Schema 指纹

同类表比较中，371 对严格指纹相同，2 对仅结构指纹相同。在严格指纹不同的比较中，155 对字段路径与类型 Jaccard 不低于 0.90。下面按表名、字段类型、嵌套、物理设计依次排序，至少有四张同类表。

| 数据集 A | 数据集 B | 同名表 | 表名 | 字段类型 | 嵌套 | 物理设计 |
| --- | --- | --- | --- | --- | --- | --- |
| bigquery-public-data.goog_blockchain_arbitrum_one_us | bigquery-public-data.goog_blockchain_avalanche_contract_chain_us | 5 | 1.000 | 1.000 | 1.000 | 1.000 |
| bigquery-public-data.goog_blockchain_arbitrum_one_us | bigquery-public-data.goog_blockchain_cronos_mainnet_us | 5 | 1.000 | 1.000 | 1.000 | 1.000 |
| bigquery-public-data.goog_blockchain_arbitrum_one_us | bigquery-public-data.goog_blockchain_optimism_mainnet_us | 5 | 1.000 | 1.000 | 1.000 | 1.000 |
| bigquery-public-data.goog_blockchain_arbitrum_one_us | bigquery-public-data.goog_blockchain_polygon_mainnet_us | 5 | 1.000 | 1.000 | 1.000 | 1.000 |
| bigquery-public-data.goog_blockchain_avalanche_contract_chain_us | bigquery-public-data.goog_blockchain_cronos_mainnet_us | 5 | 1.000 | 1.000 | 1.000 | 1.000 |
| bigquery-public-data.goog_blockchain_avalanche_contract_chain_us | bigquery-public-data.goog_blockchain_optimism_mainnet_us | 5 | 1.000 | 1.000 | 1.000 | 1.000 |
| bigquery-public-data.goog_blockchain_avalanche_contract_chain_us | bigquery-public-data.goog_blockchain_polygon_mainnet_us | 5 | 1.000 | 1.000 | 1.000 | 1.000 |
| bigquery-public-data.goog_blockchain_cronos_mainnet_us | bigquery-public-data.goog_blockchain_optimism_mainnet_us | 5 | 1.000 | 1.000 | 1.000 | 1.000 |
| bigquery-public-data.goog_blockchain_cronos_mainnet_us | bigquery-public-data.goog_blockchain_polygon_mainnet_us | 5 | 1.000 | 1.000 | 1.000 | 1.000 |
| bigquery-public-data.goog_blockchain_ethereum_goerli_us | bigquery-public-data.goog_blockchain_fantom_opera_us | 5 | 1.000 | 1.000 | 1.000 | 1.000 |
| bigquery-public-data.goog_blockchain_optimism_mainnet_us | bigquery-public-data.goog_blockchain_polygon_mainnet_us | 5 | 1.000 | 1.000 | 1.000 | 1.000 |
| bigquery-public-data.crypto_bitcoin_cash | bigquery-public-data.crypto_dash | 4 | 1.000 | 1.000 | 1.000 | 1.000 |
| bigquery-public-data.crypto_bitcoin_cash | bigquery-public-data.crypto_dogecoin | 4 | 1.000 | 1.000 | 1.000 | 1.000 |
| bigquery-public-data.crypto_bitcoin_cash | bigquery-public-data.crypto_litecoin | 4 | 1.000 | 1.000 | 1.000 | 1.000 |

`bigquery-public-data.goog_blockchain_arbitrum_one_us` 与 `bigquery-public-data.goog_blockchain_ethereum_goerli_us` 的表名及类型得分均为 1.000，物理设计均值为 0.000。结构相似便于复用投影，分区与聚簇需要独立评估。

同名字段可能拥有不同单位、枚举、状态语义或更新时间。当前只检查 Schema 与元数据。空嵌套或空物理配置的集合对得分为 1，需结合覆盖表一同读取。

## 嵌套、分区、聚簇与物化视图

表型 TABLE 385、VIEW 120、MATERIALIZED_VIEW 14、CLONE 4。字段类型 STRING 5145、INTEGER 3661、RECORD 787、TIMESTAMP 637、BOOLEAN 523、FLOAT 398、NUMERIC 370、BIGNUMERIC 124、BYTES 83、DATETIME 81、JSON 62、DATE 40。有分区 254 张，聚簇 133 张，物化视图 14 张。

嵌套字段路径数最多的数据集。不同项目暴露的镜像分别列出。

| 数据集 | 嵌套路径 | 全部路径 | 嵌套占比 |
| --- | --- | --- | --- |
| `crypto-stellar.crypto_stellar` | 1008 | 2115 | 47.7% |
| `crypto-stellar.crypto_stellar_views` | 550 | 1173 | 46.9% |
| `crypto-stellar.crypto_stellar_dbt` | 187 | 969 | 19.3% |
| `bigquery-public-data.crypto_band` | 181 | 261 | 69.3% |
| `public-data-finance.crypto_band` | 181 | 261 | 69.3% |
| `bigquery-public-data.crypto_theta` | 121 | 142 | 85.2% |
| `public-data-finance.crypto_theta` | 121 | 142 | 85.2% |
| `bigquery-public-data.crypto_multiversx_mainnet_eu` | 119 | 484 | 24.6% |
| `bigquery-public-data.crypto_iotex` | 104 | 176 | 59.1% |
| `public-data-finance.crypto_iotex` | 104 | 176 | 59.1% |
| `bigquery-public-data.crypto_aptos_mainnet_us` | 79 | 188 | 42.0% |
| `bigquery-public-data.crypto_aptos_testnet_us` | 79 | 188 | 42.0% |

以下数据集至少暴露一张带分区、聚簇或物化的表。

| 数据集 | 分区 | 聚簇 | 物化视图 |
| --- | --- | --- | --- |
| `bigquery-public-data.crypto_aptos_mainnet_us` | 8 | 8 | 0 |
| `bigquery-public-data.crypto_aptos_testnet_us` | 8 | 8 | 0 |
| `bigquery-public-data.crypto_band` | 6 | 0 | 0 |
| `bigquery-public-data.crypto_bitcoin_cash` | 2 | 0 | 0 |
| `bigquery-public-data.crypto_dash` | 2 | 0 | 0 |
| `bigquery-public-data.crypto_dogecoin` | 2 | 0 | 0 |
| `bigquery-public-data.crypto_ethereum_classic` | 6 | 0 | 0 |
| `bigquery-public-data.crypto_iotex` | 4 | 0 | 0 |
| `bigquery-public-data.crypto_litecoin` | 2 | 0 | 0 |
| `bigquery-public-data.crypto_multiversx_mainnet_eu` | 1 | 8 | 0 |
| `bigquery-public-data.crypto_near_mainnet_us` | 12 | 3 | 2 |
| `bigquery-public-data.crypto_polygon` | 7 | 0 | 0 |
| `bigquery-public-data.crypto_solana_mainnet_us` | 7 | 3 | 0 |
| `bigquery-public-data.crypto_sui_mainnet_us` | 8 | 8 | 11 |
| `bigquery-public-data.crypto_tezos` | 18 | 0 | 0 |
| `bigquery-public-data.crypto_zcash` | 2 | 0 | 0 |
| `bigquery-public-data.crypto_zilliqa` | 6 | 0 | 0 |
| `bigquery-public-data.ethereum_blockchain` | 6 | 0 | 0 |
| `bigquery-public-data.goog_blockchain_ethereum_goerli_us` | 5 | 5 | 0 |
| `bigquery-public-data.goog_blockchain_fantom_opera_us` | 5 | 5 | 0 |
| `classix-etc-data.crypto_ethereum_classic` | 7 | 0 | 0 |
| `crypto-stellar.crypto_stellar` | 38 | 38 | 0 |
| `crypto-stellar.crypto_stellar_dbt` | 10 | 17 | 0 |
| `crypto-stellar.snapshots` | 6 | 9 | 0 |
| `hedera-etl.mainnet` | 1 | 1 | 0 |
| `nodely-data-pub.algorand_mainnet_daily` | 6 | 7 | 1 |
| `public-data-finance.crypto_band` | 6 | 0 | 0 |
| `public-data-finance.crypto_ethereum2` | 3 | 0 | 0 |
| `public-data-finance.crypto_ethereum2_medalla` | 2 | 0 | 0 |
| `public-data-finance.crypto_ethereum_kovan` | 7 | 0 | 0 |
| `public-data-finance.crypto_iotex` | 4 | 0 | 0 |
| `public-data-finance.crypto_klaytn` | 8 | 8 | 0 |
| `public-data-finance.crypto_polygon` | 7 | 0 | 0 |
| `public-data-finance.crypto_tezos` | 19 | 0 | 0 |
| `public-data-finance.crypto_zilliqa` | 6 | 0 | 0 |
| `solana-data-sandbox.crypto_solana_mainnet_us` | 7 | 3 | 0 |
| `web3-publicgoods.ens` | 0 | 2 | 0 |

Google Ethereum Schema 文档描述用于地址检索的聚簇物化视图。公开链接上的同名对象以当前 API 暴露表型为准。 [Google Dataset Schemas](https://docs.cloud.google.com/blockchain-analytics/docs/schema)

## 同链版本差异与关系证据

- **bigquery-public-data.bitcoin_blockchain** ↔ **bigquery-public-data.crypto_bitcoin**。仅左 —，仅右 `inputs`, `outputs`，同名结构有变 `blocks`, `transactions`，物理设计有变 —。
- **bigquery-public-data.blockchain_analytics_ethereum_mainnet_us** ↔ **bigquery-public-data.crypto_ethereum**。仅左 `accounts`, `accounts_state`, `accounts_state_by_address`, `decoded_events`, `receipts`, `transactions_by_from_address`, `transactions_by_to_address`，仅右 `amended_tokens`, `balances`, `contracts`, `token_supply_latest`, `tokens`, `tokens_latest`，同名结构有变 `blocks`, `logs`, `token_transfers`, `traces`, `transactions`，物理设计有变 —。
- **bigquery-public-data.blockchain_analytics_ethereum_mainnet_us** ↔ **bigquery-public-data.ethereum_blockchain**。仅左 `accounts`, `accounts_state`, `accounts_state_by_address`, `decoded_events`, `receipts`, `transactions_by_from_address`, `transactions_by_to_address`，仅右 `contracts`, `live_blocks`, `live_contracts`, `live_logs`, `live_token_tokens`, `live_token_traces`, `live_token_transfers`, `live_transactions`, `tokens`，同名结构有变 `blocks`, `logs`, `token_transfers`, `traces`, `transactions`，物理设计有变 `blocks`, `logs`, `token_transfers`, `traces`, `transactions`。
- **bigquery-public-data.blockchain_analytics_ethereum_mainnet_us** ↔ **bigquery-public-data.goog_blockchain_ethereum_mainnet_us**。仅左 —，仅右 —，同名结构有变 —，物理设计有变 —。
- **bigquery-public-data.blockchain_analytics_ethereum_mainnet_us** ↔ **public-data-finance.crypto_ethereum2**。仅左 `accounts`, `accounts_state`, `accounts_state_by_address`, `blocks`, `decoded_events`, `logs`, `receipts`, `token_transfers`, `traces`, `transactions`, `transactions_by_from_address`, `transactions_by_to_address`，仅右 `beacon_blocks`, `beacon_committees`, `beacon_validators_hourly`, `beacon_validators_latest`, `load_metadata`，同名结构有变 —，物理设计有变 —。
- **bigquery-public-data.blockchain_analytics_ethereum_mainnet_us** ↔ **web3-publicgoods.ens**。仅左 `accounts`, `accounts_state`, `accounts_state_by_address`, `blocks`, `decoded_events`, `logs`, `receipts`, `token_transfers`, `traces`, `transactions`, `transactions_by_from_address`, `transactions_by_to_address`，仅右 `_agg_registry_activity`, `_agg_registry_hierarchy`, `_agg_resolver_activity`, `_agg_resolver_addresses`, `_agg_resolver_text_records`, `_agg_resolver_texts`, `_debug_reverse_records_unvalidated`, `_decoded_base_registrar_NameMigrated`, `_decoded_base_registrar_NameRegistered`, `_decoded_base_registrar_NameRenewed`, `_decoded_controller_NameRegistered`, `_decoded_controller_NameRegistered_v1`, `_decoded_controller_NameRegistered_v4`, `_decoded_controller_NameRegistered_v5`, `_decoded_controller_NameRenewed`, `_decoded_name_wrapper_ApprovalForAll`, `_decoded_name_wrapper_ExpiryExtended`, `_decoded_name_wrapper_FusesSet`, `_decoded_name_wrapper_NameUnwrapped`, `_decoded_name_wrapper_NameWrapped`, `_decoded_name_wrapper_TransferBatch`, `_decoded_name_wrapper_TransferSingle`, `_decoded_registry_NewOwner`, `_decoded_registry_NewResolver`, `_decoded_registry_Transfer`, `_decoded_resolver_ABIChanged`, `_decoded_resolver_AddrChanged`, `_decoded_resolver_AddressChanged`, `_decoded_resolver_AuthorisationChanged`, `_decoded_resolver_ContenthashChanged`, `_decoded_resolver_InterfaceChanged`, `_decoded_resolver_NameChanged`, `_decoded_resolver_PubkeyChanged`, `_decoded_resolver_TextChanged_v3`, `_decoded_resolver_TextChanged_v4`, `_decoded_resolver_VersionChanged`, `_historical_reverse_traces`, `_raw_base_registrar_events`, `_raw_controller_events`, `_raw_name_wrapper_events`, `_raw_registrar_events`, `_raw_registry_events`, `_raw_resolver_events`, `_resolvers_stats`, `_state_effective_owners`, `_state_name_wrapper_owners`, `_state_registry_labels`, `_state_registry_owners`, `_state_registry_resolvers`, `_state_resolver_abi`, `_state_resolver_authorizations`, `_state_resolver_contenthashes`, `_state_resolver_eth_addresses`, `_state_resolver_interfaces`, `_state_resolver_pubkeys`, `_state_resolver_reverse_names`, `_test_v1_full`, `_test_v1_registered`, `_test_v4_registered`, `_test_v5_registered`, `_tmp_registration_sample`, `historical_vickrey_registrations`, `labels`, `registration_periods`, `registration_periods_with_history`, `registry`, `resolutions`, `resolvers`, `resolvers_clustered`, `resolvers_extended`, `reverse_records`, `view_daily_summary`，同名结构有变 —，物理设计有变 —。
- **bigquery-public-data.blockchain_analytics_ethereum_mainnet_us** ↔ **web3-publicgoods.mempool_dumpster**。仅左 `accounts`, `accounts_state`, `accounts_state_by_address`, `blocks`, `decoded_events`, `logs`, `receipts`, `token_transfers`, `traces`, `transactions_by_from_address`, `transactions_by_to_address`，仅右 —，同名结构有变 `transactions`，物理设计有变 —。
- **bigquery-public-data.crypto_band** ↔ **public-data-finance.crypto_band**。仅左 —，仅右 —，同名结构有变 —，物理设计有变 —。
- **bigquery-public-data.crypto_ethereum** ↔ **bigquery-public-data.ethereum_blockchain**。仅左 `amended_tokens`, `balances`, `token_supply_latest`, `tokens_latest`，仅右 `live_blocks`, `live_contracts`, `live_logs`, `live_token_tokens`, `live_token_traces`, `live_token_transfers`, `live_transactions`，同名结构有变 `blocks`, `contracts`, `logs`, `token_transfers`, `tokens`, `traces`, `transactions`，物理设计有变 `blocks`, `contracts`, `logs`, `token_transfers`, `traces`, `transactions`。
- **bigquery-public-data.crypto_ethereum** ↔ **bigquery-public-data.goog_blockchain_ethereum_mainnet_us**。仅左 `amended_tokens`, `balances`, `contracts`, `token_supply_latest`, `tokens`, `tokens_latest`，仅右 `accounts`, `accounts_state`, `accounts_state_by_address`, `decoded_events`, `receipts`, `transactions_by_from_address`, `transactions_by_to_address`，同名结构有变 `blocks`, `logs`, `token_transfers`, `traces`, `transactions`，物理设计有变 —。
- **bigquery-public-data.crypto_ethereum** ↔ **public-data-finance.crypto_ethereum2**。仅左 `amended_tokens`, `balances`, `blocks`, `contracts`, `logs`, `token_supply_latest`, `token_transfers`, `tokens`, `tokens_latest`, `traces`, `transactions`，仅右 `beacon_blocks`, `beacon_committees`, `beacon_validators_hourly`, `beacon_validators_latest`, `load_metadata`，同名结构有变 —，物理设计有变 —。
- **bigquery-public-data.crypto_ethereum** ↔ **web3-publicgoods.ens**。仅左 `amended_tokens`, `balances`, `blocks`, `contracts`, `logs`, `token_supply_latest`, `token_transfers`, `tokens`, `tokens_latest`, `traces`, `transactions`，仅右 `_agg_registry_activity`, `_agg_registry_hierarchy`, `_agg_resolver_activity`, `_agg_resolver_addresses`, `_agg_resolver_text_records`, `_agg_resolver_texts`, `_debug_reverse_records_unvalidated`, `_decoded_base_registrar_NameMigrated`, `_decoded_base_registrar_NameRegistered`, `_decoded_base_registrar_NameRenewed`, `_decoded_controller_NameRegistered`, `_decoded_controller_NameRegistered_v1`, `_decoded_controller_NameRegistered_v4`, `_decoded_controller_NameRegistered_v5`, `_decoded_controller_NameRenewed`, `_decoded_name_wrapper_ApprovalForAll`, `_decoded_name_wrapper_ExpiryExtended`, `_decoded_name_wrapper_FusesSet`, `_decoded_name_wrapper_NameUnwrapped`, `_decoded_name_wrapper_NameWrapped`, `_decoded_name_wrapper_TransferBatch`, `_decoded_name_wrapper_TransferSingle`, `_decoded_registry_NewOwner`, `_decoded_registry_NewResolver`, `_decoded_registry_Transfer`, `_decoded_resolver_ABIChanged`, `_decoded_resolver_AddrChanged`, `_decoded_resolver_AddressChanged`, `_decoded_resolver_AuthorisationChanged`, `_decoded_resolver_ContenthashChanged`, `_decoded_resolver_InterfaceChanged`, `_decoded_resolver_NameChanged`, `_decoded_resolver_PubkeyChanged`, `_decoded_resolver_TextChanged_v3`, `_decoded_resolver_TextChanged_v4`, `_decoded_resolver_VersionChanged`, `_historical_reverse_traces`, `_raw_base_registrar_events`, `_raw_controller_events`, `_raw_name_wrapper_events`, `_raw_registrar_events`, `_raw_registry_events`, `_raw_resolver_events`, `_resolvers_stats`, `_state_effective_owners`, `_state_name_wrapper_owners`, `_state_registry_labels`, `_state_registry_owners`, `_state_registry_resolvers`, `_state_resolver_abi`, `_state_resolver_authorizations`, `_state_resolver_contenthashes`, `_state_resolver_eth_addresses`, `_state_resolver_interfaces`, `_state_resolver_pubkeys`, `_state_resolver_reverse_names`, `_test_v1_full`, `_test_v1_registered`, `_test_v4_registered`, `_test_v5_registered`, `_tmp_registration_sample`, `historical_vickrey_registrations`, `labels`, `registration_periods`, `registration_periods_with_history`, `registry`, `resolutions`, `resolvers`, `resolvers_clustered`, `resolvers_extended`, `reverse_records`, `view_daily_summary`，同名结构有变 —，物理设计有变 —。
- **bigquery-public-data.crypto_ethereum** ↔ **web3-publicgoods.mempool_dumpster**。仅左 `amended_tokens`, `balances`, `blocks`, `contracts`, `logs`, `token_supply_latest`, `token_transfers`, `tokens`, `tokens_latest`, `traces`，仅右 —，同名结构有变 `transactions`，物理设计有变 —。
- **bigquery-public-data.crypto_ethereum_classic** ↔ **classix-etc-data.crypto_ethereum_classic**。仅左 —，仅右 —，同名结构有变 `balances`, `blocks`, `traces`, `transactions`，物理设计有变 `blocks`, `contracts`, `logs`, `token_transfers`, `tokens`, `traces`, `transactions`。
- **bigquery-public-data.crypto_iotex** ↔ **public-data-finance.crypto_iotex**。仅左 —，仅右 —，同名结构有变 —，物理设计有变 —。
- **bigquery-public-data.crypto_polygon** ↔ **bigquery-public-data.goog_blockchain_polygon_mainnet_us**。仅左 `contracts`, `load_metadata`, `token_transfers`, `tokens`, `traces`，仅右 `decoded_events`, `receipts`，同名结构有变 `blocks`, `logs`, `transactions`，物理设计有变 `blocks`, `logs`, `transactions`。
- **bigquery-public-data.crypto_polygon** ↔ **public-data-finance.crypto_polygon**。仅左 —，仅右 —，同名结构有变 —，物理设计有变 —。
- **bigquery-public-data.crypto_solana_mainnet_us** ↔ **solana-data-sandbox.crypto_solana_mainnet_us**。仅左 —，仅右 —，同名结构有变 —，物理设计有变 —。
- **bigquery-public-data.crypto_tezos** ↔ **public-data-finance.crypto_tezos**。仅左 —，仅右 `increase_paid_storage_operations`, `operations`，同名结构有变 —，物理设计有变 —。
- **bigquery-public-data.crypto_theta** ↔ **public-data-finance.crypto_theta**。仅左 —，仅右 —，同名结构有变 —，物理设计有变 —。
- **bigquery-public-data.crypto_zilliqa** ↔ **public-data-finance.crypto_zilliqa**。仅左 —，仅右 —，同名结构有变 —，物理设计有变 —。
- **bigquery-public-data.ethereum_blockchain** ↔ **bigquery-public-data.goog_blockchain_ethereum_mainnet_us**。仅左 `contracts`, `live_blocks`, `live_contracts`, `live_logs`, `live_token_tokens`, `live_token_traces`, `live_token_transfers`, `live_transactions`, `tokens`，仅右 `accounts`, `accounts_state`, `accounts_state_by_address`, `decoded_events`, `receipts`, `transactions_by_from_address`, `transactions_by_to_address`，同名结构有变 `blocks`, `logs`, `token_transfers`, `traces`, `transactions`，物理设计有变 `blocks`, `logs`, `token_transfers`, `traces`, `transactions`。
- **bigquery-public-data.ethereum_blockchain** ↔ **public-data-finance.crypto_ethereum2**。仅左 `blocks`, `contracts`, `live_blocks`, `live_contracts`, `live_logs`, `live_token_tokens`, `live_token_traces`, `live_token_transfers`, `live_transactions`, `logs`, `token_transfers`, `tokens`, `traces`, `transactions`，仅右 `beacon_blocks`, `beacon_committees`, `beacon_validators_hourly`, `beacon_validators_latest`, `load_metadata`，同名结构有变 —，物理设计有变 —。
- **bigquery-public-data.ethereum_blockchain** ↔ **web3-publicgoods.ens**。仅左 `blocks`, `contracts`, `live_blocks`, `live_contracts`, `live_logs`, `live_token_tokens`, `live_token_traces`, `live_token_transfers`, `live_transactions`, `logs`, `token_transfers`, `tokens`, `traces`, `transactions`，仅右 `_agg_registry_activity`, `_agg_registry_hierarchy`, `_agg_resolver_activity`, `_agg_resolver_addresses`, `_agg_resolver_text_records`, `_agg_resolver_texts`, `_debug_reverse_records_unvalidated`, `_decoded_base_registrar_NameMigrated`, `_decoded_base_registrar_NameRegistered`, `_decoded_base_registrar_NameRenewed`, `_decoded_controller_NameRegistered`, `_decoded_controller_NameRegistered_v1`, `_decoded_controller_NameRegistered_v4`, `_decoded_controller_NameRegistered_v5`, `_decoded_controller_NameRenewed`, `_decoded_name_wrapper_ApprovalForAll`, `_decoded_name_wrapper_ExpiryExtended`, `_decoded_name_wrapper_FusesSet`, `_decoded_name_wrapper_NameUnwrapped`, `_decoded_name_wrapper_NameWrapped`, `_decoded_name_wrapper_TransferBatch`, `_decoded_name_wrapper_TransferSingle`, `_decoded_registry_NewOwner`, `_decoded_registry_NewResolver`, `_decoded_registry_Transfer`, `_decoded_resolver_ABIChanged`, `_decoded_resolver_AddrChanged`, `_decoded_resolver_AddressChanged`, `_decoded_resolver_AuthorisationChanged`, `_decoded_resolver_ContenthashChanged`, `_decoded_resolver_InterfaceChanged`, `_decoded_resolver_NameChanged`, `_decoded_resolver_PubkeyChanged`, `_decoded_resolver_TextChanged_v3`, `_decoded_resolver_TextChanged_v4`, `_decoded_resolver_VersionChanged`, `_historical_reverse_traces`, `_raw_base_registrar_events`, `_raw_controller_events`, `_raw_name_wrapper_events`, `_raw_registrar_events`, `_raw_registry_events`, `_raw_resolver_events`, `_resolvers_stats`, `_state_effective_owners`, `_state_name_wrapper_owners`, `_state_registry_labels`, `_state_registry_owners`, `_state_registry_resolvers`, `_state_resolver_abi`, `_state_resolver_authorizations`, `_state_resolver_contenthashes`, `_state_resolver_eth_addresses`, `_state_resolver_interfaces`, `_state_resolver_pubkeys`, `_state_resolver_reverse_names`, `_test_v1_full`, `_test_v1_registered`, `_test_v4_registered`, `_test_v5_registered`, `_tmp_registration_sample`, `historical_vickrey_registrations`, `labels`, `registration_periods`, `registration_periods_with_history`, `registry`, `resolutions`, `resolvers`, `resolvers_clustered`, `resolvers_extended`, `reverse_records`, `view_daily_summary`，同名结构有变 —，物理设计有变 —。
- **bigquery-public-data.ethereum_blockchain** ↔ **web3-publicgoods.mempool_dumpster**。仅左 `blocks`, `contracts`, `live_blocks`, `live_contracts`, `live_logs`, `live_token_tokens`, `live_token_traces`, `live_token_transfers`, `live_transactions`, `logs`, `token_transfers`, `tokens`, `traces`，仅右 —，同名结构有变 `transactions`，物理设计有变 `transactions`。
- **bigquery-public-data.goog_blockchain_ethereum_mainnet_us** ↔ **public-data-finance.crypto_ethereum2**。仅左 `accounts`, `accounts_state`, `accounts_state_by_address`, `blocks`, `decoded_events`, `logs`, `receipts`, `token_transfers`, `traces`, `transactions`, `transactions_by_from_address`, `transactions_by_to_address`，仅右 `beacon_blocks`, `beacon_committees`, `beacon_validators_hourly`, `beacon_validators_latest`, `load_metadata`，同名结构有变 —，物理设计有变 —。
- **bigquery-public-data.goog_blockchain_ethereum_mainnet_us** ↔ **web3-publicgoods.ens**。仅左 `accounts`, `accounts_state`, `accounts_state_by_address`, `blocks`, `decoded_events`, `logs`, `receipts`, `token_transfers`, `traces`, `transactions`, `transactions_by_from_address`, `transactions_by_to_address`，仅右 `_agg_registry_activity`, `_agg_registry_hierarchy`, `_agg_resolver_activity`, `_agg_resolver_addresses`, `_agg_resolver_text_records`, `_agg_resolver_texts`, `_debug_reverse_records_unvalidated`, `_decoded_base_registrar_NameMigrated`, `_decoded_base_registrar_NameRegistered`, `_decoded_base_registrar_NameRenewed`, `_decoded_controller_NameRegistered`, `_decoded_controller_NameRegistered_v1`, `_decoded_controller_NameRegistered_v4`, `_decoded_controller_NameRegistered_v5`, `_decoded_controller_NameRenewed`, `_decoded_name_wrapper_ApprovalForAll`, `_decoded_name_wrapper_ExpiryExtended`, `_decoded_name_wrapper_FusesSet`, `_decoded_name_wrapper_NameUnwrapped`, `_decoded_name_wrapper_NameWrapped`, `_decoded_name_wrapper_TransferBatch`, `_decoded_name_wrapper_TransferSingle`, `_decoded_registry_NewOwner`, `_decoded_registry_NewResolver`, `_decoded_registry_Transfer`, `_decoded_resolver_ABIChanged`, `_decoded_resolver_AddrChanged`, `_decoded_resolver_AddressChanged`, `_decoded_resolver_AuthorisationChanged`, `_decoded_resolver_ContenthashChanged`, `_decoded_resolver_InterfaceChanged`, `_decoded_resolver_NameChanged`, `_decoded_resolver_PubkeyChanged`, `_decoded_resolver_TextChanged_v3`, `_decoded_resolver_TextChanged_v4`, `_decoded_resolver_VersionChanged`, `_historical_reverse_traces`, `_raw_base_registrar_events`, `_raw_controller_events`, `_raw_name_wrapper_events`, `_raw_registrar_events`, `_raw_registry_events`, `_raw_resolver_events`, `_resolvers_stats`, `_state_effective_owners`, `_state_name_wrapper_owners`, `_state_registry_labels`, `_state_registry_owners`, `_state_registry_resolvers`, `_state_resolver_abi`, `_state_resolver_authorizations`, `_state_resolver_contenthashes`, `_state_resolver_eth_addresses`, `_state_resolver_interfaces`, `_state_resolver_pubkeys`, `_state_resolver_reverse_names`, `_test_v1_full`, `_test_v1_registered`, `_test_v4_registered`, `_test_v5_registered`, `_tmp_registration_sample`, `historical_vickrey_registrations`, `labels`, `registration_periods`, `registration_periods_with_history`, `registry`, `resolutions`, `resolvers`, `resolvers_clustered`, `resolvers_extended`, `reverse_records`, `view_daily_summary`，同名结构有变 —，物理设计有变 —。
- **bigquery-public-data.goog_blockchain_ethereum_mainnet_us** ↔ **web3-publicgoods.mempool_dumpster**。仅左 `accounts`, `accounts_state`, `accounts_state_by_address`, `blocks`, `decoded_events`, `logs`, `receipts`, `token_transfers`, `traces`, `transactions_by_from_address`, `transactions_by_to_address`，仅右 —，同名结构有变 `transactions`，物理设计有变 —。
- **bigquery-public-data.goog_blockchain_polygon_mainnet_us** ↔ **public-data-finance.crypto_polygon**。仅左 `decoded_events`, `receipts`，仅右 `contracts`, `load_metadata`, `token_transfers`, `tokens`, `traces`，同名结构有变 `blocks`, `logs`, `transactions`，物理设计有变 `blocks`, `logs`, `transactions`。
- **crypto-stellar.crypto_stellar** ↔ **crypto-stellar.crypto_stellar_dbt**。仅左 `account_signers`, `account_signers_v2`, `accounts`, `accounts_v2`, `claimable_balances`, `claimable_balances_v2`, `config_settings`, `config_settings_v2`, `contract_code`, `contract_code_v2`, `contract_data`, `contract_data_v2`, `history_assets_staging`, `history_assets_staging_v2`, `history_contract_events`, `history_contract_events_v2`, `history_effects`, `history_effects_v2`, `history_ledgers`, `history_ledgers_v2`, `history_operations`, `history_operations_v2`, `history_trades`, `history_trades_v2`, `history_transactions`, `history_transactions_v2`, `liquidity_pools`, `liquidity_pools_v2`, `offers`, `offers_v2`, `restored_key`, `restored_key_v2`, `token_transfers_raw`, `token_transfers_raw_v2`, `trust_lines`, `trust_lines_v2`, `ttl`, `ttl_v2`，仅右 `account_balances__daily_agg`, `account_signers_current`, `accounts_current`, `asset_balances__daily_agg`, `claimable_balances_current`, `config_settings_current`, `config_settings_snapshot`, `contract_code_current`, `contract_data_current`, `daily_fee_stats_agg`, `enriched_history_operations_soroban`, `evicted_keys`, `fee_stats_agg`, `hourly_fee_agg_account`, `hourly_soroban_fee_agg_contract`, `ledger_fee_stats_agg`, `liquidity_pools_current`, `offers_current`, `soroban_core_metrics`, `trade_agg`, `trust_lines_current`, `ttl_current`, `tvl_agg`，同名结构有变 `enriched_history_operations`, `history_assets`，物理设计有变 `enriched_history_operations`, `history_assets`。
- **crypto-stellar.crypto_stellar** ↔ **crypto-stellar.crypto_stellar_views**。仅左 `account_signers_v2`, `accounts_v2`, `claimable_balances_v2`, `config_settings_v2`, `contract_code_v2`, `contract_data_v2`, `history_assets_staging_v2`, `history_contract_events_v2`, `history_effects_v2`, `history_ledgers_v2`, `history_operations_v2`, `history_trades_v2`, `history_transactions_v2`, `liquidity_pools_v2`, `offers_v2`, `restored_key_v2`, `token_transfers_raw_v2`, `trust_lines_v2`, `ttl_v2`，仅右 —，同名结构有变 `account_signers`, `accounts`, `claimable_balances`, `config_settings`, `contract_code`, `contract_data`, `enriched_history_operations`, `history_assets`, `history_assets_staging`, `history_contract_events`, `history_effects`, `history_ledgers`, `history_operations`, `history_trades`, `history_transactions`, `liquidity_pools`, `offers`, `restored_key`, `token_transfers_raw`, `trust_lines`, `ttl`，物理设计有变 `account_signers`, `accounts`, `claimable_balances`, `config_settings`, `contract_code`, `contract_data`, `history_assets_staging`, `history_contract_events`, `history_effects`, `history_ledgers`, `history_operations`, `history_trades`, `history_transactions`, `liquidity_pools`, `offers`, `restored_key`, `token_transfers_raw`, `trust_lines`, `ttl`。
- **crypto-stellar.crypto_stellar** ↔ **crypto-stellar.snapshots**。仅左 `account_signers`, `account_signers_v2`, `accounts`, `accounts_v2`, `claimable_balances`, `claimable_balances_v2`, `config_settings`, `config_settings_v2`, `contract_code`, `contract_code_v2`, `contract_data`, `contract_data_v2`, `enriched_history_operations`, `history_assets`, `history_assets_staging`, `history_assets_staging_v2`, `history_contract_events`, `history_contract_events_v2`, `history_effects`, `history_effects_v2`, `history_ledgers`, `history_ledgers_v2`, `history_operations`, `history_operations_v2`, `history_trades`, `history_trades_v2`, `history_transactions`, `history_transactions_v2`, `liquidity_pools`, `liquidity_pools_v2`, `offers`, `offers_v2`, `restored_key`, `restored_key_v2`, `token_transfers_raw`, `token_transfers_raw_v2`, `trust_lines`, `trust_lines_v2`, `ttl`, `ttl_v2`，仅右 `accounts_snapshot`, `contract_data_snapshot`, `evicted_keys_snapshot`, `liquidity_pools_snapshot`, `reflector_prices_data_cex_snapshot`, `reflector_prices_data_fex_snapshot`, `reflector_prices_data_sdex_snapshot`, `trustlines_snapshot`, `trustlines_snapshot_prefix_20260729`，同名结构有变 —，物理设计有变 —。
- **crypto-stellar.crypto_stellar_dbt** ↔ **crypto-stellar.crypto_stellar_views**。仅左 `account_balances__daily_agg`, `account_signers_current`, `accounts_current`, `asset_balances__daily_agg`, `claimable_balances_current`, `config_settings_current`, `config_settings_snapshot`, `contract_code_current`, `contract_data_current`, `daily_fee_stats_agg`, `enriched_history_operations_soroban`, `evicted_keys`, `fee_stats_agg`, `hourly_fee_agg_account`, `hourly_soroban_fee_agg_contract`, `ledger_fee_stats_agg`, `liquidity_pools_current`, `offers_current`, `soroban_core_metrics`, `trade_agg`, `trust_lines_current`, `ttl_current`, `tvl_agg`，仅右 `account_signers`, `accounts`, `claimable_balances`, `config_settings`, `contract_code`, `contract_data`, `history_assets_staging`, `history_contract_events`, `history_effects`, `history_ledgers`, `history_operations`, `history_trades`, `history_transactions`, `liquidity_pools`, `offers`, `restored_key`, `token_transfers_raw`, `trust_lines`, `ttl`，同名结构有变 `enriched_history_operations`，物理设计有变 `enriched_history_operations`, `history_assets`。
- **crypto-stellar.crypto_stellar_dbt** ↔ **crypto-stellar.snapshots**。仅左 `account_balances__daily_agg`, `account_signers_current`, `accounts_current`, `asset_balances__daily_agg`, `claimable_balances_current`, `config_settings_current`, `config_settings_snapshot`, `contract_code_current`, `contract_data_current`, `daily_fee_stats_agg`, `enriched_history_operations`, `enriched_history_operations_soroban`, `evicted_keys`, `fee_stats_agg`, `history_assets`, `hourly_fee_agg_account`, `hourly_soroban_fee_agg_contract`, `ledger_fee_stats_agg`, `liquidity_pools_current`, `offers_current`, `soroban_core_metrics`, `trade_agg`, `trust_lines_current`, `ttl_current`, `tvl_agg`，仅右 `accounts_snapshot`, `contract_data_snapshot`, `evicted_keys_snapshot`, `liquidity_pools_snapshot`, `reflector_prices_data_cex_snapshot`, `reflector_prices_data_fex_snapshot`, `reflector_prices_data_sdex_snapshot`, `trustlines_snapshot`, `trustlines_snapshot_prefix_20260729`，同名结构有变 —，物理设计有变 —。
- **crypto-stellar.crypto_stellar_views** ↔ **crypto-stellar.snapshots**。仅左 `account_signers`, `accounts`, `claimable_balances`, `config_settings`, `contract_code`, `contract_data`, `enriched_history_operations`, `history_assets`, `history_assets_staging`, `history_contract_events`, `history_effects`, `history_ledgers`, `history_operations`, `history_trades`, `history_transactions`, `liquidity_pools`, `offers`, `restored_key`, `token_transfers_raw`, `trust_lines`, `ttl`，仅右 `accounts_snapshot`, `contract_data_snapshot`, `evicted_keys_snapshot`, `liquidity_pools_snapshot`, `reflector_prices_data_cex_snapshot`, `reflector_prices_data_fex_snapshot`, `reflector_prices_data_sdex_snapshot`, `trustlines_snapshot`, `trustlines_snapshot_prefix_20260729`，同名结构有变 —，物理设计有变 —。
- **public-data-finance.crypto_ethereum2** ↔ **web3-publicgoods.ens**。仅左 `beacon_blocks`, `beacon_committees`, `beacon_validators_hourly`, `beacon_validators_latest`, `load_metadata`，仅右 `_agg_registry_activity`, `_agg_registry_hierarchy`, `_agg_resolver_activity`, `_agg_resolver_addresses`, `_agg_resolver_text_records`, `_agg_resolver_texts`, `_debug_reverse_records_unvalidated`, `_decoded_base_registrar_NameMigrated`, `_decoded_base_registrar_NameRegistered`, `_decoded_base_registrar_NameRenewed`, `_decoded_controller_NameRegistered`, `_decoded_controller_NameRegistered_v1`, `_decoded_controller_NameRegistered_v4`, `_decoded_controller_NameRegistered_v5`, `_decoded_controller_NameRenewed`, `_decoded_name_wrapper_ApprovalForAll`, `_decoded_name_wrapper_ExpiryExtended`, `_decoded_name_wrapper_FusesSet`, `_decoded_name_wrapper_NameUnwrapped`, `_decoded_name_wrapper_NameWrapped`, `_decoded_name_wrapper_TransferBatch`, `_decoded_name_wrapper_TransferSingle`, `_decoded_registry_NewOwner`, `_decoded_registry_NewResolver`, `_decoded_registry_Transfer`, `_decoded_resolver_ABIChanged`, `_decoded_resolver_AddrChanged`, `_decoded_resolver_AddressChanged`, `_decoded_resolver_AuthorisationChanged`, `_decoded_resolver_ContenthashChanged`, `_decoded_resolver_InterfaceChanged`, `_decoded_resolver_NameChanged`, `_decoded_resolver_PubkeyChanged`, `_decoded_resolver_TextChanged_v3`, `_decoded_resolver_TextChanged_v4`, `_decoded_resolver_VersionChanged`, `_historical_reverse_traces`, `_raw_base_registrar_events`, `_raw_controller_events`, `_raw_name_wrapper_events`, `_raw_registrar_events`, `_raw_registry_events`, `_raw_resolver_events`, `_resolvers_stats`, `_state_effective_owners`, `_state_name_wrapper_owners`, `_state_registry_labels`, `_state_registry_owners`, `_state_registry_resolvers`, `_state_resolver_abi`, `_state_resolver_authorizations`, `_state_resolver_contenthashes`, `_state_resolver_eth_addresses`, `_state_resolver_interfaces`, `_state_resolver_pubkeys`, `_state_resolver_reverse_names`, `_test_v1_full`, `_test_v1_registered`, `_test_v4_registered`, `_test_v5_registered`, `_tmp_registration_sample`, `historical_vickrey_registrations`, `labels`, `registration_periods`, `registration_periods_with_history`, `registry`, `resolutions`, `resolvers`, `resolvers_clustered`, `resolvers_extended`, `reverse_records`, `view_daily_summary`，同名结构有变 —，物理设计有变 —。
- **public-data-finance.crypto_ethereum2** ↔ **web3-publicgoods.mempool_dumpster**。仅左 `beacon_blocks`, `beacon_committees`, `beacon_validators_hourly`, `beacon_validators_latest`, `load_metadata`，仅右 `transactions`，同名结构有变 —，物理设计有变 —。
- **web3-publicgoods.ens** ↔ **web3-publicgoods.mempool_dumpster**。仅左 `_agg_registry_activity`, `_agg_registry_hierarchy`, `_agg_resolver_activity`, `_agg_resolver_addresses`, `_agg_resolver_text_records`, `_agg_resolver_texts`, `_debug_reverse_records_unvalidated`, `_decoded_base_registrar_NameMigrated`, `_decoded_base_registrar_NameRegistered`, `_decoded_base_registrar_NameRenewed`, `_decoded_controller_NameRegistered`, `_decoded_controller_NameRegistered_v1`, `_decoded_controller_NameRegistered_v4`, `_decoded_controller_NameRegistered_v5`, `_decoded_controller_NameRenewed`, `_decoded_name_wrapper_ApprovalForAll`, `_decoded_name_wrapper_ExpiryExtended`, `_decoded_name_wrapper_FusesSet`, `_decoded_name_wrapper_NameUnwrapped`, `_decoded_name_wrapper_NameWrapped`, `_decoded_name_wrapper_TransferBatch`, `_decoded_name_wrapper_TransferSingle`, `_decoded_registry_NewOwner`, `_decoded_registry_NewResolver`, `_decoded_registry_Transfer`, `_decoded_resolver_ABIChanged`, `_decoded_resolver_AddrChanged`, `_decoded_resolver_AddressChanged`, `_decoded_resolver_AuthorisationChanged`, `_decoded_resolver_ContenthashChanged`, `_decoded_resolver_InterfaceChanged`, `_decoded_resolver_NameChanged`, `_decoded_resolver_PubkeyChanged`, `_decoded_resolver_TextChanged_v3`, `_decoded_resolver_TextChanged_v4`, `_decoded_resolver_VersionChanged`, `_historical_reverse_traces`, `_raw_base_registrar_events`, `_raw_controller_events`, `_raw_name_wrapper_events`, `_raw_registrar_events`, `_raw_registry_events`, `_raw_resolver_events`, `_resolvers_stats`, `_state_effective_owners`, `_state_name_wrapper_owners`, `_state_registry_labels`, `_state_registry_owners`, `_state_registry_resolvers`, `_state_resolver_abi`, `_state_resolver_authorizations`, `_state_resolver_contenthashes`, `_state_resolver_eth_addresses`, `_state_resolver_interfaces`, `_state_resolver_pubkeys`, `_state_resolver_reverse_names`, `_test_v1_full`, `_test_v1_registered`, `_test_v4_registered`, `_test_v5_registered`, `_tmp_registration_sample`, `historical_vickrey_registrations`, `labels`, `registration_periods`, `registration_periods_with_history`, `registry`, `resolutions`, `resolvers`, `resolvers_clustered`, `resolvers_extended`, `reverse_records`, `view_daily_summary`，仅右 `transactions`，同名结构有变 —，物理设计有变 —。

同链同网络可比较 38 对，证据不完整 138 对。同网络的共识层与执行层仍可能是不同数据范围。

API 声明约束 20 项。逻辑关联中 DECLARED 14，DOCUMENTED 2，INFERRED 330。示例 SQL 作为文档证据，仅做文本校核。关系唯一性、基数与引用完整性未验证。

## SlowMoonShip 数据建模可借鉴的结构

- Bitcoin 式的交易嵌套与 inputs/outputs 双入口适合同时服务交易级浏览和单输入输出级关联。保留父子序号与 UTXO 复合键。
- 同一执行层可复用 EVM 的区块、交易、回执、日志、已解码事件分层。对相同 Schema 的链仍逐链登记金额单位、时区和各层覆盖。
- 保留 Solana 指令和 Sui 对象版本等原生粒度，以跨链概念矩阵统一入口。对 EVM 地址查询参考按发送方、接收方分别提供访问路径的做法。

## 覆盖与可验证范围

完整记录 13 个已知项目的枚举结果和 32 个源页面请求。Google 公共目录、Blockchain Analytics 清单、历史发布材料、社区及提供者目录存在交集。Marketplace 的网页外壳不提供完整可枚举清单，需以精确 ID 与 API 核验。未订阅 Analytics Hub，只有当前身份可见的项目、表型和 Schema。无法保证覆盖不公开列出、地区隔离、招募试用和商业数据。

停更分类采用官方弃用或原始迁移说明，超 365 天静默单列。表修改时间用于观察元数据，无法据此断言链上新鲜度。跨链汇总包含社区数据和可读旧版。0G、Aleo、MANTRA、Base、Celo 等候选的实际结果详见注册表；区域旧标识探测失败不作为删除依据。

0 张表进入表名及类型 SQL 抽检，其中 0 张取得 DDL。原始英文说明按 API 回包保留。中文字段解释来自术语及结构映射。 885 条仅提供结构解释，2146 条仅能部分解释字段名。

## 资源用量

流水线 BigQuery REST 元数据请求 765 次。SQL dry run 0 次，提交 0 次。统计字段 total_bytes_processed 为 0 字节，total_bytes_billed 为 0 字节。实际账单金额未查询。

## 发现来源

- [aleo_listing](https://medium.com/google-cloud/aleo-blockchain-datasets-are-now-available-on-google-bigquery-5269b4d57da0) · 2026-11-26T11:46:22+00:00 · HTTP 403
- [aptos](https://aptos.guide/build/apis/data-providers) · 2026-11-26T11:46:21+00:00 · HTTP 200
- [base_pubsub](https://cloud.google.com/application/web3/discover/realtime-blockchain-events-with-pubsub) · 2026-11-26T11:46:23+00:00 · HTTP 200
- [bitcoin](https://cloud.google.com/blog/topics/public-datasets/bitcoin-in-bigquery-blockchain-analytics-on-public-data) · 2026-11-26T11:46:20+00:00 · HTTP 200
- [bitquery_bsc](https://docs.bitquery.io/docs/cloud/bsc/) · 2026-11-26T11:46:22+00:00 · HTTP 200
- [classix](https://classix.dev/etc-in-bigquery) · 2026-11-26T11:46:22+00:00 · HTTP 200
- [community](https://raw.githubusercontent.com/blockchain-etl/public-datasets/master/README.md) · 2026-11-26T11:46:20+00:00 · HTTP 200
- [digital_assets](https://cloud.google.com/blog/topics/financial-services/google-cloud-launches-dedicated-digital-assets-team) · 2026-11-26T11:46:21+00:00 · HTTP 200
- [ens](https://ens.domains/blog/post/google-bigquery-community-dataset) · 2026-11-26T11:46:22+00:00 · HTTP 200
- [ethereum_model](https://docs.cloud.google.com/blockchain-analytics/docs/dataset-ethereum) · 2026-11-26T11:46:22+00:00 · HTTP 200
- [examples](https://docs.cloud.google.com/blockchain-analytics/docs/example-ethereum) · 2026-11-26T11:46:21+00:00 · HTTP 200
- [expansion](https://cloud.google.com/blog/products/data-analytics/data-for-11-more-blockchains-in-bigquery-public-datasets) · 2026-11-26T11:46:20+00:00 · HTTP 200
- [flashbots](https://raw.githubusercontent.com/flashbots/mempool-dumpster/main/README.md) · 2026-11-26T11:46:23+00:00 · HTTP 200
- [hyperliquid_archive](https://hyperliquid.gitbook.io/hyperliquid-docs/historical-data) · 2026-11-26T11:46:23+00:00 · HTTP 200
- [lakehouse](https://docs.cloud.google.com/lakehouse/docs/public-datasets) · 2026-11-26T11:46:21+00:00 · HTTP 200
- [legacy](https://cloud.google.com/blog/products/data-analytics/introducing-six-new-cryptocurrencies-in-bigquery-public-datasets-and-how-to-analyze-them) · 2026-11-26T11:46:20+00:00 · HTTP 200
- [locations](https://docs.cloud.google.com/blockchain-analytics/docs/locations) · 2026-11-26T11:46:20+00:00 · HTTP 200
- [marketplace](https://console.cloud.google.com/marketplace/browse?filter=solution-type:dataset) · 2026-11-26T11:46:20+00:00 · HTTP 200
- [multiversx](https://docs.multiversx.com/sdk-and-tools/google-bigquery/) · 2026-11-26T11:46:22+00:00 · HTTP 200
- [mumbai_candidate](https://pkg.go.dev/github.com/vocdoni/census3-bigquery/bigquery) · 2026-11-26T11:46:21+00:00 · HTTP 200
- [nodely](https://nodely.io/docs/public/bigquery/) · 2026-11-26T11:46:21+00:00 · HTTP 200
- [public_data](https://docs.cloud.google.com/bigquery/public-data) · 2026-11-26T11:46:20+00:00 · HTTP 200
- [release_notes](https://docs.cloud.google.com/blockchain-analytics/docs/release-notes) · 2026-11-26T11:46:22+00:00 · HTTP 200
- [schema](https://docs.cloud.google.com/blockchain-analytics/docs/schema) · 2026-11-26T11:46:20+00:00 · HTTP 200
- [solana_rpc](https://solana.com/docs/rpc/http/gettransaction) · 2026-11-26T11:46:22+00:00 · HTTP 429
- [stellar](https://stellar.org/blog/developers/beyond-the-blockchain-unlocking-the-power-of-analytics-with-hubble) · 2026-11-26T11:46:21+00:00 · HTTP 200
- [stellar_history](https://developers.stellar.org/docs/data/analytics/hubble/developer-guide/scheduling-and-orchestration/getting-started) · 2026-11-26T11:46:22+00:00 · HTTP 200
- [stellar_metadata](https://developers.stellar.org/docs/data/analytics/hubble/analyst-guide/viewing-metadata) · 2026-11-26T11:46:21+00:00 · HTTP 200
- [subsquid](https://cloud.google.com/blog/products/data-analytics/how-to-unlock-web3-data-with-bigquery-and-subsquid) · 2026-11-26T11:46:21+00:00 · HTTP 200
- [supported](https://docs.cloud.google.com/blockchain-analytics/docs/supported-datasets) · 2026-11-26T11:46:20+00:00 · HTTP 200
- [tektonic](https://tektonic.company/blog/x402-analytics-solana-base) · 2026-11-26T11:46:22+00:00 · HTTP 200
- [tezos_octez](https://octez.tezos.com/docs/active/blocks_ops.html) · 2026-11-26T11:46:22+00:00 · HTTP 200
