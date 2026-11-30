# Avalanche · BigQuery 数据字典

快照 UTC **2026-11-26-review**。

架构标签 EVM、Account-based。Atlas 研究分类；支持重叠；所覆盖网络与数据范围见 dwd_datasets。

[返回全局目录](../index.md) · [分析口径](../data_dictionary.md)

## 数据集与表

### 938420344946.avalanche_contract_chain_eu

<!-- atlas-dataset 938420344946.avalanche_contract_chain_eu 0 0 0 -->

**Mainnet / contract_chain** · UNKNOWN · DEPRECATED_STOPPED · UNAVAILABLE

采集于 2026-11-26T11:46:48+00:00。位置 —。覆盖范围 C-Chain。

用途与来源说明 —。 [发现来源](https://docs.cloud.google.com/blockchain-analytics/docs/locations)

分类依据 数据集标识与链名称映射；Atlas 架构分类；侧链或执行子网按已采集范围标注；Google locations 公告；区域 ID 候选仍以探测验证状态为准；数据集网络后缀；项目所有者与发现来源。

[逻辑 ER 图源](../../diagrams/er/938420344946.avalanche_contract_chain_eu.mmd) · 已采集 0 表、0 字段路径。

采集反馈 get_dataset: accessDenied (HTTP 403)；list_tables: accessDenied (HTTP 403)。

### 938420344946.avalanche_contract_chain_us

<!-- atlas-dataset 938420344946.avalanche_contract_chain_us 0 0 0 -->

**Mainnet / contract_chain** · UNKNOWN · DEPRECATED_STOPPED · UNAVAILABLE

采集于 2026-11-26T11:46:47+00:00。位置 —。覆盖范围 C-Chain。

用途与来源说明 —。 [发现来源](https://docs.cloud.google.com/blockchain-analytics/docs/locations)

分类依据 数据集标识与链名称映射；Atlas 架构分类；侧链或执行子网按已采集范围标注；Google locations 公告；区域 ID 候选仍以探测验证状态为准；数据集网络后缀；项目所有者与发现来源。

[逻辑 ER 图源](../../diagrams/er/938420344946.avalanche_contract_chain_us.mmd) · 已采集 0 表、0 字段路径。

采集反馈 get_dataset: accessDenied (HTTP 403)；list_tables: accessDenied (HTTP 403)。

### bigquery-public-data.crypto_avalanche

<!-- atlas-dataset bigquery-public-data.crypto_avalanche 0 0 0 -->

**Mainnet / mainnet** · GOOGLE_CATALOG · UNKNOWN · UNAVAILABLE

采集于 2026-11-26T11:46:51+00:00。位置 —。覆盖范围 C-Chain。

用途与来源说明 —。 [发现来源](https://pkg.go.dev/github.com/vocdoni/census3-bigquery/bigquery)

分类依据 数据集标识与链名称映射；Atlas 架构分类；侧链或执行子网按已采集范围标注；仅据 API 可访问性、结构与修订时间，生命周期待确认；公开目录上下文与数据集命名；未单列网络的链历史数据默认主网；Google 公共目录所有者；维护方未独立确认。

[逻辑 ER 图源](../../diagrams/er/bigquery-public-data.crypto_avalanche.mmd) · 已采集 0 表、0 字段路径。

采集反馈 get_dataset: notFound (HTTP 404)；list_tables: notFound (HTTP 404)。

### bigquery-public-data.goog_blockchain_avalanche_contract_chain_us

<!-- atlas-dataset bigquery-public-data.goog_blockchain_avalanche_contract_chain_us 5 72 88 -->

**Mainnet / contract_chain** · GOOGLE_MANAGED · ACTIVE_DOCUMENTED · ACCESSIBLE

采集于 2026-11-26T11:46:53+00:00。位置 US。覆盖范围 C-Chain。

用途与来源说明 Comprehensive dataset of Avalanche contract blockchain data, maintained by Google.<br><br>Source listing: &#91;Avalanche Blockchain&#93;(/bigquery;cameo=analyticshub;pageName=listing-detail;pageResource=267067226573.us.cw3_public_datasets_exchange.test_pdp_avalanche_cw3_squid_data_19fd597e4c7)。 [发现来源](https://docs.cloud.google.com/blockchain-analytics/docs/locations)

分类依据 数据集标识与链名称映射；Atlas 架构分类；侧链或执行子网按已采集范围标注；Google locations 明确列为继续维护的替代数据集；数据集网络后缀；Google Blockchain Analytics 官方文档及命名。

[逻辑 ER 图源](../../diagrams/er/bigquery-public-data.goog_blockchain_avalanche_contract_chain_us.mmd) · 已采集 5 表、88 字段路径。

#### 逻辑关联

| 起始表和字段 | 目标表和字段 | 证据 | 说明 |
| --- | --- | --- | --- |
| bigquery-public-data.goog_blockchain_avalanche_contract_chain_us.decoded_events transaction_hash | bigquery-public-data.goog_blockchain_avalanche_contract_chain_us.transactions transaction_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.goog_blockchain_avalanche_contract_chain_us.receipts block_hash | bigquery-public-data.goog_blockchain_avalanche_contract_chain_us.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.goog_blockchain_avalanche_contract_chain_us.logs transaction_hash | bigquery-public-data.goog_blockchain_avalanche_contract_chain_us.transactions transaction_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.goog_blockchain_avalanche_contract_chain_us.transactions block_hash | bigquery-public-data.goog_blockchain_avalanche_contract_chain_us.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.goog_blockchain_avalanche_contract_chain_us.receipts transaction_hash | bigquery-public-data.goog_blockchain_avalanche_contract_chain_us.transactions transaction_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.goog_blockchain_avalanche_contract_chain_us.logs block_hash | bigquery-public-data.goog_blockchain_avalanche_contract_chain_us.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.goog_blockchain_avalanche_contract_chain_us.decoded_events block_hash | bigquery-public-data.goog_blockchain_avalanche_contract_chain_us.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |

#### blocks

<!-- atlas-table "bigquery-public-data.goog_blockchain_avalanche_contract_chain_us.blocks" -->

`VIEW` · 粒度 区块（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| base_fee_per_gas | — | 0 | 9 | INTEGER | NULLABLE | Reserve price that transactions must pay for inclusion in this block. | 每单位 Gas 的基础费用 <br>PUBLISHER_METADATA |
| block_hash | — | 0 | 1 | STRING | NULLABLE | Hash of the block. | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | Number of the block. | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | Unix timestamp when the block was added to the blockchain. | 区块时间戳 <br>PUBLISHER_METADATA |
| difficulty | — | 0 | 12 | RECORD | NULLABLE | Difficulty for this block. | 难度 <br>PUBLISHER_METADATA |
| difficulty.bignumeric_value | difficulty | 1 | 2 | BIGNUMERIC | NULLABLE | Decimal value stored as a bignumeric. | BIGNUMERIC · 值 <br>PUBLISHER_METADATA |
| difficulty.string_value | difficulty | 1 | 1 | STRING | NULLABLE | Decimal value stored as a string. | 字符串 · 值 <br>PUBLISHER_METADATA |
| extra_data | — | 0 | 6 | STRING | NULLABLE | Extra data of this block. Lowercase hex-encoded string prefixed with 0x. | 额外 · 数据 <br>PUBLISHER_METADATA |
| gas_limit | — | 0 | 7 | INTEGER | NULLABLE | Maximum gas allowed in this block. | Gas · 上限 <br>PUBLISHER_METADATA |
| gas_used | — | 0 | 8 | INTEGER | NULLABLE | Total gas used by all transactions in this block. | 已消耗的 Gas <br>PUBLISHER_METADATA |
| logs_bloom | — | 0 | 20 | STRING | NULLABLE | Bloom filter for the logs of the block. | 日志 · 布隆过滤器 <br>PUBLISHER_METADATA |
| miner | — | 0 | 14 | STRING | NULLABLE | Address of the beneficiary to whom the mining rewards were given. | 矿工 <br>PUBLISHER_METADATA |
| mix_hash | — | 0 | 10 | STRING | NULLABLE | 32-byte hash which proves, when combined with the nonce, that a sufficient amount of computation has been carried out on this block. | 混合 · 哈希值 <br>PUBLISHER_METADATA |
| nonce | — | 0 | 11 | BIGNUMERIC | NULLABLE | Used together with the mix hash to show the proof of work. | 随机数或序号 <br>PUBLISHER_METADATA |
| parent_hash | — | 0 | 4 | STRING | NULLABLE | Hash of the parent block. | 父级哈希 <br>PUBLISHER_METADATA |
| receipts_root | — | 0 | 18 | STRING | NULLABLE | Root of the receipts trie of the block. | 交易回执树的根哈希 <br>PUBLISHER_METADATA |
| size | — | 0 | 5 | INTEGER | NULLABLE | Size of this block in bytes. | 大小 <br>PUBLISHER_METADATA |
| state_root | — | 0 | 19 | STRING | NULLABLE | Root of the final state trie of the block. | 状态 · 根 <br>PUBLISHER_METADATA |
| total_difficulty | — | 0 | 13 | RECORD | NULLABLE | Accumulated difficulty of the chain until this block. | 总计 · 难度 <br>PUBLISHER_METADATA |
| total_difficulty.bignumeric_value | total_difficulty | 1 | 2 | BIGNUMERIC | NULLABLE | Decimal value stored as a bignumeric. | BIGNUMERIC · 值 <br>PUBLISHER_METADATA |
| total_difficulty.string_value | total_difficulty | 1 | 1 | STRING | NULLABLE | Decimal value stored as a string. | 字符串 · 值 <br>PUBLISHER_METADATA |
| transactions_root | — | 0 | 17 | STRING | NULLABLE | Root of the transaction trie of the block. Lowercase hex-encoded string prefixed with 0x. | 交易 · 根 <br>PUBLISHER_METADATA |
| uncles | — | 0 | 16 | STRING | REPEATED | Array of uncle hashes. | 叔块 <br>PUBLISHER_METADATA |
| uncles_sha3 | — | 0 | 15 | STRING | NULLABLE | SHA3 of the uncles data in the block. | 叔块 · SHA-3 <br>PUBLISHER_METADATA |

#### decoded_events

<!-- atlas-table "bigquery-public-data.goog_blockchain_avalanche_contract_chain_us.decoded_events" -->

`VIEW` · 粒度 已解码事件（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 7 | STRING | NULLABLE | Contract address that emitted the event | 地址 <br>PUBLISHER_METADATA |
| args | — | 0 | 11 | JSON | NULLABLE | Decoded positional arguments as a JSON string; null for un-decoded events | 参数 <br>PUBLISHER_METADATA |
| block_hash | — | 0 | 1 | STRING | NULLABLE | Block hash | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | Block height | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | Block timestamp (UTC, millisecond precision) | 区块时间戳 <br>PUBLISHER_METADATA |
| event_hash | — | 0 | 8 | STRING | NULLABLE | Topic-0 hash of the event | 事件 · 哈希值 <br>PUBLISHER_METADATA |
| event_signature | — | 0 | 9 | STRING | NULLABLE | Human-readable event signature | 事件 · 签名 <br>PUBLISHER_METADATA |
| log_index | — | 0 | 6 | INTEGER | NULLABLE | Log index within the block | 日志的索引 <br>PUBLISHER_METADATA |
| removed | — | 0 | 12 | BOOLEAN | NULLABLE | Whether the originating log was removed in a reorg | 已移除 <br>PUBLISHER_METADATA |
| topics | — | 0 | 10 | STRING | REPEATED | Raw log topics (including topic-0) | 主题 <br>PUBLISHER_METADATA |
| transaction_hash | — | 0 | 4 | STRING | NULLABLE | Hash of the originating transaction | 交易哈希 <br>PUBLISHER_METADATA |
| transaction_index | — | 0 | 5 | INTEGER | NULLABLE | Transaction index within the block | 交易在区块中的索引 <br>PUBLISHER_METADATA |

#### logs

<!-- atlas-table "bigquery-public-data.goog_blockchain_avalanche_contract_chain_us.logs" -->

`VIEW` · 粒度 日志条目（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 7 | STRING | NULLABLE | Address from which this log originated. | 地址 <br>PUBLISHER_METADATA |
| block_hash | — | 0 | 1 | STRING | NULLABLE | Hash of the block this log was created from. | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | Number of the block this log was created from. | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | Unix timestamp when the log was added to the blockchain. | 区块时间戳 <br>PUBLISHER_METADATA |
| data | — | 0 | 8 | STRING | NULLABLE | Contains one or more 32-byte non-indexed arguments of the log. | 数据 <br>PUBLISHER_METADATA |
| log_index | — | 0 | 6 | INTEGER | NULLABLE | The log's index position in the block. | 日志的索引 <br>PUBLISHER_METADATA |
| removed | — | 0 | 10 | BOOLEAN | NULLABLE | Whether or not the log was orphaned off the main chain. | 已移除 <br>PUBLISHER_METADATA |
| topics | — | 0 | 9 | STRING | REPEATED | Array of 0 to 4 32-byte hex of indexed log arguments. | 主题 <br>PUBLISHER_METADATA |
| transaction_hash | — | 0 | 4 | STRING | NULLABLE | Hash of the transaction this log was created from. | 交易哈希 <br>PUBLISHER_METADATA |
| transaction_index | — | 0 | 5 | INTEGER | NULLABLE | The transaction's index position in the block. | 交易在区块中的索引 <br>PUBLISHER_METADATA |

#### receipts

<!-- atlas-table "bigquery-public-data.goog_blockchain_avalanche_contract_chain_us.receipts" -->

`VIEW` · 粒度 交易回执（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_hash | — | 0 | 1 | STRING | NULLABLE | Hash of the block in which this transaction was located. | 区块哈希 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 2 | TIMESTAMP | NULLABLE | Unix timestamp when the transaction was added to the blockchain. | 区块时间戳 <br>PUBLISHER_METADATA |
| contract_address | — | 0 | 7 | STRING | NULLABLE | Hexadecimal-encoded address of new contract or absent if no contract was created. | 合约 · 地址 <br>PUBLISHER_METADATA |
| cumulative_gas_used | — | 0 | 8 | INTEGER | NULLABLE | Gas used by this and all preceding transactions in the block. | 累计消耗的 Gas <br>PUBLISHER_METADATA |
| effective_gas_price | — | 0 | 10 | INTEGER | NULLABLE | Actual value per gas deducted from the sender's account. | 实际生效 · Gas · 价格 <br>PUBLISHER_METADATA |
| from_address | — | 0 | 5 | STRING | NULLABLE | Address of the sender. | 发送方地址 <br>PUBLISHER_METADATA |
| gas_used | — | 0 | 9 | INTEGER | NULLABLE | Gas used by this transaction alone. | 已消耗的 Gas <br>PUBLISHER_METADATA |
| root | — | 0 | 11 | STRING | NULLABLE | Post-transaction state root. | 根 <br>PUBLISHER_METADATA |
| status | — | 0 | 12 | INTEGER | NULLABLE | Either 1 (success) or 0 (failure). | 状态码 <br>PUBLISHER_METADATA |
| to_address | — | 0 | 6 | STRING | NULLABLE | Address of the receiver. | 接收方地址 <br>PUBLISHER_METADATA |
| transaction_hash | — | 0 | 3 | STRING | NULLABLE | Hash of the transaction. | 交易哈希 <br>PUBLISHER_METADATA |
| transaction_index | — | 0 | 4 | INTEGER | NULLABLE | The transaction's index position in the block. | 交易在区块中的索引 <br>PUBLISHER_METADATA |

#### transactions

<!-- atlas-table "bigquery-public-data.goog_blockchain_avalanche_contract_chain_us.transactions" -->

`VIEW` · 粒度 交易（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| access_list | — | 0 | 15 | RECORD | REPEATED | List of addresses and storage keys that the transaction plans to access and has pre-paid gas for. | 交易预声明访问的地址与存储键列表 <br>PUBLISHER_METADATA |
| access_list.address | access_list | 1 | 1 | STRING | NULLABLE | Address that a particular transaction will access. | 地址 <br>PUBLISHER_METADATA |
| access_list.storage_keys | access_list | 1 | 2 | STRING | REPEATED | List of storage keys a particular transaction will access. | 存储 · 键 <br>PUBLISHER_METADATA |
| block_hash | — | 0 | 1 | STRING | NULLABLE | Hash of the block in which this transaction was located. | 区块哈希 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 2 | TIMESTAMP | NULLABLE | Unix timestamp when the transaction was added to the blockchain. | 区块时间戳 <br>PUBLISHER_METADATA |
| from_address | — | 0 | 6 | STRING | NULLABLE | Address of the sender. | 发送方地址 <br>PUBLISHER_METADATA |
| gas | — | 0 | 10 | INTEGER | NULLABLE | Quantity of gas units provided by the sender. | Gas <br>PUBLISHER_METADATA |
| gas_price | — | 0 | 11 | RECORD | NULLABLE | Price per gas unit provided by the sender in Wei. | Gas 单价 <br>PUBLISHER_METADATA |
| gas_price.bignumeric_value | gas_price | 1 | 2 | BIGNUMERIC | NULLABLE | Decimal value stored as a bignumeric. | BIGNUMERIC · 值 <br>PUBLISHER_METADATA |
| gas_price.string_value | gas_price | 1 | 1 | STRING | NULLABLE | Decimal value stored as a string. | 字符串 · 值 <br>PUBLISHER_METADATA |
| input | — | 0 | 9 | STRING | NULLABLE | Data sent along with the transaction, with a maximum size of 32 bytes. | 输入 <br>PUBLISHER_METADATA |
| max_fee_per_gas | — | 0 | 12 | INTEGER | NULLABLE | Maximum fee per unit of gas for this transaction. | 每单位 Gas 的费用上限 <br>PUBLISHER_METADATA |
| max_priority_fee_per_gas | — | 0 | 13 | INTEGER | NULLABLE | Maximum priority fee per unit of gas for this transaction. | 每单位 Gas 的优先费用上限 <br>PUBLISHER_METADATA |
| nonce | — | 0 | 5 | BIGNUMERIC | NULLABLE | Number of transactions made by the sender prior to this one. | 随机数或序号 <br>PUBLISHER_METADATA |
| r | — | 0 | 16 | RECORD | NULLABLE | ECDSA signature r. | 签名的 r 分量或协议专用字段，见原文 <br>PUBLISHER_METADATA |
| r.bignumeric_value | r | 1 | 2 | BIGNUMERIC | NULLABLE | Decimal value stored as a bignumeric. | BIGNUMERIC · 值 <br>PUBLISHER_METADATA |
| r.string_value | r | 1 | 1 | STRING | NULLABLE | Decimal value stored as a string. | 字符串 · 值 <br>PUBLISHER_METADATA |
| s | — | 0 | 17 | RECORD | NULLABLE | ECDSA signature s. | 签名的 s 分量或协议专用字段，见原文 <br>PUBLISHER_METADATA |
| s.bignumeric_value | s | 1 | 2 | BIGNUMERIC | NULLABLE | Decimal value stored as a bignumeric. | BIGNUMERIC · 值 <br>PUBLISHER_METADATA |
| s.string_value | s | 1 | 1 | STRING | NULLABLE | Decimal value stored as a string. | 字符串 · 值 <br>PUBLISHER_METADATA |
| to_address | — | 0 | 7 | STRING | NULLABLE | Address of the receiver. | 接收方地址 <br>PUBLISHER_METADATA |
| transaction_hash | — | 0 | 3 | STRING | NULLABLE | Hash of the transaction. | 交易哈希 <br>PUBLISHER_METADATA |
| transaction_index | — | 0 | 4 | INTEGER | NULLABLE | The transaction's index position in the block. | 交易在区块中的索引 <br>PUBLISHER_METADATA |
| transaction_type | — | 0 | 14 | INTEGER | NULLABLE | Type of the transaction. | 交易 · 类型 <br>PUBLISHER_METADATA |
| v | — | 0 | 18 | RECORD | NULLABLE | ECDSA signature v. | 签名恢复相关分量或协议专用字段，见原文 <br>PUBLISHER_METADATA |
| v.bignumeric_value | v | 1 | 2 | BIGNUMERIC | NULLABLE | Decimal value stored as a bignumeric. | BIGNUMERIC · 值 <br>PUBLISHER_METADATA |
| v.string_value | v | 1 | 1 | STRING | NULLABLE | Decimal value stored as a string. | 字符串 · 值 <br>PUBLISHER_METADATA |
| value | — | 0 | 8 | RECORD | NULLABLE | Value transferred in Wei. | 值 <br>PUBLISHER_METADATA |
| value.bignumeric_value | value | 1 | 2 | BIGNUMERIC | NULLABLE | Decimal value stored as a bignumeric. | BIGNUMERIC · 值 <br>PUBLISHER_METADATA |
| value.string_value | value | 1 | 1 | STRING | NULLABLE | Decimal value stored as a string. | 字符串 · 值 <br>PUBLISHER_METADATA |

### goog-blockchain.avalanche_contract_chain_eu

<!-- atlas-dataset goog-blockchain.avalanche_contract_chain_eu 0 0 0 -->

**Mainnet / contract_chain** · GOOGLE_MANAGED · DEPRECATED_STOPPED · UNAVAILABLE

采集于 2026-11-26T11:46:56+00:00。位置 —。覆盖范围 C-Chain。

用途与来源说明 —。 [发现来源](https://docs.cloud.google.com/blockchain-analytics/docs/locations)

分类依据 数据集标识与链名称映射；Atlas 架构分类；侧链或执行子网按已采集范围标注；Google locations 公告；区域 ID 候选仍以探测验证状态为准；数据集网络后缀；Google Blockchain Analytics 官方文档及命名。

[逻辑 ER 图源](../../diagrams/er/goog-blockchain.avalanche_contract_chain_eu.mmd) · 已采集 0 表、0 字段路径。

采集反馈 get_dataset: accessDenied (HTTP 403)；list_tables: accessDenied (HTTP 403)。

### goog-blockchain.avalanche_contract_chain_us

<!-- atlas-dataset goog-blockchain.avalanche_contract_chain_us 0 0 0 -->

**Mainnet / contract_chain** · GOOGLE_MANAGED · DEPRECATED_STOPPED · UNAVAILABLE

采集于 2026-11-26T11:46:55+00:00。位置 —。覆盖范围 C-Chain。

用途与来源说明 —。 [发现来源](https://docs.cloud.google.com/blockchain-analytics/docs/locations)

分类依据 数据集标识与链名称映射；Atlas 架构分类；侧链或执行子网按已采集范围标注；Google locations 公告；区域 ID 候选仍以探测验证状态为准；数据集网络后缀；Google Blockchain Analytics 官方文档及命名。

[逻辑 ER 图源](../../diagrams/er/goog-blockchain.avalanche_contract_chain_us.mmd) · 已采集 0 表、0 字段路径。

采集反馈 get_dataset: accessDenied (HTTP 403)；list_tables: accessDenied (HTTP 403)。

## 同链版本与跨链对照

| 数据集 A | 数据集 B | 同名表 | 表名 | 字段类型 | 嵌套 | 物理设计 |
| --- | --- | --- | --- | --- | --- | --- |
| bigquery-public-data.goog_blockchain_arbitrum_one_us | bigquery-public-data.goog_blockchain_avalanche_contract_chain_us | 5 | 1.000 | 1.000 | 1.000 | 1.000 |
| bigquery-public-data.goog_blockchain_avalanche_contract_chain_us | bigquery-public-data.goog_blockchain_cronos_mainnet_us | 5 | 1.000 | 1.000 | 1.000 | 1.000 |
| bigquery-public-data.goog_blockchain_avalanche_contract_chain_us | bigquery-public-data.goog_blockchain_optimism_mainnet_us | 5 | 1.000 | 1.000 | 1.000 | 1.000 |
| bigquery-public-data.goog_blockchain_avalanche_contract_chain_us | bigquery-public-data.goog_blockchain_polygon_mainnet_us | 5 | 1.000 | 1.000 | 1.000 | 1.000 |


## 已知限制

中文说明为 Atlas 术语解释。业务含义待核验的字段保留 API 类型与模式。同名字段可能具有不同业务语义。逻辑关联未用链上数据验证唯一性、引用完整性或基数。
