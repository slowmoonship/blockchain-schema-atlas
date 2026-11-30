# SlowMoonShip 区块链数据建模研究 V0.2

离线证据为 V0.1 封版快照 2026-11-26-review。

## 结论

- **协议决定哪些实体有意义，发布方决定怎样暴露和组织它们。** 本次分类覆盖 30 条链、53 个可读数据集入口及 523 个表或视图。UTXO 输出、NEAR 异步回执、Solana 指令和 Sui 对象版本分别需要自己的粒度与标识域。
- **Schema 相似性常同时包含协议与发布实现的信号。** Bitcoin-like ETL 与 Google EVM Analytics 是有出处的共享设计；同一 Polygon 网络的两种发布口径保留在对照中以观察 ETL 效应。
- **跨链基础模型可以统一标识和血缘。** 事件、资产、状态和金额仍需链特定扩展。本次由 19 组已核验对象归纳 12 个设计模式。

[设计模式目录](../catalog/patterns/index.md) · [公链模型与证据](../catalog/models/index.md) · [模型图](../diagrams/modeling/index.md) · [V0.2 数据字典](../catalog/modeling_data_dictionary.md)

## 协议和发布层为何采用不同结构

| 模型示例 | 协议证据 | 本快照的仓库观察 | 参考 |
| --- | --- | --- | --- |
| Bitcoin / Zcash | UTXO 引用先前输出。Zcash 加入屏蔽交易能力。 | 嵌套 inputs、outputs 与独立入口并存；ETL 对部分 shielded 字段做了映射。 | [来源 1](https://developer.bitcoin.org/reference/transactions.html) · [来源 2](https://zips.z.cash/protocol/protocol.pdf) · [来源 3](https://github.com/blockchain-etl/bitcoin-etl) |
| Ethereum / Avalanche C-Chain / TRON | 执行过程有回执或结果、日志及内部执行记录；Avalanche 图限 C-Chain。 | Google 将 transactions、receipts、logs 和 decoded_events 分层；TRON 另见 tron_internal_transactions。 | [来源 1](https://ethereum.org/developers/docs/apis/json-rpc/) · [来源 2](https://build.avax.network/docs/primary-network/virtual-machines) · [来源 3](https://developers.tron.network/docs/tron-protocol-transaction) · [来源 4](https://docs.cloud.google.com/blockchain-analytics/docs/schema) |
| Solana | 交易是一组有顺序的指令，执行涉及账户。 | Transactions 包含账户与余额变化，Instructions 独立暴露 program_id 和 parent_index。 | [来源 1](https://solana.com/developers/docs/core) |
| Aptos / Sui | Aptos 中资源存于地址下；Sui 的对象以 ID、版本和所有权建模。 | Aptos 发布 changes、resources、modules、table_items；Sui 发布 TRANSACTION_OBJECT，保留对象版本。 | [来源 1](https://aptos.dev/network/blockchain/resources) · [来源 2](https://docs.sui.io/develop/sui-architecture/object-model) · [来源 3](https://docs.sui.io/develop/transactions/transaction-lifecycle) |
| NEAR | 交易可以产生跨合约回执，执行回执可以产生新的回执。 | receipt_origin_transaction、receipt_details、execution_outcomes 拆分来源、回执与执行结果。 | [来源 1](https://github.com/near/nearcore/blob/master/docs/RuntimeSpec/Receipts.md) |
| Stellar / Tezos | 操作有独立含义。Stellar 交易含多个操作；Tezos 区分多种操作与操作组。 | Hubble 暴露 ledger/transaction/operation/effect；Tezos 发布方按操作类型拆表。 | [来源 1](https://stellar.org/blog/developers/try-our-new-analytics-dataset) · [来源 2](https://octez.tezos.com/docs/active/blocks_ops.html) |

按链的模型卡片分别提供协议标签、证据级别与发布结构标签。当前代表入口的多个标签可以并存。其余能读到元数据的链也进入分类，但部分协议标签沿用 V0.1 的分类层级。图中的仓库字段可由本地 ODS 复核。

未取得表级证据的链为 0G、Aleo、Base、Celo、Kusama、MANTRA、Polkadot。

## 四种口径下的盲聚类

仅将表名、表限定字段路径、类型直方图、嵌套及命名形态、分区聚簇和对象类型组合送入距离。聚类前隐去数据集名称、链与提供方列，并在部分结构字符串中屏蔽已知名称词项。聚类后恢复标签用于解读。表与字段词汇仍可能间接泄露技术族特征，故这只是结构盲测。

| 口径 | 向量 | 参与聚类 | 簇数 | 单例簇 | 最多五个簇的规模 |
| --- | --- | --- | --- | --- | --- |
| RAW | 53 | 53 | 28 | 16 | 8, 6, 5, 2, 2 |
| DEDUP | 53 | 52 | 27 | 16 | 8, 6, 6, 2, 2 |
| CORE | 53 | 52 | 26 | 15 | 8, 7, 6, 2, 2 |
| STANDARDIZED | 53 | 52 | 26 | 15 | 8, 7, 6, 2, 2 |

使用平均链接层次聚类，统一距离切值 0.32。切值是便于对照的研究参数，未用标签拟合。RAW 保留原始发布入口；DEDUP 仅按 V0.1 已确证的别名和直接投影证据过滤；CORE 再排除物化对象及匹配派生指标或查询优化规则的对象；STANDARDIZED 在 CORE 上规范化标识符形式及少量命名别名。普通视图可能是唯一公共入口，因此只在有过滤规则证据时排除。

| 结构对照 | RAW | DEDUP | CORE | STANDARDIZED |
| --- | --- | --- | --- | --- |
| 同一底层 Analytics 的入口 · `bigquery-public-data.blockchain_analytics_ethereum_mainnet_us` ↔ `bigquery-public-data.goog_blockchain_ethereum_mainnet_us` | 0.0000 | 合并或过滤 | 合并或过滤 | 合并或过滤 |
| 共同 Bitcoin ETL · `bigquery-public-data.crypto_bitcoin_cash` ↔ `bigquery-public-data.crypto_dogecoin` | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| 相似导出结构与隐私差异 · `bigquery-public-data.crypto_bitcoin` ↔ `bigquery-public-data.crypto_zcash` | 0.1000 | 0.1000 | 0.1000 | 0.1000 |
| 同一发布模板与 EVM 兼容切片 · `bigquery-public-data.goog_blockchain_arbitrum_one_us` ↔ `bigquery-public-data.goog_blockchain_avalanche_contract_chain_us` | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| 同链不同发布实现 · `bigquery-public-data.goog_blockchain_polygon_mainnet_us` ↔ `bigquery-public-data.crypto_polygon` | 0.5454 | 0.5454 | 0.5454 | 0.5454 |
| Move 共同语言与不同状态模型 · `bigquery-public-data.crypto_aptos_mainnet_us` ↔ `bigquery-public-data.crypto_sui_mainnet_us` | 0.7134 | 0.7134 | 0.6768 | 0.6768 |
| 同一发布模板的不同网络 · `bigquery-public-data.crypto_aptos_mainnet_us` ↔ `bigquery-public-data.crypto_aptos_testnet_us` | 0.0000 | 0.0000 | 0.0000 | 0.0000 |

RAW 中，Polygon 同链两个发布方入口的距离为 0.5454，高于同一 Analytics 模板下 Arbitrum One 与 Avalanche C-Chain 的 0.0000。排除派生对象后，Aptos 与 Sui 的距离从 0.7134 降至 0.6768，差异仍明显。数据发布模板和派生层足以改变排序。

上表是距离，越小越相似。同源入口从 DEDUP 起只允许一个代表参加聚类。簇的变化使用共同可比入口中的同簇对比较，从而把样本移除与距离变化分开。

| 口径对照 | 共同入口 | 均同簇 | 仅左同簇 | 仅右同簇 | 同簇对 Jaccard |
| --- | --- | --- | --- | --- | --- |
| RAW → DEDUP | 52 | 61 | 0 | 5 | 0.924 |
| DEDUP → CORE | 52 | 66 | 0 | 6 | 0.917 |
| CORE → STANDARDIZED | 52 | 72 | 0 | 0 | 1.000 |

更换切值会改变簇数。以下统计通过同一棵层次树复算。

| 簇数敏感性 | 0.28 | 0.32 | 0.36 |
| --- | --- | --- | --- |
| RAW | 29 | 28 | 26 |
| DEDUP | 28 | 27 | 26 |
| CORE | 28 | 26 | 25 |
| STANDARDIZED | 28 | 26 | 25 |

公开链接可把文档描述的底层物化视图暴露为普通 VIEW；这里采用快照中可见的表型，将文档底层说明作为补充证据。实体大小、分区布局、V0.1 可见别名和公共视图包装都会改变距离。Bitcoin-like 协议共享 UTXO 语义，但 Google 有公开证据表明它还复用同一套 ETL。Arbitrum One、Avalanche C-Chain 和其他 Google Analytics 发布对象的相似处也不等于共识、最终性或 L2 结算完全相同。 [来源 1](https://cloud.google.com/blog/products/data-analytics/introducing-six-new-cryptocurrencies-in-bigquery-public-datasets) · [来源 2](https://github.com/blockchain-etl/bitcoin-etl) · [来源 3](https://docs.cloud.google.com/blockchain-analytics/docs/schema) · [来源 4](https://build.avax.network/docs/primary-network/virtual-machines)

## 嵌套与扁平各自解决什么问题

交易中的重复 RECORD 保留父级、局部顺序和结构。扁平的 inputs、outputs 或 Instructions 为子项切开检索粒度，可单独定位脚本、输出或程序。消费层应注明一行是一笔交易还是一个子项。不同数组分别展开，用标识和父内序号相连，避免未经声明的多对多乘积。嵌套与独立视图并存仅在元数据能复核的程度上记录。

## SlowMoonShip 自建数仓的基础模型

在 30 个代表入口中，29 个有独立对象匹配纳入上下文，30 个匹配交易或操作对象。这些是对象级规则证据，字段嵌套、发布缺口及链特定对象仍需查模型卡片。

| 层级 | 建议字段或接口 | 保留的协议差异 |
| --- | --- | --- |
| 链与网络 | chain_id、network、provider、model_version、source_snapshot | 同名网络和发布入口分别编目 |
| 纳入上下文 | inclusion_kind、native_id、parent_id、native_order、event_time、finality_state | slot、height、checkpoint、ledger_sequence 各有自己的顺序语义 |
| 交易或操作 | native_tx_id、parent_inclusion_id、submitter_reference、payload_type、observed_at | 有签名的交易、共识操作和 mempool 观测保持不同状态 |
| 执行与事件 | execution_kind、native_execution_id、parent_tx_id、protocol_local_index、raw_payload | 回执、日志、执行结果、调用树、指令和操作效果保持不同粒度 |
| 资产与状态扩展 | asset_id、raw_amount、decimal_scale、unit_source、subject_kind、subject_id、subject_version | UTXO outpoint、账户状态、资源路径、对象版本和隐私不可观测性独立 |

优先启用父子拆分、原始日志与解码分层、高精度双表示。按实测负载选择分区和聚簇，再考虑为查询热点维护物化视图。保留不可观测或不适用状态，避免把缺失隐私金额填为零，也避免把相同字段名当成统一单位。

## 语义分类和适用范围

共 577 条对象标签记录，37 个对象只保留 UNKNOWN。自动标签通过物理对象类型或结构存在性得出；其余由研究规则、发布文档或人工/AI 辅助归纳。每条标签保存证据、方法和置信度。所有关系与图仅解释结构，没有扫描行级数据验证键基数、版本重叠、实际查询加速或费用。
