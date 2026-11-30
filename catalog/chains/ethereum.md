# Ethereum · BigQuery 数据字典

快照 UTC **2026-11-26-review**。

架构标签 EVM、Account-based。Atlas 研究分类；支持重叠；所覆盖网络与数据范围见 dwd_datasets。

[返回全局目录](../index.md) · [分析口径](../data_dictionary.md)

## 数据集与表

### 938420344946.ethereum_goerli_eu

<!-- atlas-dataset 938420344946.ethereum_goerli_eu 0 0 0 -->

**Testnet / goerli** · UNKNOWN · DEPRECATED_STOPPED · UNAVAILABLE

采集于 2026-11-26T11:46:49+00:00。位置 —。覆盖范围 —。

用途与来源说明 —。 [发现来源](https://docs.cloud.google.com/blockchain-analytics/docs/locations)

分类依据 数据集标识与链名称映射；Atlas 架构分类；侧链或执行子网按已采集范围标注；Google locations 公告；区域 ID 候选仍以探测验证状态为准；数据集网络后缀；项目所有者与发现来源。

[逻辑 ER 图源](../../diagrams/er/938420344946.ethereum_goerli_eu.mmd) · 已采集 0 表、0 字段路径。

采集反馈 get_dataset: accessDenied (HTTP 403)；list_tables: accessDenied (HTTP 403)。

### 938420344946.ethereum_goerli_us

<!-- atlas-dataset 938420344946.ethereum_goerli_us 0 0 0 -->

**Testnet / goerli** · UNKNOWN · DEPRECATED_STOPPED · UNAVAILABLE

采集于 2026-11-26T11:46:48+00:00。位置 —。覆盖范围 —。

用途与来源说明 —。 [发现来源](https://docs.cloud.google.com/blockchain-analytics/docs/locations)

分类依据 数据集标识与链名称映射；Atlas 架构分类；侧链或执行子网按已采集范围标注；Google locations 公告；区域 ID 候选仍以探测验证状态为准；数据集网络后缀；项目所有者与发现来源。

[逻辑 ER 图源](../../diagrams/er/938420344946.ethereum_goerli_us.mmd) · 已采集 0 表、0 字段路径。

采集反馈 get_dataset: accessDenied (HTTP 403)；list_tables: accessDenied (HTTP 403)。

### 938420344946.ethereum_mainnet_eu

<!-- atlas-dataset 938420344946.ethereum_mainnet_eu 0 0 0 -->

**Mainnet / mainnet** · UNKNOWN · DEPRECATED_STOPPED · UNAVAILABLE

采集于 2026-11-26T11:46:49+00:00。位置 —。覆盖范围 —。

用途与来源说明 —。 [发现来源](https://docs.cloud.google.com/blockchain-analytics/docs/locations)

分类依据 数据集标识与链名称映射；Atlas 架构分类；侧链或执行子网按已采集范围标注；Google locations 公告；区域 ID 候选仍以探测验证状态为准；公开目录上下文与数据集命名；未单列网络的链历史数据默认主网；项目所有者与发现来源。

[逻辑 ER 图源](../../diagrams/er/938420344946.ethereum_mainnet_eu.mmd) · 已采集 0 表、0 字段路径。

采集反馈 get_dataset: accessDenied (HTTP 403)；list_tables: accessDenied (HTTP 403)。

### 938420344946.ethereum_mainnet_us

<!-- atlas-dataset 938420344946.ethereum_mainnet_us 0 0 0 -->

**Mainnet / mainnet** · UNKNOWN · DEPRECATED_STOPPED · UNAVAILABLE

采集于 2026-11-26T11:46:48+00:00。位置 —。覆盖范围 —。

用途与来源说明 —。 [发现来源](https://docs.cloud.google.com/blockchain-analytics/docs/locations)

分类依据 数据集标识与链名称映射；Atlas 架构分类；侧链或执行子网按已采集范围标注；Google locations 公告；区域 ID 候选仍以探测验证状态为准；公开目录上下文与数据集命名；未单列网络的链历史数据默认主网；项目所有者与发现来源。

[逻辑 ER 图源](../../diagrams/er/938420344946.ethereum_mainnet_us.mmd) · 已采集 0 表、0 字段路径。

采集反馈 get_dataset: accessDenied (HTTP 403)；list_tables: accessDenied (HTTP 403)。

### bigquery-public-data.blockchain_analytics_ethereum_mainnet_us

<!-- atlas-dataset bigquery-public-data.blockchain_analytics_ethereum_mainnet_us 12 178 207 -->

**Mainnet / mainnet** · GOOGLE_MANAGED · UNKNOWN · ACCESSIBLE

采集于 2026-11-26T11:46:50+00:00。位置 US。覆盖范围 —。

用途与来源说明 Comprehensive dataset of Ethereum blockchain data, maintained by Google.<br><br>Source listing: &#91;Ethereum Blockchain - Preview&#93;(/bigquery;cameo=analyticshub;pageName=listing-detail;pageResource=267067226573.us.cw3_public_datasets_exchange.ethereum_blockchain_preview_1a01f46e923)。 [发现来源](https://docs.cloud.google.com/blockchain-analytics/docs/dataset-ethereum)

分类依据 数据集标识与链名称映射；Atlas 架构分类；侧链或执行子网按已采集范围标注；API 可见；与 replacement 的源引用及 Schema 可比较；公开目录上下文与数据集命名；未单列网络的链历史数据默认主网；Google Blockchain Analytics 官方文档及命名。

[逻辑 ER 图源](../../diagrams/er/bigquery-public-data.blockchain_analytics_ethereum_mainnet_us.mmd) · 已采集 12 表、207 字段路径。

#### 逻辑关联

| 起始表和字段 | 目标表和字段 | 证据 | 说明 |
| --- | --- | --- | --- |
| bigquery-public-data.blockchain_analytics_ethereum_mainnet_us.receipts block_hash | bigquery-public-data.blockchain_analytics_ethereum_mainnet_us.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.blockchain_analytics_ethereum_mainnet_us.transactions_by_from_address transaction_hash | bigquery-public-data.blockchain_analytics_ethereum_mainnet_us.transactions transaction_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.blockchain_analytics_ethereum_mainnet_us.logs transaction_hash | bigquery-public-data.blockchain_analytics_ethereum_mainnet_us.transactions transaction_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.blockchain_analytics_ethereum_mainnet_us.accounts_state_by_address block_hash | bigquery-public-data.blockchain_analytics_ethereum_mainnet_us.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.blockchain_analytics_ethereum_mainnet_us.traces block_hash | bigquery-public-data.blockchain_analytics_ethereum_mainnet_us.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.blockchain_analytics_ethereum_mainnet_us.token_transfers transaction_hash | bigquery-public-data.blockchain_analytics_ethereum_mainnet_us.transactions transaction_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.blockchain_analytics_ethereum_mainnet_us.accounts_state block_hash | bigquery-public-data.blockchain_analytics_ethereum_mainnet_us.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.blockchain_analytics_ethereum_mainnet_us.decoded_events block_hash | bigquery-public-data.blockchain_analytics_ethereum_mainnet_us.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.blockchain_analytics_ethereum_mainnet_us.decoded_events transaction_hash | bigquery-public-data.blockchain_analytics_ethereum_mainnet_us.transactions transaction_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.blockchain_analytics_ethereum_mainnet_us.transactions block_hash | bigquery-public-data.blockchain_analytics_ethereum_mainnet_us.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.blockchain_analytics_ethereum_mainnet_us.token_transfers block_hash | bigquery-public-data.blockchain_analytics_ethereum_mainnet_us.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.blockchain_analytics_ethereum_mainnet_us.transactions_by_to_address transaction_hash | bigquery-public-data.blockchain_analytics_ethereum_mainnet_us.transactions transaction_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.blockchain_analytics_ethereum_mainnet_us.transactions_by_to_address block_hash | bigquery-public-data.blockchain_analytics_ethereum_mainnet_us.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.blockchain_analytics_ethereum_mainnet_us.logs block_hash | bigquery-public-data.blockchain_analytics_ethereum_mainnet_us.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.blockchain_analytics_ethereum_mainnet_us.receipts transaction_hash | bigquery-public-data.blockchain_analytics_ethereum_mainnet_us.transactions transaction_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.blockchain_analytics_ethereum_mainnet_us.transactions_by_from_address block_hash | bigquery-public-data.blockchain_analytics_ethereum_mainnet_us.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.blockchain_analytics_ethereum_mainnet_us.traces transaction_hash | bigquery-public-data.blockchain_analytics_ethereum_mainnet_us.transactions transaction_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |

#### accounts

<!-- atlas-table "bigquery-public-data.blockchain_analytics_ethereum_mainnet_us.accounts" -->

`VIEW` · 粒度 账户或账户观测记录（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 1 | STRING | NULLABLE | 未提供 | 地址 <br>DOCUMENTED · Ethereum Analytics 把地址按小写索引。地址的发送方、接收方或合约角色须按表与原始说明读取。 [依据](https://docs.cloud.google.com/blockchain-analytics/docs/schema) |
| code | — | 0 | 3 | STRING | NULLABLE | 未提供 | 代码 <br>INFERRED |
| code_hash | — | 0 | 2 | STRING | NULLABLE | 未提供 | 代码 · 哈希值 <br>INFERRED |
| is_contract | — | 0 | 4 | BOOLEAN | NULLABLE | 未提供 | 是否 · 合约 <br>INFERRED |

#### accounts_state

<!-- atlas-table "bigquery-public-data.blockchain_analytics_ethereum_mainnet_us.accounts_state" -->

`VIEW` · 粒度 指定区块高度的账户状态记录（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| account_proof | — | 0 | 10 | STRING | REPEATED | Merkle proof for verifying the account balance at the given block. An array of RLP-serialized Merkle tree nodes, starting with the state root node. | 账户 · 证明 <br>PUBLISHER_METADATA |
| address | — | 0 | 4 | STRING | NULLABLE | Address identifying the account. | 地址 <br>DOCUMENTED · Ethereum Analytics 把地址按小写索引。地址的发送方、接收方或合约角色须按表与原始说明读取。 [依据](https://docs.cloud.google.com/blockchain-analytics/docs/schema) |
| balance | — | 0 | 6 | BIGNUMERIC | NULLABLE | Native Ether balance of the account in Wei. A decimal number represented as a BIGNUMERIC to preserve up to 128-bit numeric precision. | 余额 <br>PUBLISHER_METADATA |
| balance_lossless | — | 0 | 7 | STRING | NULLABLE | Native Ether balance of the account in Wei. A decimal number represented in STRING format to preserve full 256-bit numeric precision. | 余额 · 无损表示 <br>DOCUMENTED · 对应数值的无损十进制文本。按原字段的资产单位解读，避免先转浮点再比较。 [依据](https://docs.cloud.google.com/blockchain-analytics/docs/dataset-ethereum) |
| block_hash | — | 0 | 1 | STRING | NULLABLE | Hash of the block this account state was indexed from. | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | Number of the block this account state was indexed from. | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | Unix timestamp when the block was added to the blockchain. | 区块时间戳 <br>DOCUMENTED · 区块时间戳。API TIMESTAMP 是绝对时间点，Google 以该字段描述月粒度时间分区。 [依据](https://docs.cloud.google.com/blockchain-analytics/docs/schema) |
| code | — | 0 | 9 | STRING | NULLABLE | Compiled bytecode of this account in hexadecimal format, given the account is a smart contract. | 代码 <br>PUBLISHER_METADATA |
| code_hash | — | 0 | 8 | STRING | NULLABLE | Hash of the code of the account. For all externally-owned accounts this will be "0xc5d2460186f7233c927e7db2dcc703c0e500b653ca82273b7bfad8045d85a470". This is the hash when there is no code present. | 代码 · 哈希值 <br>PUBLISHER_METADATA |
| nonce | — | 0 | 5 | INTEGER | NULLABLE | Nonce (transaction count) associated with this account at this block. | 随机数或序号 <br>PUBLISHER_METADATA |
| storage_hash | — | 0 | 11 | STRING | NULLABLE | Hash of the storage root representing a Merkle proof. For all non-smart contract accounts this will be "0x56e81f171bcc55a6ff8345e692c0f86e5b48e01b996cadc001622fb5e363b421". This is the hash of an empty Merkle tree. | 存储 · 哈希值 <br>PUBLISHER_METADATA |

#### accounts_state_by_address

<!-- atlas-table "bigquery-public-data.blockchain_analytics_ethereum_mainnet_us.accounts_state_by_address" -->

`VIEW` · 粒度 指定区块高度的账户状态记录（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| account_proof | — | 0 | 10 | STRING | REPEATED | 未提供 | 账户 · 证明 <br>INFERRED |
| address | — | 0 | 4 | STRING | NULLABLE | 未提供 | 地址 <br>DOCUMENTED · Ethereum Analytics 把地址按小写索引。地址的发送方、接收方或合约角色须按表与原始说明读取。 [依据](https://docs.cloud.google.com/blockchain-analytics/docs/schema) |
| balance | — | 0 | 6 | BIGNUMERIC | NULLABLE | 未提供 | 余额 <br>INFERRED |
| balance_lossless | — | 0 | 7 | STRING | NULLABLE | 未提供 | 余额 · 无损表示 <br>DOCUMENTED · 对应数值的无损十进制文本。按原字段的资产单位解读，避免先转浮点再比较。 [依据](https://docs.cloud.google.com/blockchain-analytics/docs/dataset-ethereum) |
| block_hash | — | 0 | 1 | STRING | NULLABLE | 未提供 | 区块哈希 <br>INFERRED |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| code | — | 0 | 9 | STRING | NULLABLE | 未提供 | 代码 <br>INFERRED |
| code_hash | — | 0 | 8 | STRING | NULLABLE | 未提供 | 代码 · 哈希值 <br>INFERRED |
| nonce | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 随机数或序号 <br>INFERRED |
| storage_hash | — | 0 | 11 | STRING | NULLABLE | 未提供 | 存储 · 哈希值 <br>INFERRED |

#### blocks

<!-- atlas-table "bigquery-public-data.blockchain_analytics_ethereum_mainnet_us.blocks" -->

`VIEW` · 粒度 区块（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| base_fee_per_gas | — | 0 | 9 | INTEGER | NULLABLE | Reserve price that transactions must pay for inclusion in this block. | 每单位 Gas 的基础费用 <br>PUBLISHER_METADATA |
| block_hash | — | 0 | 1 | STRING | NULLABLE | Hash of the block. | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | Number of the block. | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | Unix timestamp when the block was added to the blockchain. | 区块时间戳 <br>DOCUMENTED · 区块时间戳。API TIMESTAMP 是绝对时间点，Google 以该字段描述月粒度时间分区。 [依据](https://docs.cloud.google.com/blockchain-analytics/docs/schema) |
| difficulty | — | 0 | 12 | BIGNUMERIC | NULLABLE | Difficulty for this block. | 难度 <br>PUBLISHER_METADATA |
| extra_data | — | 0 | 6 | STRING | NULLABLE | Extra data of this block. | 额外 · 数据 <br>PUBLISHER_METADATA |
| gas_limit | — | 0 | 7 | INTEGER | NULLABLE | Maximum gas allowed in this block. | Gas · 上限 <br>PUBLISHER_METADATA |
| gas_used | — | 0 | 8 | INTEGER | NULLABLE | Total gas used by all transactions in this block. | 已消耗的 Gas <br>PUBLISHER_METADATA |
| logs_bloom | — | 0 | 20 | STRING | NULLABLE | Bloom filter for the logs of the block. | 日志 · 布隆过滤器 <br>PUBLISHER_METADATA |
| miner | — | 0 | 14 | STRING | NULLABLE | Address of the beneficiary to whom the mining rewards were given. | 矿工 <br>PUBLISHER_METADATA |
| mix_hash | — | 0 | 10 | STRING | NULLABLE | 32-byte hash which proves, when combined with the nonce, that a sufficient amount of computation has been carried out on this block. | 混合 · 哈希值 <br>PUBLISHER_METADATA |
| nonce | — | 0 | 11 | STRING | NULLABLE | 8-byte integer in hexadecimal format. Used together with the mix hash to show the proof of work. | 随机数或序号 <br>PUBLISHER_METADATA |
| parent_hash | — | 0 | 4 | STRING | NULLABLE | Hash of the parent block. | 父级哈希 <br>PUBLISHER_METADATA |
| receipts_root | — | 0 | 18 | STRING | NULLABLE | Root of the receipts trie of the block. | 交易回执树的根哈希 <br>PUBLISHER_METADATA |
| sha3_uncles | — | 0 | 15 | STRING | NULLABLE | SHA3 of the uncles data in the block. | SHA-3 · 叔块 <br>PUBLISHER_METADATA |
| size | — | 0 | 5 | INTEGER | NULLABLE | Size of this block in bytes. | 大小 <br>PUBLISHER_METADATA |
| state_root | — | 0 | 19 | STRING | NULLABLE | Root of the final state trie of the block. | 状态 · 根 <br>PUBLISHER_METADATA |
| total_difficulty | — | 0 | 13 | BIGNUMERIC | NULLABLE | Accumulated difficulty of the chain until this block. | 总计 · 难度 <br>PUBLISHER_METADATA |
| transaction_count | — | 0 | 16 | INTEGER | NULLABLE | Number of transactions in the block. | 交易 · 数量 <br>PUBLISHER_METADATA |
| transactions_root | — | 0 | 17 | STRING | NULLABLE | Root of the transaction trie of the block. | 交易 · 根 <br>PUBLISHER_METADATA |
| withdrawals | — | 0 | 22 | RECORD | REPEATED | Validator withdrawals. | 提款 <br>PUBLISHER_METADATA |
| withdrawals.address | withdrawals | 1 | 3 | STRING | NULLABLE | Recipient address for withdrawal value. | 地址 <br>PUBLISHER_METADATA |
| withdrawals.amount | withdrawals | 1 | 4 | BIGNUMERIC | NULLABLE | Value transferred by the withdrawal in Wei. A decimal number represented as a BIGNUMERIC to preserve up to 128-bit numeric precision. | 金额 <br>PUBLISHER_METADATA |
| withdrawals.amount_lossless | withdrawals | 1 | 5 | STRING | NULLABLE | Value transferred by the withdrawal in Wei. A decimal number represented in STRING format to preserve full 256-bit numeric precision. | 金额 · 无损表示 <br>DOCUMENTED · 对应数值的无损十进制文本。按原字段的资产单位解读，避免先转浮点再比较。 [依据](https://docs.cloud.google.com/blockchain-analytics/docs/dataset-ethereum) |
| withdrawals.index | withdrawals | 1 | 1 | INTEGER | NULLABLE | Index of the withdrawal. | 索引 <br>PUBLISHER_METADATA |
| withdrawals.validator_index | withdrawals | 1 | 2 | INTEGER | NULLABLE | Index of the validator that generated withdrawal. | 验证者 · 索引 <br>PUBLISHER_METADATA |
| withdrawals_root | — | 0 | 21 | STRING | NULLABLE | Validator withdrawal root. | 提款 · 根 <br>PUBLISHER_METADATA |

#### decoded_events

<!-- atlas-table "bigquery-public-data.blockchain_analytics_ethereum_mainnet_us.decoded_events" -->

`VIEW` · 粒度 已解码事件（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 7 | STRING | NULLABLE | Address from which this event originated. | 地址 <br>PUBLISHER_METADATA |
| args | — | 0 | 11 | JSON | NULLABLE | The decoded arguments of the event as a JSON array. | 参数 <br>PUBLISHER_METADATA |
| block_hash | — | 0 | 1 | STRING | NULLABLE | Hash of the block this event was emitted from. | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | Number of the block this event was emitted from. | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | Unix timestamp when the block was added to the blockchain. | 区块时间戳 <br>DOCUMENTED · 区块时间戳。API TIMESTAMP 是绝对时间点，Google 以该字段描述月粒度时间分区。 [依据](https://docs.cloud.google.com/blockchain-analytics/docs/schema) |
| event_hash | — | 0 | 8 | STRING | NULLABLE | Keccak hash of the event signature. | 事件 · 哈希值 <br>PUBLISHER_METADATA |
| event_signature | — | 0 | 9 | STRING | NULLABLE | Function signature of the event. | 事件 · 签名 <br>PUBLISHER_METADATA |
| log_index | — | 0 | 6 | INTEGER | NULLABLE | The event's index position in the block. | 日志的索引 <br>PUBLISHER_METADATA |
| removed | — | 0 | 12 | BOOLEAN | NULLABLE | Whether or not the event was orphaned off the main chain. | 已移除 <br>PUBLISHER_METADATA |
| topics | — | 0 | 10 | STRING | REPEATED | The original indexed topics of the event. | 主题 <br>PUBLISHER_METADATA |
| transaction_hash | — | 0 | 4 | STRING | NULLABLE | Hash of the transaction this event was emitted from. | 交易哈希 <br>PUBLISHER_METADATA |
| transaction_index | — | 0 | 5 | INTEGER | NULLABLE | The transaction's index position in the block. | 交易在区块中的索引 <br>PUBLISHER_METADATA |

#### logs

<!-- atlas-table "bigquery-public-data.blockchain_analytics_ethereum_mainnet_us.logs" -->

`VIEW` · 粒度 日志条目（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 7 | STRING | NULLABLE | Address from which this log originated. | 地址 <br>DOCUMENTED · Ethereum Analytics 把地址按小写索引。地址的发送方、接收方或合约角色须按表与原始说明读取。 [依据](https://docs.cloud.google.com/blockchain-analytics/docs/schema) |
| block_hash | — | 0 | 1 | STRING | NULLABLE | Hash of the block this log was created from. | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | Number of the block this log was created from. | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | Unix timestamp when the block was added to the blockchain. | 区块时间戳 <br>DOCUMENTED · 区块时间戳。API TIMESTAMP 是绝对时间点，Google 以该字段描述月粒度时间分区。 [依据](https://docs.cloud.google.com/blockchain-analytics/docs/schema) |
| data | — | 0 | 8 | STRING | NULLABLE | Contains one or more 32-byte non-indexed arguments of the log. | 数据 <br>PUBLISHER_METADATA |
| log_index | — | 0 | 6 | INTEGER | NULLABLE | The log's index position in the block. | 日志的索引 <br>PUBLISHER_METADATA |
| removed | — | 0 | 10 | BOOLEAN | NULLABLE | Whether or not the log was orphaned off the main chain. | 已移除 <br>PUBLISHER_METADATA |
| topics | — | 0 | 9 | STRING | REPEATED | Array of 0 to 4 32-byte hex of indexed log arguments. | 主题 <br>PUBLISHER_METADATA |
| transaction_hash | — | 0 | 4 | STRING | NULLABLE | Hash of the transaction this log was created from. | 交易哈希 <br>PUBLISHER_METADATA |
| transaction_index | — | 0 | 5 | INTEGER | NULLABLE | The transaction's index position in the block. | 交易在区块中的索引 <br>PUBLISHER_METADATA |

#### receipts

<!-- atlas-table "bigquery-public-data.blockchain_analytics_ethereum_mainnet_us.receipts" -->

`VIEW` · 粒度 交易回执（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_hash | — | 0 | 1 | STRING | NULLABLE | Hash of the block in which this transaction was located. | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | Number of the block in which this transaction was located. | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | Unix timestamp when the block was added to the blockchain. | 区块时间戳 <br>DOCUMENTED · 区块时间戳。API TIMESTAMP 是绝对时间点，Google 以该字段描述月粒度时间分区。 [依据](https://docs.cloud.google.com/blockchain-analytics/docs/schema) |
| contract_address | — | 0 | 8 | STRING | NULLABLE | Hexadecimal-encoded address of new contract or absent if no contract was created. | 合约 · 地址 <br>DOCUMENTED · Ethereum Analytics 把地址按小写索引。地址的发送方、接收方或合约角色须按表与原始说明读取。 [依据](https://docs.cloud.google.com/blockchain-analytics/docs/schema) |
| cumulative_gas_used | — | 0 | 9 | INTEGER | NULLABLE | Gas used by this and all preceding transactions in the block. | 累计消耗的 Gas <br>PUBLISHER_METADATA |
| effective_gas_price | — | 0 | 11 | INTEGER | NULLABLE | Actual value per gas deducted from the sender's account. | 实际生效 · Gas · 价格 <br>DOCUMENTED · Google 的 EIP-1559 示例以 gas_used 表示 Gas 消耗量，以 effective_gas_price 表示有效 Gas 单价。两者计算总费用时须保留整数精度。 [依据](https://docs.cloud.google.com/blockchain-analytics/docs/example-ethereum) |
| from_address | — | 0 | 6 | STRING | NULLABLE | Address of the sender. | 发送方地址 <br>DOCUMENTED · Ethereum Analytics 把地址按小写索引。地址的发送方、接收方或合约角色须按表与原始说明读取。 [依据](https://docs.cloud.google.com/blockchain-analytics/docs/schema) |
| gas_used | — | 0 | 10 | INTEGER | NULLABLE | Gas used by this transaction alone. | 已消耗的 Gas <br>DOCUMENTED · Google 的 EIP-1559 示例以 gas_used 表示 Gas 消耗量，以 effective_gas_price 表示有效 Gas 单价。两者计算总费用时须保留整数精度。 [依据](https://docs.cloud.google.com/blockchain-analytics/docs/example-ethereum) |
| logs_bloom | — | 0 | 12 | STRING | NULLABLE | Bloom filter of the logs from this transaction. | 日志 · 布隆过滤器 <br>PUBLISHER_METADATA |
| root | — | 0 | 13 | STRING | NULLABLE | Post-transaction state root. | 根 <br>PUBLISHER_METADATA |
| status | — | 0 | 14 | INTEGER | NULLABLE | Either 1 (success) or 0 (failure). | 状态码 <br>PUBLISHER_METADATA |
| to_address | — | 0 | 7 | STRING | NULLABLE | Address of the receiver. | 接收方地址 <br>DOCUMENTED · Ethereum Analytics 把地址按小写索引。地址的发送方、接收方或合约角色须按表与原始说明读取。 [依据](https://docs.cloud.google.com/blockchain-analytics/docs/schema) |
| transaction_hash | — | 0 | 4 | STRING | NULLABLE | Hash of the transaction. | 交易哈希 <br>PUBLISHER_METADATA |
| transaction_index | — | 0 | 5 | INTEGER | NULLABLE | The transaction's index position in the block. | 交易在区块中的索引 <br>PUBLISHER_METADATA |

#### token_transfers

<!-- atlas-table "bigquery-public-data.blockchain_analytics_ethereum_mainnet_us.token_transfers" -->

`VIEW` · 粒度 代币转账条目（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 8 | STRING | NULLABLE | Address from which this event originated. | 地址 <br>PUBLISHER_METADATA |
| batch_index | — | 0 | 7 | INTEGER | NULLABLE | The transfer's position in the batch transfer event. | 批次 · 索引 <br>PUBLISHER_METADATA |
| block_hash | — | 0 | 1 | STRING | NULLABLE | Hash of the block this event was emitted from. | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | Number of the block this event was emitted from. | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | Unix timestamp when the block was added to the blockchain. | 区块时间戳 <br>PUBLISHER_METADATA |
| event_hash | — | 0 | 10 | STRING | NULLABLE | Keccak hash of the event signature. | 事件 · 哈希值 <br>PUBLISHER_METADATA |
| event_index | — | 0 | 6 | INTEGER | NULLABLE | The event's index position in the block. | 事件 · 索引 <br>PUBLISHER_METADATA |
| event_signature | — | 0 | 11 | STRING | NULLABLE | Function signature of the event. | 事件 · 签名 <br>PUBLISHER_METADATA |
| event_type | — | 0 | 9 | STRING | NULLABLE | Token standard that matches the event. | 事件 · 类型 <br>PUBLISHER_METADATA |
| from_address | — | 0 | 13 | STRING | NULLABLE | Address of the previous owner of the token(s). | 发送方地址 <br>PUBLISHER_METADATA |
| operator_address | — | 0 | 12 | STRING | NULLABLE | Address of the transfer operator. | 运营者 · 地址 <br>PUBLISHER_METADATA |
| quantity | — | 0 | 16 | STRING | NULLABLE | Quantity of tokens being transferred. | `quantity` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| removed | — | 0 | 17 | BOOLEAN | NULLABLE | Whether or not the event was orphaned off the main chain. | 已移除 <br>PUBLISHER_METADATA |
| to_address | — | 0 | 14 | STRING | NULLABLE | Address of the new owner of the token(s). | 接收方地址 <br>PUBLISHER_METADATA |
| token_id | — | 0 | 15 | STRING | NULLABLE | Identifier of the token(s) being transferred. | 代币标识 <br>PUBLISHER_METADATA |
| transaction_hash | — | 0 | 4 | STRING | NULLABLE | Hash of the transaction this event was emitted from. | 交易哈希 <br>PUBLISHER_METADATA |
| transaction_index | — | 0 | 5 | INTEGER | NULLABLE | The transaction's index position in the block. | 交易在区块中的索引 <br>PUBLISHER_METADATA |

#### traces

<!-- atlas-table "bigquery-public-data.blockchain_analytics_ethereum_mainnet_us.traces" -->

`VIEW` · 粒度 执行轨迹条目（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| action | — | 0 | 9 | RECORD | NULLABLE | Action being carried out by this trace. | 动作 <br>PUBLISHER_METADATA |
| action.author | action | 1 | 9 | STRING | NULLABLE | Recipient of the block or uncle reward. Available only for "reward" traces. | `author` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA · 区块或叔块奖励领受方，仅用于 reward 轨迹。 [依据](https://bigquery.googleapis.com/bigquery/v2/projects/bigquery-public-data/datasets/blockchain_analytics_ethereum_mainnet_us/tables/traces) |
| action.call_type | action | 1 | 3 | STRING | NULLABLE | Trace call type. One of "call", "callcode", "staticcall" or "delegatecall". Available only for "call" traces. | 调用 · 类型 <br>PUBLISHER_METADATA |
| action.from_address | action | 1 | 1 | STRING | NULLABLE | Address of the sender. Null for "suicide" and "reward" traces. | 发送方地址 <br>PUBLISHER_METADATA |
| action.gas | action | 1 | 4 | INTEGER | NULLABLE | Amount of gas provided by the sender. | Gas <br>PUBLISHER_METADATA |
| action.init | action | 1 | 8 | STRING | NULLABLE | Input sent along with the transaction that deploys the contract. Available only for "create" traces. | `init` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA · 合约部署交易附带的初始化输入，仅出现于 create 轨迹。 [依据](https://bigquery.googleapis.com/bigquery/v2/projects/bigquery-public-data/datasets/blockchain_analytics_ethereum_mainnet_us/tables/traces) |
| action.input | action | 1 | 5 | STRING | NULLABLE | Input sent along with the transaction. Available only for "call" traces. | 输入 <br>PUBLISHER_METADATA |
| action.refund_address | action | 1 | 11 | STRING | NULLABLE | Address to which the remaining balance of a suicided contract was transferred. Value is set only for "suicide" traces. | refund · 地址（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA · 接收自毁合约剩余余额的地址，仅用于对应轨迹。 [依据](https://bigquery.googleapis.com/bigquery/v2/projects/bigquery-public-data/datasets/blockchain_analytics_ethereum_mainnet_us/tables/traces) |
| action.refund_balance | action | 1 | 12 | BIGNUMERIC | NULLABLE | Refund balance in Wei for a suicided contract. A decimal number represented as a BIGNUMERIC to preserve up to 128-bit numeric precision. Available only for "suicide" traces. | refund · 余额（BIGNUMERIC）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA · 自毁合约退回余额，单位 Wei，使用 BIGNUMERIC。 [依据](https://bigquery.googleapis.com/bigquery/v2/projects/bigquery-public-data/datasets/blockchain_analytics_ethereum_mainnet_us/tables/traces) |
| action.refund_balance_lossless | action | 1 | 13 | STRING | NULLABLE | Refund balance in Wei for a suicided contract. A decimal number represented in STRING format to preserve full 256-bit numeric precision. Available only for "suicide" traces. | refund · 余额 · 无损表示（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA · 自毁合约退回余额，单位 Wei。该列采用无损十进制文本。 [依据](https://bigquery.googleapis.com/bigquery/v2/projects/bigquery-public-data/datasets/blockchain_analytics_ethereum_mainnet_us/tables/traces) |
| action.reward_type | action | 1 | 10 | STRING | NULLABLE | Reward type. One of "block" or "uncle". Available only for "reward" traces. | 奖励 · 类型 <br>PUBLISHER_METADATA |
| action.self_destructed_address | action | 1 | 14 | STRING | NULLABLE | Address of the contract being self-destructed. Available only for "suicide" traces. | self · destructed · 地址（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA · 自毁合约自身的地址。 [依据](https://bigquery.googleapis.com/bigquery/v2/projects/bigquery-public-data/datasets/blockchain_analytics_ethereum_mainnet_us/tables/traces) |
| action.to_address | action | 1 | 2 | STRING | NULLABLE | Address of the receiver. Null for "suicide" and "reward" traces. | 接收方地址 <br>PUBLISHER_METADATA |
| action.value | action | 1 | 6 | BIGNUMERIC | NULLABLE | Value transferred by this trace in Wei. A decimal number represented as a BIGNUMERIC to preserve up to 128-bit numeric precision. Available only for "call" traces. | 值 <br>PUBLISHER_METADATA |
| action.value_lossless | action | 1 | 7 | STRING | NULLABLE | Value transferred by this trace in Wei. A decimal number represented in STRING format to preserve full 256-bit numeric precision. Available only for "call" traces. | 用于保留精度的值 <br>PUBLISHER_METADATA |
| block_hash | — | 0 | 1 | STRING | NULLABLE | Hash of the block this trace was created from. | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | Number of the block this trace was created from. | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | Unix timestamp when the block was added to the blockchain. | 区块时间戳 <br>DOCUMENTED · 区块时间戳。API TIMESTAMP 是绝对时间点，Google 以该字段描述月粒度时间分区。 [依据](https://docs.cloud.google.com/blockchain-analytics/docs/schema) |
| error | — | 0 | 11 | STRING | NULLABLE | Error message of this trace, if any. | 错误 <br>PUBLISHER_METADATA |
| result | — | 0 | 10 | RECORD | NULLABLE | Result of this trace. | 结果 <br>PUBLISHER_METADATA |
| result.address | result | 1 | 3 | STRING | NULLABLE | Address of the deployed smart contract. Available only for "create" traces. | 地址 <br>PUBLISHER_METADATA |
| result.code | result | 1 | 4 | STRING | NULLABLE | Code of the deployed smart contract. Available only for "create" traces. | 代码 <br>PUBLISHER_METADATA |
| result.gas_used | result | 1 | 1 | INTEGER | NULLABLE | Gas used by this trace alone. | 已消耗的 Gas <br>PUBLISHER_METADATA |
| result.output | result | 1 | 2 | STRING | NULLABLE | Value returned by the contract call. Empty if the RETURN method was not executed. | 输出 <br>PUBLISHER_METADATA |
| subtrace_count | — | 0 | 8 | INTEGER | NULLABLE | Number of subtraces of this trace. | subtrace · 数量（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA · 本条轨迹的子轨迹数量。 [依据](https://bigquery.googleapis.com/bigquery/v2/projects/bigquery-public-data/datasets/blockchain_analytics_ethereum_mainnet_us/tables/traces) |
| trace_address | — | 0 | 7 | INTEGER | REPEATED | A sequence of indices that uniquely identifies this trace within the call tree. Available only for transaction-scoped traces. | 执行轨迹 · 地址 <br>PUBLISHER_METADATA |
| trace_type | — | 0 | 6 | STRING | NULLABLE | Trace type. One of "create", "suicide", "call" or "reward". | 执行轨迹 · 类型 <br>PUBLISHER_METADATA |
| transaction_hash | — | 0 | 4 | STRING | NULLABLE | Hash of the transaction. | 交易哈希 <br>PUBLISHER_METADATA |
| transaction_index | — | 0 | 5 | INTEGER | NULLABLE | The transaction's index position in the block. | 交易在区块中的索引 <br>PUBLISHER_METADATA |

#### transactions

<!-- atlas-table "bigquery-public-data.blockchain_analytics_ethereum_mainnet_us.transactions" -->

`VIEW` · 粒度 交易（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| access_list | — | 0 | 18 | RECORD | REPEATED | List of addresses and storage keys that the transaction plans to access and has pre-paid gas for. | 交易预声明访问的地址与存储键列表 <br>PUBLISHER_METADATA |
| access_list.address | access_list | 1 | 1 | STRING | NULLABLE | Smart contract or wallet address. | 地址 <br>PUBLISHER_METADATA |
| access_list.storage_keys | access_list | 1 | 2 | STRING | REPEATED | Storage keys for accessing the Merkle tree state. | 存储 · 键 <br>PUBLISHER_METADATA |
| block_hash | — | 0 | 1 | STRING | NULLABLE | Hash of the block in which this transaction was located. | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | Number of the block in which this transaction was located. | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | Unix timestamp when the block was added to the blockchain. | 区块时间戳 <br>DOCUMENTED · 区块时间戳。API TIMESTAMP 是绝对时间点，Google 以该字段描述月粒度时间分区。 [依据](https://docs.cloud.google.com/blockchain-analytics/docs/schema) |
| chain_id | — | 0 | 17 | INTEGER | NULLABLE | Chain ID used in transaction signing. | 链 · 标识 <br>PUBLISHER_METADATA |
| from_address | — | 0 | 7 | STRING | NULLABLE | Address of the sender. | 发送方地址 <br>DOCUMENTED · Ethereum Analytics 把地址按小写索引。地址的发送方、接收方或合约角色须按表与原始说明读取。 [依据](https://docs.cloud.google.com/blockchain-analytics/docs/schema) |
| gas | — | 0 | 11 | INTEGER | NULLABLE | Quantity of gas units provided by the sender. | Gas <br>PUBLISHER_METADATA |
| gas_price | — | 0 | 12 | INTEGER | NULLABLE | Price per gas unit provided by the sender in Wei. | Gas 单价 <br>PUBLISHER_METADATA |
| input | — | 0 | 13 | STRING | NULLABLE | Data sent along with the transaction, with a maximum size of 32 bytes. | 输入 <br>PUBLISHER_METADATA |
| max_fee_per_gas | — | 0 | 14 | INTEGER | NULLABLE | Maximum fee per unit of gas for this transaction. | 每单位 Gas 的费用上限 <br>PUBLISHER_METADATA |
| max_priority_fee_per_gas | — | 0 | 15 | INTEGER | NULLABLE | Maximum priority fee per unit of gas for this transaction. | 每单位 Gas 的优先费用上限 <br>PUBLISHER_METADATA |
| nonce | — | 0 | 6 | INTEGER | NULLABLE | Number of transactions made by the sender prior to this one. | 随机数或序号 <br>PUBLISHER_METADATA |
| r | — | 0 | 19 | STRING | NULLABLE | ECDSA signature r. | 签名的 r 分量或协议专用字段，见原文 <br>PUBLISHER_METADATA |
| s | — | 0 | 20 | STRING | NULLABLE | ECDSA signature s. | 签名的 s 分量或协议专用字段，见原文 <br>PUBLISHER_METADATA |
| to_address | — | 0 | 8 | STRING | NULLABLE | Address of the receiver. | 接收方地址 <br>DOCUMENTED · Ethereum Analytics 把地址按小写索引。地址的发送方、接收方或合约角色须按表与原始说明读取。 [依据](https://docs.cloud.google.com/blockchain-analytics/docs/schema) |
| transaction_hash | — | 0 | 4 | STRING | NULLABLE | Hash of the transaction. | 交易哈希 <br>PUBLISHER_METADATA |
| transaction_index | — | 0 | 5 | INTEGER | NULLABLE | The transaction's index position in the block. | 交易在区块中的索引 <br>PUBLISHER_METADATA |
| transaction_type | — | 0 | 16 | INTEGER | NULLABLE | Type of the transaction. | 交易 · 类型 <br>PUBLISHER_METADATA |
| v | — | 0 | 21 | STRING | NULLABLE | ECDSA signature v. | 签名恢复相关分量或协议专用字段，见原文 <br>PUBLISHER_METADATA |
| value | — | 0 | 9 | BIGNUMERIC | NULLABLE | Value transferred in Wei. A decimal number represented as a BIGNUMERIC to preserve up to 128-bit numeric precision. | 值 <br>PUBLISHER_METADATA |
| value_lossless | — | 0 | 10 | STRING | NULLABLE | Value transferred in Wei. A decimal number represented in STRING format to preserve full 256-bit numeric precision. | 用于保留精度的值 <br>DOCUMENTED · 对应数值的无损十进制文本。按原字段的资产单位解读，避免先转浮点再比较。 [依据](https://docs.cloud.google.com/blockchain-analytics/docs/dataset-ethereum) |
| y_parity | — | 0 | 22 | STRING | NULLABLE | ECDSA signature y_parity. | `y_parity` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |

#### transactions_by_from_address

<!-- atlas-table "bigquery-public-data.blockchain_analytics_ethereum_mainnet_us.transactions_by_from_address" -->

`VIEW` · 粒度 交易（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| access_list | — | 0 | 18 | RECORD | REPEATED | List of addresses and storage keys that the transaction plans to access and has pre-paid gas for. | 交易预声明访问的地址与存储键列表 <br>PUBLISHER_METADATA |
| access_list.address | access_list | 1 | 1 | STRING | NULLABLE | Smart contract or wallet address. | 地址 <br>PUBLISHER_METADATA |
| access_list.storage_keys | access_list | 1 | 2 | STRING | REPEATED | Storage keys for accessing the Merkle tree state. | 存储 · 键 <br>PUBLISHER_METADATA |
| block_hash | — | 0 | 1 | STRING | NULLABLE | Hash of the block in which this transaction was located. | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | Number of the block in which this transaction was located. | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | Unix timestamp when the block was added to the blockchain. | 区块时间戳 <br>PUBLISHER_METADATA |
| chain_id | — | 0 | 17 | INTEGER | NULLABLE | Chain ID used in transaction signing. | 链 · 标识 <br>PUBLISHER_METADATA |
| from_address | — | 0 | 7 | STRING | NULLABLE | Address of the sender. | 发送方地址 <br>DOCUMENTED · Ethereum Analytics 把地址按小写索引。地址的发送方、接收方或合约角色须按表与原始说明读取。 [依据](https://docs.cloud.google.com/blockchain-analytics/docs/schema) |
| gas | — | 0 | 11 | INTEGER | NULLABLE | Quantity of gas units provided by the sender. | Gas <br>PUBLISHER_METADATA |
| gas_price | — | 0 | 12 | INTEGER | NULLABLE | Price per gas unit provided by the sender in Wei. | Gas 单价 <br>PUBLISHER_METADATA |
| input | — | 0 | 13 | STRING | NULLABLE | Data sent along with the transaction, with a maximum size of 32 bytes. | 输入 <br>PUBLISHER_METADATA |
| max_fee_per_gas | — | 0 | 14 | INTEGER | NULLABLE | Maximum fee per unit of gas for this transaction. | 每单位 Gas 的费用上限 <br>PUBLISHER_METADATA |
| max_priority_fee_per_gas | — | 0 | 15 | INTEGER | NULLABLE | Maximum priority fee per unit of gas for this transaction. | 每单位 Gas 的优先费用上限 <br>PUBLISHER_METADATA |
| nonce | — | 0 | 6 | INTEGER | NULLABLE | Number of transactions made by the sender prior to this one. | 随机数或序号 <br>PUBLISHER_METADATA |
| r | — | 0 | 19 | STRING | NULLABLE | ECDSA signature r. | 签名的 r 分量或协议专用字段，见原文 <br>PUBLISHER_METADATA |
| s | — | 0 | 20 | STRING | NULLABLE | ECDSA signature s. | 签名的 s 分量或协议专用字段，见原文 <br>PUBLISHER_METADATA |
| to_address | — | 0 | 8 | STRING | NULLABLE | Address of the receiver. | 接收方地址 <br>DOCUMENTED · Ethereum Analytics 把地址按小写索引。地址的发送方、接收方或合约角色须按表与原始说明读取。 [依据](https://docs.cloud.google.com/blockchain-analytics/docs/schema) |
| transaction_hash | — | 0 | 4 | STRING | NULLABLE | Hash of the transaction. | 交易哈希 <br>PUBLISHER_METADATA |
| transaction_index | — | 0 | 5 | INTEGER | NULLABLE | The transaction's index position in the block. | 交易在区块中的索引 <br>PUBLISHER_METADATA |
| transaction_type | — | 0 | 16 | INTEGER | NULLABLE | Type of the transaction. | 交易 · 类型 <br>PUBLISHER_METADATA |
| v | — | 0 | 21 | STRING | NULLABLE | ECDSA signature v. | 签名恢复相关分量或协议专用字段，见原文 <br>PUBLISHER_METADATA |
| value | — | 0 | 9 | BIGNUMERIC | NULLABLE | Value transferred in Wei. A decimal number represented as a BIGNUMERIC to preserve up to 128-bit numeric precision. | 值 <br>PUBLISHER_METADATA |
| value_lossless | — | 0 | 10 | STRING | NULLABLE | Value transferred in Wei. A decimal number represented in STRING format to preserve full 256-bit numeric precision. | 用于保留精度的值 <br>DOCUMENTED · 对应数值的无损十进制文本。按原字段的资产单位解读，避免先转浮点再比较。 [依据](https://docs.cloud.google.com/blockchain-analytics/docs/dataset-ethereum) |
| y_parity | — | 0 | 22 | STRING | NULLABLE | ECDSA signature y_parity. | `y_parity` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |

#### transactions_by_to_address

<!-- atlas-table "bigquery-public-data.blockchain_analytics_ethereum_mainnet_us.transactions_by_to_address" -->

`VIEW` · 粒度 交易（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| access_list | — | 0 | 18 | RECORD | REPEATED | List of addresses and storage keys that the transaction plans to access and has pre-paid gas for. | 交易预声明访问的地址与存储键列表 <br>PUBLISHER_METADATA |
| access_list.address | access_list | 1 | 1 | STRING | NULLABLE | Smart contract or wallet address. | 地址 <br>PUBLISHER_METADATA |
| access_list.storage_keys | access_list | 1 | 2 | STRING | REPEATED | Storage keys for accessing the Merkle tree state. | 存储 · 键 <br>PUBLISHER_METADATA |
| block_hash | — | 0 | 1 | STRING | NULLABLE | Hash of the block in which this transaction was located. | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | Number of the block in which this transaction was located. | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | Unix timestamp when the block was added to the blockchain. | 区块时间戳 <br>PUBLISHER_METADATA |
| chain_id | — | 0 | 17 | INTEGER | NULLABLE | Chain ID used in transaction signing. | 链 · 标识 <br>PUBLISHER_METADATA |
| from_address | — | 0 | 7 | STRING | NULLABLE | Address of the sender. | 发送方地址 <br>DOCUMENTED · Ethereum Analytics 把地址按小写索引。地址的发送方、接收方或合约角色须按表与原始说明读取。 [依据](https://docs.cloud.google.com/blockchain-analytics/docs/schema) |
| gas | — | 0 | 11 | INTEGER | NULLABLE | Quantity of gas units provided by the sender. | Gas <br>PUBLISHER_METADATA |
| gas_price | — | 0 | 12 | INTEGER | NULLABLE | Price per gas unit provided by the sender in Wei. | Gas 单价 <br>PUBLISHER_METADATA |
| input | — | 0 | 13 | STRING | NULLABLE | Data sent along with the transaction, with a maximum size of 32 bytes. | 输入 <br>PUBLISHER_METADATA |
| max_fee_per_gas | — | 0 | 14 | INTEGER | NULLABLE | Maximum fee per unit of gas for this transaction. | 每单位 Gas 的费用上限 <br>PUBLISHER_METADATA |
| max_priority_fee_per_gas | — | 0 | 15 | INTEGER | NULLABLE | Maximum priority fee per unit of gas for this transaction. | 每单位 Gas 的优先费用上限 <br>PUBLISHER_METADATA |
| nonce | — | 0 | 6 | INTEGER | NULLABLE | Number of transactions made by the sender prior to this one. | 随机数或序号 <br>PUBLISHER_METADATA |
| r | — | 0 | 19 | STRING | NULLABLE | ECDSA signature r. | 签名的 r 分量或协议专用字段，见原文 <br>PUBLISHER_METADATA |
| s | — | 0 | 20 | STRING | NULLABLE | ECDSA signature s. | 签名的 s 分量或协议专用字段，见原文 <br>PUBLISHER_METADATA |
| to_address | — | 0 | 8 | STRING | NULLABLE | Address of the receiver. | 接收方地址 <br>DOCUMENTED · Ethereum Analytics 把地址按小写索引。地址的发送方、接收方或合约角色须按表与原始说明读取。 [依据](https://docs.cloud.google.com/blockchain-analytics/docs/schema) |
| transaction_hash | — | 0 | 4 | STRING | NULLABLE | Hash of the transaction. | 交易哈希 <br>PUBLISHER_METADATA |
| transaction_index | — | 0 | 5 | INTEGER | NULLABLE | The transaction's index position in the block. | 交易在区块中的索引 <br>PUBLISHER_METADATA |
| transaction_type | — | 0 | 16 | INTEGER | NULLABLE | Type of the transaction. | 交易 · 类型 <br>PUBLISHER_METADATA |
| v | — | 0 | 21 | STRING | NULLABLE | ECDSA signature v. | 签名恢复相关分量或协议专用字段，见原文 <br>PUBLISHER_METADATA |
| value | — | 0 | 9 | BIGNUMERIC | NULLABLE | Value transferred in Wei. A decimal number represented as a BIGNUMERIC to preserve up to 128-bit numeric precision. | 值 <br>PUBLISHER_METADATA |
| value_lossless | — | 0 | 10 | STRING | NULLABLE | Value transferred in Wei. A decimal number represented in STRING format to preserve full 256-bit numeric precision. | 用于保留精度的值 <br>DOCUMENTED · 对应数值的无损十进制文本。按原字段的资产单位解读，避免先转浮点再比较。 [依据](https://docs.cloud.google.com/blockchain-analytics/docs/dataset-ethereum) |
| y_parity | — | 0 | 22 | STRING | NULLABLE | ECDSA signature y_parity. | `y_parity` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |

### bigquery-public-data.crypto_ethereum

<!-- atlas-dataset bigquery-public-data.crypto_ethereum 11 145 149 -->

**Mainnet / mainnet** · GOOGLE_MANAGED · UNKNOWN · ACCESSIBLE

采集于 2026-11-26T11:46:51+00:00。位置 US。覆盖范围 —。

用途与来源说明 Community dataset of Ethereum blockchain data, maintained by Google.<br><br>Source listing: &#91;Ethereum Blockchain - Community&#93;(/bigquery;cameo=analyticshub;pageName=listing-detail;pageResource=267067226573.us.cw3_public_datasets_exchange.ethereum_blockchain_community_1a07243d177)。 [发现来源](https://cloud.google.com/blog/products/data-analytics/data-for-11-more-blockchains-in-bigquery-public-datasets)

分类依据 数据集标识与链名称映射；Atlas 架构分类；侧链或执行子网按已采集范围标注；仅据 API 可访问性、结构与修订时间，生命周期待确认；公开目录上下文与数据集命名；未单列网络的链历史数据默认主网；BigQuery 数据集原始维护说明；历史生产者可能是社区。

[逻辑 ER 图源](../../diagrams/er/bigquery-public-data.crypto_ethereum.mmd) · 已采集 11 表、149 字段路径。

#### 逻辑关联

| 起始表和字段 | 目标表和字段 | 证据 | 说明 |
| --- | --- | --- | --- |
| bigquery-public-data.crypto_ethereum.traces block_hash | bigquery-public-data.crypto_ethereum.blocks hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_ethereum.logs block_hash | bigquery-public-data.crypto_ethereum.blocks hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_ethereum.traces transaction_hash | bigquery-public-data.crypto_ethereum.transactions hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_ethereum.logs transaction_hash | bigquery-public-data.crypto_ethereum.transactions hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_ethereum.transactions block_hash | bigquery-public-data.crypto_ethereum.blocks hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_ethereum.token_transfers transaction_hash | bigquery-public-data.crypto_ethereum.transactions hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_ethereum.tokens block_hash | bigquery-public-data.crypto_ethereum.blocks hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_ethereum.token_transfers token_address | bigquery-public-data.crypto_ethereum.tokens address | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_ethereum.token_transfers block_hash | bigquery-public-data.crypto_ethereum.blocks hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_ethereum.tokens_latest block_hash | bigquery-public-data.crypto_ethereum.blocks hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_ethereum.contracts block_hash | bigquery-public-data.crypto_ethereum.blocks hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_ethereum.token_supply_latest block_hash | bigquery-public-data.crypto_ethereum.blocks hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |

#### amended_tokens

<!-- atlas-table "bigquery-public-data.crypto_ethereum.amended_tokens" -->

`VIEW` · 粒度 包含 address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 1 | STRING | NULLABLE | Lowercase token contract address. | 地址 <br>PUBLISHER_METADATA |
| decimals | — | 0 | 4 | STRING | NULLABLE | Amended decimals: the hand-written amendment when one exists, else the probed value. | 小数位数 <br>PUBLISHER_METADATA |
| name | — | 0 | 3 | STRING | NULLABLE | Amended name: the hand-written amendment when one exists, else the probed value. | 名称 <br>PUBLISHER_METADATA |
| symbol | — | 0 | 2 | STRING | NULLABLE | Amended symbol: the hand-written amendment when one exists, else the probed value. | 符号 <br>PUBLISHER_METADATA |

#### balances

<!-- atlas-table "bigquery-public-data.crypto_ethereum.balances" -->

`VIEW` · 粒度 包含 address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 1 | STRING | NULLABLE | Address | 地址 <br>PUBLISHER_METADATA |
| eth_balance | — | 0 | 2 | NUMERIC | NULLABLE | Ether balance | eth · 余额（NUMERIC）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |

#### blocks

<!-- atlas-table "bigquery-public-data.crypto_ethereum.blocks" -->

`VIEW` · 粒度 区块（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| base_fee_per_gas | — | 0 | 19 | INTEGER | NULLABLE | Protocol base fee per gas, which can move up or down | 每单位 Gas 的基础费用 <br>PUBLISHER_METADATA |
| blob_gas_used | — | 0 | 22 | INTEGER | NULLABLE | The total amount of blob gas consumed by transactions in the block | blob · Gas · 消耗（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| difficulty | — | 0 | 12 | NUMERIC | NULLABLE | Integer of the difficulty for this block | 难度 <br>PUBLISHER_METADATA |
| excess_blob_gas | — | 0 | 23 | INTEGER | NULLABLE | A running total of blob gas consumed in excess of the target, prior to the block. This is used to set blob gas pricing | excess · blob · Gas（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| extra_data | — | 0 | 15 | STRING | NULLABLE | The extra data field of this block | 额外 · 数据 <br>PUBLISHER_METADATA |
| gas_limit | — | 0 | 16 | INTEGER | NULLABLE | The maximum gas allowed in this block | Gas · 上限 <br>PUBLISHER_METADATA |
| gas_used | — | 0 | 17 | INTEGER | NULLABLE | The total used gas by all transactions in this block | 已消耗的 Gas <br>PUBLISHER_METADATA |
| hash | — | 0 | 3 | STRING | NULLABLE | Hash of the block | 哈希值 <br>PUBLISHER_METADATA |
| logs_bloom | — | 0 | 7 | STRING | NULLABLE | The bloom filter for the logs of the block | 日志 · 布隆过滤器 <br>PUBLISHER_METADATA |
| miner | — | 0 | 11 | STRING | NULLABLE | The address of the beneficiary to whom the mining rewards were given | 矿工 <br>PUBLISHER_METADATA |
| nonce | — | 0 | 5 | STRING | NULLABLE | Hash of the generated proof-of-work | 随机数或序号 <br>PUBLISHER_METADATA |
| number | — | 0 | 2 | INTEGER | NULLABLE | The block number | 编号 <br>PUBLISHER_METADATA |
| parent_hash | — | 0 | 4 | STRING | NULLABLE | Hash of the parent block | 父级哈希 <br>PUBLISHER_METADATA |
| receipts_root | — | 0 | 10 | STRING | NULLABLE | The root of the receipts trie of the block | 交易回执树的根哈希 <br>PUBLISHER_METADATA |
| sha3_uncles | — | 0 | 6 | STRING | NULLABLE | SHA3 of the uncles data in the block | SHA-3 · 叔块 <br>PUBLISHER_METADATA |
| size | — | 0 | 14 | INTEGER | NULLABLE | The size of this block in bytes | 大小 <br>PUBLISHER_METADATA |
| state_root | — | 0 | 9 | STRING | NULLABLE | The root of the final state trie of the block | 状态 · 根 <br>PUBLISHER_METADATA |
| timestamp | — | 0 | 1 | TIMESTAMP | NULLABLE | The timestamp for when the block was collated | 时间戳 <br>PUBLISHER_METADATA |
| total_difficulty | — | 0 | 13 | NUMERIC | NULLABLE | Integer of the total difficulty of the chain until this block | 总计 · 难度 <br>PUBLISHER_METADATA |
| transaction_count | — | 0 | 18 | INTEGER | NULLABLE | The number of transactions in the block | 交易 · 数量 <br>PUBLISHER_METADATA |
| transactions_root | — | 0 | 8 | STRING | NULLABLE | The root of the transaction trie of the block | 交易 · 根 <br>PUBLISHER_METADATA |
| withdrawals | — | 0 | 21 | RECORD | REPEATED | Validator withdrawals | 提款 <br>PUBLISHER_METADATA |
| withdrawals.address | withdrawals | 1 | 3 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| withdrawals.amount | withdrawals | 1 | 4 | STRING | NULLABLE | 未提供 | 金额 <br>INFERRED |
| withdrawals.index | withdrawals | 1 | 1 | INTEGER | NULLABLE | 未提供 | 索引 <br>INFERRED |
| withdrawals.validator_index | withdrawals | 1 | 2 | INTEGER | NULLABLE | 未提供 | 验证者 · 索引 <br>INFERRED |
| withdrawals_root | — | 0 | 20 | STRING | NULLABLE | The root of the withdrawal trie of the block | 提款 · 根 <br>PUBLISHER_METADATA |

#### contracts

<!-- atlas-table "bigquery-public-data.crypto_ethereum.contracts" -->

`VIEW` · 粒度 合约或部署记录（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 1 | STRING | NULLABLE | Address of the contract | 地址 <br>PUBLISHER_METADATA |
| block_hash | — | 0 | 8 | STRING | NULLABLE | Hash of the block where this contract was created | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 7 | INTEGER | NULLABLE | Block number where this contract was created | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 6 | TIMESTAMP | NULLABLE | Timestamp of the block where this contract was created | 区块时间戳 <br>PUBLISHER_METADATA |
| bytecode | — | 0 | 2 | STRING | NULLABLE | Bytecode of the contract | 字节码 <br>PUBLISHER_METADATA |
| function_sighashes | — | 0 | 3 | STRING | REPEATED | 4-byte function signature hashes | 函数签名哈希集合 <br>PUBLISHER_METADATA |
| is_erc20 | — | 0 | 4 | BOOLEAN | NULLABLE | Whether this contract is an ERC20 contract | 是否 · ERC-20 <br>PUBLISHER_METADATA |
| is_erc721 | — | 0 | 5 | BOOLEAN | NULLABLE | Whether this contract is an ERC721 contract | 是否 · ERC-721 <br>PUBLISHER_METADATA |

#### logs

<!-- atlas-table "bigquery-public-data.crypto_ethereum.logs" -->

`VIEW` · 粒度 日志条目（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 4 | STRING | NULLABLE | Address from which this log originated | 地址 <br>PUBLISHER_METADATA |
| block_hash | — | 0 | 9 | STRING | NULLABLE | Hash of the block where this log was in | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 8 | INTEGER | NULLABLE | The block number where this log was in | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 7 | TIMESTAMP | NULLABLE | Timestamp of the block where this log was in | 区块时间戳 <br>PUBLISHER_METADATA |
| data | — | 0 | 5 | STRING | NULLABLE | Contains one or more 32 Bytes non-indexed arguments of the log | 数据 <br>PUBLISHER_METADATA |
| log_index | — | 0 | 1 | INTEGER | NULLABLE | Integer of the log index position in the block | 日志的索引 <br>PUBLISHER_METADATA |
| topics | — | 0 | 6 | STRING | REPEATED | Indexed log arguments (0 to 4 32-byte hex strings). (In solidity: The first topic is the hash of the signature of the event (e.g. Deposit(address,bytes32,uint256)), except you declared the event with the anonymous specifier.) | 主题 <br>PUBLISHER_METADATA |
| transaction_hash | — | 0 | 2 | STRING | NULLABLE | Hash of the transactions this log was created from | 交易哈希 <br>PUBLISHER_METADATA |
| transaction_index | — | 0 | 3 | INTEGER | NULLABLE | Integer of the transactions index position log was created from | 交易在区块中的索引 <br>PUBLISHER_METADATA |

#### token_supply_latest

<!-- atlas-table "bigquery-public-data.crypto_ethereum.token_supply_latest" -->

`VIEW` · 粒度 包含 block_number、address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 1 | STRING | NULLABLE | The token contract address | 地址 <br>PUBLISHER_METADATA |
| block_hash | — | 0 | 7 | STRING | NULLABLE | Hash of the block the supply was read at, the EIP-1898 reference the probe pinned | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 5 | INTEGER | NULLABLE | The block the supply was read at | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 6 | TIMESTAMP | NULLABLE | Timestamp of the block the supply was read at | 区块时间戳 <br>PUBLISHER_METADATA |
| token_id | — | 0 | 2 | STRING | NULLABLE | The ERC-1155 token id this supply belongs to; NULL for a contract-wide supply | 代币标识 <br>PUBLISHER_METADATA |
| total_supply | — | 0 | 3 | STRING | NULLABLE | The supply read at block_number. Use safe_cast for casting to NUMERIC or FLOAT64 | 总供应量 <br>PUBLISHER_METADATA |
| total_supply_bignumeric | — | 0 | 4 | BIGNUMERIC | NULLABLE | The same supply as BIGNUMERIC where it fits, for arithmetic without casting | 总计 · 供应量 · BIGNUMERIC <br>PUBLISHER_METADATA |

#### token_transfers

<!-- atlas-table "bigquery-public-data.crypto_ethereum.token_transfers" -->

`VIEW` · 粒度 代币转账条目（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_hash | — | 0 | 9 | STRING | NULLABLE | Hash of the block where this transfer was in | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 8 | INTEGER | NULLABLE | Block number where this transfer was in | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 7 | TIMESTAMP | NULLABLE | Timestamp of the block where this transfer was in | 区块时间戳 <br>PUBLISHER_METADATA |
| from_address | — | 0 | 2 | STRING | NULLABLE | Address of the sender | 发送方地址 <br>PUBLISHER_METADATA |
| log_index | — | 0 | 6 | INTEGER | NULLABLE | Log index in the transaction receipt | 日志的索引 <br>PUBLISHER_METADATA |
| to_address | — | 0 | 3 | STRING | NULLABLE | Address of the receiver | 接收方地址 <br>PUBLISHER_METADATA |
| token_address | — | 0 | 1 | STRING | NULLABLE | ERC20 token address | 代币 · 地址 <br>PUBLISHER_METADATA |
| transaction_hash | — | 0 | 5 | STRING | NULLABLE | Transaction hash | 交易哈希 <br>PUBLISHER_METADATA |
| value | — | 0 | 4 | STRING | NULLABLE | Amount of tokens transferred (ERC20) / id of the token transferred (ERC721). Use safe_cast for casting to NUMERIC or FLOAT64 | 值 <br>PUBLISHER_METADATA |

#### tokens

<!-- atlas-table "bigquery-public-data.crypto_ethereum.tokens" -->

`VIEW` · 粒度 代币、铸币记录或代币观测记录（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 1 | STRING | NULLABLE | The address of the ERC20 token | 地址 <br>PUBLISHER_METADATA |
| block_hash | — | 0 | 8 | STRING | NULLABLE | Hash of the block where this token was created | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 7 | INTEGER | NULLABLE | Block number where this token was created | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 6 | TIMESTAMP | NULLABLE | Timestamp of the block where this token was created | 区块时间戳 <br>PUBLISHER_METADATA |
| decimals | — | 0 | 4 | STRING | NULLABLE | The number of decimals the token uses. Use safe_cast for casting to NUMERIC or FLOAT64 | 小数位数 <br>PUBLISHER_METADATA |
| name | — | 0 | 3 | STRING | NULLABLE | The name of the ERC20 token | 名称 <br>PUBLISHER_METADATA |
| symbol | — | 0 | 2 | STRING | NULLABLE | The symbol of the ERC20 token | 符号 <br>PUBLISHER_METADATA |
| total_supply | — | 0 | 5 | STRING | NULLABLE | The total token supply, tracked in near-real-time (unlike the reference's unrecorded-block snapshot). Use safe_cast for casting to NUMERIC or FLOAT64. NULL by design for pure ERC-1155 contracts, whose standard has no contract-wide supply. | 总供应量 <br>PUBLISHER_METADATA |

#### tokens_latest

<!-- atlas-table "bigquery-public-data.crypto_ethereum.tokens_latest" -->

`VIEW` · 粒度 包含 block_number、address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 1 | STRING | NULLABLE | The token contract address | 地址 <br>PUBLISHER_METADATA |
| admitted_by | — | 0 | 24 | STRING | NULLABLE | Provenance of THIS probe row: what admitted the address on an admission row, or what triggered the re-probe on an upgrade/redeployment/sweep row (creation_bytecode, first_transfer_log, protocol_event, reconciliation_sweep). Read with probe_reason, which says which of the two it is | `admitted_by` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| block_hash | — | 0 | 30 | STRING | NULLABLE | Hash of the block where this token was created | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 29 | INTEGER | NULLABLE | Block number where this token was created | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 28 | TIMESTAMP | NULLABLE | Timestamp of the block where this token was created | 区块时间戳 <br>PUBLISHER_METADATA |
| creation_transaction_hash | — | 0 | 27 | STRING | NULLABLE | Hash of the transaction that deployed the contract | creation · 交易 · 哈希值（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| creator_address | — | 0 | 26 | STRING | NULLABLE | The address that deployed the contract | creator · 地址（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| decimals | — | 0 | 4 | STRING | NULLABLE | Decimals as reported, as a string. Use safe_cast for casting to NUMERIC or FLOAT64 | 小数位数 <br>PUBLISHER_METADATA |
| decimals_int | — | 0 | 5 | INTEGER | NULLABLE | Decimals as an integer where the reported value is a sane decimal, else NULL | 小数位数 · int（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| has_code_at_metadata_block | — | 0 | 21 | BOOLEAN | NULLABLE | The address had runtime code at the metadata probe block | 是否具有 · 代码 · 发生时间 · 元数据 · 区块 <br>PUBLISHER_METADATA |
| implementation_address | — | 0 | 22 | STRING | NULLABLE | For proxies, the implementation the contract delegates to | implementation · 地址（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| is_erc1155 | — | 0 | 18 | BOOLEAN | NULLABLE | The deployed bytecode satisfies the ERC-1155 selector predicate | 是否 · ERC-1155 <br>PUBLISHER_METADATA |
| is_erc20 | — | 0 | 16 | BOOLEAN | NULLABLE | The deployed bytecode satisfies the ERC-20 selector predicate | 是否 · ERC-20 <br>PUBLISHER_METADATA |
| is_erc721 | — | 0 | 17 | BOOLEAN | NULLABLE | The deployed bytecode satisfies the ERC-721 selector predicate | 是否 · ERC-721 <br>PUBLISHER_METADATA |
| metadata_block_hash | — | 0 | 12 | STRING | NULLABLE | Hash of the metadata probe block, the EIP-1898 reference the probe pinned | 元数据 · 区块 · 哈希值 <br>PUBLISHER_METADATA |
| metadata_block_number | — | 0 | 10 | INTEGER | NULLABLE | Block the metadata (symbol/name/decimals/standards) was probed at | 元数据 · 区块 · 编号 <br>PUBLISHER_METADATA |
| metadata_block_timestamp | — | 0 | 11 | TIMESTAMP | NULLABLE | Timestamp of the metadata probe block | 元数据 · 区块 · 时间戳 <br>PUBLISHER_METADATA |
| name | — | 0 | 3 | STRING | NULLABLE | The name the contract reported when last probed | 名称 <br>PUBLISHER_METADATA |
| probe_reason | — | 0 | 25 | STRING | NULLABLE | Why this probe ran: admission, upgrade, redeployment, sweep or protocol_added | `probe_reason` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| protocols | — | 0 | 15 | STRING | REPEATED | Protocol tags, lowercase - the extension point for standards beyond the launch set | `protocols` 字段（STRING，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| proxy_standard | — | 0 | 23 | STRING | NULLABLE | How implementation_address was determined: eip1167 or eip1967 | `proxy_standard` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| supports_erc1155_interface | — | 0 | 20 | BOOLEAN | NULLABLE | The contract answered the ERC-165 ERC-1155 interface id | supports · ERC-1155 · interface（BOOLEAN）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| supports_erc721_interface | — | 0 | 19 | BOOLEAN | NULLABLE | The contract answered the ERC-165 ERC-721 interface id | supports · ERC-721 · interface（BOOLEAN）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| symbol | — | 0 | 2 | STRING | NULLABLE | The symbol the contract reported when last probed | 符号 <br>PUBLISHER_METADATA |
| token_standard | — | 0 | 13 | STRING | NULLABLE | The most specific standard the contract satisfies: ERC1155, ERC721 or ERC20 | 代币 · standard（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| token_standards | — | 0 | 14 | STRING | REPEATED | Every standard the contract satisfies, from bytecode evidence unioned with ERC-165 answers | 代币 · standards（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| total_supply | — | 0 | 6 | STRING | NULLABLE | The freshest known total supply: the latest reading when it is at least as recent as the metadata probe, else the probe's own value. NULL by design for pure ERC-1155 contracts | 总供应量 <br>PUBLISHER_METADATA |
| total_supply_bignumeric | — | 0 | 7 | BIGNUMERIC | NULLABLE | The same supply as BIGNUMERIC where it fits, for arithmetic without casting | 总计 · 供应量 · BIGNUMERIC <br>PUBLISHER_METADATA |
| total_supply_block_number | — | 0 | 8 | INTEGER | NULLABLE | The block total_supply was read at - the freshness handle the compat shape cannot carry | 总计 · 供应量 · 区块 · 编号 <br>PUBLISHER_METADATA |
| total_supply_block_timestamp | — | 0 | 9 | TIMESTAMP | NULLABLE | Timestamp of the block total_supply was read at | 总计 · 供应量 · 区块 · 时间戳 <br>PUBLISHER_METADATA |

#### traces

<!-- atlas-table "bigquery-public-data.crypto_ethereum.traces" -->

`VIEW` · 粒度 执行轨迹条目（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_hash | — | 0 | 19 | STRING | NULLABLE | Hash of the block where this trace was in | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 18 | INTEGER | NULLABLE | Block number where this trace was in | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 17 | TIMESTAMP | NULLABLE | Timestamp of the block where this trace was in | 区块时间戳 <br>PUBLISHER_METADATA |
| call_type | — | 0 | 9 | STRING | NULLABLE | One of call, callcode, delegatecall, staticcall | 调用 · 类型 <br>PUBLISHER_METADATA |
| error | — | 0 | 15 | STRING | NULLABLE | Error if message call failed. This field doesn't contain top-level trace errors. | 错误 <br>PUBLISHER_METADATA |
| from_address | — | 0 | 3 | STRING | NULLABLE | Address of the sender, null when trace_type is genesis or reward | 发送方地址 <br>PUBLISHER_METADATA |
| gas | — | 0 | 11 | INTEGER | NULLABLE | Gas provided with the message call | Gas <br>PUBLISHER_METADATA |
| gas_used | — | 0 | 12 | INTEGER | NULLABLE | Gas used by the message call | 已消耗的 Gas <br>PUBLISHER_METADATA |
| input | — | 0 | 6 | STRING | NULLABLE | The data sent along with the message call | 输入 <br>PUBLISHER_METADATA |
| output | — | 0 | 7 | STRING | NULLABLE | The output of the message call, bytecode of contract when trace_type is create | 输出 <br>PUBLISHER_METADATA |
| reward_type | — | 0 | 10 | STRING | NULLABLE | One of block, uncle | 奖励 · 类型 <br>PUBLISHER_METADATA |
| status | — | 0 | 16 | INTEGER | NULLABLE | Either 1 (success) or 0 (failure, due to any operation that can cause the call itself or any top-level call to revert) | 状态码 <br>PUBLISHER_METADATA |
| subtraces | — | 0 | 13 | INTEGER | NULLABLE | Number of subtraces | 子轨迹 <br>PUBLISHER_METADATA |
| to_address | — | 0 | 4 | STRING | NULLABLE | Address of the receiver if trace_type is call, address of new contract or null if trace_type is create, beneficiary address if trace_type is suicide, miner address if trace_type is reward, shareholder address if trace_type is genesis, WithdrawDAO address if trace_type is daofork | 接收方地址 <br>PUBLISHER_METADATA |
| trace_address | — | 0 | 14 | STRING | NULLABLE | Comma separated list of trace address in call tree | 执行轨迹 · 地址 <br>PUBLISHER_METADATA |
| trace_id | — | 0 | 20 | STRING | NULLABLE | Unique string that identifies the trace. For transaction-scoped traces it is {trace_type}_{transaction_hash}_{trace_address}. For block-scoped traces it is {trace_type}_{block_number}_{index_within_block} | 执行轨迹 · 标识 <br>PUBLISHER_METADATA |
| trace_type | — | 0 | 8 | STRING | NULLABLE | One of call, create, suicide, reward, genesis, daofork | 执行轨迹 · 类型 <br>PUBLISHER_METADATA |
| transaction_hash | — | 0 | 1 | STRING | NULLABLE | Transaction hash where this trace was in | 交易哈希 <br>PUBLISHER_METADATA |
| transaction_index | — | 0 | 2 | INTEGER | NULLABLE | Integer of the transactions index position in the block | 交易在区块中的索引 <br>PUBLISHER_METADATA |
| value | — | 0 | 5 | NUMERIC | NULLABLE | Value transferred in Wei | 值 <br>PUBLISHER_METADATA |

#### transactions

<!-- atlas-table "bigquery-public-data.crypto_ethereum.transactions" -->

`VIEW` · 粒度 交易（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| blob_versioned_hashes | — | 0 | 23 | STRING | REPEATED | A list of hashed outputs from kzg_to_versioned_hash | `blob_versioned_hashes` 字段（STRING，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| block_hash | — | 0 | 17 | STRING | NULLABLE | Hash of the block where this transaction was in | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 16 | INTEGER | NULLABLE | Block number where this transaction was in | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 15 | TIMESTAMP | NULLABLE | Timestamp of the block where this transaction was in | 区块时间戳 <br>PUBLISHER_METADATA |
| from_address | — | 0 | 4 | STRING | NULLABLE | Address of the sender | 发送方地址 <br>PUBLISHER_METADATA |
| gas | — | 0 | 7 | INTEGER | NULLABLE | Gas provided by the sender | Gas <br>PUBLISHER_METADATA |
| gas_price | — | 0 | 8 | INTEGER | NULLABLE | Gas price provided by the sender in Wei | Gas 单价 <br>PUBLISHER_METADATA |
| hash | — | 0 | 1 | STRING | NULLABLE | Hash of the transaction | 哈希值 <br>PUBLISHER_METADATA |
| input | — | 0 | 9 | STRING | NULLABLE | The data sent along with the transaction | 输入 <br>PUBLISHER_METADATA |
| max_fee_per_blob_gas | — | 0 | 22 | INTEGER | NULLABLE | The maximum fee a user is willing to pay per blob gas | 最大 · 手续费 · 每 · blob · Gas（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| max_fee_per_gas | — | 0 | 18 | INTEGER | NULLABLE | Total fee that covers both base and priority fees | 每单位 Gas 的费用上限 <br>PUBLISHER_METADATA |
| max_priority_fee_per_gas | — | 0 | 19 | INTEGER | NULLABLE | Fee given to miners to incentivize them to include the transaction | 每单位 Gas 的优先费用上限 <br>PUBLISHER_METADATA |
| nonce | — | 0 | 2 | INTEGER | NULLABLE | The number of transactions made by the sender prior to this one | 随机数或序号 <br>PUBLISHER_METADATA |
| receipt_blob_gas_price | — | 0 | 24 | INTEGER | NULLABLE | Blob gas price | 回执 · blob · Gas · 价格（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| receipt_blob_gas_used | — | 0 | 25 | INTEGER | NULLABLE | Blob gas used | 回执 · blob · Gas · 消耗（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| receipt_contract_address | — | 0 | 12 | STRING | NULLABLE | The contract address created, if the transaction was a contract creation, otherwise null | 回执 · 合约 · 地址 <br>PUBLISHER_METADATA |
| receipt_cumulative_gas_used | — | 0 | 10 | INTEGER | NULLABLE | The total amount of gas used when this transaction was executed in the block | 回执 · cumulative · Gas · 消耗（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| receipt_effective_gas_price | — | 0 | 21 | INTEGER | NULLABLE | The actual value per gas deducted from the senders account. Replacement of gas_price after EIP-1559 | 回执 · 实际生效 · Gas · 价格 <br>PUBLISHER_METADATA |
| receipt_gas_used | — | 0 | 11 | INTEGER | NULLABLE | The amount of gas used by this specific transaction alone | 回执 · Gas · 消耗 <br>PUBLISHER_METADATA |
| receipt_root | — | 0 | 13 | STRING | NULLABLE | 32 bytes of post-transaction stateroot (pre Byzantium) | 回执 · 根 <br>PUBLISHER_METADATA |
| receipt_status | — | 0 | 14 | INTEGER | NULLABLE | Either 1 (success) or 0 (failure) (post Byzantium) | 回执 · 状态码 <br>PUBLISHER_METADATA |
| to_address | — | 0 | 5 | STRING | NULLABLE | Address of the receiver. null when its a contract creation transaction | 接收方地址 <br>PUBLISHER_METADATA |
| transaction_index | — | 0 | 3 | INTEGER | NULLABLE | Integer of the transactions index position in the block | 交易在区块中的索引 <br>PUBLISHER_METADATA |
| transaction_type | — | 0 | 20 | INTEGER | NULLABLE | Transaction type | 交易 · 类型 <br>PUBLISHER_METADATA |
| value | — | 0 | 6 | NUMERIC | NULLABLE | Value transferred in Wei | 值 <br>PUBLISHER_METADATA |

### bigquery-public-data.ethereum_blockchain

<!-- atlas-dataset bigquery-public-data.ethereum_blockchain 14 176 176 -->

**Mainnet / mainnet** · GOOGLE_CATALOG · MIGRATED_LEGACY · ACCESSIBLE

采集于 2026-11-26T11:46:53+00:00。位置 US。覆盖范围 —。

用途与来源说明 Data Updated On : 2020-02-07<br>****NOTE: This dataset has been migrated to `bigquery-public-data.crypto_ethereum`. Updates to the data are being sent to the new version of this dataset, whose schema is better aligned with our other cryptocurrency offerings. <br><br>This version of the data is no longer being updated and will be removed within the next 15 days.。 [发现来源](https://cloud.google.com/blog/products/data-analytics/introducing-six-new-cryptocurrencies-in-bigquery-public-datasets-and-how-to-analyze-them)

分类依据 发现来源中的链名称与数据集标识对照；Atlas 架构分类；侧链或执行子网按已采集范围标注；BigQuery 原始说明明确给出迁移；公开目录上下文与数据集命名；未单列网络的链历史数据默认主网；Google 公共目录所有者；维护方未独立确认。

[逻辑 ER 图源](../../diagrams/er/bigquery-public-data.ethereum_blockchain.mmd) · 已采集 14 表、176 字段路径。

#### 逻辑关联

| 起始表和字段 | 目标表和字段 | 证据 | 说明 |
| --- | --- | --- | --- |
| bigquery-public-data.ethereum_blockchain.traces block_hash | bigquery-public-data.ethereum_blockchain.blocks hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.ethereum_blockchain.token_transfers transaction_hash | bigquery-public-data.ethereum_blockchain.transactions hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.ethereum_blockchain.live_token_traces transaction_hash | bigquery-public-data.ethereum_blockchain.transactions hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.ethereum_blockchain.live_transactions block_hash | bigquery-public-data.ethereum_blockchain.blocks hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.ethereum_blockchain.live_token_transfers block_hash | bigquery-public-data.ethereum_blockchain.blocks hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.ethereum_blockchain.live_token_tokens block_hash | bigquery-public-data.ethereum_blockchain.blocks hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.ethereum_blockchain.logs block_hash | bigquery-public-data.ethereum_blockchain.blocks hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.ethereum_blockchain.live_token_transfers token_address | bigquery-public-data.ethereum_blockchain.tokens address | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.ethereum_blockchain.token_transfers block_hash | bigquery-public-data.ethereum_blockchain.blocks hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.ethereum_blockchain.live_logs block_hash | bigquery-public-data.ethereum_blockchain.blocks hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.ethereum_blockchain.transactions block_hash | bigquery-public-data.ethereum_blockchain.blocks hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.ethereum_blockchain.tokens block_hash | bigquery-public-data.ethereum_blockchain.blocks hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.ethereum_blockchain.token_transfers token_address | bigquery-public-data.ethereum_blockchain.tokens address | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.ethereum_blockchain.live_contracts block_hash | bigquery-public-data.ethereum_blockchain.blocks hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.ethereum_blockchain.traces transaction_hash | bigquery-public-data.ethereum_blockchain.transactions hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.ethereum_blockchain.contracts block_hash | bigquery-public-data.ethereum_blockchain.blocks hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.ethereum_blockchain.live_token_transfers transaction_hash | bigquery-public-data.ethereum_blockchain.transactions hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.ethereum_blockchain.logs transaction_hash | bigquery-public-data.ethereum_blockchain.transactions hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.ethereum_blockchain.live_logs transaction_hash | bigquery-public-data.ethereum_blockchain.transactions hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.ethereum_blockchain.live_token_traces block_hash | bigquery-public-data.ethereum_blockchain.blocks hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |

#### blocks

<!-- atlas-table "bigquery-public-data.ethereum_blockchain.blocks" -->

`TABLE` · 粒度 区块（按表名语义推定，未验证唯一键）。

原始表说明 The Ethereum blockchain is composed of a series of blocks. This table contains a set of all blocks in the blockchain and their attributes. <br>Data is exported using https://github.com/medvedev1088/ethereum-etl。

分区 TIME_UNIT_COLUMN / timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| difficulty | — | 0 | 12 | NUMERIC | NULLABLE | Integer of the difficulty for this block | 难度 <br>PUBLISHER_METADATA |
| extra_data | — | 0 | 15 | STRING | NULLABLE | The extra data field of this block | 额外 · 数据 <br>PUBLISHER_METADATA |
| gas_limit | — | 0 | 16 | INTEGER | NULLABLE | The maximum gas allowed in this block | Gas · 上限 <br>PUBLISHER_METADATA |
| gas_used | — | 0 | 17 | INTEGER | NULLABLE | The total used gas by all transactions in this block | 已消耗的 Gas <br>PUBLISHER_METADATA |
| hash | — | 0 | 3 | STRING | REQUIRED | Hash of the block | 哈希值 <br>PUBLISHER_METADATA |
| logs_bloom | — | 0 | 7 | STRING | NULLABLE | The bloom filter for the logs of the block | 日志 · 布隆过滤器 <br>PUBLISHER_METADATA |
| miner | — | 0 | 11 | STRING | NULLABLE | The address of the beneficiary to whom the mining rewards were given | 矿工 <br>PUBLISHER_METADATA |
| nonce | — | 0 | 5 | STRING | REQUIRED | Hash of the generated proof-of-work | 随机数或序号 <br>PUBLISHER_METADATA |
| number | — | 0 | 2 | INTEGER | REQUIRED | The block number | 编号 <br>PUBLISHER_METADATA |
| parent_hash | — | 0 | 4 | STRING | NULLABLE | Hash of the parent block | 父级哈希 <br>PUBLISHER_METADATA |
| receipts_root | — | 0 | 10 | STRING | NULLABLE | The root of the receipts trie of the block | 交易回执树的根哈希 <br>PUBLISHER_METADATA |
| sha3_uncles | — | 0 | 6 | STRING | NULLABLE | SHA3 of the uncles data in the block | SHA-3 · 叔块 <br>PUBLISHER_METADATA |
| size | — | 0 | 14 | INTEGER | NULLABLE | The size of this block in bytes | 大小 <br>PUBLISHER_METADATA |
| state_root | — | 0 | 9 | STRING | NULLABLE | The root of the final state trie of the block | 状态 · 根 <br>PUBLISHER_METADATA |
| timestamp | — | 0 | 1 | TIMESTAMP | REQUIRED | The timestamp for when the block was collated | 时间戳 <br>PUBLISHER_METADATA |
| total_difficulty | — | 0 | 13 | NUMERIC | NULLABLE | Integer of the total difficulty of the chain until this block | 总计 · 难度 <br>PUBLISHER_METADATA |
| transaction_count | — | 0 | 18 | INTEGER | NULLABLE | The number of transactions in the block | 交易 · 数量 <br>PUBLISHER_METADATA |
| transactions_root | — | 0 | 8 | STRING | NULLABLE | The root of the transaction trie of the block | 交易 · 根 <br>PUBLISHER_METADATA |

#### contracts

<!-- atlas-table "bigquery-public-data.ethereum_blockchain.contracts" -->

`TABLE` · 粒度 合约或部署记录（按表名语义推定，未验证唯一键）。

原始表说明 Some transactions create smart contracts from their input bytes, and this smart contract is stored at a particular 20-byte address. This table contains a subset of Ethereum addresses that contain contract byte-code, as well as some basic analysis of that byte-code. <br>Data is exported using https://github.com/medvedev1088/ethereum-etl。

分区 TIME_UNIT_COLUMN / block_timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 1 | STRING | REQUIRED | Address of the contract | 地址 <br>PUBLISHER_METADATA |
| block_hash | — | 0 | 8 | STRING | REQUIRED | Hash of the block where this contract was created | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 7 | INTEGER | REQUIRED | Block number where this contract was created | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 6 | TIMESTAMP | REQUIRED | Timestamp of the block where this contract was created | 区块时间戳 <br>PUBLISHER_METADATA |
| bytecode | — | 0 | 2 | STRING | NULLABLE | Bytecode of the contract | 字节码 <br>PUBLISHER_METADATA |
| function_sighashes | — | 0 | 3 | STRING | REPEATED | 4-byte function signature hashes | 函数签名哈希集合 <br>PUBLISHER_METADATA |
| is_erc20 | — | 0 | 4 | BOOLEAN | NULLABLE | Whether this contract is an ERC20 contract | 是否 · ERC-20 <br>PUBLISHER_METADATA |
| is_erc721 | — | 0 | 5 | BOOLEAN | NULLABLE | Whether this contract is an ERC721 contract | 是否 · ERC-721 <br>PUBLISHER_METADATA |

#### live_blocks

<!-- atlas-table "bigquery-public-data.ethereum_blockchain.live_blocks" -->

`VIEW` · 粒度 区块（按表名语义推定，未验证唯一键）。

原始表说明 Live Ethereum data in bigquery-public-data.crypto_ethereum dataset。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| difficulty | — | 0 | 12 | NUMERIC | NULLABLE | 未提供 | 难度 <br>INFERRED |
| extra_data | — | 0 | 15 | STRING | NULLABLE | 未提供 | 额外 · 数据 <br>INFERRED |
| gas_limit | — | 0 | 16 | INTEGER | NULLABLE | 未提供 | Gas · 上限 <br>INFERRED |
| gas_used | — | 0 | 17 | INTEGER | NULLABLE | 未提供 | 已消耗的 Gas <br>INFERRED |
| hash | — | 0 | 3 | STRING | NULLABLE | 未提供 | 哈希值 <br>INFERRED |
| logs_bloom | — | 0 | 7 | STRING | NULLABLE | 未提供 | 日志 · 布隆过滤器 <br>INFERRED |
| miner | — | 0 | 11 | STRING | NULLABLE | 未提供 | 矿工 <br>INFERRED |
| nonce | — | 0 | 5 | STRING | NULLABLE | 未提供 | 随机数或序号 <br>INFERRED |
| number | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 编号 <br>INFERRED |
| parent_hash | — | 0 | 4 | STRING | NULLABLE | 未提供 | 父级哈希 <br>INFERRED |
| receipts_root | — | 0 | 10 | STRING | NULLABLE | 未提供 | 交易回执树的根哈希 <br>INFERRED |
| sha3_uncles | — | 0 | 6 | STRING | NULLABLE | 未提供 | SHA-3 · 叔块 <br>INFERRED |
| size | — | 0 | 14 | INTEGER | NULLABLE | 未提供 | 大小 <br>INFERRED |
| state_root | — | 0 | 9 | STRING | NULLABLE | 未提供 | 状态 · 根 <br>INFERRED |
| timestamp | — | 0 | 1 | TIMESTAMP | NULLABLE | 未提供 | 时间戳 <br>INFERRED |
| total_difficulty | — | 0 | 13 | NUMERIC | NULLABLE | 未提供 | 总计 · 难度 <br>INFERRED |
| transaction_count | — | 0 | 18 | INTEGER | NULLABLE | 未提供 | 交易 · 数量 <br>INFERRED |
| transactions_root | — | 0 | 8 | STRING | NULLABLE | 未提供 | 交易 · 根 <br>INFERRED |

#### live_contracts

<!-- atlas-table "bigquery-public-data.ethereum_blockchain.live_contracts" -->

`VIEW` · 粒度 合约或部署记录（按表名语义推定，未验证唯一键）。

原始表说明 Live Ethereum data in bigquery-public-data.crypto_ethereum dataset。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 1 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| block_hash | — | 0 | 8 | STRING | NULLABLE | 未提供 | 区块哈希 <br>INFERRED |
| block_number | — | 0 | 7 | INTEGER | NULLABLE | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 6 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| bytecode | — | 0 | 2 | STRING | NULLABLE | 未提供 | 字节码 <br>INFERRED |
| function_sighashes | — | 0 | 3 | STRING | REPEATED | 未提供 | 函数签名哈希集合 <br>INFERRED |
| is_erc20 | — | 0 | 4 | BOOLEAN | NULLABLE | 未提供 | 是否 · ERC-20 <br>INFERRED |
| is_erc721 | — | 0 | 5 | BOOLEAN | NULLABLE | 未提供 | 是否 · ERC-721 <br>INFERRED |

#### live_logs

<!-- atlas-table "bigquery-public-data.ethereum_blockchain.live_logs" -->

`VIEW` · 粒度 日志条目（按表名语义推定，未验证唯一键）。

原始表说明 Live Ethereum data in bigquery-public-data.crypto_ethereum dataset。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 4 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| block_hash | — | 0 | 9 | STRING | NULLABLE | 未提供 | 区块哈希 <br>INFERRED |
| block_number | — | 0 | 8 | INTEGER | NULLABLE | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 7 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| data | — | 0 | 5 | STRING | NULLABLE | 未提供 | 数据 <br>INFERRED |
| log_index | — | 0 | 1 | INTEGER | NULLABLE | 未提供 | 日志的索引 <br>INFERRED |
| topics | — | 0 | 6 | STRING | REPEATED | 未提供 | 主题 <br>INFERRED |
| transaction_hash | — | 0 | 2 | STRING | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |
| transaction_index | — | 0 | 3 | INTEGER | NULLABLE | 未提供 | 交易在区块中的索引 <br>INFERRED |

#### live_token_tokens

<!-- atlas-table "bigquery-public-data.ethereum_blockchain.live_token_tokens" -->

`VIEW` · 粒度 包含 block_number、address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 Live Ethereum data in bigquery-public-data.crypto_ethereum dataset。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 1 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| block_hash | — | 0 | 8 | STRING | NULLABLE | 未提供 | 区块哈希 <br>INFERRED |
| block_number | — | 0 | 7 | INTEGER | NULLABLE | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 6 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| decimals | — | 0 | 4 | STRING | NULLABLE | 未提供 | 小数位数 <br>INFERRED |
| name | — | 0 | 3 | STRING | NULLABLE | 未提供 | 名称 <br>INFERRED |
| symbol | — | 0 | 2 | STRING | NULLABLE | 未提供 | 符号 <br>INFERRED |
| total_supply | — | 0 | 5 | STRING | NULLABLE | 未提供 | 总供应量 <br>INFERRED |

#### live_token_traces

<!-- atlas-table "bigquery-public-data.ethereum_blockchain.live_token_traces" -->

`VIEW` · 粒度 包含 transaction_hash、block_number 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 Live Ethereum data in bigquery-public-data.crypto_ethereum dataset。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_hash | — | 0 | 19 | STRING | NULLABLE | 未提供 | 区块哈希 <br>INFERRED |
| block_number | — | 0 | 18 | INTEGER | NULLABLE | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 17 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| call_type | — | 0 | 9 | STRING | NULLABLE | 未提供 | 调用 · 类型 <br>INFERRED |
| error | — | 0 | 15 | STRING | NULLABLE | 未提供 | 错误 <br>INFERRED |
| from_address | — | 0 | 3 | STRING | NULLABLE | 未提供 | 发送方地址 <br>INFERRED |
| gas | — | 0 | 11 | INTEGER | NULLABLE | 未提供 | Gas <br>INFERRED |
| gas_used | — | 0 | 12 | INTEGER | NULLABLE | 未提供 | 已消耗的 Gas <br>INFERRED |
| input | — | 0 | 6 | STRING | NULLABLE | 未提供 | 输入 <br>INFERRED |
| output | — | 0 | 7 | STRING | NULLABLE | 未提供 | 输出 <br>INFERRED |
| reward_type | — | 0 | 10 | STRING | NULLABLE | 未提供 | 奖励 · 类型 <br>INFERRED |
| status | — | 0 | 16 | INTEGER | NULLABLE | 未提供 | 状态码 <br>INFERRED |
| subtraces | — | 0 | 13 | INTEGER | NULLABLE | 未提供 | 子轨迹 <br>INFERRED |
| to_address | — | 0 | 4 | STRING | NULLABLE | 未提供 | 接收方地址 <br>INFERRED |
| trace_address | — | 0 | 14 | STRING | NULLABLE | 未提供 | 执行轨迹 · 地址 <br>INFERRED |
| trace_type | — | 0 | 8 | STRING | NULLABLE | 未提供 | 执行轨迹 · 类型 <br>INFERRED |
| transaction_hash | — | 0 | 1 | STRING | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |
| transaction_index | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 交易在区块中的索引 <br>INFERRED |
| value | — | 0 | 5 | NUMERIC | NULLABLE | 未提供 | 值 <br>INFERRED |

#### live_token_transfers

<!-- atlas-table "bigquery-public-data.ethereum_blockchain.live_token_transfers" -->

`VIEW` · 粒度 代币转账条目（按表名语义推定，未验证唯一键）。

原始表说明 Live Ethereum data in bigquery-public-data.crypto_ethereum dataset。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_hash | — | 0 | 9 | STRING | NULLABLE | 未提供 | 区块哈希 <br>INFERRED |
| block_number | — | 0 | 8 | INTEGER | NULLABLE | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 7 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| from_address | — | 0 | 2 | STRING | NULLABLE | 未提供 | 发送方地址 <br>INFERRED |
| log_index | — | 0 | 6 | INTEGER | NULLABLE | 未提供 | 日志的索引 <br>INFERRED |
| to_address | — | 0 | 3 | STRING | NULLABLE | 未提供 | 接收方地址 <br>INFERRED |
| token_address | — | 0 | 1 | STRING | NULLABLE | 未提供 | 代币 · 地址 <br>INFERRED |
| transaction_hash | — | 0 | 5 | STRING | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |
| value | — | 0 | 4 | STRING | NULLABLE | 未提供 | 值 <br>INFERRED |

#### live_transactions

<!-- atlas-table "bigquery-public-data.ethereum_blockchain.live_transactions" -->

`VIEW` · 粒度 交易（按表名语义推定，未验证唯一键）。

原始表说明 Live Ethereum data in bigquery-public-data.crypto_ethereum dataset。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_hash | — | 0 | 17 | STRING | NULLABLE | 未提供 | 区块哈希 <br>INFERRED |
| block_number | — | 0 | 16 | INTEGER | NULLABLE | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 15 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| from_address | — | 0 | 4 | STRING | NULLABLE | 未提供 | 发送方地址 <br>INFERRED |
| gas | — | 0 | 7 | INTEGER | NULLABLE | 未提供 | Gas <br>INFERRED |
| gas_price | — | 0 | 8 | INTEGER | NULLABLE | 未提供 | Gas 单价 <br>INFERRED |
| hash | — | 0 | 1 | STRING | NULLABLE | 未提供 | 哈希值 <br>INFERRED |
| input | — | 0 | 9 | STRING | NULLABLE | 未提供 | 输入 <br>INFERRED |
| nonce | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 随机数或序号 <br>INFERRED |
| receipt_contract_address | — | 0 | 12 | STRING | NULLABLE | 未提供 | 回执 · 合约 · 地址 <br>INFERRED |
| receipt_cumulative_gas_used | — | 0 | 10 | INTEGER | NULLABLE | 未提供 | 回执 · cumulative · Gas · 消耗（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| receipt_gas_used | — | 0 | 11 | INTEGER | NULLABLE | 未提供 | 回执 · Gas · 消耗 <br>INFERRED |
| receipt_root | — | 0 | 13 | STRING | NULLABLE | 未提供 | 回执 · 根 <br>INFERRED |
| receipt_status | — | 0 | 14 | INTEGER | NULLABLE | 未提供 | 回执 · 状态码 <br>INFERRED |
| to_address | — | 0 | 5 | STRING | NULLABLE | 未提供 | 接收方地址 <br>INFERRED |
| transaction_index | — | 0 | 3 | INTEGER | NULLABLE | 未提供 | 交易在区块中的索引 <br>INFERRED |
| value | — | 0 | 6 | NUMERIC | NULLABLE | 未提供 | 值 <br>INFERRED |

#### logs

<!-- atlas-table "bigquery-public-data.ethereum_blockchain.logs" -->

`TABLE` · 粒度 日志条目（按表名语义推定，未验证唯一键）。

原始表说明 Similar to the token_transfers table, the logs table contains data for smart contract events. However, it contains all log data, not only ERC20 token transfers.<br>This table is generally useful for reporting on any logged event type on the Ethereum blockchain.<br>Data is exported using https://github.com/medvedev1088/ethereum-etl。

分区 TIME_UNIT_COLUMN / block_timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 4 | STRING | NULLABLE | Address from which this log originated | 地址 <br>PUBLISHER_METADATA |
| block_hash | — | 0 | 9 | STRING | REQUIRED | Hash of the block where this log was in | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 8 | INTEGER | REQUIRED | The block number where this log was in | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 7 | TIMESTAMP | REQUIRED | Timestamp of the block where this log was in | 区块时间戳 <br>PUBLISHER_METADATA |
| data | — | 0 | 5 | STRING | NULLABLE | Contains one or more 32 Bytes non-indexed arguments of the log | 数据 <br>PUBLISHER_METADATA |
| log_index | — | 0 | 1 | INTEGER | REQUIRED | Integer of the log index position in the block | 日志的索引 <br>PUBLISHER_METADATA |
| topics | — | 0 | 6 | STRING | REPEATED | Indexed log arguments (0 to 4 32-byte hex strings). (In solidity: The first topic is the hash of the signature of the event (e.g. Deposit(address,bytes32,uint256)), except you declared the event with the anonymous specifier.) | 主题 <br>PUBLISHER_METADATA |
| transaction_hash | — | 0 | 2 | STRING | REQUIRED | Hash of the transactions this log was created from | 交易哈希 <br>PUBLISHER_METADATA |
| transaction_index | — | 0 | 3 | INTEGER | REQUIRED | Integer of the transactions index position log was created from | 交易在区块中的索引 <br>PUBLISHER_METADATA |

#### token_transfers

<!-- atlas-table "bigquery-public-data.ethereum_blockchain.token_transfers" -->

`TABLE` · 粒度 代币转账条目（按表名语义推定，未验证唯一键）。

原始表说明 The most popular type of transaction on the Ethereum blockchain invokes a contract of type ERC20 to perform a transfer operation, moving some number of tokens from one 20-byte address to another 20-byte address. This table contains the subset of those transactions and has further processed and denormalized the data to make it easier to consume for analysis of token transfer events. <br>Data is exported using https://github.com/medvedev1088/ethereum-etl。

分区 TIME_UNIT_COLUMN / block_timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_hash | — | 0 | 9 | STRING | REQUIRED | Hash of the block where this transfer was in | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 8 | INTEGER | REQUIRED | Block number where this transfer was in | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 7 | TIMESTAMP | REQUIRED | Timestamp of the block where this transfer was in | 区块时间戳 <br>PUBLISHER_METADATA |
| from_address | — | 0 | 2 | STRING | NULLABLE | Address of the sender | 发送方地址 <br>PUBLISHER_METADATA |
| log_index | — | 0 | 6 | INTEGER | REQUIRED | Log index in the transaction receipt | 日志的索引 <br>PUBLISHER_METADATA |
| to_address | — | 0 | 3 | STRING | NULLABLE | Address of the receiver | 接收方地址 <br>PUBLISHER_METADATA |
| token_address | — | 0 | 1 | STRING | REQUIRED | ERC20 token address | 代币 · 地址 <br>PUBLISHER_METADATA |
| transaction_hash | — | 0 | 5 | STRING | REQUIRED | Transaction hash | 交易哈希 <br>PUBLISHER_METADATA |
| value | — | 0 | 4 | STRING | NULLABLE | Amount of tokens transferred (ERC20) / id of the token transferred (ERC721). Use safe_cast for casting to NUMERIC or FLOAT64 | 值 <br>PUBLISHER_METADATA |

#### tokens

<!-- atlas-table "bigquery-public-data.ethereum_blockchain.tokens" -->

`TABLE` · 粒度 代币、铸币记录或代币观测记录（按表名语义推定，未验证唯一键）。

原始表说明 Token data.<br>Data is exported using https://github.com/medvedev1088/ethereum-etl。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 1 | STRING | REQUIRED | The address of the ERC20 token | 地址 <br>PUBLISHER_METADATA |
| block_hash | — | 0 | 8 | STRING | REQUIRED | Hash of the block where this token was created | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 7 | INTEGER | REQUIRED | Block number where this token was created | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 6 | TIMESTAMP | REQUIRED | Timestamp of the block where this token was created | 区块时间戳 <br>PUBLISHER_METADATA |
| decimals | — | 0 | 4 | STRING | NULLABLE | The number of decimals the token uses. Use safe_cast for casting to NUMERIC or FLOAT64 | 小数位数 <br>PUBLISHER_METADATA |
| name | — | 0 | 3 | STRING | NULLABLE | The name of the ERC20 token | 名称 <br>PUBLISHER_METADATA |
| symbol | — | 0 | 2 | STRING | NULLABLE | The symbol of the ERC20 token | 符号 <br>PUBLISHER_METADATA |
| total_supply | — | 0 | 5 | STRING | NULLABLE | The total token supply. Use safe_cast for casting to NUMERIC or FLOAT64 | 总供应量 <br>PUBLISHER_METADATA |

#### traces

<!-- atlas-table "bigquery-public-data.ethereum_blockchain.traces" -->

`TABLE` · 粒度 执行轨迹条目（按表名语义推定，未验证唯一键）。

原始表说明 Traces exported using Parity trace module https://wiki.parity.io/JSONRPC-trace-module.<br>Data is exported using https://github.com/medvedev1088/ethereum-etl<br>。

分区 TIME_UNIT_COLUMN / block_timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_hash | — | 0 | 19 | STRING | REQUIRED | Hash of the block where this trace was in | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 18 | INTEGER | REQUIRED | Block number where this trace was in | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 17 | TIMESTAMP | REQUIRED | Timestamp of the block where this trace was in | 区块时间戳 <br>PUBLISHER_METADATA |
| call_type | — | 0 | 9 | STRING | NULLABLE | One of call, callcode, delegatecall, staticcall | 调用 · 类型 <br>PUBLISHER_METADATA |
| error | — | 0 | 15 | STRING | NULLABLE | Error if message call failed. This field doesn't contain top-level trace errors. | 错误 <br>PUBLISHER_METADATA |
| from_address | — | 0 | 3 | STRING | NULLABLE | Address of the sender, null when trace_type is genesis or reward | 发送方地址 <br>PUBLISHER_METADATA |
| gas | — | 0 | 11 | INTEGER | NULLABLE | Gas provided with the message call | Gas <br>PUBLISHER_METADATA |
| gas_used | — | 0 | 12 | INTEGER | NULLABLE | Gas used by the message call | 已消耗的 Gas <br>PUBLISHER_METADATA |
| input | — | 0 | 6 | STRING | NULLABLE | The data sent along with the message call | 输入 <br>PUBLISHER_METADATA |
| output | — | 0 | 7 | STRING | NULLABLE | The output of the message call, bytecode of contract when trace_type is create | 输出 <br>PUBLISHER_METADATA |
| reward_type | — | 0 | 10 | STRING | NULLABLE | One of block, uncle | 奖励 · 类型 <br>PUBLISHER_METADATA |
| status | — | 0 | 16 | INTEGER | NULLABLE | Either 1 (success) or 0 (failure, due to any operation that can cause the call itself or any top-level call to revert) | 状态码 <br>PUBLISHER_METADATA |
| subtraces | — | 0 | 13 | INTEGER | NULLABLE | Number of subtraces | 子轨迹 <br>PUBLISHER_METADATA |
| to_address | — | 0 | 4 | STRING | NULLABLE | Address of the receiver if trace_type is call, address of new contract or null if trace_type is create, beneficiary address if trace_type is suicide, miner address if trace_type is reward, shareholder address if trace_type is genesis, WithdrawDAO address if trace_type is daofork | 接收方地址 <br>PUBLISHER_METADATA |
| trace_address | — | 0 | 14 | STRING | NULLABLE | Comma separated list of trace address in call tree | 执行轨迹 · 地址 <br>PUBLISHER_METADATA |
| trace_type | — | 0 | 8 | STRING | REQUIRED | One of call, create, suicide, reward, genesis, daofork | 执行轨迹 · 类型 <br>PUBLISHER_METADATA |
| transaction_hash | — | 0 | 1 | STRING | NULLABLE | Transaction hash where this trace was in | 交易哈希 <br>PUBLISHER_METADATA |
| transaction_index | — | 0 | 2 | INTEGER | NULLABLE | Integer of the transactions index position in the block | 交易在区块中的索引 <br>PUBLISHER_METADATA |
| value | — | 0 | 5 | NUMERIC | NULLABLE | Value transferred in Wei | 值 <br>PUBLISHER_METADATA |

#### transactions

<!-- atlas-table "bigquery-public-data.ethereum_blockchain.transactions" -->

`TABLE` · 粒度 交易（按表名语义推定，未验证唯一键）。

原始表说明 Each block in the blockchain is composed of zero or more transactions. Each transaction has a source address, a target address, an amount of Ether transferred, and an array of input bytes. This table contains a set of all transactions from all blocks, and contains a block identifier to get associated block-specific information associated with each transaction. <br>Data is exported using https://github.com/medvedev1088/ethereum-etl。

分区 TIME_UNIT_COLUMN / block_timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_hash | — | 0 | 17 | STRING | REQUIRED | Hash of the block where this transaction was in | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 16 | INTEGER | REQUIRED | Block number where this transaction was in | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 15 | TIMESTAMP | REQUIRED | Timestamp of the block where this transaction was in | 区块时间戳 <br>PUBLISHER_METADATA |
| from_address | — | 0 | 4 | STRING | REQUIRED | Address of the sender | 发送方地址 <br>PUBLISHER_METADATA |
| gas | — | 0 | 7 | INTEGER | NULLABLE | Gas provided by the sender | Gas <br>PUBLISHER_METADATA |
| gas_price | — | 0 | 8 | INTEGER | NULLABLE | Gas price provided by the sender in Wei | Gas 单价 <br>PUBLISHER_METADATA |
| hash | — | 0 | 1 | STRING | REQUIRED | Hash of the transaction | 哈希值 <br>PUBLISHER_METADATA |
| input | — | 0 | 9 | STRING | NULLABLE | The data sent along with the transaction | 输入 <br>PUBLISHER_METADATA |
| nonce | — | 0 | 2 | INTEGER | REQUIRED | The number of transactions made by the sender prior to this one | 随机数或序号 <br>PUBLISHER_METADATA |
| receipt_contract_address | — | 0 | 12 | STRING | NULLABLE | The contract address created, if the transaction was a contract creation, otherwise null | 回执 · 合约 · 地址 <br>PUBLISHER_METADATA |
| receipt_cumulative_gas_used | — | 0 | 10 | INTEGER | NULLABLE | The total amount of gas used when this transaction was executed in the block | 回执 · cumulative · Gas · 消耗（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| receipt_gas_used | — | 0 | 11 | INTEGER | NULLABLE | The amount of gas used by this specific transaction alone | 回执 · Gas · 消耗 <br>PUBLISHER_METADATA |
| receipt_root | — | 0 | 13 | STRING | NULLABLE | 32 bytes of post-transaction stateroot (pre Byzantium) | 回执 · 根 <br>PUBLISHER_METADATA |
| receipt_status | — | 0 | 14 | INTEGER | NULLABLE | Either 1 (success) or 0 (failure) (post Byzantium) | 回执 · 状态码 <br>PUBLISHER_METADATA |
| to_address | — | 0 | 5 | STRING | NULLABLE | Address of the receiver. null when its a contract creation transaction | 接收方地址 <br>PUBLISHER_METADATA |
| transaction_index | — | 0 | 3 | INTEGER | REQUIRED | Integer of the transactions index position in the block | 交易在区块中的索引 <br>PUBLISHER_METADATA |
| value | — | 0 | 6 | NUMERIC | NULLABLE | Value transferred in Wei | 值 <br>PUBLISHER_METADATA |

### bigquery-public-data.goog_blockchain_ethereum_goerli_us

<!-- atlas-dataset bigquery-public-data.goog_blockchain_ethereum_goerli_us 5 72 88 -->

**Testnet / goerli** · GOOGLE_MANAGED · DEPRECATED_NO_REPLACEMENT · ACCESSIBLE

采集于 2026-11-26T11:46:54+00:00。位置 US。覆盖范围 —。

用途与来源说明 Source listing: &#91;PUBLIC PREVIEW - Blockchain Analytics Ethereum Goerli Testnet&#93;(/bigquery;cameo=analyticshub;pageName=listing-detail;pageResource=938420344946.us.preview_google_cloud_blockchain_analytics_189b1d89e86.public_preview_blockchain_analytics_ethereum_goerli_testnet_18c125c72cb)。 [发现来源](https://docs.cloud.google.com/blockchain-analytics/docs/schema)

分类依据 发现来源中的链名称与数据集标识对照；Atlas 架构分类；侧链或执行子网按已采集范围标注；Google schema / locations 弃用公告；数据集网络后缀；Google Blockchain Analytics 官方文档及命名。

[逻辑 ER 图源](../../diagrams/er/bigquery-public-data.goog_blockchain_ethereum_goerli_us.mmd) · 已采集 5 表、88 字段路径。

#### 逻辑关联

| 起始表和字段 | 目标表和字段 | 证据 | 说明 |
| --- | --- | --- | --- |
| bigquery-public-data.goog_blockchain_ethereum_goerli_us.transactions block_hash | bigquery-public-data.goog_blockchain_ethereum_goerli_us.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.goog_blockchain_ethereum_goerli_us.receipts transaction_hash | bigquery-public-data.goog_blockchain_ethereum_goerli_us.transactions transaction_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.goog_blockchain_ethereum_goerli_us.receipts block_hash | bigquery-public-data.goog_blockchain_ethereum_goerli_us.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.goog_blockchain_ethereum_goerli_us.logs block_hash | bigquery-public-data.goog_blockchain_ethereum_goerli_us.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.goog_blockchain_ethereum_goerli_us.logs transaction_hash | bigquery-public-data.goog_blockchain_ethereum_goerli_us.transactions transaction_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.goog_blockchain_ethereum_goerli_us.decoded_events block_hash | bigquery-public-data.goog_blockchain_ethereum_goerli_us.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.goog_blockchain_ethereum_goerli_us.decoded_events transaction_hash | bigquery-public-data.goog_blockchain_ethereum_goerli_us.transactions transaction_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |

#### blocks

<!-- atlas-table "bigquery-public-data.goog_blockchain_ethereum_goerli_us.blocks" -->

`TABLE` · 粒度 区块（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / block_timestamp / MONTH。 分区过滤 —。 聚簇 block_timestamp。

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

<!-- atlas-table "bigquery-public-data.goog_blockchain_ethereum_goerli_us.decoded_events" -->

`TABLE` · 粒度 已解码事件（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / block_timestamp / MONTH。 分区过滤 —。 聚簇 block_timestamp。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 7 | STRING | NULLABLE | Address from which this event originated. | 地址 <br>PUBLISHER_METADATA |
| args | — | 0 | 11 | JSON | NULLABLE | Decoded event arguments serialized as a JSON array. | 参数 <br>PUBLISHER_METADATA |
| block_hash | — | 0 | 1 | STRING | NULLABLE | Hash of the block this event was emitted on. | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | Number of the block this event was emitted on. | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | Unix timestamp when the block was added to the blockchain. | 区块时间戳 <br>PUBLISHER_METADATA |
| event_hash | — | 0 | 8 | STRING | NULLABLE | Keccak hash of the event signature. | 事件 · 哈希值 <br>PUBLISHER_METADATA |
| event_signature | — | 0 | 9 | STRING | NULLABLE | The function signature of the event. | 事件 · 签名 <br>PUBLISHER_METADATA |
| log_index | — | 0 | 6 | INTEGER | NULLABLE | The event's index position in the transaction. | 日志的索引 <br>PUBLISHER_METADATA |
| removed | — | 0 | 12 | BOOLEAN | NULLABLE | Whether or not the event was orphaned off the main chain. | 已移除 <br>PUBLISHER_METADATA |
| topics | — | 0 | 10 | STRING | REPEATED | The indexed topics of the event. | 主题 <br>PUBLISHER_METADATA |
| transaction_hash | — | 0 | 4 | STRING | NULLABLE | Hash of the transaction this event was emitted on. | 交易哈希 <br>PUBLISHER_METADATA |
| transaction_index | — | 0 | 5 | INTEGER | NULLABLE | The transaction's index position in the block. | 交易在区块中的索引 <br>PUBLISHER_METADATA |

#### logs

<!-- atlas-table "bigquery-public-data.goog_blockchain_ethereum_goerli_us.logs" -->

`TABLE` · 粒度 日志条目（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / block_timestamp / MONTH。 分区过滤 —。 聚簇 block_timestamp。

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

<!-- atlas-table "bigquery-public-data.goog_blockchain_ethereum_goerli_us.receipts" -->

`TABLE` · 粒度 交易回执（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / block_timestamp / MONTH。 分区过滤 —。 聚簇 block_timestamp。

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

<!-- atlas-table "bigquery-public-data.goog_blockchain_ethereum_goerli_us.transactions" -->

`TABLE` · 粒度 交易（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / block_timestamp / MONTH。 分区过滤 —。 聚簇 block_timestamp。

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

### bigquery-public-data.goog_blockchain_ethereum_mainnet_us

<!-- atlas-dataset bigquery-public-data.goog_blockchain_ethereum_mainnet_us 12 178 207 -->

**Mainnet / mainnet** · GOOGLE_MANAGED · ACTIVE_DOCUMENTED · ACCESSIBLE

采集于 2026-11-26T11:46:54+00:00。位置 US。覆盖范围 —。

用途与来源说明 Comprehensive dataset of Ethereum blockchain data, maintained by Google.<br><br>Source listing: &#91;Ethereum Blockchain - Preview&#93;(/bigquery;cameo=analyticshub;pageName=listing-detail;pageResource=267067226573.us.cw3_public_datasets_exchange.ethereum_blockchain_preview_1a01f46e923)。 [发现来源](https://cloud.google.com/blog/products/data-analytics/data-for-11-more-blockchains-in-bigquery-public-datasets)

分类依据 数据集标识与链名称映射；Atlas 架构分类；侧链或执行子网按已采集范围标注；Google locations 明确列为继续维护的替代数据集；公开目录上下文与数据集命名；未单列网络的链历史数据默认主网；Google Blockchain Analytics 官方文档及命名。

[逻辑 ER 图源](../../diagrams/er/bigquery-public-data.goog_blockchain_ethereum_mainnet_us.mmd) · 已采集 12 表、207 字段路径。

#### 逻辑关联

| 起始表和字段 | 目标表和字段 | 证据 | 说明 |
| --- | --- | --- | --- |
| bigquery-public-data.goog_blockchain_ethereum_mainnet_us.logs block_hash | bigquery-public-data.goog_blockchain_ethereum_mainnet_us.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.goog_blockchain_ethereum_mainnet_us.accounts_state_by_address block_hash | bigquery-public-data.goog_blockchain_ethereum_mainnet_us.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.goog_blockchain_ethereum_mainnet_us.transactions_by_to_address transaction_hash | bigquery-public-data.goog_blockchain_ethereum_mainnet_us.transactions transaction_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.goog_blockchain_ethereum_mainnet_us.transactions block_number | bigquery-public-data.goog_blockchain_ethereum_mainnet_us.blocks block_number | DOCUMENTED | Ethereum Mainnet example: Earned mining transaction fees since EIP-1559 joins blocks to tgas.block_number from transactions. [文档](https://docs.cloud.google.com/blockchain-analytics/docs/example-ethereum) |
| bigquery-public-data.goog_blockchain_ethereum_mainnet_us.logs transaction_hash | bigquery-public-data.goog_blockchain_ethereum_mainnet_us.transactions transaction_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.goog_blockchain_ethereum_mainnet_us.token_transfers block_hash | bigquery-public-data.goog_blockchain_ethereum_mainnet_us.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.goog_blockchain_ethereum_mainnet_us.transactions block_hash | bigquery-public-data.goog_blockchain_ethereum_mainnet_us.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.goog_blockchain_ethereum_mainnet_us.decoded_events block_hash | bigquery-public-data.goog_blockchain_ethereum_mainnet_us.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.goog_blockchain_ethereum_mainnet_us.transactions_by_from_address block_hash | bigquery-public-data.goog_blockchain_ethereum_mainnet_us.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.goog_blockchain_ethereum_mainnet_us.token_transfers transaction_hash | bigquery-public-data.goog_blockchain_ethereum_mainnet_us.transactions transaction_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.goog_blockchain_ethereum_mainnet_us.receipts block_number, transaction_hash | bigquery-public-data.goog_blockchain_ethereum_mainnet_us.transactions block_number, transaction_hash | DOCUMENTED | Ethereum Mainnet example: Earned mining transaction fees since EIP-1559, CTE tgas. [文档](https://docs.cloud.google.com/blockchain-analytics/docs/example-ethereum) |
| bigquery-public-data.goog_blockchain_ethereum_mainnet_us.accounts_state block_hash | bigquery-public-data.goog_blockchain_ethereum_mainnet_us.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.goog_blockchain_ethereum_mainnet_us.receipts transaction_hash | bigquery-public-data.goog_blockchain_ethereum_mainnet_us.transactions transaction_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.goog_blockchain_ethereum_mainnet_us.decoded_events transaction_hash | bigquery-public-data.goog_blockchain_ethereum_mainnet_us.transactions transaction_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.goog_blockchain_ethereum_mainnet_us.transactions_by_from_address transaction_hash | bigquery-public-data.goog_blockchain_ethereum_mainnet_us.transactions transaction_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.goog_blockchain_ethereum_mainnet_us.receipts block_hash | bigquery-public-data.goog_blockchain_ethereum_mainnet_us.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.goog_blockchain_ethereum_mainnet_us.traces block_hash | bigquery-public-data.goog_blockchain_ethereum_mainnet_us.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.goog_blockchain_ethereum_mainnet_us.traces transaction_hash | bigquery-public-data.goog_blockchain_ethereum_mainnet_us.transactions transaction_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.goog_blockchain_ethereum_mainnet_us.transactions_by_to_address block_hash | bigquery-public-data.goog_blockchain_ethereum_mainnet_us.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |

#### accounts

<!-- atlas-table "bigquery-public-data.goog_blockchain_ethereum_mainnet_us.accounts" -->

`VIEW` · 粒度 账户或账户观测记录（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 1 | STRING | NULLABLE | 未提供 | 地址 <br>DOCUMENTED · Ethereum Analytics 把地址按小写索引。地址的发送方、接收方或合约角色须按表与原始说明读取。 [依据](https://docs.cloud.google.com/blockchain-analytics/docs/schema) |
| code | — | 0 | 3 | STRING | NULLABLE | 未提供 | 代码 <br>INFERRED |
| code_hash | — | 0 | 2 | STRING | NULLABLE | 未提供 | 代码 · 哈希值 <br>INFERRED |
| is_contract | — | 0 | 4 | BOOLEAN | NULLABLE | 未提供 | 是否 · 合约 <br>INFERRED |

#### accounts_state

<!-- atlas-table "bigquery-public-data.goog_blockchain_ethereum_mainnet_us.accounts_state" -->

`VIEW` · 粒度 指定区块高度的账户状态记录（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| account_proof | — | 0 | 10 | STRING | REPEATED | Merkle proof for verifying the account balance at the given block. An array of RLP-serialized Merkle tree nodes, starting with the state root node. | 账户 · 证明 <br>PUBLISHER_METADATA |
| address | — | 0 | 4 | STRING | NULLABLE | Address identifying the account. | 地址 <br>DOCUMENTED · Ethereum Analytics 把地址按小写索引。地址的发送方、接收方或合约角色须按表与原始说明读取。 [依据](https://docs.cloud.google.com/blockchain-analytics/docs/schema) |
| balance | — | 0 | 6 | BIGNUMERIC | NULLABLE | Native Ether balance of the account in Wei. A decimal number represented as a BIGNUMERIC to preserve up to 128-bit numeric precision. | 余额 <br>PUBLISHER_METADATA |
| balance_lossless | — | 0 | 7 | STRING | NULLABLE | Native Ether balance of the account in Wei. A decimal number represented in STRING format to preserve full 256-bit numeric precision. | 余额 · 无损表示 <br>DOCUMENTED · 对应数值的无损十进制文本。按原字段的资产单位解读，避免先转浮点再比较。 [依据](https://docs.cloud.google.com/blockchain-analytics/docs/dataset-ethereum) |
| block_hash | — | 0 | 1 | STRING | NULLABLE | Hash of the block this account state was indexed from. | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | Number of the block this account state was indexed from. | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | Unix timestamp when the block was added to the blockchain. | 区块时间戳 <br>DOCUMENTED · 区块时间戳。API TIMESTAMP 是绝对时间点，Google 以该字段描述月粒度时间分区。 [依据](https://docs.cloud.google.com/blockchain-analytics/docs/schema) |
| code | — | 0 | 9 | STRING | NULLABLE | Compiled bytecode of this account in hexadecimal format, given the account is a smart contract. | 代码 <br>PUBLISHER_METADATA |
| code_hash | — | 0 | 8 | STRING | NULLABLE | Hash of the code of the account. For all externally-owned accounts this will be "0xc5d2460186f7233c927e7db2dcc703c0e500b653ca82273b7bfad8045d85a470". This is the hash when there is no code present. | 代码 · 哈希值 <br>PUBLISHER_METADATA |
| nonce | — | 0 | 5 | INTEGER | NULLABLE | Nonce (transaction count) associated with this account at this block. | 随机数或序号 <br>PUBLISHER_METADATA |
| storage_hash | — | 0 | 11 | STRING | NULLABLE | Hash of the storage root representing a Merkle proof. For all non-smart contract accounts this will be "0x56e81f171bcc55a6ff8345e692c0f86e5b48e01b996cadc001622fb5e363b421". This is the hash of an empty Merkle tree. | 存储 · 哈希值 <br>PUBLISHER_METADATA |

#### accounts_state_by_address

<!-- atlas-table "bigquery-public-data.goog_blockchain_ethereum_mainnet_us.accounts_state_by_address" -->

`VIEW` · 粒度 指定区块高度的账户状态记录（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| account_proof | — | 0 | 10 | STRING | REPEATED | 未提供 | 账户 · 证明 <br>INFERRED |
| address | — | 0 | 4 | STRING | NULLABLE | 未提供 | 地址 <br>DOCUMENTED · Ethereum Analytics 把地址按小写索引。地址的发送方、接收方或合约角色须按表与原始说明读取。 [依据](https://docs.cloud.google.com/blockchain-analytics/docs/schema) |
| balance | — | 0 | 6 | BIGNUMERIC | NULLABLE | 未提供 | 余额 <br>INFERRED |
| balance_lossless | — | 0 | 7 | STRING | NULLABLE | 未提供 | 余额 · 无损表示 <br>DOCUMENTED · 对应数值的无损十进制文本。按原字段的资产单位解读，避免先转浮点再比较。 [依据](https://docs.cloud.google.com/blockchain-analytics/docs/dataset-ethereum) |
| block_hash | — | 0 | 1 | STRING | NULLABLE | 未提供 | 区块哈希 <br>INFERRED |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| code | — | 0 | 9 | STRING | NULLABLE | 未提供 | 代码 <br>INFERRED |
| code_hash | — | 0 | 8 | STRING | NULLABLE | 未提供 | 代码 · 哈希值 <br>INFERRED |
| nonce | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 随机数或序号 <br>INFERRED |
| storage_hash | — | 0 | 11 | STRING | NULLABLE | 未提供 | 存储 · 哈希值 <br>INFERRED |

#### blocks

<!-- atlas-table "bigquery-public-data.goog_blockchain_ethereum_mainnet_us.blocks" -->

`VIEW` · 粒度 区块（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| base_fee_per_gas | — | 0 | 9 | INTEGER | NULLABLE | Reserve price that transactions must pay for inclusion in this block. | 每单位 Gas 的基础费用 <br>PUBLISHER_METADATA |
| block_hash | — | 0 | 1 | STRING | NULLABLE | Hash of the block. | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | Number of the block. | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | Unix timestamp when the block was added to the blockchain. | 区块时间戳 <br>DOCUMENTED · 区块时间戳。API TIMESTAMP 是绝对时间点，Google 以该字段描述月粒度时间分区。 [依据](https://docs.cloud.google.com/blockchain-analytics/docs/schema) |
| difficulty | — | 0 | 12 | BIGNUMERIC | NULLABLE | Difficulty for this block. | 难度 <br>PUBLISHER_METADATA |
| extra_data | — | 0 | 6 | STRING | NULLABLE | Extra data of this block. | 额外 · 数据 <br>PUBLISHER_METADATA |
| gas_limit | — | 0 | 7 | INTEGER | NULLABLE | Maximum gas allowed in this block. | Gas · 上限 <br>PUBLISHER_METADATA |
| gas_used | — | 0 | 8 | INTEGER | NULLABLE | Total gas used by all transactions in this block. | 已消耗的 Gas <br>PUBLISHER_METADATA |
| logs_bloom | — | 0 | 20 | STRING | NULLABLE | Bloom filter for the logs of the block. | 日志 · 布隆过滤器 <br>PUBLISHER_METADATA |
| miner | — | 0 | 14 | STRING | NULLABLE | Address of the beneficiary to whom the mining rewards were given. | 矿工 <br>PUBLISHER_METADATA |
| mix_hash | — | 0 | 10 | STRING | NULLABLE | 32-byte hash which proves, when combined with the nonce, that a sufficient amount of computation has been carried out on this block. | 混合 · 哈希值 <br>PUBLISHER_METADATA |
| nonce | — | 0 | 11 | STRING | NULLABLE | 8-byte integer in hexadecimal format. Used together with the mix hash to show the proof of work. | 随机数或序号 <br>PUBLISHER_METADATA |
| parent_hash | — | 0 | 4 | STRING | NULLABLE | Hash of the parent block. | 父级哈希 <br>PUBLISHER_METADATA |
| receipts_root | — | 0 | 18 | STRING | NULLABLE | Root of the receipts trie of the block. | 交易回执树的根哈希 <br>PUBLISHER_METADATA |
| sha3_uncles | — | 0 | 15 | STRING | NULLABLE | SHA3 of the uncles data in the block. | SHA-3 · 叔块 <br>PUBLISHER_METADATA |
| size | — | 0 | 5 | INTEGER | NULLABLE | Size of this block in bytes. | 大小 <br>PUBLISHER_METADATA |
| state_root | — | 0 | 19 | STRING | NULLABLE | Root of the final state trie of the block. | 状态 · 根 <br>PUBLISHER_METADATA |
| total_difficulty | — | 0 | 13 | BIGNUMERIC | NULLABLE | Accumulated difficulty of the chain until this block. | 总计 · 难度 <br>PUBLISHER_METADATA |
| transaction_count | — | 0 | 16 | INTEGER | NULLABLE | Number of transactions in the block. | 交易 · 数量 <br>PUBLISHER_METADATA |
| transactions_root | — | 0 | 17 | STRING | NULLABLE | Root of the transaction trie of the block. | 交易 · 根 <br>PUBLISHER_METADATA |
| withdrawals | — | 0 | 22 | RECORD | REPEATED | Validator withdrawals. | 提款 <br>PUBLISHER_METADATA |
| withdrawals.address | withdrawals | 1 | 3 | STRING | NULLABLE | Recipient address for withdrawal value. | 地址 <br>PUBLISHER_METADATA |
| withdrawals.amount | withdrawals | 1 | 4 | BIGNUMERIC | NULLABLE | Value transferred by the withdrawal in Wei. A decimal number represented as a BIGNUMERIC to preserve up to 128-bit numeric precision. | 金额 <br>PUBLISHER_METADATA |
| withdrawals.amount_lossless | withdrawals | 1 | 5 | STRING | NULLABLE | Value transferred by the withdrawal in Wei. A decimal number represented in STRING format to preserve full 256-bit numeric precision. | 金额 · 无损表示 <br>DOCUMENTED · 对应数值的无损十进制文本。按原字段的资产单位解读，避免先转浮点再比较。 [依据](https://docs.cloud.google.com/blockchain-analytics/docs/dataset-ethereum) |
| withdrawals.index | withdrawals | 1 | 1 | INTEGER | NULLABLE | Index of the withdrawal. | 索引 <br>PUBLISHER_METADATA |
| withdrawals.validator_index | withdrawals | 1 | 2 | INTEGER | NULLABLE | Index of the validator that generated withdrawal. | 验证者 · 索引 <br>PUBLISHER_METADATA |
| withdrawals_root | — | 0 | 21 | STRING | NULLABLE | Validator withdrawal root. | 提款 · 根 <br>PUBLISHER_METADATA |

#### decoded_events

<!-- atlas-table "bigquery-public-data.goog_blockchain_ethereum_mainnet_us.decoded_events" -->

`VIEW` · 粒度 已解码事件（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 7 | STRING | NULLABLE | Address from which this event originated. | 地址 <br>PUBLISHER_METADATA |
| args | — | 0 | 11 | JSON | NULLABLE | The decoded arguments of the event as a JSON array. | 参数 <br>PUBLISHER_METADATA |
| block_hash | — | 0 | 1 | STRING | NULLABLE | Hash of the block this event was emitted from. | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | Number of the block this event was emitted from. | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | Unix timestamp when the block was added to the blockchain. | 区块时间戳 <br>DOCUMENTED · 区块时间戳。API TIMESTAMP 是绝对时间点，Google 以该字段描述月粒度时间分区。 [依据](https://docs.cloud.google.com/blockchain-analytics/docs/schema) |
| event_hash | — | 0 | 8 | STRING | NULLABLE | Keccak hash of the event signature. | 事件 · 哈希值 <br>PUBLISHER_METADATA |
| event_signature | — | 0 | 9 | STRING | NULLABLE | Function signature of the event. | 事件 · 签名 <br>PUBLISHER_METADATA |
| log_index | — | 0 | 6 | INTEGER | NULLABLE | The event's index position in the block. | 日志的索引 <br>PUBLISHER_METADATA |
| removed | — | 0 | 12 | BOOLEAN | NULLABLE | Whether or not the event was orphaned off the main chain. | 已移除 <br>PUBLISHER_METADATA |
| topics | — | 0 | 10 | STRING | REPEATED | The original indexed topics of the event. | 主题 <br>PUBLISHER_METADATA |
| transaction_hash | — | 0 | 4 | STRING | NULLABLE | Hash of the transaction this event was emitted from. | 交易哈希 <br>PUBLISHER_METADATA |
| transaction_index | — | 0 | 5 | INTEGER | NULLABLE | The transaction's index position in the block. | 交易在区块中的索引 <br>PUBLISHER_METADATA |

#### logs

<!-- atlas-table "bigquery-public-data.goog_blockchain_ethereum_mainnet_us.logs" -->

`VIEW` · 粒度 日志条目（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 7 | STRING | NULLABLE | Address from which this log originated. | 地址 <br>DOCUMENTED · Ethereum Analytics 把地址按小写索引。地址的发送方、接收方或合约角色须按表与原始说明读取。 [依据](https://docs.cloud.google.com/blockchain-analytics/docs/schema) |
| block_hash | — | 0 | 1 | STRING | NULLABLE | Hash of the block this log was created from. | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | Number of the block this log was created from. | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | Unix timestamp when the block was added to the blockchain. | 区块时间戳 <br>DOCUMENTED · 区块时间戳。API TIMESTAMP 是绝对时间点，Google 以该字段描述月粒度时间分区。 [依据](https://docs.cloud.google.com/blockchain-analytics/docs/schema) |
| data | — | 0 | 8 | STRING | NULLABLE | Contains one or more 32-byte non-indexed arguments of the log. | 数据 <br>PUBLISHER_METADATA |
| log_index | — | 0 | 6 | INTEGER | NULLABLE | The log's index position in the block. | 日志的索引 <br>PUBLISHER_METADATA |
| removed | — | 0 | 10 | BOOLEAN | NULLABLE | Whether or not the log was orphaned off the main chain. | 已移除 <br>PUBLISHER_METADATA |
| topics | — | 0 | 9 | STRING | REPEATED | Array of 0 to 4 32-byte hex of indexed log arguments. | 主题 <br>PUBLISHER_METADATA |
| transaction_hash | — | 0 | 4 | STRING | NULLABLE | Hash of the transaction this log was created from. | 交易哈希 <br>PUBLISHER_METADATA |
| transaction_index | — | 0 | 5 | INTEGER | NULLABLE | The transaction's index position in the block. | 交易在区块中的索引 <br>PUBLISHER_METADATA |

#### receipts

<!-- atlas-table "bigquery-public-data.goog_blockchain_ethereum_mainnet_us.receipts" -->

`VIEW` · 粒度 交易回执（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_hash | — | 0 | 1 | STRING | NULLABLE | Hash of the block in which this transaction was located. | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | Number of the block in which this transaction was located. | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | Unix timestamp when the block was added to the blockchain. | 区块时间戳 <br>DOCUMENTED · 区块时间戳。API TIMESTAMP 是绝对时间点，Google 以该字段描述月粒度时间分区。 [依据](https://docs.cloud.google.com/blockchain-analytics/docs/schema) |
| contract_address | — | 0 | 8 | STRING | NULLABLE | Hexadecimal-encoded address of new contract or absent if no contract was created. | 合约 · 地址 <br>DOCUMENTED · Ethereum Analytics 把地址按小写索引。地址的发送方、接收方或合约角色须按表与原始说明读取。 [依据](https://docs.cloud.google.com/blockchain-analytics/docs/schema) |
| cumulative_gas_used | — | 0 | 9 | INTEGER | NULLABLE | Gas used by this and all preceding transactions in the block. | 累计消耗的 Gas <br>PUBLISHER_METADATA |
| effective_gas_price | — | 0 | 11 | INTEGER | NULLABLE | Actual value per gas deducted from the sender's account. | 实际生效 · Gas · 价格 <br>DOCUMENTED · Google 的 EIP-1559 示例以 gas_used 表示 Gas 消耗量，以 effective_gas_price 表示有效 Gas 单价。两者计算总费用时须保留整数精度。 [依据](https://docs.cloud.google.com/blockchain-analytics/docs/example-ethereum) |
| from_address | — | 0 | 6 | STRING | NULLABLE | Address of the sender. | 发送方地址 <br>DOCUMENTED · Ethereum Analytics 把地址按小写索引。地址的发送方、接收方或合约角色须按表与原始说明读取。 [依据](https://docs.cloud.google.com/blockchain-analytics/docs/schema) |
| gas_used | — | 0 | 10 | INTEGER | NULLABLE | Gas used by this transaction alone. | 已消耗的 Gas <br>DOCUMENTED · Google 的 EIP-1559 示例以 gas_used 表示 Gas 消耗量，以 effective_gas_price 表示有效 Gas 单价。两者计算总费用时须保留整数精度。 [依据](https://docs.cloud.google.com/blockchain-analytics/docs/example-ethereum) |
| logs_bloom | — | 0 | 12 | STRING | NULLABLE | Bloom filter of the logs from this transaction. | 日志 · 布隆过滤器 <br>PUBLISHER_METADATA |
| root | — | 0 | 13 | STRING | NULLABLE | Post-transaction state root. | 根 <br>PUBLISHER_METADATA |
| status | — | 0 | 14 | INTEGER | NULLABLE | Either 1 (success) or 0 (failure). | 状态码 <br>PUBLISHER_METADATA |
| to_address | — | 0 | 7 | STRING | NULLABLE | Address of the receiver. | 接收方地址 <br>DOCUMENTED · Ethereum Analytics 把地址按小写索引。地址的发送方、接收方或合约角色须按表与原始说明读取。 [依据](https://docs.cloud.google.com/blockchain-analytics/docs/schema) |
| transaction_hash | — | 0 | 4 | STRING | NULLABLE | Hash of the transaction. | 交易哈希 <br>PUBLISHER_METADATA |
| transaction_index | — | 0 | 5 | INTEGER | NULLABLE | The transaction's index position in the block. | 交易在区块中的索引 <br>PUBLISHER_METADATA |

#### token_transfers

<!-- atlas-table "bigquery-public-data.goog_blockchain_ethereum_mainnet_us.token_transfers" -->

`VIEW` · 粒度 代币转账条目（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 8 | STRING | NULLABLE | Address from which this event originated. | 地址 <br>PUBLISHER_METADATA |
| batch_index | — | 0 | 7 | INTEGER | NULLABLE | The transfer's position in the batch transfer event. | 批次 · 索引 <br>PUBLISHER_METADATA |
| block_hash | — | 0 | 1 | STRING | NULLABLE | Hash of the block this event was emitted from. | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | Number of the block this event was emitted from. | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | Unix timestamp when the block was added to the blockchain. | 区块时间戳 <br>PUBLISHER_METADATA |
| event_hash | — | 0 | 10 | STRING | NULLABLE | Keccak hash of the event signature. | 事件 · 哈希值 <br>PUBLISHER_METADATA |
| event_index | — | 0 | 6 | INTEGER | NULLABLE | The event's index position in the block. | 事件 · 索引 <br>PUBLISHER_METADATA |
| event_signature | — | 0 | 11 | STRING | NULLABLE | Function signature of the event. | 事件 · 签名 <br>PUBLISHER_METADATA |
| event_type | — | 0 | 9 | STRING | NULLABLE | Token standard that matches the event. | 事件 · 类型 <br>PUBLISHER_METADATA |
| from_address | — | 0 | 13 | STRING | NULLABLE | Address of the previous owner of the token(s). | 发送方地址 <br>PUBLISHER_METADATA |
| operator_address | — | 0 | 12 | STRING | NULLABLE | Address of the transfer operator. | 运营者 · 地址 <br>PUBLISHER_METADATA |
| quantity | — | 0 | 16 | STRING | NULLABLE | Quantity of tokens being transferred. | `quantity` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| removed | — | 0 | 17 | BOOLEAN | NULLABLE | Whether or not the event was orphaned off the main chain. | 已移除 <br>PUBLISHER_METADATA |
| to_address | — | 0 | 14 | STRING | NULLABLE | Address of the new owner of the token(s). | 接收方地址 <br>PUBLISHER_METADATA |
| token_id | — | 0 | 15 | STRING | NULLABLE | Identifier of the token(s) being transferred. | 代币标识 <br>PUBLISHER_METADATA |
| transaction_hash | — | 0 | 4 | STRING | NULLABLE | Hash of the transaction this event was emitted from. | 交易哈希 <br>PUBLISHER_METADATA |
| transaction_index | — | 0 | 5 | INTEGER | NULLABLE | The transaction's index position in the block. | 交易在区块中的索引 <br>PUBLISHER_METADATA |

#### traces

<!-- atlas-table "bigquery-public-data.goog_blockchain_ethereum_mainnet_us.traces" -->

`VIEW` · 粒度 执行轨迹条目（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| action | — | 0 | 9 | RECORD | NULLABLE | Action being carried out by this trace. | 动作 <br>PUBLISHER_METADATA |
| action.author | action | 1 | 9 | STRING | NULLABLE | Recipient of the block or uncle reward. Available only for "reward" traces. | `author` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA · 区块或叔块奖励领受方，仅用于 reward 轨迹。 [依据](https://bigquery.googleapis.com/bigquery/v2/projects/bigquery-public-data/datasets/goog_blockchain_ethereum_mainnet_us/tables/traces) |
| action.call_type | action | 1 | 3 | STRING | NULLABLE | Trace call type. One of "call", "callcode", "staticcall" or "delegatecall". Available only for "call" traces. | 调用 · 类型 <br>PUBLISHER_METADATA |
| action.from_address | action | 1 | 1 | STRING | NULLABLE | Address of the sender. Null for "suicide" and "reward" traces. | 发送方地址 <br>PUBLISHER_METADATA |
| action.gas | action | 1 | 4 | INTEGER | NULLABLE | Amount of gas provided by the sender. | Gas <br>PUBLISHER_METADATA |
| action.init | action | 1 | 8 | STRING | NULLABLE | Input sent along with the transaction that deploys the contract. Available only for "create" traces. | `init` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA · 合约部署交易附带的初始化输入，仅出现于 create 轨迹。 [依据](https://bigquery.googleapis.com/bigquery/v2/projects/bigquery-public-data/datasets/goog_blockchain_ethereum_mainnet_us/tables/traces) |
| action.input | action | 1 | 5 | STRING | NULLABLE | Input sent along with the transaction. Available only for "call" traces. | 输入 <br>PUBLISHER_METADATA |
| action.refund_address | action | 1 | 11 | STRING | NULLABLE | Address to which the remaining balance of a suicided contract was transferred. Value is set only for "suicide" traces. | refund · 地址（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA · 接收自毁合约剩余余额的地址，仅用于对应轨迹。 [依据](https://bigquery.googleapis.com/bigquery/v2/projects/bigquery-public-data/datasets/goog_blockchain_ethereum_mainnet_us/tables/traces) |
| action.refund_balance | action | 1 | 12 | BIGNUMERIC | NULLABLE | Refund balance in Wei for a suicided contract. A decimal number represented as a BIGNUMERIC to preserve up to 128-bit numeric precision. Available only for "suicide" traces. | refund · 余额（BIGNUMERIC）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA · 自毁合约退回余额，单位 Wei，使用 BIGNUMERIC。 [依据](https://bigquery.googleapis.com/bigquery/v2/projects/bigquery-public-data/datasets/goog_blockchain_ethereum_mainnet_us/tables/traces) |
| action.refund_balance_lossless | action | 1 | 13 | STRING | NULLABLE | Refund balance in Wei for a suicided contract. A decimal number represented in STRING format to preserve full 256-bit numeric precision. Available only for "suicide" traces. | refund · 余额 · 无损表示（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA · 自毁合约退回余额，单位 Wei。该列采用无损十进制文本。 [依据](https://bigquery.googleapis.com/bigquery/v2/projects/bigquery-public-data/datasets/goog_blockchain_ethereum_mainnet_us/tables/traces) |
| action.reward_type | action | 1 | 10 | STRING | NULLABLE | Reward type. One of "block" or "uncle". Available only for "reward" traces. | 奖励 · 类型 <br>PUBLISHER_METADATA |
| action.self_destructed_address | action | 1 | 14 | STRING | NULLABLE | Address of the contract being self-destructed. Available only for "suicide" traces. | self · destructed · 地址（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA · 自毁合约自身的地址。 [依据](https://bigquery.googleapis.com/bigquery/v2/projects/bigquery-public-data/datasets/goog_blockchain_ethereum_mainnet_us/tables/traces) |
| action.to_address | action | 1 | 2 | STRING | NULLABLE | Address of the receiver. Null for "suicide" and "reward" traces. | 接收方地址 <br>PUBLISHER_METADATA |
| action.value | action | 1 | 6 | BIGNUMERIC | NULLABLE | Value transferred by this trace in Wei. A decimal number represented as a BIGNUMERIC to preserve up to 128-bit numeric precision. Available only for "call" traces. | 值 <br>PUBLISHER_METADATA |
| action.value_lossless | action | 1 | 7 | STRING | NULLABLE | Value transferred by this trace in Wei. A decimal number represented in STRING format to preserve full 256-bit numeric precision. Available only for "call" traces. | 用于保留精度的值 <br>PUBLISHER_METADATA |
| block_hash | — | 0 | 1 | STRING | NULLABLE | Hash of the block this trace was created from. | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | Number of the block this trace was created from. | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | Unix timestamp when the block was added to the blockchain. | 区块时间戳 <br>DOCUMENTED · 区块时间戳。API TIMESTAMP 是绝对时间点，Google 以该字段描述月粒度时间分区。 [依据](https://docs.cloud.google.com/blockchain-analytics/docs/schema) |
| error | — | 0 | 11 | STRING | NULLABLE | Error message of this trace, if any. | 错误 <br>PUBLISHER_METADATA |
| result | — | 0 | 10 | RECORD | NULLABLE | Result of this trace. | 结果 <br>PUBLISHER_METADATA |
| result.address | result | 1 | 3 | STRING | NULLABLE | Address of the deployed smart contract. Available only for "create" traces. | 地址 <br>PUBLISHER_METADATA |
| result.code | result | 1 | 4 | STRING | NULLABLE | Code of the deployed smart contract. Available only for "create" traces. | 代码 <br>PUBLISHER_METADATA |
| result.gas_used | result | 1 | 1 | INTEGER | NULLABLE | Gas used by this trace alone. | 已消耗的 Gas <br>PUBLISHER_METADATA |
| result.output | result | 1 | 2 | STRING | NULLABLE | Value returned by the contract call. Empty if the RETURN method was not executed. | 输出 <br>PUBLISHER_METADATA |
| subtrace_count | — | 0 | 8 | INTEGER | NULLABLE | Number of subtraces of this trace. | subtrace · 数量（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA · 本条轨迹的子轨迹数量。 [依据](https://bigquery.googleapis.com/bigquery/v2/projects/bigquery-public-data/datasets/goog_blockchain_ethereum_mainnet_us/tables/traces) |
| trace_address | — | 0 | 7 | INTEGER | REPEATED | A sequence of indices that uniquely identifies this trace within the call tree. Available only for transaction-scoped traces. | 执行轨迹 · 地址 <br>PUBLISHER_METADATA |
| trace_type | — | 0 | 6 | STRING | NULLABLE | Trace type. One of "create", "suicide", "call" or "reward". | 执行轨迹 · 类型 <br>PUBLISHER_METADATA |
| transaction_hash | — | 0 | 4 | STRING | NULLABLE | Hash of the transaction. | 交易哈希 <br>PUBLISHER_METADATA |
| transaction_index | — | 0 | 5 | INTEGER | NULLABLE | The transaction's index position in the block. | 交易在区块中的索引 <br>PUBLISHER_METADATA |

#### transactions

<!-- atlas-table "bigquery-public-data.goog_blockchain_ethereum_mainnet_us.transactions" -->

`VIEW` · 粒度 交易（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| access_list | — | 0 | 18 | RECORD | REPEATED | List of addresses and storage keys that the transaction plans to access and has pre-paid gas for. | 交易预声明访问的地址与存储键列表 <br>PUBLISHER_METADATA |
| access_list.address | access_list | 1 | 1 | STRING | NULLABLE | Smart contract or wallet address. | 地址 <br>PUBLISHER_METADATA |
| access_list.storage_keys | access_list | 1 | 2 | STRING | REPEATED | Storage keys for accessing the Merkle tree state. | 存储 · 键 <br>PUBLISHER_METADATA |
| block_hash | — | 0 | 1 | STRING | NULLABLE | Hash of the block in which this transaction was located. | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | Number of the block in which this transaction was located. | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | Unix timestamp when the block was added to the blockchain. | 区块时间戳 <br>DOCUMENTED · 区块时间戳。API TIMESTAMP 是绝对时间点，Google 以该字段描述月粒度时间分区。 [依据](https://docs.cloud.google.com/blockchain-analytics/docs/schema) |
| chain_id | — | 0 | 17 | INTEGER | NULLABLE | Chain ID used in transaction signing. | 链 · 标识 <br>PUBLISHER_METADATA |
| from_address | — | 0 | 7 | STRING | NULLABLE | Address of the sender. | 发送方地址 <br>DOCUMENTED · Ethereum Analytics 把地址按小写索引。地址的发送方、接收方或合约角色须按表与原始说明读取。 [依据](https://docs.cloud.google.com/blockchain-analytics/docs/schema) |
| gas | — | 0 | 11 | INTEGER | NULLABLE | Quantity of gas units provided by the sender. | Gas <br>PUBLISHER_METADATA |
| gas_price | — | 0 | 12 | INTEGER | NULLABLE | Price per gas unit provided by the sender in Wei. | Gas 单价 <br>PUBLISHER_METADATA |
| input | — | 0 | 13 | STRING | NULLABLE | Data sent along with the transaction, with a maximum size of 32 bytes. | 输入 <br>PUBLISHER_METADATA |
| max_fee_per_gas | — | 0 | 14 | INTEGER | NULLABLE | Maximum fee per unit of gas for this transaction. | 每单位 Gas 的费用上限 <br>PUBLISHER_METADATA |
| max_priority_fee_per_gas | — | 0 | 15 | INTEGER | NULLABLE | Maximum priority fee per unit of gas for this transaction. | 每单位 Gas 的优先费用上限 <br>PUBLISHER_METADATA |
| nonce | — | 0 | 6 | INTEGER | NULLABLE | Number of transactions made by the sender prior to this one. | 随机数或序号 <br>PUBLISHER_METADATA |
| r | — | 0 | 19 | STRING | NULLABLE | ECDSA signature r. | 签名的 r 分量或协议专用字段，见原文 <br>PUBLISHER_METADATA |
| s | — | 0 | 20 | STRING | NULLABLE | ECDSA signature s. | 签名的 s 分量或协议专用字段，见原文 <br>PUBLISHER_METADATA |
| to_address | — | 0 | 8 | STRING | NULLABLE | Address of the receiver. | 接收方地址 <br>DOCUMENTED · Ethereum Analytics 把地址按小写索引。地址的发送方、接收方或合约角色须按表与原始说明读取。 [依据](https://docs.cloud.google.com/blockchain-analytics/docs/schema) |
| transaction_hash | — | 0 | 4 | STRING | NULLABLE | Hash of the transaction. | 交易哈希 <br>PUBLISHER_METADATA |
| transaction_index | — | 0 | 5 | INTEGER | NULLABLE | The transaction's index position in the block. | 交易在区块中的索引 <br>PUBLISHER_METADATA |
| transaction_type | — | 0 | 16 | INTEGER | NULLABLE | Type of the transaction. | 交易 · 类型 <br>PUBLISHER_METADATA |
| v | — | 0 | 21 | STRING | NULLABLE | ECDSA signature v. | 签名恢复相关分量或协议专用字段，见原文 <br>PUBLISHER_METADATA |
| value | — | 0 | 9 | BIGNUMERIC | NULLABLE | Value transferred in Wei. A decimal number represented as a BIGNUMERIC to preserve up to 128-bit numeric precision. | 值 <br>PUBLISHER_METADATA |
| value_lossless | — | 0 | 10 | STRING | NULLABLE | Value transferred in Wei. A decimal number represented in STRING format to preserve full 256-bit numeric precision. | 用于保留精度的值 <br>DOCUMENTED · 对应数值的无损十进制文本。按原字段的资产单位解读，避免先转浮点再比较。 [依据](https://docs.cloud.google.com/blockchain-analytics/docs/dataset-ethereum) |
| y_parity | — | 0 | 22 | STRING | NULLABLE | ECDSA signature y_parity. | `y_parity` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |

#### transactions_by_from_address

<!-- atlas-table "bigquery-public-data.goog_blockchain_ethereum_mainnet_us.transactions_by_from_address" -->

`VIEW` · 粒度 交易（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| access_list | — | 0 | 18 | RECORD | REPEATED | List of addresses and storage keys that the transaction plans to access and has pre-paid gas for. | 交易预声明访问的地址与存储键列表 <br>PUBLISHER_METADATA |
| access_list.address | access_list | 1 | 1 | STRING | NULLABLE | Smart contract or wallet address. | 地址 <br>PUBLISHER_METADATA |
| access_list.storage_keys | access_list | 1 | 2 | STRING | REPEATED | Storage keys for accessing the Merkle tree state. | 存储 · 键 <br>PUBLISHER_METADATA |
| block_hash | — | 0 | 1 | STRING | NULLABLE | Hash of the block in which this transaction was located. | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | Number of the block in which this transaction was located. | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | Unix timestamp when the block was added to the blockchain. | 区块时间戳 <br>PUBLISHER_METADATA |
| chain_id | — | 0 | 17 | INTEGER | NULLABLE | Chain ID used in transaction signing. | 链 · 标识 <br>PUBLISHER_METADATA |
| from_address | — | 0 | 7 | STRING | NULLABLE | Address of the sender. | 发送方地址 <br>DOCUMENTED · Ethereum Analytics 把地址按小写索引。地址的发送方、接收方或合约角色须按表与原始说明读取。 [依据](https://docs.cloud.google.com/blockchain-analytics/docs/schema) |
| gas | — | 0 | 11 | INTEGER | NULLABLE | Quantity of gas units provided by the sender. | Gas <br>PUBLISHER_METADATA |
| gas_price | — | 0 | 12 | INTEGER | NULLABLE | Price per gas unit provided by the sender in Wei. | Gas 单价 <br>PUBLISHER_METADATA |
| input | — | 0 | 13 | STRING | NULLABLE | Data sent along with the transaction, with a maximum size of 32 bytes. | 输入 <br>PUBLISHER_METADATA |
| max_fee_per_gas | — | 0 | 14 | INTEGER | NULLABLE | Maximum fee per unit of gas for this transaction. | 每单位 Gas 的费用上限 <br>PUBLISHER_METADATA |
| max_priority_fee_per_gas | — | 0 | 15 | INTEGER | NULLABLE | Maximum priority fee per unit of gas for this transaction. | 每单位 Gas 的优先费用上限 <br>PUBLISHER_METADATA |
| nonce | — | 0 | 6 | INTEGER | NULLABLE | Number of transactions made by the sender prior to this one. | 随机数或序号 <br>PUBLISHER_METADATA |
| r | — | 0 | 19 | STRING | NULLABLE | ECDSA signature r. | 签名的 r 分量或协议专用字段，见原文 <br>PUBLISHER_METADATA |
| s | — | 0 | 20 | STRING | NULLABLE | ECDSA signature s. | 签名的 s 分量或协议专用字段，见原文 <br>PUBLISHER_METADATA |
| to_address | — | 0 | 8 | STRING | NULLABLE | Address of the receiver. | 接收方地址 <br>DOCUMENTED · Ethereum Analytics 把地址按小写索引。地址的发送方、接收方或合约角色须按表与原始说明读取。 [依据](https://docs.cloud.google.com/blockchain-analytics/docs/schema) |
| transaction_hash | — | 0 | 4 | STRING | NULLABLE | Hash of the transaction. | 交易哈希 <br>PUBLISHER_METADATA |
| transaction_index | — | 0 | 5 | INTEGER | NULLABLE | The transaction's index position in the block. | 交易在区块中的索引 <br>PUBLISHER_METADATA |
| transaction_type | — | 0 | 16 | INTEGER | NULLABLE | Type of the transaction. | 交易 · 类型 <br>PUBLISHER_METADATA |
| v | — | 0 | 21 | STRING | NULLABLE | ECDSA signature v. | 签名恢复相关分量或协议专用字段，见原文 <br>PUBLISHER_METADATA |
| value | — | 0 | 9 | BIGNUMERIC | NULLABLE | Value transferred in Wei. A decimal number represented as a BIGNUMERIC to preserve up to 128-bit numeric precision. | 值 <br>PUBLISHER_METADATA |
| value_lossless | — | 0 | 10 | STRING | NULLABLE | Value transferred in Wei. A decimal number represented in STRING format to preserve full 256-bit numeric precision. | 用于保留精度的值 <br>DOCUMENTED · 对应数值的无损十进制文本。按原字段的资产单位解读，避免先转浮点再比较。 [依据](https://docs.cloud.google.com/blockchain-analytics/docs/dataset-ethereum) |
| y_parity | — | 0 | 22 | STRING | NULLABLE | ECDSA signature y_parity. | `y_parity` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |

#### transactions_by_to_address

<!-- atlas-table "bigquery-public-data.goog_blockchain_ethereum_mainnet_us.transactions_by_to_address" -->

`VIEW` · 粒度 交易（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| access_list | — | 0 | 18 | RECORD | REPEATED | List of addresses and storage keys that the transaction plans to access and has pre-paid gas for. | 交易预声明访问的地址与存储键列表 <br>PUBLISHER_METADATA |
| access_list.address | access_list | 1 | 1 | STRING | NULLABLE | Smart contract or wallet address. | 地址 <br>PUBLISHER_METADATA |
| access_list.storage_keys | access_list | 1 | 2 | STRING | REPEATED | Storage keys for accessing the Merkle tree state. | 存储 · 键 <br>PUBLISHER_METADATA |
| block_hash | — | 0 | 1 | STRING | NULLABLE | Hash of the block in which this transaction was located. | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | Number of the block in which this transaction was located. | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | Unix timestamp when the block was added to the blockchain. | 区块时间戳 <br>PUBLISHER_METADATA |
| chain_id | — | 0 | 17 | INTEGER | NULLABLE | Chain ID used in transaction signing. | 链 · 标识 <br>PUBLISHER_METADATA |
| from_address | — | 0 | 7 | STRING | NULLABLE | Address of the sender. | 发送方地址 <br>DOCUMENTED · Ethereum Analytics 把地址按小写索引。地址的发送方、接收方或合约角色须按表与原始说明读取。 [依据](https://docs.cloud.google.com/blockchain-analytics/docs/schema) |
| gas | — | 0 | 11 | INTEGER | NULLABLE | Quantity of gas units provided by the sender. | Gas <br>PUBLISHER_METADATA |
| gas_price | — | 0 | 12 | INTEGER | NULLABLE | Price per gas unit provided by the sender in Wei. | Gas 单价 <br>PUBLISHER_METADATA |
| input | — | 0 | 13 | STRING | NULLABLE | Data sent along with the transaction, with a maximum size of 32 bytes. | 输入 <br>PUBLISHER_METADATA |
| max_fee_per_gas | — | 0 | 14 | INTEGER | NULLABLE | Maximum fee per unit of gas for this transaction. | 每单位 Gas 的费用上限 <br>PUBLISHER_METADATA |
| max_priority_fee_per_gas | — | 0 | 15 | INTEGER | NULLABLE | Maximum priority fee per unit of gas for this transaction. | 每单位 Gas 的优先费用上限 <br>PUBLISHER_METADATA |
| nonce | — | 0 | 6 | INTEGER | NULLABLE | Number of transactions made by the sender prior to this one. | 随机数或序号 <br>PUBLISHER_METADATA |
| r | — | 0 | 19 | STRING | NULLABLE | ECDSA signature r. | 签名的 r 分量或协议专用字段，见原文 <br>PUBLISHER_METADATA |
| s | — | 0 | 20 | STRING | NULLABLE | ECDSA signature s. | 签名的 s 分量或协议专用字段，见原文 <br>PUBLISHER_METADATA |
| to_address | — | 0 | 8 | STRING | NULLABLE | Address of the receiver. | 接收方地址 <br>DOCUMENTED · Ethereum Analytics 把地址按小写索引。地址的发送方、接收方或合约角色须按表与原始说明读取。 [依据](https://docs.cloud.google.com/blockchain-analytics/docs/schema) |
| transaction_hash | — | 0 | 4 | STRING | NULLABLE | Hash of the transaction. | 交易哈希 <br>PUBLISHER_METADATA |
| transaction_index | — | 0 | 5 | INTEGER | NULLABLE | The transaction's index position in the block. | 交易在区块中的索引 <br>PUBLISHER_METADATA |
| transaction_type | — | 0 | 16 | INTEGER | NULLABLE | Type of the transaction. | 交易 · 类型 <br>PUBLISHER_METADATA |
| v | — | 0 | 21 | STRING | NULLABLE | ECDSA signature v. | 签名恢复相关分量或协议专用字段，见原文 <br>PUBLISHER_METADATA |
| value | — | 0 | 9 | BIGNUMERIC | NULLABLE | Value transferred in Wei. A decimal number represented as a BIGNUMERIC to preserve up to 128-bit numeric precision. | 值 <br>PUBLISHER_METADATA |
| value_lossless | — | 0 | 10 | STRING | NULLABLE | Value transferred in Wei. A decimal number represented in STRING format to preserve full 256-bit numeric precision. | 用于保留精度的值 <br>DOCUMENTED · 对应数值的无损十进制文本。按原字段的资产单位解读，避免先转浮点再比较。 [依据](https://docs.cloud.google.com/blockchain-analytics/docs/dataset-ethereum) |
| y_parity | — | 0 | 22 | STRING | NULLABLE | ECDSA signature y_parity. | `y_parity` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |

### goog-blockchain.ethereum_goerli_eu

<!-- atlas-dataset goog-blockchain.ethereum_goerli_eu 0 0 0 -->

**Testnet / goerli** · GOOGLE_MANAGED · DEPRECATED_STOPPED · UNAVAILABLE

采集于 2026-11-26T11:46:56+00:00。位置 —。覆盖范围 —。

用途与来源说明 —。 [发现来源](https://docs.cloud.google.com/blockchain-analytics/docs/locations)

分类依据 数据集标识与链名称映射；Atlas 架构分类；侧链或执行子网按已采集范围标注；Google locations 公告；区域 ID 候选仍以探测验证状态为准；数据集网络后缀；Google Blockchain Analytics 官方文档及命名。

[逻辑 ER 图源](../../diagrams/er/goog-blockchain.ethereum_goerli_eu.mmd) · 已采集 0 表、0 字段路径。

采集反馈 get_dataset: accessDenied (HTTP 403)；list_tables: accessDenied (HTTP 403)。

### goog-blockchain.ethereum_goerli_us

<!-- atlas-dataset goog-blockchain.ethereum_goerli_us 0 0 0 -->

**Testnet / goerli** · GOOGLE_MANAGED · DEPRECATED_STOPPED · UNAVAILABLE

采集于 2026-11-26T11:46:56+00:00。位置 —。覆盖范围 —。

用途与来源说明 —。 [发现来源](https://docs.cloud.google.com/blockchain-analytics/docs/locations)

分类依据 数据集标识与链名称映射；Atlas 架构分类；侧链或执行子网按已采集范围标注；Google locations 公告；区域 ID 候选仍以探测验证状态为准；数据集网络后缀；Google Blockchain Analytics 官方文档及命名。

[逻辑 ER 图源](../../diagrams/er/goog-blockchain.ethereum_goerli_us.mmd) · 已采集 0 表、0 字段路径。

采集反馈 get_dataset: accessDenied (HTTP 403)；list_tables: accessDenied (HTTP 403)。

### goog-blockchain.ethereum_mainnet_eu

<!-- atlas-dataset goog-blockchain.ethereum_mainnet_eu 0 0 0 -->

**Mainnet / mainnet** · GOOGLE_MANAGED · DEPRECATED_STOPPED · UNAVAILABLE

采集于 2026-11-26T11:46:56+00:00。位置 —。覆盖范围 —。

用途与来源说明 —。 [发现来源](https://docs.cloud.google.com/blockchain-analytics/docs/locations)

分类依据 数据集标识与链名称映射；Atlas 架构分类；侧链或执行子网按已采集范围标注；Google locations 公告；区域 ID 候选仍以探测验证状态为准；公开目录上下文与数据集命名；未单列网络的链历史数据默认主网；Google Blockchain Analytics 官方文档及命名。

[逻辑 ER 图源](../../diagrams/er/goog-blockchain.ethereum_mainnet_eu.mmd) · 已采集 0 表、0 字段路径。

采集反馈 get_dataset: accessDenied (HTTP 403)；list_tables: accessDenied (HTTP 403)。

### goog-blockchain.ethereum_mainnet_us

<!-- atlas-dataset goog-blockchain.ethereum_mainnet_us 0 0 0 -->

**Mainnet / mainnet** · GOOGLE_MANAGED · DEPRECATED_STOPPED · UNAVAILABLE

采集于 2026-11-26T11:46:56+00:00。位置 —。覆盖范围 —。

用途与来源说明 —。 [发现来源](https://docs.cloud.google.com/blockchain-analytics/docs/locations)

分类依据 数据集标识与链名称映射；Atlas 架构分类；侧链或执行子网按已采集范围标注；Google locations 公告；区域 ID 候选仍以探测验证状态为准；公开目录上下文与数据集命名；未单列网络的链历史数据默认主网；Google Blockchain Analytics 官方文档及命名。

[逻辑 ER 图源](../../diagrams/er/goog-blockchain.ethereum_mainnet_us.mmd) · 已采集 0 表、0 字段路径。

采集反馈 get_dataset: accessDenied (HTTP 403)；list_tables: accessDenied (HTTP 403)。

### lakehouse-public-data.crypto_ethereum

<!-- atlas-dataset lakehouse-public-data.crypto_ethereum 0 0 0 -->

**Mainnet / mainnet** · GOOGLE_CATALOG · UNKNOWN · UNAVAILABLE

采集于 2026-11-26T11:46:57+00:00。位置 —。覆盖范围 —。

用途与来源说明 —。 [发现来源](https://docs.cloud.google.com/lakehouse/docs/public-datasets)

分类依据 发现来源中的链名称与数据集标识对照；Atlas 架构分类；侧链或执行子网按已采集范围标注；仅据 API 可访问性、结构与修订时间，生命周期待确认；公开目录上下文与数据集命名；未单列网络的链历史数据默认主网；Borderless Lakehouse 公共目录。

[逻辑 ER 图源](../../diagrams/er/lakehouse-public-data.crypto_ethereum.mmd) · 已采集 0 表、0 字段路径。

采集反馈 get_dataset: notFound (HTTP 404)；list_tables: notFound (HTTP 404)。

### public-data-finance.crypto_ethereum2

<!-- atlas-dataset public-data-finance.crypto_ethereum2 5 61 107 -->

**Mainnet / mainnet** · THIRD_PARTY · UNKNOWN · ACCESSIBLE

采集于 2026-11-26T11:46:58+00:00。位置 US。覆盖范围 Beacon chain (consensus)。

用途与来源说明 —。 [发现来源](https://raw.githubusercontent.com/blockchain-etl/public-datasets/master/README.md)

分类依据 数据集标识与链名称映射；Atlas 架构分类；侧链或执行子网按已采集范围标注；仅据 API 可访问性、结构与修订时间，生命周期待确认；公开目录上下文与数据集命名；未单列网络的链历史数据默认主网；项目所有者与发现来源。

[逻辑 ER 图源](../../diagrams/er/public-data-finance.crypto_ethereum2.mmd) · 已采集 5 表、107 字段路径。

#### beacon_blocks

<!-- atlas-table "public-data-finance.crypto_ethereum2.beacon_blocks" -->

`TABLE` · 粒度 信标链区块（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / block_timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| attestations | — | 0 | 15 | RECORD | REPEATED | 未提供 | `attestations` 字段（RECORD，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| attestations.aggregation_bits | attestations | 1 | 1 | STRING | NULLABLE | 未提供 | aggregation · 比特或难度压缩编码（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| attestations.beacon_block_root | attestations | 1 | 4 | STRING | NULLABLE | 未提供 | beacon · 区块 · 根（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| attestations.index | attestations | 1 | 3 | INTEGER | NULLABLE | 未提供 | 索引 <br>INFERRED |
| attestations.signature | attestations | 1 | 9 | STRING | NULLABLE | 未提供 | 签名 <br>INFERRED |
| attestations.slot | attestations | 1 | 2 | INTEGER | NULLABLE | 未提供 | 槽位 <br>INFERRED |
| attestations.source_epoch | attestations | 1 | 5 | INTEGER | NULLABLE | 未提供 | 来源 · 纪元 <br>INFERRED |
| attestations.source_root | attestations | 1 | 6 | STRING | NULLABLE | 未提供 | 来源 · 根 <br>INFERRED |
| attestations.target_epoch | attestations | 1 | 7 | INTEGER | NULLABLE | 未提供 | 目标 · 纪元 <br>INFERRED |
| attestations.target_root | attestations | 1 | 8 | STRING | NULLABLE | 未提供 | 目标 · 根 <br>INFERRED |
| attester_slashings | — | 0 | 18 | RECORD | REPEATED | 未提供 | `attester_slashings` 字段（RECORD，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| attester_slashings.attestation_1_attesting_indices | attester_slashings | 1 | 1 | INTEGER | REPEATED | 未提供 | 证明消息 · 1 · attesting · indices（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| attester_slashings.attestation_1_beacon_block_root | attester_slashings | 1 | 4 | STRING | NULLABLE | 未提供 | 证明消息 · 1 · beacon · 区块 · 根（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| attester_slashings.attestation_1_index | attester_slashings | 1 | 3 | INTEGER | NULLABLE | 未提供 | 证明消息 · 1 · 索引 <br>INFERRED |
| attester_slashings.attestation_1_signature | attester_slashings | 1 | 9 | STRING | NULLABLE | 未提供 | 证明消息 · 1 · 签名 <br>INFERRED |
| attester_slashings.attestation_1_slot | attester_slashings | 1 | 2 | INTEGER | NULLABLE | 未提供 | 证明消息 · 1 · 槽位 <br>INFERRED |
| attester_slashings.attestation_1_source_epoch | attester_slashings | 1 | 5 | INTEGER | NULLABLE | 未提供 | 证明消息 · 1 · 来源 · 纪元 <br>INFERRED |
| attester_slashings.attestation_1_source_root | attester_slashings | 1 | 6 | STRING | NULLABLE | 未提供 | 证明消息 · 1 · 来源 · 根 <br>INFERRED |
| attester_slashings.attestation_1_target_epoch | attester_slashings | 1 | 7 | INTEGER | NULLABLE | 未提供 | 证明消息 · 1 · 目标 · 纪元 <br>INFERRED |
| attester_slashings.attestation_1_target_root | attester_slashings | 1 | 8 | STRING | NULLABLE | 未提供 | 证明消息 · 1 · 目标 · 根 <br>INFERRED |
| attester_slashings.attestation_2_attesting_indices | attester_slashings | 1 | 10 | INTEGER | REPEATED | 未提供 | 证明消息 · 2 · attesting · indices（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| attester_slashings.attestation_2_beacon_block_root | attester_slashings | 1 | 13 | STRING | NULLABLE | 未提供 | 证明消息 · 2 · beacon · 区块 · 根（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| attester_slashings.attestation_2_index | attester_slashings | 1 | 12 | INTEGER | NULLABLE | 未提供 | 证明消息 · 2 · 索引 <br>INFERRED |
| attester_slashings.attestation_2_signature | attester_slashings | 1 | 18 | STRING | NULLABLE | 未提供 | 证明消息 · 2 · 签名 <br>INFERRED |
| attester_slashings.attestation_2_slot | attester_slashings | 1 | 11 | INTEGER | NULLABLE | 未提供 | 证明消息 · 2 · 槽位 <br>INFERRED |
| attester_slashings.attestation_2_source_epoch | attester_slashings | 1 | 14 | INTEGER | NULLABLE | 未提供 | 证明消息 · 2 · 来源 · 纪元 <br>INFERRED |
| attester_slashings.attestation_2_source_root | attester_slashings | 1 | 15 | STRING | NULLABLE | 未提供 | 证明消息 · 2 · 来源 · 根 <br>INFERRED |
| attester_slashings.attestation_2_target_epoch | attester_slashings | 1 | 16 | INTEGER | NULLABLE | 未提供 | 证明消息 · 2 · 目标 · 纪元 <br>INFERRED |
| attester_slashings.attestation_2_target_root | attester_slashings | 1 | 17 | STRING | NULLABLE | 未提供 | 证明消息 · 2 · 目标 · 根 <br>INFERRED |
| block_epoch | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 区块 · 纪元 <br>INFERRED |
| block_root | — | 0 | 6 | STRING | NULLABLE | 未提供 | 区块 · 根 <br>INFERRED |
| block_slot | — | 0 | 1 | INTEGER | NULLABLE | 未提供 | 区块 · 槽位 <br>INFERRED |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| deposits | — | 0 | 16 | RECORD | REPEATED | 未提供 | `deposits` 字段（RECORD，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| deposits.amount | deposits | 1 | 3 | INTEGER | NULLABLE | 未提供 | 金额 <br>INFERRED |
| deposits.pubkey | deposits | 1 | 1 | STRING | NULLABLE | 未提供 | 公钥 <br>INFERRED |
| deposits.signature | deposits | 1 | 4 | STRING | NULLABLE | 未提供 | 签名 <br>INFERRED |
| deposits.withdrawal_credentials | deposits | 1 | 2 | STRING | NULLABLE | 未提供 | 提款 · credentials（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| eth1_block_hash | — | 0 | 11 | STRING | NULLABLE | 未提供 | eth1 · 区块 · 哈希值（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| eth1_deposit_count | — | 0 | 13 | INTEGER | NULLABLE | 未提供 | eth1 · 存入 · 数量（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| eth1_deposit_root | — | 0 | 12 | STRING | NULLABLE | 未提供 | eth1 · 存入 · 根（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| execution_payload_block_hash | — | 0 | 23 | STRING | NULLABLE | 未提供 | 执行 · 载荷 · 区块 · 哈希值 <br>INFERRED |
| execution_payload_block_number | — | 0 | 22 | INTEGER | NULLABLE | 未提供 | 执行 · 载荷 · 区块 · 编号 <br>INFERRED |
| graffiti | — | 0 | 10 | STRING | NULLABLE | 未提供 | `graffiti` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| parent_root | — | 0 | 7 | STRING | NULLABLE | 未提供 | 父级 · 根 <br>INFERRED |
| proposer_index | — | 0 | 4 | INTEGER | NULLABLE | 未提供 | 提议者 · 索引 <br>INFERRED |
| proposer_slashings | — | 0 | 17 | RECORD | REPEATED | 未提供 | 提议者 · slashings（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| proposer_slashings.header_1_body_root | proposer_slashings | 1 | 5 | FLOAT | NULLABLE | 未提供 | header · 1 · 主体 · 根（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| proposer_slashings.header_1_parent_root | proposer_slashings | 1 | 3 | FLOAT | NULLABLE | 未提供 | header · 1 · 父级 · 根（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| proposer_slashings.header_1_proposer_index | proposer_slashings | 1 | 2 | INTEGER | NULLABLE | 未提供 | header · 1 · 提议者 · 索引（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| proposer_slashings.header_1_signature | proposer_slashings | 1 | 6 | FLOAT | NULLABLE | 未提供 | header · 1 · 签名（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| proposer_slashings.header_1_slot | proposer_slashings | 1 | 1 | INTEGER | NULLABLE | 未提供 | header · 1 · 槽位（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| proposer_slashings.header_1_state_root | proposer_slashings | 1 | 4 | FLOAT | NULLABLE | 未提供 | header · 1 · 状态 · 根（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| proposer_slashings.header_2_body_root | proposer_slashings | 1 | 11 | FLOAT | NULLABLE | 未提供 | header · 2 · 主体 · 根（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| proposer_slashings.header_2_parent_root | proposer_slashings | 1 | 9 | FLOAT | NULLABLE | 未提供 | header · 2 · 父级 · 根（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| proposer_slashings.header_2_proposer_index | proposer_slashings | 1 | 8 | INTEGER | NULLABLE | 未提供 | header · 2 · 提议者 · 索引（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| proposer_slashings.header_2_signature | proposer_slashings | 1 | 12 | FLOAT | NULLABLE | 未提供 | header · 2 · 签名（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| proposer_slashings.header_2_slot | proposer_slashings | 1 | 7 | INTEGER | NULLABLE | 未提供 | header · 2 · 槽位（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| proposer_slashings.header_2_state_root | proposer_slashings | 1 | 10 | FLOAT | NULLABLE | 未提供 | header · 2 · 状态 · 根（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| randao_reveal | — | 0 | 9 | STRING | NULLABLE | 未提供 | `randao_reveal` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| signature | — | 0 | 14 | STRING | NULLABLE | 未提供 | 签名 <br>INFERRED |
| skipped | — | 0 | 5 | BOOLEAN | NULLABLE | 未提供 | `skipped` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>UNKNOWN |
| state_root | — | 0 | 8 | STRING | NULLABLE | 未提供 | 状态 · 根 <br>INFERRED |
| sync_aggregate_sync_committee_bits | — | 0 | 20 | STRING | NULLABLE | 未提供 | sync · aggregate · sync · committee · 比特或难度压缩编码（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| sync_aggregate_sync_committee_signature | — | 0 | 21 | STRING | NULLABLE | 未提供 | sync · aggregate · sync · committee · 签名（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| voluntary_exits | — | 0 | 19 | RECORD | REPEATED | 未提供 | `voluntary_exits` 字段（RECORD，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| voluntary_exits.epoch | voluntary_exits | 1 | 1 | INTEGER | NULLABLE | 未提供 | 纪元 <br>INFERRED |
| voluntary_exits.signature | voluntary_exits | 1 | 3 | STRING | NULLABLE | 未提供 | 签名 <br>INFERRED |
| voluntary_exits.validator_index | voluntary_exits | 1 | 2 | INTEGER | NULLABLE | 未提供 | 验证者 · 索引 <br>INFERRED |

#### beacon_committees

<!-- atlas-table "public-data-finance.crypto_ethereum2.beacon_committees" -->

`TABLE` · 粒度 包含 epoch、slot 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / epoch_timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| committee | — | 0 | 5 | INTEGER | REPEATED | 未提供 | `committee` 字段（INTEGER，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| epoch | — | 0 | 1 | INTEGER | NULLABLE | 未提供 | 纪元 <br>INFERRED |
| epoch_timestamp | — | 0 | 2 | TIMESTAMP | NULLABLE | 未提供 | 纪元 · 时间戳 <br>INFERRED |
| index | — | 0 | 4 | INTEGER | NULLABLE | 未提供 | 索引 <br>INFERRED |
| slot | — | 0 | 3 | INTEGER | NULLABLE | 未提供 | 槽位 <br>INFERRED |

#### beacon_validators_hourly

<!-- atlas-table "public-data-finance.crypto_ethereum2.beacon_validators_hourly" -->

`TABLE` · 粒度 包含 epoch 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / load_timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| activation_eligibility_epoch | — | 0 | 9 | STRING | NULLABLE | 未提供 | activation · eligibility · 纪元（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| activation_epoch | — | 0 | 10 | STRING | NULLABLE | 未提供 | activation · 纪元（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| balance | — | 0 | 5 | NUMERIC | NULLABLE | 未提供 | 余额 <br>INFERRED |
| effective_balance | — | 0 | 7 | NUMERIC | NULLABLE | 未提供 | 实际生效 · 余额 <br>INFERRED |
| epoch | — | 0 | 1 | INTEGER | NULLABLE | 未提供 | 纪元 <br>INFERRED |
| epoch_timestamp | — | 0 | 2 | TIMESTAMP | NULLABLE | 未提供 | 纪元 · 时间戳 <br>INFERRED |
| exit_epoch | — | 0 | 11 | STRING | NULLABLE | 未提供 | 退出 · 纪元 <br>INFERRED |
| load_timestamp | — | 0 | 14 | TIMESTAMP | NULLABLE | 未提供 | load · 时间戳（TIMESTAMP）；部分术语和业务口径待核验。 <br>INFERRED |
| pubkey | — | 0 | 3 | STRING | NULLABLE | 未提供 | 公钥 <br>INFERRED |
| slashed | — | 0 | 8 | BOOLEAN | NULLABLE | 未提供 | `slashed` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>UNKNOWN |
| status | — | 0 | 13 | STRING | NULLABLE | 未提供 | 状态码 <br>INFERRED |
| validator_index | — | 0 | 4 | INTEGER | NULLABLE | 未提供 | 验证者 · 索引 <br>INFERRED |
| withdrawable_epoch | — | 0 | 12 | STRING | NULLABLE | 未提供 | withdrawable · 纪元（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| withdrawal_credentials | — | 0 | 6 | STRING | NULLABLE | 未提供 | 提款 · credentials（STRING）；部分术语和业务口径待核验。 <br>INFERRED |

#### beacon_validators_latest

<!-- atlas-table "public-data-finance.crypto_ethereum2.beacon_validators_latest" -->

`TABLE` · 粒度 包含 epoch 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| activation_eligibility_epoch | — | 0 | 9 | STRING | NULLABLE | 未提供 | activation · eligibility · 纪元（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| activation_epoch | — | 0 | 10 | STRING | NULLABLE | 未提供 | activation · 纪元（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| balance | — | 0 | 5 | NUMERIC | NULLABLE | 未提供 | 余额 <br>INFERRED |
| effective_balance | — | 0 | 7 | NUMERIC | NULLABLE | 未提供 | 实际生效 · 余额 <br>INFERRED |
| epoch | — | 0 | 1 | INTEGER | NULLABLE | 未提供 | 纪元 <br>INFERRED |
| epoch_timestamp | — | 0 | 2 | TIMESTAMP | NULLABLE | 未提供 | 纪元 · 时间戳 <br>INFERRED |
| exit_epoch | — | 0 | 11 | STRING | NULLABLE | 未提供 | 退出 · 纪元 <br>INFERRED |
| load_timestamp | — | 0 | 14 | TIMESTAMP | NULLABLE | 未提供 | load · 时间戳（TIMESTAMP）；部分术语和业务口径待核验。 <br>INFERRED |
| pubkey | — | 0 | 3 | STRING | NULLABLE | 未提供 | 公钥 <br>INFERRED |
| slashed | — | 0 | 8 | BOOLEAN | NULLABLE | 未提供 | `slashed` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>UNKNOWN |
| status | — | 0 | 13 | STRING | NULLABLE | 未提供 | 状态码 <br>INFERRED |
| validator_index | — | 0 | 4 | INTEGER | NULLABLE | 未提供 | 验证者 · 索引 <br>INFERRED |
| withdrawable_epoch | — | 0 | 12 | STRING | NULLABLE | 未提供 | withdrawable · 纪元（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| withdrawal_credentials | — | 0 | 6 | STRING | NULLABLE | 未提供 | 提款 · credentials（STRING）；部分术语和业务口径待核验。 <br>INFERRED |

#### load_metadata

<!-- atlas-table "public-data-finance.crypto_ethereum2.load_metadata" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| chain | — | 0 | 1 | STRING | NULLABLE | 未提供 | 链 <br>INFERRED |
| complete_at | — | 0 | 5 | TIMESTAMP | NULLABLE | 未提供 | complete · 发生时间（TIMESTAMP）；部分术语和业务口径待核验。 <br>INFERRED |
| ds | — | 0 | 3 | DATE | NULLABLE | 未提供 | `ds` 字段（DATE，单值）；中文业务含义待核验。 <br>UNKNOWN |
| load_all_partitions | — | 0 | 2 | BOOLEAN | NULLABLE | 未提供 | `load_all_partitions` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>UNKNOWN |
| run_id | — | 0 | 4 | STRING | NULLABLE | 未提供 | run · 标识（STRING）；部分术语和业务口径待核验。 <br>INFERRED |

### public-data-finance.crypto_ethereum2_medalla

<!-- atlas-dataset public-data-finance.crypto_ethereum2_medalla 3 35 81 -->

**Testnet / medalla** · THIRD_PARTY · STALE_METADATA_365D · ACCESSIBLE

采集于 2026-11-26T11:46:58+00:00。位置 US。覆盖范围 Beacon chain (consensus)。

用途与来源说明 —。 [发现来源](https://bigquery.googleapis.com/bigquery/v2/projects/public-data-finance/datasets/crypto_ethereum2_medalla)

分类依据 数据集标识与链名称映射；Atlas 架构分类；侧链或执行子网按已采集范围标注；最近一张表的 API 最后修改时间超过 365 天；仅为元数据静默信号；数据集网络后缀；项目所有者与发现来源。

[逻辑 ER 图源](../../diagrams/er/public-data-finance.crypto_ethereum2_medalla.mmd) · 已采集 3 表、81 字段路径。

#### beacon_blocks

<!-- atlas-table "public-data-finance.crypto_ethereum2_medalla.beacon_blocks" -->

`TABLE` · 粒度 信标链区块（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / block_timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| attestations | — | 0 | 15 | RECORD | REPEATED | 未提供 | `attestations` 字段（RECORD，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| attestations.aggregation_bits | attestations | 1 | 1 | STRING | NULLABLE | 未提供 | aggregation · 比特或难度压缩编码（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| attestations.beacon_block_root | attestations | 1 | 4 | STRING | NULLABLE | 未提供 | beacon · 区块 · 根（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| attestations.index | attestations | 1 | 3 | INTEGER | NULLABLE | 未提供 | 索引 <br>INFERRED |
| attestations.signature | attestations | 1 | 9 | STRING | NULLABLE | 未提供 | 签名 <br>INFERRED |
| attestations.slot | attestations | 1 | 2 | INTEGER | NULLABLE | 未提供 | 槽位 <br>INFERRED |
| attestations.source_epoch | attestations | 1 | 5 | INTEGER | NULLABLE | 未提供 | 来源 · 纪元 <br>INFERRED |
| attestations.source_root | attestations | 1 | 6 | STRING | NULLABLE | 未提供 | 来源 · 根 <br>INFERRED |
| attestations.target_epoch | attestations | 1 | 7 | INTEGER | NULLABLE | 未提供 | 目标 · 纪元 <br>INFERRED |
| attestations.target_root | attestations | 1 | 8 | STRING | NULLABLE | 未提供 | 目标 · 根 <br>INFERRED |
| attester_slashings | — | 0 | 18 | RECORD | REPEATED | 未提供 | `attester_slashings` 字段（RECORD，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| attester_slashings.attestation_1_attesting_indices | attester_slashings | 1 | 1 | INTEGER | REPEATED | 未提供 | 证明消息 · 1 · attesting · indices（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| attester_slashings.attestation_1_beacon_block_root | attester_slashings | 1 | 4 | STRING | NULLABLE | 未提供 | 证明消息 · 1 · beacon · 区块 · 根（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| attester_slashings.attestation_1_index | attester_slashings | 1 | 3 | INTEGER | NULLABLE | 未提供 | 证明消息 · 1 · 索引 <br>INFERRED |
| attester_slashings.attestation_1_signature | attester_slashings | 1 | 9 | STRING | NULLABLE | 未提供 | 证明消息 · 1 · 签名 <br>INFERRED |
| attester_slashings.attestation_1_slot | attester_slashings | 1 | 2 | INTEGER | NULLABLE | 未提供 | 证明消息 · 1 · 槽位 <br>INFERRED |
| attester_slashings.attestation_1_source_epoch | attester_slashings | 1 | 5 | INTEGER | NULLABLE | 未提供 | 证明消息 · 1 · 来源 · 纪元 <br>INFERRED |
| attester_slashings.attestation_1_source_root | attester_slashings | 1 | 6 | STRING | NULLABLE | 未提供 | 证明消息 · 1 · 来源 · 根 <br>INFERRED |
| attester_slashings.attestation_1_target_epoch | attester_slashings | 1 | 7 | INTEGER | NULLABLE | 未提供 | 证明消息 · 1 · 目标 · 纪元 <br>INFERRED |
| attester_slashings.attestation_1_target_root | attester_slashings | 1 | 8 | STRING | NULLABLE | 未提供 | 证明消息 · 1 · 目标 · 根 <br>INFERRED |
| attester_slashings.attestation_2_attesting_indices | attester_slashings | 1 | 10 | INTEGER | REPEATED | 未提供 | 证明消息 · 2 · attesting · indices（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| attester_slashings.attestation_2_beacon_block_root | attester_slashings | 1 | 13 | STRING | NULLABLE | 未提供 | 证明消息 · 2 · beacon · 区块 · 根（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| attester_slashings.attestation_2_index | attester_slashings | 1 | 12 | INTEGER | NULLABLE | 未提供 | 证明消息 · 2 · 索引 <br>INFERRED |
| attester_slashings.attestation_2_signature | attester_slashings | 1 | 18 | STRING | NULLABLE | 未提供 | 证明消息 · 2 · 签名 <br>INFERRED |
| attester_slashings.attestation_2_slot | attester_slashings | 1 | 11 | INTEGER | NULLABLE | 未提供 | 证明消息 · 2 · 槽位 <br>INFERRED |
| attester_slashings.attestation_2_source_epoch | attester_slashings | 1 | 14 | INTEGER | NULLABLE | 未提供 | 证明消息 · 2 · 来源 · 纪元 <br>INFERRED |
| attester_slashings.attestation_2_source_root | attester_slashings | 1 | 15 | STRING | NULLABLE | 未提供 | 证明消息 · 2 · 来源 · 根 <br>INFERRED |
| attester_slashings.attestation_2_target_epoch | attester_slashings | 1 | 16 | INTEGER | NULLABLE | 未提供 | 证明消息 · 2 · 目标 · 纪元 <br>INFERRED |
| attester_slashings.attestation_2_target_root | attester_slashings | 1 | 17 | STRING | NULLABLE | 未提供 | 证明消息 · 2 · 目标 · 根 <br>INFERRED |
| block_epoch | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 区块 · 纪元 <br>INFERRED |
| block_root | — | 0 | 6 | STRING | NULLABLE | 未提供 | 区块 · 根 <br>INFERRED |
| block_slot | — | 0 | 1 | INTEGER | NULLABLE | 未提供 | 区块 · 槽位 <br>INFERRED |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| deposits | — | 0 | 16 | RECORD | REPEATED | 未提供 | `deposits` 字段（RECORD，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| deposits.amount | deposits | 1 | 3 | INTEGER | NULLABLE | 未提供 | 金额 <br>INFERRED |
| deposits.pubkey | deposits | 1 | 1 | STRING | NULLABLE | 未提供 | 公钥 <br>INFERRED |
| deposits.signature | deposits | 1 | 4 | STRING | NULLABLE | 未提供 | 签名 <br>INFERRED |
| deposits.withdrawal_credentials | deposits | 1 | 2 | STRING | NULLABLE | 未提供 | 提款 · credentials（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| eth1_block_hash | — | 0 | 11 | STRING | NULLABLE | 未提供 | eth1 · 区块 · 哈希值（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| eth1_deposit_count | — | 0 | 13 | INTEGER | NULLABLE | 未提供 | eth1 · 存入 · 数量（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| eth1_deposit_root | — | 0 | 12 | STRING | NULLABLE | 未提供 | eth1 · 存入 · 根（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| graffiti | — | 0 | 10 | STRING | NULLABLE | 未提供 | `graffiti` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| parent_root | — | 0 | 7 | STRING | NULLABLE | 未提供 | 父级 · 根 <br>INFERRED |
| proposer_index | — | 0 | 4 | INTEGER | NULLABLE | 未提供 | 提议者 · 索引 <br>INFERRED |
| proposer_slashings | — | 0 | 17 | RECORD | REPEATED | 未提供 | 提议者 · slashings（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| proposer_slashings.header_1_body_root | proposer_slashings | 1 | 5 | FLOAT | NULLABLE | 未提供 | header · 1 · 主体 · 根（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| proposer_slashings.header_1_parent_root | proposer_slashings | 1 | 3 | FLOAT | NULLABLE | 未提供 | header · 1 · 父级 · 根（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| proposer_slashings.header_1_proposer_index | proposer_slashings | 1 | 2 | INTEGER | NULLABLE | 未提供 | header · 1 · 提议者 · 索引（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| proposer_slashings.header_1_signature | proposer_slashings | 1 | 6 | FLOAT | NULLABLE | 未提供 | header · 1 · 签名（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| proposer_slashings.header_1_slot | proposer_slashings | 1 | 1 | INTEGER | NULLABLE | 未提供 | header · 1 · 槽位（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| proposer_slashings.header_1_state_root | proposer_slashings | 1 | 4 | FLOAT | NULLABLE | 未提供 | header · 1 · 状态 · 根（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| proposer_slashings.header_2_body_root | proposer_slashings | 1 | 11 | FLOAT | NULLABLE | 未提供 | header · 2 · 主体 · 根（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| proposer_slashings.header_2_parent_root | proposer_slashings | 1 | 9 | FLOAT | NULLABLE | 未提供 | header · 2 · 父级 · 根（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| proposer_slashings.header_2_proposer_index | proposer_slashings | 1 | 8 | INTEGER | NULLABLE | 未提供 | header · 2 · 提议者 · 索引（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| proposer_slashings.header_2_signature | proposer_slashings | 1 | 12 | FLOAT | NULLABLE | 未提供 | header · 2 · 签名（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| proposer_slashings.header_2_slot | proposer_slashings | 1 | 7 | INTEGER | NULLABLE | 未提供 | header · 2 · 槽位（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| proposer_slashings.header_2_state_root | proposer_slashings | 1 | 10 | FLOAT | NULLABLE | 未提供 | header · 2 · 状态 · 根（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| randao_reveal | — | 0 | 9 | STRING | NULLABLE | 未提供 | `randao_reveal` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| signature | — | 0 | 14 | STRING | NULLABLE | 未提供 | 签名 <br>INFERRED |
| skipped | — | 0 | 5 | BOOLEAN | NULLABLE | 未提供 | `skipped` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>UNKNOWN |
| state_root | — | 0 | 8 | STRING | NULLABLE | 未提供 | 状态 · 根 <br>INFERRED |
| voluntary_exits | — | 0 | 19 | RECORD | REPEATED | 未提供 | `voluntary_exits` 字段（RECORD，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| voluntary_exits.epoch | voluntary_exits | 1 | 1 | INTEGER | NULLABLE | 未提供 | 纪元 <br>INFERRED |
| voluntary_exits.signature | voluntary_exits | 1 | 3 | STRING | NULLABLE | 未提供 | 签名 <br>INFERRED |
| voluntary_exits.validator_index | voluntary_exits | 1 | 2 | INTEGER | NULLABLE | 未提供 | 验证者 · 索引 <br>INFERRED |

#### beacon_committees

<!-- atlas-table "public-data-finance.crypto_ethereum2_medalla.beacon_committees" -->

`TABLE` · 粒度 包含 epoch、slot 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / epoch_timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| committee | — | 0 | 5 | INTEGER | REPEATED | 未提供 | `committee` 字段（INTEGER，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| epoch | — | 0 | 1 | INTEGER | NULLABLE | 未提供 | 纪元 <br>INFERRED |
| epoch_timestamp | — | 0 | 2 | TIMESTAMP | NULLABLE | 未提供 | 纪元 · 时间戳 <br>INFERRED |
| index | — | 0 | 4 | INTEGER | NULLABLE | 未提供 | 索引 <br>INFERRED |
| slot | — | 0 | 3 | INTEGER | NULLABLE | 未提供 | 槽位 <br>INFERRED |

#### beacon_validators

<!-- atlas-table "public-data-finance.crypto_ethereum2_medalla.beacon_validators" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| activation_eligibility_epoch | — | 0 | 7 | STRING | NULLABLE | 未提供 | activation · eligibility · 纪元（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| activation_epoch | — | 0 | 8 | STRING | NULLABLE | 未提供 | activation · 纪元（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| balance | — | 0 | 3 | NUMERIC | NULLABLE | 未提供 | 余额 <br>INFERRED |
| effective_balance | — | 0 | 5 | NUMERIC | NULLABLE | 未提供 | 实际生效 · 余额 <br>INFERRED |
| exit_epoch | — | 0 | 9 | STRING | NULLABLE | 未提供 | 退出 · 纪元 <br>INFERRED |
| pubkey | — | 0 | 1 | STRING | NULLABLE | 未提供 | 公钥 <br>INFERRED |
| slashed | — | 0 | 6 | BOOLEAN | NULLABLE | 未提供 | `slashed` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>UNKNOWN |
| status | — | 0 | 11 | STRING | NULLABLE | 未提供 | 状态码 <br>INFERRED |
| validator_index | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 验证者 · 索引 <br>INFERRED |
| withdrawable_epoch | — | 0 | 10 | STRING | NULLABLE | 未提供 | withdrawable · 纪元（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| withdrawal_credentials | — | 0 | 4 | STRING | NULLABLE | 未提供 | 提款 · credentials（STRING）；部分术语和业务口径待核验。 <br>INFERRED |

### public-data-finance.crypto_ethereum_kovan

<!-- atlas-dataset public-data-finance.crypto_ethereum_kovan 8 96 96 -->

**Testnet / kovan** · THIRD_PARTY · STALE_METADATA_365D · ACCESSIBLE

采集于 2026-11-26T11:46:58+00:00。位置 US。覆盖范围 —。

用途与来源说明 —。 [发现来源](https://bigquery.googleapis.com/bigquery/v2/projects/public-data-finance/datasets/crypto_ethereum_kovan)

分类依据 数据集标识与链名称映射；Atlas 架构分类；侧链或执行子网按已采集范围标注；最近一张表的 API 最后修改时间超过 365 天；仅为元数据静默信号；数据集网络后缀；项目所有者与发现来源。

[逻辑 ER 图源](../../diagrams/er/public-data-finance.crypto_ethereum_kovan.mmd) · 已采集 8 表、96 字段路径。

#### 逻辑关联

| 起始表和字段 | 目标表和字段 | 证据 | 说明 |
| --- | --- | --- | --- |
| public-data-finance.crypto_ethereum_kovan.token_transfers token_address | public-data-finance.crypto_ethereum_kovan.tokens address | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| public-data-finance.crypto_ethereum_kovan.traces transaction_hash | public-data-finance.crypto_ethereum_kovan.transactions hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| public-data-finance.crypto_ethereum_kovan.tokens block_hash | public-data-finance.crypto_ethereum_kovan.blocks hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| public-data-finance.crypto_ethereum_kovan.logs transaction_hash | public-data-finance.crypto_ethereum_kovan.transactions hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| public-data-finance.crypto_ethereum_kovan.token_transfers block_hash | public-data-finance.crypto_ethereum_kovan.blocks hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| public-data-finance.crypto_ethereum_kovan.traces block_hash | public-data-finance.crypto_ethereum_kovan.blocks hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| public-data-finance.crypto_ethereum_kovan.contracts block_hash | public-data-finance.crypto_ethereum_kovan.blocks hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| public-data-finance.crypto_ethereum_kovan.logs block_hash | public-data-finance.crypto_ethereum_kovan.blocks hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| public-data-finance.crypto_ethereum_kovan.transactions block_hash | public-data-finance.crypto_ethereum_kovan.blocks hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| public-data-finance.crypto_ethereum_kovan.token_transfers transaction_hash | public-data-finance.crypto_ethereum_kovan.transactions hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |

#### balances

<!-- atlas-table "public-data-finance.crypto_ethereum_kovan.balances" -->

`TABLE` · 粒度 包含 address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 This table contains Ether balances of all addresses, updated daily.<br>Data is exported using https://github.com/medvedev1088/ethereum-etl。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 1 | STRING | REQUIRED | Address | 地址 <br>PUBLISHER_METADATA |
| eth_balance | — | 0 | 2 | NUMERIC | NULLABLE | Ether balance | eth · 余额（NUMERIC）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |

#### blocks

<!-- atlas-table "public-data-finance.crypto_ethereum_kovan.blocks" -->

`TABLE` · 粒度 区块（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| base_fee_per_gas | — | 0 | 17 | INTEGER | NULLABLE | Protocol base fee per gas, which can move up or down | 每单位 Gas 的基础费用 <br>PUBLISHER_METADATA |
| difficulty | — | 0 | 18 | FLOAT | NULLABLE | 未提供 | 难度 <br>INFERRED |
| extra_data | — | 0 | 13 | STRING | NULLABLE | 未提供 | 额外 · 数据 <br>INFERRED |
| gas_limit | — | 0 | 14 | INTEGER | NULLABLE | 未提供 | Gas · 上限 <br>INFERRED |
| gas_used | — | 0 | 15 | INTEGER | NULLABLE | 未提供 | 已消耗的 Gas <br>INFERRED |
| hash | — | 0 | 3 | STRING | NULLABLE | 未提供 | 哈希值 <br>INFERRED |
| logs_bloom | — | 0 | 7 | STRING | NULLABLE | 未提供 | 日志 · 布隆过滤器 <br>INFERRED |
| miner | — | 0 | 11 | STRING | NULLABLE | 未提供 | 矿工 <br>INFERRED |
| nonce | — | 0 | 5 | STRING | NULLABLE | 未提供 | 随机数或序号 <br>INFERRED |
| number | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 编号 <br>INFERRED |
| parent_hash | — | 0 | 4 | STRING | NULLABLE | 未提供 | 父级哈希 <br>INFERRED |
| receipts_root | — | 0 | 10 | STRING | NULLABLE | 未提供 | 交易回执树的根哈希 <br>INFERRED |
| sha3_uncles | — | 0 | 6 | STRING | NULLABLE | 未提供 | SHA-3 · 叔块 <br>INFERRED |
| size | — | 0 | 12 | INTEGER | NULLABLE | 未提供 | 大小 <br>INFERRED |
| state_root | — | 0 | 9 | STRING | NULLABLE | 未提供 | 状态 · 根 <br>INFERRED |
| timestamp | — | 0 | 1 | TIMESTAMP | NULLABLE | 未提供 | 时间戳 <br>INFERRED |
| total_difficulty | — | 0 | 19 | FLOAT | NULLABLE | 未提供 | 总计 · 难度 <br>INFERRED |
| transaction_count | — | 0 | 16 | INTEGER | NULLABLE | 未提供 | 交易 · 数量 <br>INFERRED |
| transactions_root | — | 0 | 8 | STRING | NULLABLE | 未提供 | 交易 · 根 <br>INFERRED |

#### contracts

<!-- atlas-table "public-data-finance.crypto_ethereum_kovan.contracts" -->

`TABLE` · 粒度 合约或部署记录（按表名语义推定，未验证唯一键）。

原始表说明 Some transactions create smart contracts from their input bytes, and this smart contract is stored at a particular 20-byte address.<br>This table contains a subset of Ethereum addresses that contain contract byte-code, as well as some basic analysis of that byte-code.<br>Data is exported using https://github.com/medvedev1088/ethereum-etl。

分区 TIME_UNIT_COLUMN / block_timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 1 | STRING | REQUIRED | Address of the contract | 地址 <br>PUBLISHER_METADATA |
| block_hash | — | 0 | 8 | STRING | REQUIRED | Hash of the block where this contract was created | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 7 | INTEGER | REQUIRED | Block number where this contract was created | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 6 | TIMESTAMP | REQUIRED | Timestamp of the block where this contract was created | 区块时间戳 <br>PUBLISHER_METADATA |
| bytecode | — | 0 | 2 | STRING | NULLABLE | Bytecode of the contract | 字节码 <br>PUBLISHER_METADATA |
| function_sighashes | — | 0 | 3 | STRING | REPEATED | 4-byte function signature hashes | 函数签名哈希集合 <br>PUBLISHER_METADATA |
| is_erc20 | — | 0 | 4 | BOOLEAN | NULLABLE | Whether this contract is an ERC20 contract | 是否 · ERC-20 <br>PUBLISHER_METADATA |
| is_erc721 | — | 0 | 5 | BOOLEAN | NULLABLE | Whether this contract is an ERC721 contract | 是否 · ERC-721 <br>PUBLISHER_METADATA |

#### logs

<!-- atlas-table "public-data-finance.crypto_ethereum_kovan.logs" -->

`TABLE` · 粒度 日志条目（按表名语义推定，未验证唯一键）。

原始表说明 Similar to the token_transfers table, the logs table contains data for smart contract events. However, it contains all log data, not only ERC20 token transfers.<br>This table is generally useful for reporting on any logged event type on the Ethereum blockchain.<br>Data is exported using https://github.com/medvedev1088/ethereum-etl。

分区 TIME_UNIT_COLUMN / block_timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 4 | STRING | NULLABLE | Address from which this log originated | 地址 <br>PUBLISHER_METADATA |
| block_hash | — | 0 | 9 | STRING | REQUIRED | Hash of the block where this log was in | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 8 | INTEGER | REQUIRED | The block number where this log was in | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 7 | TIMESTAMP | REQUIRED | Timestamp of the block where this log was in | 区块时间戳 <br>PUBLISHER_METADATA |
| data | — | 0 | 5 | STRING | NULLABLE | Contains one or more 32 Bytes non-indexed arguments of the log | 数据 <br>PUBLISHER_METADATA |
| log_index | — | 0 | 1 | INTEGER | REQUIRED | Integer of the log index position in the block | 日志的索引 <br>PUBLISHER_METADATA |
| topics | — | 0 | 6 | STRING | REPEATED | Indexed log arguments (0 to 4 32-byte hex strings). (In solidity: The first topic is the hash of the signature of the event (e.g. Deposit(address,bytes32,uint256)), except you declared the event with the anonymous specifier.) | 主题 <br>PUBLISHER_METADATA |
| transaction_hash | — | 0 | 2 | STRING | REQUIRED | Hash of the transactions this log was created from | 交易哈希 <br>PUBLISHER_METADATA |
| transaction_index | — | 0 | 3 | INTEGER | REQUIRED | Integer of the transactions index position log was created from | 交易在区块中的索引 <br>PUBLISHER_METADATA |

#### token_transfers

<!-- atlas-table "public-data-finance.crypto_ethereum_kovan.token_transfers" -->

`TABLE` · 粒度 代币转账条目（按表名语义推定，未验证唯一键）。

原始表说明 The most popular type of transaction on the Ethereum blockchain invokes a contract of type ERC20 to perform a transfer operation, moving some number of tokens from one 20-byte address to another 20-byte address.<br>This table contains the subset of those transactions and has further processed and denormalized the data to make it easier to consume for analysis of token transfer events.<br>Data is exported using https://github.com/medvedev1088/ethereum-etl<br>。

分区 TIME_UNIT_COLUMN / block_timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_hash | — | 0 | 9 | STRING | REQUIRED | Hash of the block where this transfer was in | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 8 | INTEGER | REQUIRED | Block number where this transfer was in | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 7 | TIMESTAMP | REQUIRED | Timestamp of the block where this transfer was in | 区块时间戳 <br>PUBLISHER_METADATA |
| from_address | — | 0 | 2 | STRING | NULLABLE | Address of the sender | 发送方地址 <br>PUBLISHER_METADATA |
| log_index | — | 0 | 6 | INTEGER | REQUIRED | Log index in the transaction receipt | 日志的索引 <br>PUBLISHER_METADATA |
| to_address | — | 0 | 3 | STRING | NULLABLE | Address of the receiver | 接收方地址 <br>PUBLISHER_METADATA |
| token_address | — | 0 | 1 | STRING | REQUIRED | ERC20 token address | 代币 · 地址 <br>PUBLISHER_METADATA |
| transaction_hash | — | 0 | 5 | STRING | REQUIRED | Transaction hash | 交易哈希 <br>PUBLISHER_METADATA |
| value | — | 0 | 4 | STRING | NULLABLE | Amount of tokens transferred (ERC20) / id of the token transferred (ERC721). Use safe_cast for casting to NUMERIC or FLOAT64 | 值 <br>PUBLISHER_METADATA |

#### tokens

<!-- atlas-table "public-data-finance.crypto_ethereum_kovan.tokens" -->

`TABLE` · 粒度 代币、铸币记录或代币观测记录（按表名语义推定，未验证唯一键）。

原始表说明 Token data.<br>Data is exported using https://github.com/medvedev1088/ethereum-etl。

分区 TIME_UNIT_COLUMN / block_timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 1 | STRING | REQUIRED | The address of the ERC20 token | 地址 <br>PUBLISHER_METADATA |
| block_hash | — | 0 | 8 | STRING | REQUIRED | Hash of the block where this token was created | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 7 | INTEGER | REQUIRED | Block number where this token was created | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 6 | TIMESTAMP | REQUIRED | Timestamp of the block where this token was created | 区块时间戳 <br>PUBLISHER_METADATA |
| decimals | — | 0 | 4 | STRING | NULLABLE | The number of decimals the token uses. Use safe_cast for casting to NUMERIC or FLOAT64 | 小数位数 <br>PUBLISHER_METADATA |
| name | — | 0 | 3 | STRING | NULLABLE | The name of the ERC20 token | 名称 <br>PUBLISHER_METADATA |
| symbol | — | 0 | 2 | STRING | NULLABLE | The symbol of the ERC20 token | 符号 <br>PUBLISHER_METADATA |
| total_supply | — | 0 | 5 | STRING | NULLABLE | The total token supply. Use safe_cast for casting to NUMERIC or FLOAT64 | 总供应量 <br>PUBLISHER_METADATA |

#### traces

<!-- atlas-table "public-data-finance.crypto_ethereum_kovan.traces" -->

`TABLE` · 粒度 执行轨迹条目（按表名语义推定，未验证唯一键）。

原始表说明 Traces exported using Parity trace module https://wiki.parity.io/JSONRPC-trace-module.<br>Data is exported using https://github.com/medvedev1088/ethereum-etl<br>。

分区 TIME_UNIT_COLUMN / block_timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_hash | — | 0 | 20 | STRING | REQUIRED | Hash of the block where this trace was in | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 19 | INTEGER | REQUIRED | Block number where this trace was in | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 18 | TIMESTAMP | REQUIRED | Timestamp of the block where this trace was in | 区块时间戳 <br>PUBLISHER_METADATA |
| call_type | — | 0 | 9 | STRING | NULLABLE | One of call, callcode, delegatecall, staticcall | 调用 · 类型 <br>PUBLISHER_METADATA |
| error | — | 0 | 15 | STRING | NULLABLE | Error if message call failed. This field doesn't contain top-level trace errors. | 错误 <br>PUBLISHER_METADATA |
| from_address | — | 0 | 3 | STRING | NULLABLE | Address of the sender, null when trace_type is genesis or reward | 发送方地址 <br>PUBLISHER_METADATA |
| gas | — | 0 | 11 | INTEGER | NULLABLE | Gas provided with the message call | Gas <br>PUBLISHER_METADATA |
| gas_used | — | 0 | 12 | INTEGER | NULLABLE | Gas used by the message call | 已消耗的 Gas <br>PUBLISHER_METADATA |
| input | — | 0 | 6 | STRING | NULLABLE | The data sent along with the message call | 输入 <br>PUBLISHER_METADATA |
| output | — | 0 | 7 | STRING | NULLABLE | The output of the message call, bytecode of contract when trace_type is create | 输出 <br>PUBLISHER_METADATA |
| reward_type | — | 0 | 10 | STRING | NULLABLE | One of block, uncle | 奖励 · 类型 <br>PUBLISHER_METADATA |
| status | — | 0 | 16 | INTEGER | NULLABLE | Either 1 (success) or 0 (failure, due to any operation that can cause the call itself or any top-level call to revert) | 状态码 <br>PUBLISHER_METADATA |
| subtraces | — | 0 | 13 | INTEGER | NULLABLE | Number of subtraces | 子轨迹 <br>PUBLISHER_METADATA |
| to_address | — | 0 | 4 | STRING | NULLABLE | Address of the receiver if trace_type is call, address of new contract or null if trace_type is create, beneficiary address if trace_type is suicide, miner address if trace_type is reward, shareholder address if trace_type is genesis, WithdrawDAO address if trace_type is daofork | 接收方地址 <br>PUBLISHER_METADATA |
| trace_address | — | 0 | 14 | STRING | NULLABLE | Comma separated list of trace address in call tree | 执行轨迹 · 地址 <br>PUBLISHER_METADATA |
| trace_id | — | 0 | 17 | STRING | NULLABLE | Unique string that identifies the trace. For transaction-scoped traces it is {trace_type}_{transaction_hash}_{trace_address}. For block-scoped traces it is {trace_type}_{block_number}_{index_within_block} | 执行轨迹 · 标识 <br>PUBLISHER_METADATA |
| trace_type | — | 0 | 8 | STRING | REQUIRED | One of call, create, suicide, reward, genesis, daofork | 执行轨迹 · 类型 <br>PUBLISHER_METADATA |
| transaction_hash | — | 0 | 1 | STRING | NULLABLE | Transaction hash where this trace was in | 交易哈希 <br>PUBLISHER_METADATA |
| transaction_index | — | 0 | 2 | INTEGER | NULLABLE | Integer of the transactions index position in the block | 交易在区块中的索引 <br>PUBLISHER_METADATA |
| value | — | 0 | 5 | NUMERIC | NULLABLE | Value transferred in Wei | 值 <br>PUBLISHER_METADATA |

#### transactions

<!-- atlas-table "public-data-finance.crypto_ethereum_kovan.transactions" -->

`TABLE` · 粒度 交易（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / block_timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_hash | — | 0 | 17 | STRING | NULLABLE | 未提供 | 区块哈希 <br>INFERRED |
| block_number | — | 0 | 16 | INTEGER | NULLABLE | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 15 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| from_address | — | 0 | 4 | STRING | NULLABLE | 未提供 | 发送方地址 <br>INFERRED |
| gas | — | 0 | 7 | INTEGER | NULLABLE | 未提供 | Gas <br>INFERRED |
| gas_price | — | 0 | 8 | INTEGER | NULLABLE | 未提供 | Gas 单价 <br>INFERRED |
| hash | — | 0 | 1 | STRING | NULLABLE | 未提供 | 哈希值 <br>INFERRED |
| input | — | 0 | 9 | STRING | NULLABLE | 未提供 | 输入 <br>INFERRED |
| max_fee_per_gas | — | 0 | 18 | INTEGER | NULLABLE | Total fee that covers both base and priority fees | 每单位 Gas 的费用上限 <br>PUBLISHER_METADATA |
| max_priority_fee_per_gas | — | 0 | 19 | INTEGER | NULLABLE | Fee given to miners to incentivize them to include the transaction | 每单位 Gas 的优先费用上限 <br>PUBLISHER_METADATA |
| nonce | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 随机数或序号 <br>INFERRED |
| receipt_contract_address | — | 0 | 12 | STRING | NULLABLE | 未提供 | 回执 · 合约 · 地址 <br>INFERRED |
| receipt_cumulative_gas_used | — | 0 | 10 | INTEGER | NULLABLE | 未提供 | 回执 · cumulative · Gas · 消耗（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| receipt_effective_gas_price | — | 0 | 21 | INTEGER | NULLABLE | The actual value per gas deducted from the senders account. Replacement of gas_price after EIP-1559 | 回执 · 实际生效 · Gas · 价格 <br>PUBLISHER_METADATA |
| receipt_gas_used | — | 0 | 11 | INTEGER | NULLABLE | 未提供 | 回执 · Gas · 消耗 <br>INFERRED |
| receipt_root | — | 0 | 13 | STRING | NULLABLE | 未提供 | 回执 · 根 <br>INFERRED |
| receipt_status | — | 0 | 14 | INTEGER | NULLABLE | 未提供 | 回执 · 状态码 <br>INFERRED |
| to_address | — | 0 | 5 | STRING | NULLABLE | 未提供 | 接收方地址 <br>INFERRED |
| transaction_index | — | 0 | 3 | INTEGER | NULLABLE | 未提供 | 交易在区块中的索引 <br>INFERRED |
| transaction_type | — | 0 | 20 | INTEGER | NULLABLE | Transaction type | 交易 · 类型 <br>PUBLISHER_METADATA |
| value | — | 0 | 6 | NUMERIC | NULLABLE | 未提供 | 值 <br>INFERRED |

### web3-publicgoods.ens

<!-- atlas-dataset web3-publicgoods.ens 72 624 646 -->

**Mainnet / mainnet** · THIRD_PARTY · UNKNOWN · ACCESSIBLE

采集于 2026-11-26T11:46:59+00:00。位置 US。覆盖范围 ENS protocol data derived from Ethereum。

用途与来源说明 —。 [发现来源](https://ens.domains/blog/post/google-bigquery-community-dataset)

分类依据 发现来源中的链名称与数据集标识对照；Atlas 架构分类；侧链或执行子网按已采集范围标注；仅据 API 可访问性、结构与修订时间，生命周期待确认；公开目录上下文与数据集命名；未单列网络的链历史数据默认主网；项目所有者与发现来源。

[逻辑 ER 图源](../../diagrams/er/web3-publicgoods.ens.mmd) · 已采集 72 表、646 字段路径。

#### _agg_registry_activity

<!-- atlas-table "web3-publicgoods.ens._agg_registry_activity" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| activity_days | — | 0 | 8 | INTEGER | NULLABLE | 未提供 | `activity_days` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| event_types | — | 0 | 7 | STRING | REPEATED | 未提供 | 事件 · types（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| events_per_day | — | 0 | 9 | FLOAT | NULLABLE | 未提供 | 事件 · 每 · day（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| first_activity | — | 0 | 5 | TIMESTAMP | NULLABLE | 未提供 | `first_activity` 字段（TIMESTAMP，单值）；中文业务含义待核验。 <br>UNKNOWN |
| last_activity | — | 0 | 6 | TIMESTAMP | NULLABLE | 未提供 | 最近一次 · activity（TIMESTAMP）；部分术语和业务口径待核验。 <br>INFERRED |
| node | — | 0 | 1 | STRING | NULLABLE | 未提供 | `node` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| total_events | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 总计 · 事件 <br>INFERRED |
| unique_event_types | — | 0 | 3 | INTEGER | NULLABLE | 未提供 | unique · 事件 · types（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| unique_owners | — | 0 | 4 | INTEGER | NULLABLE | 未提供 | `unique_owners` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |

#### _agg_registry_hierarchy

<!-- atlas-table "web3-publicgoods.ens._agg_registry_hierarchy" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| creation_timestamp | — | 0 | 7 | TIMESTAMP | NULLABLE | 未提供 | creation · 时间戳（TIMESTAMP）；部分术语和业务口径待核验。 <br>INFERRED |
| creator | — | 0 | 8 | STRING | NULLABLE | 未提供 | `creator` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| label_hash | — | 0 | 3 | STRING | NULLABLE | 未提供 | label · 哈希值（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| label_text | — | 0 | 4 | STRING | NULLABLE | 未提供 | `label_text` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| name | — | 0 | 5 | STRING | NULLABLE | 未提供 | 名称 <br>INFERRED |
| node | — | 0 | 1 | STRING | NULLABLE | 未提供 | `node` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| parent_node | — | 0 | 2 | STRING | NULLABLE | 未提供 | 父级 · node（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| parent_type | — | 0 | 6 | STRING | NULLABLE | 未提供 | 父级 · 类型 <br>INFERRED |

#### _agg_resolver_activity

<!-- atlas-table "web3-publicgoods.ens._agg_resolver_activity" -->

`TABLE` · 粒度 包含 address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| activity_days | — | 0 | 8 | INTEGER | NULLABLE | 未提供 | `activity_days` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| address | — | 0 | 1 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| event_types | — | 0 | 7 | STRING | REPEATED | 未提供 | 事件 · types（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| events_per_day | — | 0 | 9 | FLOAT | NULLABLE | 未提供 | 事件 · 每 · day（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| first_activity | — | 0 | 5 | TIMESTAMP | NULLABLE | 未提供 | `first_activity` 字段（TIMESTAMP，单值）；中文业务含义待核验。 <br>UNKNOWN |
| last_activity | — | 0 | 6 | TIMESTAMP | NULLABLE | 未提供 | 最近一次 · activity（TIMESTAMP）；部分术语和业务口径待核验。 <br>INFERRED |
| node | — | 0 | 2 | STRING | NULLABLE | 未提供 | `node` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| total_events | — | 0 | 3 | INTEGER | NULLABLE | 未提供 | 总计 · 事件 <br>INFERRED |
| unique_event_types | — | 0 | 4 | INTEGER | NULLABLE | 未提供 | unique · 事件 · types（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |

#### _agg_resolver_addresses

<!-- atlas-table "web3-publicgoods.ens._agg_resolver_addresses" -->

`TABLE` · 粒度 包含 address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 1 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| address_count | — | 0 | 6 | INTEGER | NULLABLE | 未提供 | 地址 · 数量 <br>INFERRED |
| addresses_array | — | 0 | 3 | RECORD | REPEATED | 未提供 | 地址 · array（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| addresses_array.coinType | addresses_array | 1 | 1 | INTEGER | NULLABLE | 未提供 | 币 · 类型 <br>INFERRED |
| addresses_array.newAddress | addresses_array | 1 | 2 | STRING | NULLABLE | 未提供 | new · 地址（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| addresses_json | — | 0 | 4 | STRING | NULLABLE | 未提供 | 地址 · JSON <br>INFERRED |
| last_updated_timestamp | — | 0 | 7 | TIMESTAMP | NULLABLE | 未提供 | 最近一次 · 更新 · 时间戳 <br>INFERRED |
| node | — | 0 | 2 | STRING | NULLABLE | 未提供 | `node` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| supported_cointypes | — | 0 | 5 | STRING | NULLABLE | 未提供 | `supported_cointypes` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |

#### _agg_resolver_text_records

<!-- atlas-table "web3-publicgoods.ens._agg_resolver_text_records" -->

`TABLE` · 粒度 包含 address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 1 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| last_updated_timestamp | — | 0 | 6 | TIMESTAMP | NULLABLE | 未提供 | 最近一次 · 更新 · 时间戳 <br>INFERRED |
| node | — | 0 | 2 | STRING | NULLABLE | 未提供 | `node` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| text_keys_csv | — | 0 | 4 | STRING | NULLABLE | 未提供 | text · 键 · csv（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| text_record_count | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | text · record · 数量（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| text_records | — | 0 | 3 | RECORD | REPEATED | 未提供 | `text_records` 字段（RECORD，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| text_records.key | text_records | 1 | 1 | STRING | NULLABLE | 未提供 | 键 <br>INFERRED |
| text_records.value | text_records | 1 | 2 | STRING | NULLABLE | 未提供 | 值 <br>INFERRED |

#### _agg_resolver_texts

<!-- atlas-table "web3-publicgoods.ens._agg_resolver_texts" -->

`TABLE` · 粒度 包含 address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 1 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| last_updated_timestamp | — | 0 | 6 | TIMESTAMP | NULLABLE | 未提供 | 最近一次 · 更新 · 时间戳 <br>INFERRED |
| node | — | 0 | 2 | STRING | NULLABLE | 未提供 | `node` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| text_keys | — | 0 | 3 | STRING | REPEATED | 未提供 | text · 键（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| text_keys_count | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | text · 键 · 数量（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| text_keys_csv | — | 0 | 4 | STRING | NULLABLE | 未提供 | text · 键 · csv（STRING）；部分术语和业务口径待核验。 <br>INFERRED |

#### _debug_reverse_records_unvalidated

<!-- atlas-table "web3-publicgoods.ens._debug_reverse_records_unvalidated" -->

`TABLE` · 粒度 包含 address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 1 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| name | — | 0 | 2 | STRING | NULLABLE | 未提供 | 名称 <br>INFERRED |

#### _decoded_base_registrar_NameMigrated

<!-- atlas-table "web3-publicgoods.ens._decoded_base_registrar_NameMigrated" -->

`TABLE` · 粒度 包含 transaction_hash、block_number、address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 5 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 1 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| expires | — | 0 | 8 | INTEGER | NULLABLE | 未提供 | `expires` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| id | — | 0 | 6 | STRING | NULLABLE | 未提供 | 标识 <br>INFERRED |
| labelhash | — | 0 | 9 | STRING | NULLABLE | 未提供 | `labelhash` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| log_index | — | 0 | 3 | INTEGER | NULLABLE | 未提供 | 日志的索引 <br>INFERRED |
| owner | — | 0 | 7 | STRING | NULLABLE | 未提供 | 所有者 <br>INFERRED |
| transaction_hash | — | 0 | 4 | STRING | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |

#### _decoded_base_registrar_NameRegistered

<!-- atlas-table "web3-publicgoods.ens._decoded_base_registrar_NameRegistered" -->

`TABLE` · 粒度 包含 transaction_hash、block_number、address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 5 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 1 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| expires | — | 0 | 8 | INTEGER | NULLABLE | 未提供 | `expires` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| id | — | 0 | 6 | STRING | NULLABLE | 未提供 | 标识 <br>INFERRED |
| labelhash | — | 0 | 9 | STRING | NULLABLE | 未提供 | `labelhash` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| log_index | — | 0 | 3 | INTEGER | NULLABLE | 未提供 | 日志的索引 <br>INFERRED |
| owner | — | 0 | 7 | STRING | NULLABLE | 未提供 | 所有者 <br>INFERRED |
| transaction_hash | — | 0 | 4 | STRING | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |

#### _decoded_base_registrar_NameRenewed

<!-- atlas-table "web3-publicgoods.ens._decoded_base_registrar_NameRenewed" -->

`TABLE` · 粒度 包含 transaction_hash、block_number、address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 5 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 1 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| expires | — | 0 | 7 | INTEGER | NULLABLE | 未提供 | `expires` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| id | — | 0 | 6 | STRING | NULLABLE | 未提供 | 标识 <br>INFERRED |
| labelhash | — | 0 | 8 | STRING | NULLABLE | 未提供 | `labelhash` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| log_index | — | 0 | 3 | INTEGER | NULLABLE | 未提供 | 日志的索引 <br>INFERRED |
| transaction_hash | — | 0 | 4 | STRING | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |

#### _decoded_controller_NameRegistered

<!-- atlas-table "web3-publicgoods.ens._decoded_controller_NameRegistered" -->

`TABLE` · 粒度 包含 transaction_hash、block_number、address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 5 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| base_cost | — | 0 | 10 | BIGNUMERIC | NULLABLE | 未提供 | 基础 · cost（BIGNUMERIC）；部分术语和业务口径待核验。 <br>INFERRED |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 1 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| cost | — | 0 | 9 | BIGNUMERIC | NULLABLE | 未提供 | `cost` 字段（BIGNUMERIC，单值）；中文业务含义待核验。 <br>UNKNOWN |
| expires | — | 0 | 12 | INTEGER | NULLABLE | 未提供 | `expires` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| label | — | 0 | 6 | STRING | NULLABLE | 未提供 | `label` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| log_index | — | 0 | 3 | INTEGER | NULLABLE | 未提供 | 日志的索引 <br>INFERRED |
| name | — | 0 | 8 | STRING | NULLABLE | 未提供 | 名称 <br>INFERRED |
| owner | — | 0 | 7 | STRING | NULLABLE | 未提供 | 所有者 <br>INFERRED |
| premium | — | 0 | 11 | BIGNUMERIC | NULLABLE | 未提供 | `premium` 字段（BIGNUMERIC，单值）；中文业务含义待核验。 <br>UNKNOWN |
| referrer | — | 0 | 13 | STRING | NULLABLE | 未提供 | `referrer` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| transaction_hash | — | 0 | 4 | STRING | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |

#### _decoded_controller_NameRegistered_v1

<!-- atlas-table "web3-publicgoods.ens._decoded_controller_NameRegistered_v1" -->

`TABLE` · 粒度 包含 transaction_hash、block_number、address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 5 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| base_cost | — | 0 | 10 | BIGNUMERIC | NULLABLE | 未提供 | 基础 · cost（BIGNUMERIC）；部分术语和业务口径待核验。 <br>INFERRED |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 1 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| cost | — | 0 | 9 | BIGNUMERIC | NULLABLE | 未提供 | `cost` 字段（BIGNUMERIC，单值）；中文业务含义待核验。 <br>UNKNOWN |
| expires | — | 0 | 12 | INTEGER | NULLABLE | 未提供 | `expires` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| label | — | 0 | 6 | STRING | NULLABLE | 未提供 | `label` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| log_index | — | 0 | 3 | INTEGER | NULLABLE | 未提供 | 日志的索引 <br>INFERRED |
| name | — | 0 | 8 | STRING | NULLABLE | 未提供 | 名称 <br>INFERRED |
| owner | — | 0 | 7 | STRING | NULLABLE | 未提供 | 所有者 <br>INFERRED |
| premium | — | 0 | 11 | BIGNUMERIC | NULLABLE | 未提供 | `premium` 字段（BIGNUMERIC，单值）；中文业务含义待核验。 <br>UNKNOWN |
| referrer | — | 0 | 13 | STRING | NULLABLE | 未提供 | `referrer` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| transaction_hash | — | 0 | 4 | STRING | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |

#### _decoded_controller_NameRegistered_v4

<!-- atlas-table "web3-publicgoods.ens._decoded_controller_NameRegistered_v4" -->

`TABLE` · 粒度 包含 transaction_hash、block_number、address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 5 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| base_cost | — | 0 | 10 | BIGNUMERIC | NULLABLE | 未提供 | 基础 · cost（BIGNUMERIC）；部分术语和业务口径待核验。 <br>INFERRED |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 1 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| cost | — | 0 | 9 | BIGNUMERIC | NULLABLE | 未提供 | `cost` 字段（BIGNUMERIC，单值）；中文业务含义待核验。 <br>UNKNOWN |
| expires | — | 0 | 12 | INTEGER | NULLABLE | 未提供 | `expires` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| label | — | 0 | 6 | STRING | NULLABLE | 未提供 | `label` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| log_index | — | 0 | 3 | INTEGER | NULLABLE | 未提供 | 日志的索引 <br>INFERRED |
| name | — | 0 | 8 | STRING | NULLABLE | 未提供 | 名称 <br>INFERRED |
| owner | — | 0 | 7 | STRING | NULLABLE | 未提供 | 所有者 <br>INFERRED |
| premium | — | 0 | 11 | BIGNUMERIC | NULLABLE | 未提供 | `premium` 字段（BIGNUMERIC，单值）；中文业务含义待核验。 <br>UNKNOWN |
| referrer | — | 0 | 13 | STRING | NULLABLE | 未提供 | `referrer` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| transaction_hash | — | 0 | 4 | STRING | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |

#### _decoded_controller_NameRegistered_v5

<!-- atlas-table "web3-publicgoods.ens._decoded_controller_NameRegistered_v5" -->

`TABLE` · 粒度 包含 transaction_hash、block_number、address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 5 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| base_cost | — | 0 | 10 | BIGNUMERIC | NULLABLE | 未提供 | 基础 · cost（BIGNUMERIC）；部分术语和业务口径待核验。 <br>INFERRED |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 1 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| cost | — | 0 | 9 | BIGNUMERIC | NULLABLE | 未提供 | `cost` 字段（BIGNUMERIC，单值）；中文业务含义待核验。 <br>UNKNOWN |
| expires | — | 0 | 12 | INTEGER | NULLABLE | 未提供 | `expires` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| label | — | 0 | 6 | STRING | NULLABLE | 未提供 | `label` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| log_index | — | 0 | 3 | INTEGER | NULLABLE | 未提供 | 日志的索引 <br>INFERRED |
| name | — | 0 | 8 | STRING | NULLABLE | 未提供 | 名称 <br>INFERRED |
| owner | — | 0 | 7 | STRING | NULLABLE | 未提供 | 所有者 <br>INFERRED |
| premium | — | 0 | 11 | BIGNUMERIC | NULLABLE | 未提供 | `premium` 字段（BIGNUMERIC，单值）；中文业务含义待核验。 <br>UNKNOWN |
| referrer | — | 0 | 13 | STRING | NULLABLE | 未提供 | `referrer` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| transaction_hash | — | 0 | 4 | STRING | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |

#### _decoded_controller_NameRenewed

<!-- atlas-table "web3-publicgoods.ens._decoded_controller_NameRenewed" -->

`TABLE` · 粒度 包含 transaction_hash、block_number、address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 5 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| base_cost | — | 0 | 10 | INTEGER | NULLABLE | 未提供 | 基础 · cost（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 1 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| cost | — | 0 | 8 | BIGNUMERIC | NULLABLE | 未提供 | `cost` 字段（BIGNUMERIC，单值）；中文业务含义待核验。 <br>UNKNOWN |
| expires | — | 0 | 9 | INTEGER | NULLABLE | 未提供 | `expires` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| label | — | 0 | 6 | STRING | NULLABLE | 未提供 | `label` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| log_index | — | 0 | 3 | INTEGER | NULLABLE | 未提供 | 日志的索引 <br>INFERRED |
| name | — | 0 | 7 | STRING | NULLABLE | 未提供 | 名称 <br>INFERRED |
| premium | — | 0 | 11 | INTEGER | NULLABLE | 未提供 | `premium` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| referrer | — | 0 | 12 | STRING | NULLABLE | 未提供 | `referrer` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| transaction_hash | — | 0 | 4 | STRING | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |

#### _decoded_name_wrapper_ApprovalForAll

<!-- atlas-table "web3-publicgoods.ens._decoded_name_wrapper_ApprovalForAll" -->

`TABLE` · 粒度 包含 transaction_hash、block_number、address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| account | — | 0 | 7 | STRING | NULLABLE | 未提供 | 账户 <br>INFERRED |
| address | — | 0 | 6 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| approved | — | 0 | 9 | BOOLEAN | NULLABLE | 未提供 | `approved` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>UNKNOWN |
| block_hash | — | 0 | 4 | STRING | NULLABLE | 未提供 | 区块哈希 <br>INFERRED |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| log_index | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 日志的索引 <br>INFERRED |
| operator | — | 0 | 8 | STRING | NULLABLE | 未提供 | 运营者 <br>INFERRED |
| transaction_hash | — | 0 | 1 | STRING | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |

#### _decoded_name_wrapper_ExpiryExtended

<!-- atlas-table "web3-publicgoods.ens._decoded_name_wrapper_ExpiryExtended" -->

`TABLE` · 粒度 包含 transaction_hash、block_number、address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 6 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| block_hash | — | 0 | 4 | STRING | NULLABLE | 未提供 | 区块哈希 <br>INFERRED |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| expiry | — | 0 | 8 | INTEGER | NULLABLE | 未提供 | `expiry` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| expiry_timestamp | — | 0 | 9 | TIMESTAMP | NULLABLE | 未提供 | expiry · 时间戳（TIMESTAMP）；部分术语和业务口径待核验。 <br>INFERRED |
| log_index | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 日志的索引 <br>INFERRED |
| node | — | 0 | 7 | STRING | NULLABLE | 未提供 | `node` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| transaction_hash | — | 0 | 1 | STRING | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |

#### _decoded_name_wrapper_FusesSet

<!-- atlas-table "web3-publicgoods.ens._decoded_name_wrapper_FusesSet" -->

`TABLE` · 粒度 包含 transaction_hash、block_number、address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 6 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| block_hash | — | 0 | 4 | STRING | NULLABLE | 未提供 | 区块哈希 <br>INFERRED |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| fuses | — | 0 | 8 | INTEGER | NULLABLE | 未提供 | `fuses` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| log_index | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 日志的索引 <br>INFERRED |
| node | — | 0 | 7 | STRING | NULLABLE | 未提供 | `node` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| transaction_hash | — | 0 | 1 | STRING | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |

#### _decoded_name_wrapper_NameUnwrapped

<!-- atlas-table "web3-publicgoods.ens._decoded_name_wrapper_NameUnwrapped" -->

`TABLE` · 粒度 包含 transaction_hash、block_number、address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 6 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| block_hash | — | 0 | 4 | STRING | NULLABLE | 未提供 | 区块哈希 <br>INFERRED |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| log_index | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 日志的索引 <br>INFERRED |
| node | — | 0 | 7 | STRING | NULLABLE | 未提供 | `node` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| owner | — | 0 | 8 | STRING | NULLABLE | 未提供 | 所有者 <br>INFERRED |
| transaction_hash | — | 0 | 1 | STRING | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |

#### _decoded_name_wrapper_NameWrapped

<!-- atlas-table "web3-publicgoods.ens._decoded_name_wrapper_NameWrapped" -->

`TABLE` · 粒度 包含 transaction_hash、block_number、address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 6 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| block_hash | — | 0 | 4 | STRING | NULLABLE | 未提供 | 区块哈希 <br>INFERRED |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| expiry | — | 0 | 10 | INTEGER | NULLABLE | 未提供 | `expiry` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| expiry_timestamp | — | 0 | 11 | TIMESTAMP | NULLABLE | 未提供 | expiry · 时间戳（TIMESTAMP）；部分术语和业务口径待核验。 <br>INFERRED |
| fuses | — | 0 | 9 | INTEGER | NULLABLE | 未提供 | `fuses` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| log_index | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 日志的索引 <br>INFERRED |
| node | — | 0 | 7 | STRING | NULLABLE | 未提供 | `node` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| owner | — | 0 | 8 | STRING | NULLABLE | 未提供 | 所有者 <br>INFERRED |
| raw_data | — | 0 | 12 | STRING | NULLABLE | 未提供 | 原始 · 数据 <br>INFERRED |
| transaction_hash | — | 0 | 1 | STRING | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |

#### _decoded_name_wrapper_TransferBatch

<!-- atlas-table "web3-publicgoods.ens._decoded_name_wrapper_TransferBatch" -->

`TABLE` · 粒度 包含 transaction_hash、block_number、address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 6 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| block_hash | — | 0 | 4 | STRING | NULLABLE | 未提供 | 区块哈希 <br>INFERRED |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| from_address | — | 0 | 8 | STRING | NULLABLE | 未提供 | 发送方地址 <br>INFERRED |
| log_index | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 日志的索引 <br>INFERRED |
| operator | — | 0 | 7 | STRING | NULLABLE | 未提供 | 运营者 <br>INFERRED |
| raw_data | — | 0 | 10 | STRING | NULLABLE | 未提供 | 原始 · 数据 <br>INFERRED |
| to_address | — | 0 | 9 | STRING | NULLABLE | 未提供 | 接收方地址 <br>INFERRED |
| transaction_hash | — | 0 | 1 | STRING | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |

#### _decoded_name_wrapper_TransferSingle

<!-- atlas-table "web3-publicgoods.ens._decoded_name_wrapper_TransferSingle" -->

`TABLE` · 粒度 包含 transaction_hash、block_number、address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 6 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| block_hash | — | 0 | 4 | STRING | NULLABLE | 未提供 | 区块哈希 <br>INFERRED |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| from_address | — | 0 | 8 | STRING | NULLABLE | 未提供 | 发送方地址 <br>INFERRED |
| log_index | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 日志的索引 <br>INFERRED |
| node | — | 0 | 10 | STRING | NULLABLE | 未提供 | `node` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| operator | — | 0 | 7 | STRING | NULLABLE | 未提供 | 运营者 <br>INFERRED |
| to_address | — | 0 | 9 | STRING | NULLABLE | 未提供 | 接收方地址 <br>INFERRED |
| token_value | — | 0 | 11 | INTEGER | NULLABLE | 未提供 | 代币 · 值 <br>INFERRED |
| transaction_hash | — | 0 | 1 | STRING | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |

#### _decoded_registry_NewOwner

<!-- atlas-table "web3-publicgoods.ens._decoded_registry_NewOwner" -->

`TABLE` · 粒度 包含 transaction_hash、block_number、address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 5 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 1 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| label | — | 0 | 8 | STRING | NULLABLE | 未提供 | `label` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| log_index | — | 0 | 3 | INTEGER | NULLABLE | 未提供 | 日志的索引 <br>INFERRED |
| node | — | 0 | 6 | STRING | NULLABLE | 未提供 | `node` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| owner | — | 0 | 9 | STRING | NULLABLE | 未提供 | 所有者 <br>INFERRED |
| parent_node | — | 0 | 7 | STRING | NULLABLE | 未提供 | 父级 · node（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| transaction_hash | — | 0 | 4 | STRING | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |

#### _decoded_registry_NewResolver

<!-- atlas-table "web3-publicgoods.ens._decoded_registry_NewResolver" -->

`TABLE` · 粒度 包含 transaction_hash、block_number、address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 5 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 1 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| log_index | — | 0 | 3 | INTEGER | NULLABLE | 未提供 | 日志的索引 <br>INFERRED |
| node | — | 0 | 6 | STRING | NULLABLE | 未提供 | `node` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| resolver | — | 0 | 7 | STRING | NULLABLE | 未提供 | `resolver` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| transaction_hash | — | 0 | 4 | STRING | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |

#### _decoded_registry_Transfer

<!-- atlas-table "web3-publicgoods.ens._decoded_registry_Transfer" -->

`TABLE` · 粒度 包含 transaction_hash、block_number、address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 5 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 1 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| log_index | — | 0 | 3 | INTEGER | NULLABLE | 未提供 | 日志的索引 <br>INFERRED |
| node | — | 0 | 6 | STRING | NULLABLE | 未提供 | `node` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| owner | — | 0 | 7 | STRING | NULLABLE | 未提供 | 所有者 <br>INFERRED |
| transaction_hash | — | 0 | 4 | STRING | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |

#### _decoded_resolver_ABIChanged

<!-- atlas-table "web3-publicgoods.ens._decoded_resolver_ABIChanged" -->

`TABLE` · 粒度 包含 transaction_hash、block_number、address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 6 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| block_hash | — | 0 | 4 | STRING | NULLABLE | 未提供 | 区块哈希 <br>INFERRED |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| contentType | — | 0 | 8 | STRING | NULLABLE | 未提供 | 内容 · 类型 <br>INFERRED |
| log_index | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 日志的索引 <br>INFERRED |
| node | — | 0 | 7 | STRING | NULLABLE | 未提供 | `node` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| transaction_hash | — | 0 | 1 | STRING | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |

#### _decoded_resolver_AddrChanged

<!-- atlas-table "web3-publicgoods.ens._decoded_resolver_AddrChanged" -->

`TABLE` · 粒度 包含 transaction_hash、block_number、address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| a | — | 0 | 8 | STRING | NULLABLE | 未提供 | `a` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| address | — | 0 | 6 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| block_hash | — | 0 | 4 | STRING | NULLABLE | 未提供 | 区块哈希 <br>INFERRED |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| log_index | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 日志的索引 <br>INFERRED |
| node | — | 0 | 7 | STRING | NULLABLE | 未提供 | `node` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| transaction_hash | — | 0 | 1 | STRING | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |

#### _decoded_resolver_AddressChanged

<!-- atlas-table "web3-publicgoods.ens._decoded_resolver_AddressChanged" -->

`TABLE` · 粒度 包含 transaction_hash、block_number、address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 6 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| block_hash | — | 0 | 4 | STRING | NULLABLE | 未提供 | 区块哈希 <br>INFERRED |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| coinType | — | 0 | 8 | INTEGER | NULLABLE | 未提供 | 币 · 类型 <br>INFERRED |
| log_index | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 日志的索引 <br>INFERRED |
| newAddress | — | 0 | 9 | STRING | NULLABLE | 未提供 | new · 地址（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| node | — | 0 | 7 | STRING | NULLABLE | 未提供 | `node` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| raw_data | — | 0 | 10 | STRING | NULLABLE | 未提供 | 原始 · 数据 <br>INFERRED |
| transaction_hash | — | 0 | 1 | STRING | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |

#### _decoded_resolver_AuthorisationChanged

<!-- atlas-table "web3-publicgoods.ens._decoded_resolver_AuthorisationChanged" -->

`TABLE` · 粒度 包含 transaction_hash、block_number、address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 6 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| block_hash | — | 0 | 4 | STRING | NULLABLE | 未提供 | 区块哈希 <br>INFERRED |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| isAuthorised | — | 0 | 10 | BOOLEAN | NULLABLE | 未提供 | 是否 · authorised（BOOLEAN）；部分术语和业务口径待核验。 <br>INFERRED |
| log_index | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 日志的索引 <br>INFERRED |
| node | — | 0 | 7 | STRING | NULLABLE | 未提供 | `node` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| owner | — | 0 | 8 | STRING | NULLABLE | 未提供 | 所有者 <br>INFERRED |
| target | — | 0 | 9 | STRING | NULLABLE | 未提供 | 目标 <br>INFERRED |
| transaction_hash | — | 0 | 1 | STRING | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |

#### _decoded_resolver_ContenthashChanged

<!-- atlas-table "web3-publicgoods.ens._decoded_resolver_ContenthashChanged" -->

`TABLE` · 粒度 包含 transaction_hash、block_number、address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 6 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| block_hash | — | 0 | 4 | STRING | NULLABLE | 未提供 | 区块哈希 <br>INFERRED |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| content_hash | — | 0 | 8 | STRING | NULLABLE | 未提供 | 内容 · 哈希值 <br>INFERRED |
| content_type | — | 0 | 11 | STRING | NULLABLE | 未提供 | 内容 · 类型 <br>INFERRED |
| decoded_contenthash | — | 0 | 10 | RECORD | NULLABLE | 未提供 | 已解码 · contenthash（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| decoded_contenthash.content_type | decoded_contenthash | 1 | 2 | STRING | NULLABLE | 未提供 | 内容 · 类型 <br>INFERRED |
| decoded_contenthash.decoded | decoded_contenthash | 1 | 1 | STRING | NULLABLE | 未提供 | 已解码 <br>INFERRED |
| log_index | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 日志的索引 <br>INFERRED |
| node | — | 0 | 7 | STRING | NULLABLE | 未提供 | `node` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| raw_contenthash | — | 0 | 9 | STRING | NULLABLE | 未提供 | 原始 · contenthash（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| transaction_hash | — | 0 | 1 | STRING | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |

#### _decoded_resolver_InterfaceChanged

<!-- atlas-table "web3-publicgoods.ens._decoded_resolver_InterfaceChanged" -->

`TABLE` · 粒度 包含 transaction_hash、block_number、address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 6 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| block_hash | — | 0 | 4 | STRING | NULLABLE | 未提供 | 区块哈希 <br>INFERRED |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| implementer | — | 0 | 9 | STRING | NULLABLE | 未提供 | `implementer` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| interfaceID | — | 0 | 8 | STRING | NULLABLE | 未提供 | interface · 标识（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| log_index | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 日志的索引 <br>INFERRED |
| node | — | 0 | 7 | STRING | NULLABLE | 未提供 | `node` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| transaction_hash | — | 0 | 1 | STRING | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |

#### _decoded_resolver_NameChanged

<!-- atlas-table "web3-publicgoods.ens._decoded_resolver_NameChanged" -->

`TABLE` · 粒度 包含 transaction_hash、block_number、address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 6 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| block_hash | — | 0 | 4 | STRING | NULLABLE | 未提供 | 区块哈希 <br>INFERRED |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| domain_name | — | 0 | 8 | STRING | NULLABLE | 未提供 | domain · 名称（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| log_index | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 日志的索引 <br>INFERRED |
| node | — | 0 | 7 | STRING | NULLABLE | 未提供 | `node` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| transaction_hash | — | 0 | 1 | STRING | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |

#### _decoded_resolver_PubkeyChanged

<!-- atlas-table "web3-publicgoods.ens._decoded_resolver_PubkeyChanged" -->

`TABLE` · 粒度 包含 transaction_hash、block_number、address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 6 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| block_hash | — | 0 | 4 | STRING | NULLABLE | 未提供 | 区块哈希 <br>INFERRED |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| log_index | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 日志的索引 <br>INFERRED |
| node | — | 0 | 7 | STRING | NULLABLE | 未提供 | `node` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| transaction_hash | — | 0 | 1 | STRING | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |
| x | — | 0 | 8 | STRING | NULLABLE | 未提供 | `x` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| y | — | 0 | 9 | STRING | NULLABLE | 未提供 | `y` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |

#### _decoded_resolver_TextChanged_v3

<!-- atlas-table "web3-publicgoods.ens._decoded_resolver_TextChanged_v3" -->

`TABLE` · 粒度 包含 transaction_hash、block_number、address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 6 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| block_hash | — | 0 | 4 | STRING | NULLABLE | 未提供 | 区块哈希 <br>INFERRED |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| indexedKey | — | 0 | 8 | STRING | NULLABLE | 未提供 | indexed · 键（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| log_index | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 日志的索引 <br>INFERRED |
| node | — | 0 | 7 | STRING | NULLABLE | 未提供 | `node` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| text_key | — | 0 | 9 | STRING | NULLABLE | 未提供 | text · 键（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| transaction_hash | — | 0 | 1 | STRING | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |
| version | — | 0 | 10 | STRING | NULLABLE | 未提供 | 版本 <br>INFERRED |

#### _decoded_resolver_TextChanged_v4

<!-- atlas-table "web3-publicgoods.ens._decoded_resolver_TextChanged_v4" -->

`TABLE` · 粒度 包含 transaction_hash、block_number、address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 6 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| block_hash | — | 0 | 4 | STRING | NULLABLE | 未提供 | 区块哈希 <br>INFERRED |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| indexedKey | — | 0 | 8 | STRING | NULLABLE | 未提供 | indexed · 键（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| log_index | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 日志的索引 <br>INFERRED |
| node | — | 0 | 7 | STRING | NULLABLE | 未提供 | `node` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| text_key | — | 0 | 9 | STRING | NULLABLE | 未提供 | text · 键（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| text_value | — | 0 | 10 | STRING | NULLABLE | 未提供 | text · 值（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| transaction_hash | — | 0 | 1 | STRING | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |
| version | — | 0 | 11 | STRING | NULLABLE | 未提供 | 版本 <br>INFERRED |

#### _decoded_resolver_VersionChanged

<!-- atlas-table "web3-publicgoods.ens._decoded_resolver_VersionChanged" -->

`TABLE` · 粒度 包含 transaction_hash、block_number、address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 6 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| block_hash | — | 0 | 4 | STRING | NULLABLE | 未提供 | 区块哈希 <br>INFERRED |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| log_index | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 日志的索引 <br>INFERRED |
| newVersion | — | 0 | 8 | INTEGER | NULLABLE | 未提供 | new · 版本（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| node | — | 0 | 7 | STRING | NULLABLE | 未提供 | `node` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| transaction_hash | — | 0 | 1 | STRING | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |

#### _historical_reverse_traces

<!-- atlas-table "web3-publicgoods.ens._historical_reverse_traces" -->

`TABLE` · 粒度 包含 transaction_hash、block_number 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_number | — | 0 | 1 | INTEGER | NULLABLE | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 2 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| domain_name | — | 0 | 6 | STRING | NULLABLE | 未提供 | domain · 名称（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| node | — | 0 | 5 | STRING | NULLABLE | 未提供 | `node` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| resolver_address | — | 0 | 4 | STRING | NULLABLE | 未提供 | resolver · 地址（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| source | — | 0 | 7 | STRING | NULLABLE | 未提供 | 来源 <br>INFERRED |
| transaction_hash | — | 0 | 3 | STRING | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |

#### _raw_base_registrar_events

<!-- atlas-table "web3-publicgoods.ens._raw_base_registrar_events" -->

`TABLE` · 粒度 包含 transaction_hash、block_number、address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 7 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| block_hash | — | 0 | 1 | STRING | NULLABLE | 未提供 | 区块哈希 <br>INFERRED |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| data | — | 0 | 8 | STRING | NULLABLE | 未提供 | 数据 <br>INFERRED |
| log_index | — | 0 | 6 | INTEGER | NULLABLE | 未提供 | 日志的索引 <br>INFERRED |
| topics | — | 0 | 9 | STRING | REPEATED | 未提供 | 主题 <br>INFERRED |
| transaction_hash | — | 0 | 4 | STRING | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |
| transaction_index | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 交易在区块中的索引 <br>INFERRED |

#### _raw_controller_events

<!-- atlas-table "web3-publicgoods.ens._raw_controller_events" -->

`TABLE` · 粒度 包含 transaction_hash、block_number、address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 7 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| block_hash | — | 0 | 1 | STRING | NULLABLE | 未提供 | 区块哈希 <br>INFERRED |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| data | — | 0 | 8 | STRING | NULLABLE | 未提供 | 数据 <br>INFERRED |
| log_index | — | 0 | 6 | INTEGER | NULLABLE | 未提供 | 日志的索引 <br>INFERRED |
| topics | — | 0 | 9 | STRING | REPEATED | 未提供 | 主题 <br>INFERRED |
| transaction_hash | — | 0 | 4 | STRING | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |
| transaction_index | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 交易在区块中的索引 <br>INFERRED |

#### _raw_name_wrapper_events

<!-- atlas-table "web3-publicgoods.ens._raw_name_wrapper_events" -->

`TABLE` · 粒度 包含 transaction_hash、block_number、address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 7 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| block_hash | — | 0 | 1 | STRING | NULLABLE | 未提供 | 区块哈希 <br>INFERRED |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| data | — | 0 | 8 | STRING | NULLABLE | 未提供 | 数据 <br>INFERRED |
| log_index | — | 0 | 6 | INTEGER | NULLABLE | 未提供 | 日志的索引 <br>INFERRED |
| topics | — | 0 | 9 | STRING | REPEATED | 未提供 | 主题 <br>INFERRED |
| transaction_hash | — | 0 | 4 | STRING | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |
| transaction_index | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 交易在区块中的索引 <br>INFERRED |

#### _raw_registrar_events

<!-- atlas-table "web3-publicgoods.ens._raw_registrar_events" -->

`TABLE` · 粒度 包含 transaction_hash、block_number、address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 7 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| block_hash | — | 0 | 1 | STRING | NULLABLE | 未提供 | 区块哈希 <br>INFERRED |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| data | — | 0 | 8 | STRING | NULLABLE | 未提供 | 数据 <br>INFERRED |
| log_index | — | 0 | 6 | INTEGER | NULLABLE | 未提供 | 日志的索引 <br>INFERRED |
| topics | — | 0 | 9 | STRING | REPEATED | 未提供 | 主题 <br>INFERRED |
| transaction_hash | — | 0 | 4 | STRING | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |
| transaction_index | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 交易在区块中的索引 <br>INFERRED |

#### _raw_registry_events

<!-- atlas-table "web3-publicgoods.ens._raw_registry_events" -->

`TABLE` · 粒度 包含 transaction_hash、block_number、address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 7 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| block_hash | — | 0 | 1 | STRING | NULLABLE | 未提供 | 区块哈希 <br>INFERRED |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| data | — | 0 | 8 | STRING | NULLABLE | 未提供 | 数据 <br>INFERRED |
| log_index | — | 0 | 6 | INTEGER | NULLABLE | 未提供 | 日志的索引 <br>INFERRED |
| topics | — | 0 | 9 | STRING | REPEATED | 未提供 | 主题 <br>INFERRED |
| transaction_hash | — | 0 | 4 | STRING | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |
| transaction_index | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 交易在区块中的索引 <br>INFERRED |

#### _raw_resolver_events

<!-- atlas-table "web3-publicgoods.ens._raw_resolver_events" -->

`TABLE` · 粒度 包含 transaction_hash、block_number、address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 7 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| block_hash | — | 0 | 1 | STRING | NULLABLE | 未提供 | 区块哈希 <br>INFERRED |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| data | — | 0 | 8 | STRING | NULLABLE | 未提供 | 数据 <br>INFERRED |
| log_index | — | 0 | 6 | INTEGER | NULLABLE | 未提供 | 日志的索引 <br>INFERRED |
| topics | — | 0 | 9 | STRING | REPEATED | 未提供 | 主题 <br>INFERRED |
| transaction_hash | — | 0 | 4 | STRING | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |
| transaction_index | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 交易在区块中的索引 <br>INFERRED |

#### _resolvers_stats

<!-- atlas-table "web3-publicgoods.ens._resolvers_stats" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| nodes_with_contenthash | — | 0 | 7 | INTEGER | NULLABLE | 未提供 | `nodes_with_contenthash` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| nodes_with_decoded_contenthash | — | 0 | 9 | INTEGER | NULLABLE | 未提供 | nodes · with · 已解码 · contenthash（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| nodes_with_eth_address | — | 0 | 4 | INTEGER | NULLABLE | 未提供 | nodes · with · eth · 地址（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| nodes_with_ipfs_content | — | 0 | 10 | INTEGER | NULLABLE | 未提供 | nodes · with · ipfs · 内容（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| nodes_with_ipns_content | — | 0 | 11 | INTEGER | NULLABLE | 未提供 | nodes · with · ipns · 内容（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| nodes_with_multichain_addresses | — | 0 | 6 | INTEGER | NULLABLE | 未提供 | nodes · with · multichain · 地址（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| nodes_with_raw_contenthash | — | 0 | 8 | INTEGER | NULLABLE | 未提供 | nodes · with · 原始 · contenthash（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| nodes_with_reverse_name | — | 0 | 13 | INTEGER | NULLABLE | 未提供 | nodes · with · reverse · 名称（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| nodes_with_swarm_content | — | 0 | 12 | INTEGER | NULLABLE | 未提供 | nodes · with · swarm · 内容（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| nodes_with_text_records | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | `nodes_with_text_records` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| stats_generated_at | — | 0 | 14 | TIMESTAMP | NULLABLE | 未提供 | stats · generated · 发生时间（TIMESTAMP）；部分术语和业务口径待核验。 <br>INFERRED |
| total_resolver_records | — | 0 | 1 | INTEGER | NULLABLE | 未提供 | 总计 · resolver · records（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| unique_nodes | — | 0 | 3 | INTEGER | NULLABLE | 未提供 | `unique_nodes` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| unique_resolver_addresses | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | unique · resolver · 地址（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |

#### _state_effective_owners

<!-- atlas-table "web3-publicgoods.ens._state_effective_owners" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| effective_owner | — | 0 | 5 | STRING | NULLABLE | 未提供 | 实际生效 · 所有者 <br>INFERRED |
| is_wrapped | — | 0 | 4 | BOOLEAN | NULLABLE | 未提供 | 是否 · wrapped（BOOLEAN）；部分术语和业务口径待核验。 <br>INFERRED |
| node | — | 0 | 1 | STRING | NULLABLE | 未提供 | `node` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| registry_owner | — | 0 | 2 | STRING | NULLABLE | 未提供 | registry · 所有者（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| wrapper_owner | — | 0 | 3 | STRING | NULLABLE | 未提供 | wrapper · 所有者（STRING）；部分术语和业务口径待核验。 <br>INFERRED |

#### _state_name_wrapper_owners

<!-- atlas-table "web3-publicgoods.ens._state_name_wrapper_owners" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| is_wrapped | — | 0 | 3 | BOOLEAN | NULLABLE | 未提供 | 是否 · wrapped（BOOLEAN）；部分术语和业务口径待核验。 <br>INFERRED |
| last_transfer_block | — | 0 | 4 | INTEGER | NULLABLE | 未提供 | 最近一次 · 转账 · 区块 <br>INFERRED |
| last_transfer_timestamp | — | 0 | 5 | TIMESTAMP | NULLABLE | 未提供 | 最近一次 · 转账 · 时间戳 <br>INFERRED |
| node | — | 0 | 1 | STRING | NULLABLE | 未提供 | `node` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| owner | — | 0 | 2 | STRING | NULLABLE | 未提供 | 所有者 <br>INFERRED |

#### _state_registry_labels

<!-- atlas-table "web3-publicgoods.ens._state_registry_labels" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| creation_block | — | 0 | 6 | INTEGER | NULLABLE | 未提供 | creation · 区块（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| creation_timestamp | — | 0 | 5 | TIMESTAMP | NULLABLE | 未提供 | creation · 时间戳（TIMESTAMP）；部分术语和业务口径待核验。 <br>INFERRED |
| creation_tx | — | 0 | 7 | STRING | NULLABLE | 未提供 | creation · 交易（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| creator | — | 0 | 4 | STRING | NULLABLE | 未提供 | `creator` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| labelHash | — | 0 | 3 | STRING | NULLABLE | 未提供 | label · 哈希值（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| node | — | 0 | 1 | STRING | NULLABLE | 未提供 | `node` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| parent_node | — | 0 | 2 | STRING | NULLABLE | 未提供 | 父级 · node（STRING）；部分术语和业务口径待核验。 <br>INFERRED |

#### _state_registry_owners

<!-- atlas-table "web3-publicgoods.ens._state_registry_owners" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| last_updated_block | — | 0 | 4 | INTEGER | NULLABLE | 未提供 | 最近一次 · 更新 · 区块 <br>INFERRED |
| last_updated_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | 未提供 | 最近一次 · 更新 · 时间戳 <br>INFERRED |
| last_updated_tx | — | 0 | 5 | STRING | NULLABLE | 未提供 | 最近一次 · 更新 · 交易 <br>INFERRED |
| node | — | 0 | 1 | STRING | NULLABLE | 未提供 | `node` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| owner | — | 0 | 2 | STRING | NULLABLE | 未提供 | 所有者 <br>INFERRED |

#### _state_registry_resolvers

<!-- atlas-table "web3-publicgoods.ens._state_registry_resolvers" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| last_updated_block | — | 0 | 4 | INTEGER | NULLABLE | 未提供 | 最近一次 · 更新 · 区块 <br>INFERRED |
| last_updated_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | 未提供 | 最近一次 · 更新 · 时间戳 <br>INFERRED |
| last_updated_tx | — | 0 | 5 | STRING | NULLABLE | 未提供 | 最近一次 · 更新 · 交易 <br>INFERRED |
| node | — | 0 | 1 | STRING | NULLABLE | 未提供 | `node` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| resolver | — | 0 | 2 | STRING | NULLABLE | 未提供 | `resolver` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |

#### _state_resolver_abi

<!-- atlas-table "web3-publicgoods.ens._state_resolver_abi" -->

`TABLE` · 粒度 包含 address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| abi_types | — | 0 | 3 | RECORD | REPEATED | 未提供 | `abi_types` 字段（RECORD，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| abi_types.abi_contentType | abi_types | 1 | 1 | STRING | NULLABLE | 未提供 | abi · 内容 · 类型（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| abi_types.block_number | abi_types | 1 | 3 | INTEGER | NULLABLE | 未提供 | 区块编号 <br>INFERRED |
| abi_types.block_timestamp | abi_types | 1 | 2 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| abi_types.transaction_hash | abi_types | 1 | 4 | STRING | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |
| address | — | 0 | 1 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| last_updated_block | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 最近一次 · 更新 · 区块 <br>INFERRED |
| last_updated_timestamp | — | 0 | 4 | TIMESTAMP | NULLABLE | 未提供 | 最近一次 · 更新 · 时间戳 <br>INFERRED |
| node | — | 0 | 2 | STRING | NULLABLE | 未提供 | `node` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |

#### _state_resolver_authorizations

<!-- atlas-table "web3-publicgoods.ens._state_resolver_authorizations" -->

`TABLE` · 粒度 包含 address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 1 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| authorized_targets | — | 0 | 4 | STRING | REPEATED | 未提供 | 已授权 · targets（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| last_updated_block | — | 0 | 6 | INTEGER | NULLABLE | 未提供 | 最近一次 · 更新 · 区块 <br>INFERRED |
| last_updated_timestamp | — | 0 | 5 | TIMESTAMP | NULLABLE | 未提供 | 最近一次 · 更新 · 时间戳 <br>INFERRED |
| node | — | 0 | 2 | STRING | NULLABLE | 未提供 | `node` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| owner | — | 0 | 3 | STRING | NULLABLE | 未提供 | 所有者 <br>INFERRED |

#### _state_resolver_contenthashes

<!-- atlas-table "web3-publicgoods.ens._state_resolver_contenthashes" -->

`TABLE` · 粒度 包含 address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 1 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| contenthash | — | 0 | 3 | STRING | NULLABLE | 未提供 | `contenthash` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| last_updated_block | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 最近一次 · 更新 · 区块 <br>INFERRED |
| last_updated_timestamp | — | 0 | 4 | TIMESTAMP | NULLABLE | 未提供 | 最近一次 · 更新 · 时间戳 <br>INFERRED |
| last_updated_tx | — | 0 | 6 | STRING | NULLABLE | 未提供 | 最近一次 · 更新 · 交易 <br>INFERRED |
| node | — | 0 | 2 | STRING | NULLABLE | 未提供 | `node` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |

#### _state_resolver_eth_addresses

<!-- atlas-table "web3-publicgoods.ens._state_resolver_eth_addresses" -->

`TABLE` · 粒度 包含 address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| addr | — | 0 | 3 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| address | — | 0 | 1 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| last_updated_block | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 最近一次 · 更新 · 区块 <br>INFERRED |
| last_updated_timestamp | — | 0 | 4 | TIMESTAMP | NULLABLE | 未提供 | 最近一次 · 更新 · 时间戳 <br>INFERRED |
| last_updated_tx | — | 0 | 6 | STRING | NULLABLE | 未提供 | 最近一次 · 更新 · 交易 <br>INFERRED |
| node | — | 0 | 2 | STRING | NULLABLE | 未提供 | `node` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |

#### _state_resolver_interfaces

<!-- atlas-table "web3-publicgoods.ens._state_resolver_interfaces" -->

`TABLE` · 粒度 包含 address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 1 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| interfaces | — | 0 | 3 | RECORD | REPEATED | 未提供 | `interfaces` 字段（RECORD，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| interfaces.implementer | interfaces | 1 | 2 | STRING | NULLABLE | 未提供 | `implementer` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| interfaces.interfaceID | interfaces | 1 | 1 | STRING | NULLABLE | 未提供 | interface · 标识（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| last_updated_block | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 最近一次 · 更新 · 区块 <br>INFERRED |
| last_updated_timestamp | — | 0 | 4 | TIMESTAMP | NULLABLE | 未提供 | 最近一次 · 更新 · 时间戳 <br>INFERRED |
| node | — | 0 | 2 | STRING | NULLABLE | 未提供 | `node` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |

#### _state_resolver_pubkeys

<!-- atlas-table "web3-publicgoods.ens._state_resolver_pubkeys" -->

`TABLE` · 粒度 包含 address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 1 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| last_updated_block | — | 0 | 6 | INTEGER | NULLABLE | 未提供 | 最近一次 · 更新 · 区块 <br>INFERRED |
| last_updated_timestamp | — | 0 | 5 | TIMESTAMP | NULLABLE | 未提供 | 最近一次 · 更新 · 时间戳 <br>INFERRED |
| last_updated_tx | — | 0 | 7 | STRING | NULLABLE | 未提供 | 最近一次 · 更新 · 交易 <br>INFERRED |
| node | — | 0 | 2 | STRING | NULLABLE | 未提供 | `node` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| pubkey_x | — | 0 | 3 | STRING | NULLABLE | 未提供 | 公钥 · x（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| pubkey_y | — | 0 | 4 | STRING | NULLABLE | 未提供 | 公钥 · y（STRING）；部分术语和业务口径待核验。 <br>INFERRED |

#### _state_resolver_reverse_names

<!-- atlas-table "web3-publicgoods.ens._state_resolver_reverse_names" -->

`TABLE` · 粒度 包含 address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 1 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| last_updated_block | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 最近一次 · 更新 · 区块 <br>INFERRED |
| last_updated_timestamp | — | 0 | 4 | TIMESTAMP | NULLABLE | 未提供 | 最近一次 · 更新 · 时间戳 <br>INFERRED |
| last_updated_tx | — | 0 | 6 | STRING | NULLABLE | 未提供 | 最近一次 · 更新 · 交易 <br>INFERRED |
| node | — | 0 | 2 | STRING | NULLABLE | 未提供 | `node` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| reverseName | — | 0 | 3 | STRING | NULLABLE | 未提供 | reverse · 名称（STRING）；部分术语和业务口径待核验。 <br>INFERRED |

#### _test_v1_full

<!-- atlas-table "web3-publicgoods.ens._test_v1_full" -->

`TABLE` · 粒度 包含 transaction_hash、block_number、address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 5 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| base_cost | — | 0 | 10 | BIGNUMERIC | NULLABLE | 未提供 | 基础 · cost（BIGNUMERIC）；部分术语和业务口径待核验。 <br>INFERRED |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 1 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| cost | — | 0 | 9 | BIGNUMERIC | NULLABLE | 未提供 | `cost` 字段（BIGNUMERIC，单值）；中文业务含义待核验。 <br>UNKNOWN |
| expires | — | 0 | 12 | INTEGER | NULLABLE | 未提供 | `expires` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| label | — | 0 | 6 | STRING | NULLABLE | 未提供 | `label` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| log_index | — | 0 | 3 | INTEGER | NULLABLE | 未提供 | 日志的索引 <br>INFERRED |
| name | — | 0 | 8 | STRING | NULLABLE | 未提供 | 名称 <br>INFERRED |
| owner | — | 0 | 7 | STRING | NULLABLE | 未提供 | 所有者 <br>INFERRED |
| premium | — | 0 | 11 | BIGNUMERIC | NULLABLE | 未提供 | `premium` 字段（BIGNUMERIC，单值）；中文业务含义待核验。 <br>UNKNOWN |
| referrer | — | 0 | 13 | STRING | NULLABLE | 未提供 | `referrer` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| transaction_hash | — | 0 | 4 | STRING | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |

#### _test_v1_registered

<!-- atlas-table "web3-publicgoods.ens._test_v1_registered" -->

`TABLE` · 粒度 包含 transaction_hash、block_number、address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 5 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| base_cost | — | 0 | 10 | BIGNUMERIC | NULLABLE | 未提供 | 基础 · cost（BIGNUMERIC）；部分术语和业务口径待核验。 <br>INFERRED |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 1 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| cost | — | 0 | 9 | BIGNUMERIC | NULLABLE | 未提供 | `cost` 字段（BIGNUMERIC，单值）；中文业务含义待核验。 <br>UNKNOWN |
| expires | — | 0 | 12 | INTEGER | NULLABLE | 未提供 | `expires` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| label | — | 0 | 6 | STRING | NULLABLE | 未提供 | `label` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| log_index | — | 0 | 3 | INTEGER | NULLABLE | 未提供 | 日志的索引 <br>INFERRED |
| name | — | 0 | 8 | STRING | NULLABLE | 未提供 | 名称 <br>INFERRED |
| owner | — | 0 | 7 | STRING | NULLABLE | 未提供 | 所有者 <br>INFERRED |
| premium | — | 0 | 11 | BIGNUMERIC | NULLABLE | 未提供 | `premium` 字段（BIGNUMERIC，单值）；中文业务含义待核验。 <br>UNKNOWN |
| referrer | — | 0 | 13 | STRING | NULLABLE | 未提供 | `referrer` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| transaction_hash | — | 0 | 4 | STRING | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |

#### _test_v4_registered

<!-- atlas-table "web3-publicgoods.ens._test_v4_registered" -->

`TABLE` · 粒度 包含 transaction_hash、block_number、address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 5 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| base_cost | — | 0 | 10 | BIGNUMERIC | NULLABLE | 未提供 | 基础 · cost（BIGNUMERIC）；部分术语和业务口径待核验。 <br>INFERRED |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 1 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| cost | — | 0 | 9 | BIGNUMERIC | NULLABLE | 未提供 | `cost` 字段（BIGNUMERIC，单值）；中文业务含义待核验。 <br>UNKNOWN |
| expires | — | 0 | 12 | INTEGER | NULLABLE | 未提供 | `expires` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| label | — | 0 | 6 | STRING | NULLABLE | 未提供 | `label` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| log_index | — | 0 | 3 | INTEGER | NULLABLE | 未提供 | 日志的索引 <br>INFERRED |
| name | — | 0 | 8 | STRING | NULLABLE | 未提供 | 名称 <br>INFERRED |
| owner | — | 0 | 7 | STRING | NULLABLE | 未提供 | 所有者 <br>INFERRED |
| premium | — | 0 | 11 | BIGNUMERIC | NULLABLE | 未提供 | `premium` 字段（BIGNUMERIC，单值）；中文业务含义待核验。 <br>UNKNOWN |
| referrer | — | 0 | 13 | STRING | NULLABLE | 未提供 | `referrer` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| transaction_hash | — | 0 | 4 | STRING | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |

#### _test_v5_registered

<!-- atlas-table "web3-publicgoods.ens._test_v5_registered" -->

`TABLE` · 粒度 包含 transaction_hash、block_number、address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 5 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| base_cost | — | 0 | 10 | BIGNUMERIC | NULLABLE | 未提供 | 基础 · cost（BIGNUMERIC）；部分术语和业务口径待核验。 <br>INFERRED |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 1 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| cost | — | 0 | 9 | BIGNUMERIC | NULLABLE | 未提供 | `cost` 字段（BIGNUMERIC，单值）；中文业务含义待核验。 <br>UNKNOWN |
| expires | — | 0 | 12 | INTEGER | NULLABLE | 未提供 | `expires` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| label | — | 0 | 6 | STRING | NULLABLE | 未提供 | `label` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| log_index | — | 0 | 3 | INTEGER | NULLABLE | 未提供 | 日志的索引 <br>INFERRED |
| name | — | 0 | 8 | STRING | NULLABLE | 未提供 | 名称 <br>INFERRED |
| owner | — | 0 | 7 | STRING | NULLABLE | 未提供 | 所有者 <br>INFERRED |
| premium | — | 0 | 11 | BIGNUMERIC | NULLABLE | 未提供 | `premium` 字段（BIGNUMERIC，单值）；中文业务含义待核验。 <br>UNKNOWN |
| referrer | — | 0 | 13 | STRING | NULLABLE | 未提供 | `referrer` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| transaction_hash | — | 0 | 4 | STRING | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |

#### _tmp_registration_sample

<!-- atlas-table "web3-publicgoods.ens._tmp_registration_sample" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| expiryDate | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | expiry · 日期（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| label | — | 0 | 2 | STRING | NULLABLE | 未提供 | `label` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| labelhash | — | 0 | 3 | FLOAT | NULLABLE | 未提供 | `labelhash` 字段（FLOAT，单值）；中文业务含义待核验。 <br>UNKNOWN |
| name | — | 0 | 1 | STRING | NULLABLE | 未提供 | 名称 <br>INFERRED |
| registrant | — | 0 | 4 | FLOAT | NULLABLE | 未提供 | `registrant` 字段（FLOAT，单值）；中文业务含义待核验。 <br>UNKNOWN |
| registrationDate | — | 0 | 6 | INTEGER | NULLABLE | 未提供 | registration · 日期（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |

#### historical_vickrey_registrations

<!-- atlas-table "web3-publicgoods.ens.historical_vickrey_registrations" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 labelhash。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| finalize_tx | — | 0 | 7 | STRING | NULLABLE | 未提供 | finalize · 交易（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| finalized_at | — | 0 | 6 | TIMESTAMP | NULLABLE | 未提供 | 已最终确定 · 发生时间 <br>INFERRED |
| label | — | 0 | 2 | STRING | NULLABLE | 未提供 | `label` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| labelhash | — | 0 | 1 | STRING | NULLABLE | 未提供 | `labelhash` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| log_index | — | 0 | 8 | INTEGER | NULLABLE | 未提供 | 日志的索引 <br>INFERRED |
| owner | — | 0 | 3 | STRING | NULLABLE | 未提供 | 所有者 <br>INFERRED |
| registration_date | — | 0 | 4 | TIMESTAMP | NULLABLE | 未提供 | registration · 日期（TIMESTAMP）；部分术语和业务口径待核验。 <br>INFERRED |
| value_wei | — | 0 | 5 | BIGNUMERIC | NULLABLE | 未提供 | 值 · wei（BIGNUMERIC）；部分术语和业务口径待核验。 <br>INFERRED |

#### labels

<!-- atlas-table "web3-publicgoods.ens.labels" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 This table stores the association between human-readable labels and their hashed representations. It serves as a lookup for resolving names within the Ethereum Name Service. The table facilitates the process of translating names into a format suitable for on-chain storage and retrieval. It is a core component for name resolution.。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| label | — | 0 | 2 | STRING | NULLABLE | Human-readable label. | `label` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| labelHash | — | 0 | 1 | BYTES | NULLABLE | Hashed representation of a label. | label · 哈希值（BYTES）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |

#### registration_periods

<!-- atlas-table "web3-publicgoods.ens.registration_periods" -->

`TABLE` · 粒度 包含 transaction_hash 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| base_cost_usd | — | 0 | 11 | FLOAT | NULLABLE | 未提供 | 基础 · cost · usd（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| base_cost_usd_per_year | — | 0 | 10 | FLOAT | NULLABLE | 未提供 | 基础 · cost · usd · 每 · year（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| cost | — | 0 | 6 | FLOAT | NULLABLE | 未提供 | `cost` 字段（FLOAT，单值）；中文业务含义待核验。 <br>UNKNOWN |
| duration_years | — | 0 | 9 | FLOAT | NULLABLE | 未提供 | 持续时长 · years（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| end_time | — | 0 | 5 | TIMESTAMP | NULLABLE | 未提供 | end · 时间（TIMESTAMP）；部分术语和业务口径待核验。 <br>INFERRED |
| eth_usd_rate | — | 0 | 12 | FLOAT | NULLABLE | 未提供 | `eth_usd_rate` 字段（FLOAT，单值）；中文业务含义待核验。 <br>UNKNOWN |
| event | — | 0 | 7 | STRING | NULLABLE | 未提供 | 事件 <br>INFERRED |
| event_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | 未提供 | 事件 · 时间戳 <br>INFERRED |
| label | — | 0 | 2 | STRING | NULLABLE | 未提供 | `label` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| labelhash | — | 0 | 1 | STRING | NULLABLE | 未提供 | `labelhash` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| premium | — | 0 | 13 | FLOAT | NULLABLE | 未提供 | `premium` 字段（FLOAT，单值）；中文业务含义待核验。 <br>UNKNOWN |
| premium_usd | — | 0 | 14 | FLOAT | NULLABLE | 未提供 | `premium_usd` 字段（FLOAT，单值）；中文业务含义待核验。 <br>UNKNOWN |
| start_time | — | 0 | 4 | TIMESTAMP | NULLABLE | 未提供 | start · 时间（TIMESTAMP）；部分术语和业务口径待核验。 <br>INFERRED |
| transaction_hash | — | 0 | 8 | STRING | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |

#### registration_periods_with_history

<!-- atlas-table "web3-publicgoods.ens.registration_periods_with_history" -->

`VIEW` · 粒度 包含 transaction_hash 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| base_cost_usd | — | 0 | 11 | FLOAT | NULLABLE | 未提供 | 基础 · cost · usd（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| base_cost_usd_per_year | — | 0 | 10 | FLOAT | NULLABLE | 未提供 | 基础 · cost · usd · 每 · year（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| cost | — | 0 | 6 | FLOAT | NULLABLE | 未提供 | `cost` 字段（FLOAT，单值）；中文业务含义待核验。 <br>UNKNOWN |
| duration_years | — | 0 | 9 | FLOAT | NULLABLE | 未提供 | 持续时长 · years（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| end_time | — | 0 | 5 | TIMESTAMP | NULLABLE | 未提供 | end · 时间（TIMESTAMP）；部分术语和业务口径待核验。 <br>INFERRED |
| eth_usd_rate | — | 0 | 12 | FLOAT | NULLABLE | 未提供 | `eth_usd_rate` 字段（FLOAT，单值）；中文业务含义待核验。 <br>UNKNOWN |
| event | — | 0 | 7 | STRING | NULLABLE | 未提供 | 事件 <br>INFERRED |
| event_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | 未提供 | 事件 · 时间戳 <br>INFERRED |
| label | — | 0 | 2 | STRING | NULLABLE | 未提供 | `label` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| labelhash | — | 0 | 1 | STRING | NULLABLE | 未提供 | `labelhash` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| premium | — | 0 | 13 | FLOAT | NULLABLE | 未提供 | `premium` 字段（FLOAT，单值）；中文业务含义待核验。 <br>UNKNOWN |
| premium_usd | — | 0 | 14 | FLOAT | NULLABLE | 未提供 | `premium_usd` 字段（FLOAT，单值）；中文业务含义待核验。 <br>UNKNOWN |
| start_time | — | 0 | 4 | TIMESTAMP | NULLABLE | 未提供 | start · 时间（TIMESTAMP）；部分术语和业务口径待核验。 <br>INFERRED |
| transaction_hash | — | 0 | 8 | STRING | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |

#### registry

<!-- atlas-table "web3-publicgoods.ens.registry" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| labelHash | — | 0 | 2 | STRING | NULLABLE | 未提供 | label · 哈希值（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| name | — | 0 | 6 | STRING | NULLABLE | 未提供 | 名称 <br>INFERRED |
| node | — | 0 | 1 | STRING | NULLABLE | 未提供 | `node` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| owner | — | 0 | 4 | STRING | NULLABLE | 未提供 | 所有者 <br>INFERRED |
| parentNode | — | 0 | 3 | STRING | NULLABLE | 未提供 | 父级 · node（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| resolver | — | 0 | 5 | STRING | NULLABLE | 未提供 | `resolver` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |

#### resolutions

<!-- atlas-table "web3-publicgoods.ens.resolutions" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| addr | — | 0 | 3 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| addresses | — | 0 | 5 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| name | — | 0 | 2 | STRING | NULLABLE | 未提供 | 名称 <br>INFERRED |
| node | — | 0 | 1 | STRING | NULLABLE | 未提供 | `node` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| texts | — | 0 | 4 | STRING | NULLABLE | 未提供 | `texts` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |

#### resolvers

<!-- atlas-table "web3-publicgoods.ens.resolvers" -->

`TABLE` · 粒度 包含 address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| addr | — | 0 | 3 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| address | — | 0 | 1 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| addresses | — | 0 | 6 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| content_type | — | 0 | 10 | STRING | NULLABLE | 未提供 | 内容 · 类型 <br>INFERRED |
| contenthash | — | 0 | 7 | STRING | NULLABLE | 未提供 | `contenthash` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| decoded_contenthash | — | 0 | 9 | RECORD | NULLABLE | 未提供 | 已解码 · contenthash（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| decoded_contenthash.content_type | decoded_contenthash | 1 | 2 | STRING | NULLABLE | 未提供 | 内容 · 类型 <br>INFERRED |
| decoded_contenthash.decoded | decoded_contenthash | 1 | 1 | STRING | NULLABLE | 未提供 | 已解码 <br>INFERRED |
| node | — | 0 | 2 | STRING | NULLABLE | 未提供 | `node` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| raw_contenthash | — | 0 | 8 | STRING | NULLABLE | 未提供 | 原始 · contenthash（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| reverseName | — | 0 | 11 | STRING | NULLABLE | 未提供 | reverse · 名称（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| text_records | — | 0 | 4 | RECORD | REPEATED | 未提供 | `text_records` 字段（RECORD，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| text_records.key | text_records | 1 | 1 | STRING | NULLABLE | 未提供 | 键 <br>INFERRED |
| text_records.value | text_records | 1 | 2 | STRING | NULLABLE | 未提供 | 值 <br>INFERRED |
| texts | — | 0 | 5 | STRING | NULLABLE | 未提供 | `texts` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |

#### resolvers_clustered

<!-- atlas-table "web3-publicgoods.ens.resolvers_clustered" -->

`TABLE` · 粒度 包含 address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 address, node。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| addr | — | 0 | 3 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| address | — | 0 | 1 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| addresses | — | 0 | 6 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| content_type | — | 0 | 10 | STRING | NULLABLE | 未提供 | 内容 · 类型 <br>INFERRED |
| contenthash | — | 0 | 7 | STRING | NULLABLE | 未提供 | `contenthash` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| decoded_contenthash | — | 0 | 9 | RECORD | NULLABLE | 未提供 | 已解码 · contenthash（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| decoded_contenthash.content_type | decoded_contenthash | 1 | 2 | STRING | NULLABLE | 未提供 | 内容 · 类型 <br>INFERRED |
| decoded_contenthash.decoded | decoded_contenthash | 1 | 1 | STRING | NULLABLE | 未提供 | 已解码 <br>INFERRED |
| node | — | 0 | 2 | STRING | NULLABLE | 未提供 | `node` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| raw_contenthash | — | 0 | 8 | STRING | NULLABLE | 未提供 | 原始 · contenthash（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| reverseName | — | 0 | 11 | STRING | NULLABLE | 未提供 | reverse · 名称（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| text_records | — | 0 | 4 | RECORD | REPEATED | 未提供 | `text_records` 字段（RECORD，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| text_records.key | text_records | 1 | 1 | STRING | NULLABLE | 未提供 | 键 <br>INFERRED |
| text_records.value | text_records | 1 | 2 | STRING | NULLABLE | 未提供 | 值 <br>INFERRED |
| texts | — | 0 | 5 | STRING | NULLABLE | 未提供 | `texts` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |

#### resolvers_extended

<!-- atlas-table "web3-publicgoods.ens.resolvers_extended" -->

`VIEW` · 粒度 包含 address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| addr | — | 0 | 3 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| address | — | 0 | 1 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| address_count | — | 0 | 7 | INTEGER | NULLABLE | 未提供 | 地址 · 数量 <br>INFERRED |
| addresses | — | 0 | 6 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| content_type | — | 0 | 11 | STRING | NULLABLE | 未提供 | 内容 · 类型 <br>INFERRED |
| contenthash | — | 0 | 8 | STRING | NULLABLE | 未提供 | `contenthash` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| decoded_contenthash | — | 0 | 10 | RECORD | NULLABLE | 未提供 | 已解码 · contenthash（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| decoded_contenthash.content_type | decoded_contenthash | 1 | 2 | STRING | NULLABLE | 未提供 | 内容 · 类型 <br>INFERRED |
| decoded_contenthash.decoded | decoded_contenthash | 1 | 1 | STRING | NULLABLE | 未提供 | 已解码 <br>INFERRED |
| is_reverse_record | — | 0 | 13 | BOOLEAN | NULLABLE | 未提供 | 是否 · reverse · record（BOOLEAN）；部分术语和业务口径待核验。 <br>INFERRED |
| node | — | 0 | 2 | STRING | NULLABLE | 未提供 | `node` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| raw_contenthash | — | 0 | 9 | STRING | NULLABLE | 未提供 | 原始 · contenthash（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| reverseName | — | 0 | 12 | STRING | NULLABLE | 未提供 | reverse · 名称（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| text_count | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | text · 数量（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| texts | — | 0 | 4 | STRING | NULLABLE | 未提供 | `texts` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |

#### reverse_records

<!-- atlas-table "web3-publicgoods.ens.reverse_records" -->

`TABLE` · 粒度 包含 address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 1 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| forward_resolution | — | 0 | 3 | BOOLEAN | NULLABLE | 未提供 | `forward_resolution` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>UNKNOWN |
| name | — | 0 | 2 | STRING | NULLABLE | 未提供 | 名称 <br>INFERRED |

#### view_daily_summary

<!-- atlas-table "web3-publicgoods.ens.view_daily_summary" -->

`VIEW` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| daily_registration_cost | — | 0 | 4 | FLOAT | NULLABLE | 未提供 | `daily_registration_cost` 字段（FLOAT，单值）；中文业务含义待核验。 <br>UNKNOWN |
| daily_registrations | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | `daily_registrations` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| daily_renewal_cost | — | 0 | 5 | FLOAT | NULLABLE | 未提供 | `daily_renewal_cost` 字段（FLOAT，单值）；中文业务含义待核验。 <br>UNKNOWN |
| daily_renewals | — | 0 | 3 | INTEGER | NULLABLE | 未提供 | `daily_renewals` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| event_date | — | 0 | 1 | DATE | NULLABLE | 未提供 | 事件 · 日期 <br>INFERRED |
| registrations_with_premium_count | — | 0 | 6 | INTEGER | NULLABLE | 未提供 | registrations · with · premium · 数量（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| total_premium_usd_for_registrations | — | 0 | 7 | FLOAT | NULLABLE | 未提供 | 总计 · premium · usd · for · registrations（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |

### web3-publicgoods.mempool_dumpster

<!-- atlas-dataset web3-publicgoods.mempool_dumpster 1 18 18 -->

**Mainnet / mainnet** · THIRD_PARTY · UNKNOWN · ACCESSIBLE

采集于 2026-11-26T11:46:59+00:00。位置 US。覆盖范围 Ethereum mempool observations; inclusion is not guaranteed。

用途与来源说明 Mempool Dumpster is a free mempool transaction archive brought to you by Flashbots in collaboration with Google Cloud Web3. Data is published under the CC-0 public domain license. More details available at https://github.com/flashbots/mempool-dumpster.。 [发现来源](https://raw.githubusercontent.com/flashbots/mempool-dumpster/main/README.md)

分类依据 发现来源中的链名称与数据集标识对照；Atlas 架构分类；侧链或执行子网按已采集范围标注；仅据 API 可访问性、结构与修订时间，生命周期待确认；公开目录上下文与数据集命名；未单列网络的链历史数据默认主网；项目所有者与发现来源。

[逻辑 ER 图源](../../diagrams/er/web3-publicgoods.mempool_dumpster.mmd) · 已采集 1 表、18 字段路径。

#### transactions

<!-- atlas-table "web3-publicgoods.mempool_dumpster.transactions" -->

`TABLE` · 粒度 mempool 观测的交易归档记录，包含待处理交易。（文档支持 https://raw.githubusercontent.com/flashbots/mempool-dumpster/main/README.md）。

原始表说明 This table stores comprehensive information about Ethereum transactions observed in the Ethereum public mempool. It captures details about transaction initiation, execution parameters, and network inclusion. The data supports analysis of transaction flow, network congestion, and fee dynamics. It provides a historical record of unconfirmed and recently confirmed transactions.。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| chain_id | — | 0 | 3 | INTEGER | NULLABLE | The identifier of the blockchain network where the transaction originated. | 链 · 标识 <br>PUBLISHER_METADATA |
| data_4bytes | — | 0 | 13 | STRING | NULLABLE | The first four bytes of the transaction's input data. | 数据 · 4bytes（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| data_size | — | 0 | 12 | STRING | NULLABLE | The size of the transaction's input data. | 数据 · 大小 <br>PUBLISHER_METADATA |
| from | — | 0 | 4 | STRING | NULLABLE | The address of the sender of the transaction. | 发出方 <br>PUBLISHER_METADATA |
| gas | — | 0 | 8 | STRING | NULLABLE | The maximum amount of gas the sender is willing to spend for the transaction. | Gas <br>PUBLISHER_METADATA |
| gas_fee_cap | — | 0 | 11 | STRING | NULLABLE | The maximum total fee per gas unit the sender is willing to pay. | Gas · 手续费 · cap（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| gas_price | — | 0 | 9 | STRING | NULLABLE | The price of gas offered for the transaction. | Gas 单价 <br>PUBLISHER_METADATA |
| gas_tip_cap | — | 0 | 10 | STRING | NULLABLE | The maximum tip per gas unit the sender is willing to pay. | Gas · tip · cap（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| hash | — | 0 | 2 | STRING | NULLABLE | The unique identifier for the transaction. | 哈希值 <br>PUBLISHER_METADATA |
| included_at_block_height | — | 0 | 15 | STRING | NULLABLE | The block number at which the transaction was included. | included · 发生时间 · 区块 · 高度（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| included_block_timestamp_ms | — | 0 | 16 | STRING | NULLABLE | The timestamp in milliseconds when the block including the transaction was created. | included · 区块 · 时间戳 · 毫秒（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| inclusion_delay_ms | — | 0 | 17 | STRING | NULLABLE | The time in milliseconds between observation and inclusion of the transaction. | inclusion · delay · 毫秒（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| nonce | — | 0 | 7 | STRING | NULLABLE | The transaction count for the sender's address. | 随机数或序号 <br>PUBLISHER_METADATA |
| sources | — | 0 | 14 | STRING | NULLABLE | The sources from which the transaction was observed. | `sources` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| timestamp_ms | — | 0 | 1 | INTEGER | NULLABLE | The timestamp in milliseconds when the transaction was observed. | 毫秒级时间戳 <br>PUBLISHER_METADATA |
| to | — | 0 | 5 | STRING | NULLABLE | The address of the recipient of the transaction. | 接收方 <br>PUBLISHER_METADATA |
| tx_type | — | 0 | 18 | STRING | NULLABLE | The type of the transaction. | 交易 · 类型 <br>PUBLISHER_METADATA |
| value | — | 0 | 6 | STRING | NULLABLE | The amount of cryptocurrency transferred in the transaction. | 值 <br>PUBLISHER_METADATA |

## 同链版本与跨链对照

| 数据集 A | 数据集 B | 同名表 | 表名 | 字段类型 | 嵌套 | 物理设计 |
| --- | --- | --- | --- | --- | --- | --- |
| bigquery-public-data.goog_blockchain_ethereum_goerli_us | bigquery-public-data.goog_blockchain_fantom_opera_us | 5 | 1.000 | 1.000 | 1.000 | 1.000 |
| bigquery-public-data.goog_blockchain_arbitrum_one_us | bigquery-public-data.goog_blockchain_ethereum_goerli_us | 5 | 1.000 | 1.000 | 1.000 | 0.000 |
| bigquery-public-data.goog_blockchain_avalanche_contract_chain_us | bigquery-public-data.goog_blockchain_ethereum_goerli_us | 5 | 1.000 | 1.000 | 1.000 | 0.000 |
| bigquery-public-data.goog_blockchain_cronos_mainnet_us | bigquery-public-data.goog_blockchain_ethereum_goerli_us | 5 | 1.000 | 1.000 | 1.000 | 0.000 |

- **bigquery-public-data.blockchain_analytics_ethereum_mainnet_us** ↔ **bigquery-public-data.crypto_ethereum**。仅左 `accounts`, `accounts_state`, `accounts_state_by_address`, `decoded_events`, `receipts`, `transactions_by_from_address`, `transactions_by_to_address`，仅右 `amended_tokens`, `balances`, `contracts`, `token_supply_latest`, `tokens`, `tokens_latest`，同名结构有变 `blocks`, `logs`, `token_transfers`, `traces`, `transactions`，物理设计有变 —。
- **bigquery-public-data.blockchain_analytics_ethereum_mainnet_us** ↔ **bigquery-public-data.ethereum_blockchain**。仅左 `accounts`, `accounts_state`, `accounts_state_by_address`, `decoded_events`, `receipts`, `transactions_by_from_address`, `transactions_by_to_address`，仅右 `contracts`, `live_blocks`, `live_contracts`, `live_logs`, `live_token_tokens`, `live_token_traces`, `live_token_transfers`, `live_transactions`, `tokens`，同名结构有变 `blocks`, `logs`, `token_transfers`, `traces`, `transactions`，物理设计有变 `blocks`, `logs`, `token_transfers`, `traces`, `transactions`。
- **bigquery-public-data.blockchain_analytics_ethereum_mainnet_us** ↔ **bigquery-public-data.goog_blockchain_ethereum_mainnet_us**。仅左 —，仅右 —，同名结构有变 —，物理设计有变 —。
- **bigquery-public-data.blockchain_analytics_ethereum_mainnet_us** ↔ **public-data-finance.crypto_ethereum2**。仅左 `accounts`, `accounts_state`, `accounts_state_by_address`, `blocks`, `decoded_events`, `logs`, `receipts`, `token_transfers`, `traces`, `transactions`, `transactions_by_from_address`, `transactions_by_to_address`，仅右 `beacon_blocks`, `beacon_committees`, `beacon_validators_hourly`, `beacon_validators_latest`, `load_metadata`，同名结构有变 —，物理设计有变 —。
- **bigquery-public-data.blockchain_analytics_ethereum_mainnet_us** ↔ **web3-publicgoods.ens**。仅左 `accounts`, `accounts_state`, `accounts_state_by_address`, `blocks`, `decoded_events`, `logs`, `receipts`, `token_transfers`, `traces`, `transactions`, `transactions_by_from_address`, `transactions_by_to_address`，仅右 `_agg_registry_activity`, `_agg_registry_hierarchy`, `_agg_resolver_activity`, `_agg_resolver_addresses`, `_agg_resolver_text_records`, `_agg_resolver_texts`, `_debug_reverse_records_unvalidated`, `_decoded_base_registrar_NameMigrated`, `_decoded_base_registrar_NameRegistered`, `_decoded_base_registrar_NameRenewed`, `_decoded_controller_NameRegistered`, `_decoded_controller_NameRegistered_v1`, `_decoded_controller_NameRegistered_v4`, `_decoded_controller_NameRegistered_v5`, `_decoded_controller_NameRenewed`, `_decoded_name_wrapper_ApprovalForAll`, `_decoded_name_wrapper_ExpiryExtended`, `_decoded_name_wrapper_FusesSet`, `_decoded_name_wrapper_NameUnwrapped`, `_decoded_name_wrapper_NameWrapped`, `_decoded_name_wrapper_TransferBatch`, `_decoded_name_wrapper_TransferSingle`, `_decoded_registry_NewOwner`, `_decoded_registry_NewResolver`, `_decoded_registry_Transfer`, `_decoded_resolver_ABIChanged`, `_decoded_resolver_AddrChanged`, `_decoded_resolver_AddressChanged`, `_decoded_resolver_AuthorisationChanged`, `_decoded_resolver_ContenthashChanged`, `_decoded_resolver_InterfaceChanged`, `_decoded_resolver_NameChanged`, `_decoded_resolver_PubkeyChanged`, `_decoded_resolver_TextChanged_v3`, `_decoded_resolver_TextChanged_v4`, `_decoded_resolver_VersionChanged`, `_historical_reverse_traces`, `_raw_base_registrar_events`, `_raw_controller_events`, `_raw_name_wrapper_events`, `_raw_registrar_events`, `_raw_registry_events`, `_raw_resolver_events`, `_resolvers_stats`, `_state_effective_owners`, `_state_name_wrapper_owners`, `_state_registry_labels`, `_state_registry_owners`, `_state_registry_resolvers`, `_state_resolver_abi`, `_state_resolver_authorizations`, `_state_resolver_contenthashes`, `_state_resolver_eth_addresses`, `_state_resolver_interfaces`, `_state_resolver_pubkeys`, `_state_resolver_reverse_names`, `_test_v1_full`, `_test_v1_registered`, `_test_v4_registered`, `_test_v5_registered`, `_tmp_registration_sample`, `historical_vickrey_registrations`, `labels`, `registration_periods`, `registration_periods_with_history`, `registry`, `resolutions`, `resolvers`, `resolvers_clustered`, `resolvers_extended`, `reverse_records`, `view_daily_summary`，同名结构有变 —，物理设计有变 —。
- **bigquery-public-data.blockchain_analytics_ethereum_mainnet_us** ↔ **web3-publicgoods.mempool_dumpster**。仅左 `accounts`, `accounts_state`, `accounts_state_by_address`, `blocks`, `decoded_events`, `logs`, `receipts`, `token_transfers`, `traces`, `transactions_by_from_address`, `transactions_by_to_address`，仅右 —，同名结构有变 `transactions`，物理设计有变 —。
- **bigquery-public-data.crypto_ethereum** ↔ **bigquery-public-data.ethereum_blockchain**。仅左 `amended_tokens`, `balances`, `token_supply_latest`, `tokens_latest`，仅右 `live_blocks`, `live_contracts`, `live_logs`, `live_token_tokens`, `live_token_traces`, `live_token_transfers`, `live_transactions`，同名结构有变 `blocks`, `contracts`, `logs`, `token_transfers`, `tokens`, `traces`, `transactions`，物理设计有变 `blocks`, `contracts`, `logs`, `token_transfers`, `traces`, `transactions`。
- **bigquery-public-data.crypto_ethereum** ↔ **bigquery-public-data.goog_blockchain_ethereum_mainnet_us**。仅左 `amended_tokens`, `balances`, `contracts`, `token_supply_latest`, `tokens`, `tokens_latest`，仅右 `accounts`, `accounts_state`, `accounts_state_by_address`, `decoded_events`, `receipts`, `transactions_by_from_address`, `transactions_by_to_address`，同名结构有变 `blocks`, `logs`, `token_transfers`, `traces`, `transactions`，物理设计有变 —。
- **bigquery-public-data.crypto_ethereum** ↔ **public-data-finance.crypto_ethereum2**。仅左 `amended_tokens`, `balances`, `blocks`, `contracts`, `logs`, `token_supply_latest`, `token_transfers`, `tokens`, `tokens_latest`, `traces`, `transactions`，仅右 `beacon_blocks`, `beacon_committees`, `beacon_validators_hourly`, `beacon_validators_latest`, `load_metadata`，同名结构有变 —，物理设计有变 —。
- **bigquery-public-data.crypto_ethereum** ↔ **web3-publicgoods.ens**。仅左 `amended_tokens`, `balances`, `blocks`, `contracts`, `logs`, `token_supply_latest`, `token_transfers`, `tokens`, `tokens_latest`, `traces`, `transactions`，仅右 `_agg_registry_activity`, `_agg_registry_hierarchy`, `_agg_resolver_activity`, `_agg_resolver_addresses`, `_agg_resolver_text_records`, `_agg_resolver_texts`, `_debug_reverse_records_unvalidated`, `_decoded_base_registrar_NameMigrated`, `_decoded_base_registrar_NameRegistered`, `_decoded_base_registrar_NameRenewed`, `_decoded_controller_NameRegistered`, `_decoded_controller_NameRegistered_v1`, `_decoded_controller_NameRegistered_v4`, `_decoded_controller_NameRegistered_v5`, `_decoded_controller_NameRenewed`, `_decoded_name_wrapper_ApprovalForAll`, `_decoded_name_wrapper_ExpiryExtended`, `_decoded_name_wrapper_FusesSet`, `_decoded_name_wrapper_NameUnwrapped`, `_decoded_name_wrapper_NameWrapped`, `_decoded_name_wrapper_TransferBatch`, `_decoded_name_wrapper_TransferSingle`, `_decoded_registry_NewOwner`, `_decoded_registry_NewResolver`, `_decoded_registry_Transfer`, `_decoded_resolver_ABIChanged`, `_decoded_resolver_AddrChanged`, `_decoded_resolver_AddressChanged`, `_decoded_resolver_AuthorisationChanged`, `_decoded_resolver_ContenthashChanged`, `_decoded_resolver_InterfaceChanged`, `_decoded_resolver_NameChanged`, `_decoded_resolver_PubkeyChanged`, `_decoded_resolver_TextChanged_v3`, `_decoded_resolver_TextChanged_v4`, `_decoded_resolver_VersionChanged`, `_historical_reverse_traces`, `_raw_base_registrar_events`, `_raw_controller_events`, `_raw_name_wrapper_events`, `_raw_registrar_events`, `_raw_registry_events`, `_raw_resolver_events`, `_resolvers_stats`, `_state_effective_owners`, `_state_name_wrapper_owners`, `_state_registry_labels`, `_state_registry_owners`, `_state_registry_resolvers`, `_state_resolver_abi`, `_state_resolver_authorizations`, `_state_resolver_contenthashes`, `_state_resolver_eth_addresses`, `_state_resolver_interfaces`, `_state_resolver_pubkeys`, `_state_resolver_reverse_names`, `_test_v1_full`, `_test_v1_registered`, `_test_v4_registered`, `_test_v5_registered`, `_tmp_registration_sample`, `historical_vickrey_registrations`, `labels`, `registration_periods`, `registration_periods_with_history`, `registry`, `resolutions`, `resolvers`, `resolvers_clustered`, `resolvers_extended`, `reverse_records`, `view_daily_summary`，同名结构有变 —，物理设计有变 —。
- **bigquery-public-data.crypto_ethereum** ↔ **web3-publicgoods.mempool_dumpster**。仅左 `amended_tokens`, `balances`, `blocks`, `contracts`, `logs`, `token_supply_latest`, `token_transfers`, `tokens`, `tokens_latest`, `traces`，仅右 —，同名结构有变 `transactions`，物理设计有变 —。
- **bigquery-public-data.ethereum_blockchain** ↔ **bigquery-public-data.goog_blockchain_ethereum_mainnet_us**。仅左 `contracts`, `live_blocks`, `live_contracts`, `live_logs`, `live_token_tokens`, `live_token_traces`, `live_token_transfers`, `live_transactions`, `tokens`，仅右 `accounts`, `accounts_state`, `accounts_state_by_address`, `decoded_events`, `receipts`, `transactions_by_from_address`, `transactions_by_to_address`，同名结构有变 `blocks`, `logs`, `token_transfers`, `traces`, `transactions`，物理设计有变 `blocks`, `logs`, `token_transfers`, `traces`, `transactions`。
- **bigquery-public-data.ethereum_blockchain** ↔ **public-data-finance.crypto_ethereum2**。仅左 `blocks`, `contracts`, `live_blocks`, `live_contracts`, `live_logs`, `live_token_tokens`, `live_token_traces`, `live_token_transfers`, `live_transactions`, `logs`, `token_transfers`, `tokens`, `traces`, `transactions`，仅右 `beacon_blocks`, `beacon_committees`, `beacon_validators_hourly`, `beacon_validators_latest`, `load_metadata`，同名结构有变 —，物理设计有变 —。
- **bigquery-public-data.ethereum_blockchain** ↔ **web3-publicgoods.ens**。仅左 `blocks`, `contracts`, `live_blocks`, `live_contracts`, `live_logs`, `live_token_tokens`, `live_token_traces`, `live_token_transfers`, `live_transactions`, `logs`, `token_transfers`, `tokens`, `traces`, `transactions`，仅右 `_agg_registry_activity`, `_agg_registry_hierarchy`, `_agg_resolver_activity`, `_agg_resolver_addresses`, `_agg_resolver_text_records`, `_agg_resolver_texts`, `_debug_reverse_records_unvalidated`, `_decoded_base_registrar_NameMigrated`, `_decoded_base_registrar_NameRegistered`, `_decoded_base_registrar_NameRenewed`, `_decoded_controller_NameRegistered`, `_decoded_controller_NameRegistered_v1`, `_decoded_controller_NameRegistered_v4`, `_decoded_controller_NameRegistered_v5`, `_decoded_controller_NameRenewed`, `_decoded_name_wrapper_ApprovalForAll`, `_decoded_name_wrapper_ExpiryExtended`, `_decoded_name_wrapper_FusesSet`, `_decoded_name_wrapper_NameUnwrapped`, `_decoded_name_wrapper_NameWrapped`, `_decoded_name_wrapper_TransferBatch`, `_decoded_name_wrapper_TransferSingle`, `_decoded_registry_NewOwner`, `_decoded_registry_NewResolver`, `_decoded_registry_Transfer`, `_decoded_resolver_ABIChanged`, `_decoded_resolver_AddrChanged`, `_decoded_resolver_AddressChanged`, `_decoded_resolver_AuthorisationChanged`, `_decoded_resolver_ContenthashChanged`, `_decoded_resolver_InterfaceChanged`, `_decoded_resolver_NameChanged`, `_decoded_resolver_PubkeyChanged`, `_decoded_resolver_TextChanged_v3`, `_decoded_resolver_TextChanged_v4`, `_decoded_resolver_VersionChanged`, `_historical_reverse_traces`, `_raw_base_registrar_events`, `_raw_controller_events`, `_raw_name_wrapper_events`, `_raw_registrar_events`, `_raw_registry_events`, `_raw_resolver_events`, `_resolvers_stats`, `_state_effective_owners`, `_state_name_wrapper_owners`, `_state_registry_labels`, `_state_registry_owners`, `_state_registry_resolvers`, `_state_resolver_abi`, `_state_resolver_authorizations`, `_state_resolver_contenthashes`, `_state_resolver_eth_addresses`, `_state_resolver_interfaces`, `_state_resolver_pubkeys`, `_state_resolver_reverse_names`, `_test_v1_full`, `_test_v1_registered`, `_test_v4_registered`, `_test_v5_registered`, `_tmp_registration_sample`, `historical_vickrey_registrations`, `labels`, `registration_periods`, `registration_periods_with_history`, `registry`, `resolutions`, `resolvers`, `resolvers_clustered`, `resolvers_extended`, `reverse_records`, `view_daily_summary`，同名结构有变 —，物理设计有变 —。
- **bigquery-public-data.ethereum_blockchain** ↔ **web3-publicgoods.mempool_dumpster**。仅左 `blocks`, `contracts`, `live_blocks`, `live_contracts`, `live_logs`, `live_token_tokens`, `live_token_traces`, `live_token_transfers`, `live_transactions`, `logs`, `token_transfers`, `tokens`, `traces`，仅右 —，同名结构有变 `transactions`，物理设计有变 `transactions`。
- **bigquery-public-data.goog_blockchain_ethereum_mainnet_us** ↔ **public-data-finance.crypto_ethereum2**。仅左 `accounts`, `accounts_state`, `accounts_state_by_address`, `blocks`, `decoded_events`, `logs`, `receipts`, `token_transfers`, `traces`, `transactions`, `transactions_by_from_address`, `transactions_by_to_address`，仅右 `beacon_blocks`, `beacon_committees`, `beacon_validators_hourly`, `beacon_validators_latest`, `load_metadata`，同名结构有变 —，物理设计有变 —。
- **bigquery-public-data.goog_blockchain_ethereum_mainnet_us** ↔ **web3-publicgoods.ens**。仅左 `accounts`, `accounts_state`, `accounts_state_by_address`, `blocks`, `decoded_events`, `logs`, `receipts`, `token_transfers`, `traces`, `transactions`, `transactions_by_from_address`, `transactions_by_to_address`，仅右 `_agg_registry_activity`, `_agg_registry_hierarchy`, `_agg_resolver_activity`, `_agg_resolver_addresses`, `_agg_resolver_text_records`, `_agg_resolver_texts`, `_debug_reverse_records_unvalidated`, `_decoded_base_registrar_NameMigrated`, `_decoded_base_registrar_NameRegistered`, `_decoded_base_registrar_NameRenewed`, `_decoded_controller_NameRegistered`, `_decoded_controller_NameRegistered_v1`, `_decoded_controller_NameRegistered_v4`, `_decoded_controller_NameRegistered_v5`, `_decoded_controller_NameRenewed`, `_decoded_name_wrapper_ApprovalForAll`, `_decoded_name_wrapper_ExpiryExtended`, `_decoded_name_wrapper_FusesSet`, `_decoded_name_wrapper_NameUnwrapped`, `_decoded_name_wrapper_NameWrapped`, `_decoded_name_wrapper_TransferBatch`, `_decoded_name_wrapper_TransferSingle`, `_decoded_registry_NewOwner`, `_decoded_registry_NewResolver`, `_decoded_registry_Transfer`, `_decoded_resolver_ABIChanged`, `_decoded_resolver_AddrChanged`, `_decoded_resolver_AddressChanged`, `_decoded_resolver_AuthorisationChanged`, `_decoded_resolver_ContenthashChanged`, `_decoded_resolver_InterfaceChanged`, `_decoded_resolver_NameChanged`, `_decoded_resolver_PubkeyChanged`, `_decoded_resolver_TextChanged_v3`, `_decoded_resolver_TextChanged_v4`, `_decoded_resolver_VersionChanged`, `_historical_reverse_traces`, `_raw_base_registrar_events`, `_raw_controller_events`, `_raw_name_wrapper_events`, `_raw_registrar_events`, `_raw_registry_events`, `_raw_resolver_events`, `_resolvers_stats`, `_state_effective_owners`, `_state_name_wrapper_owners`, `_state_registry_labels`, `_state_registry_owners`, `_state_registry_resolvers`, `_state_resolver_abi`, `_state_resolver_authorizations`, `_state_resolver_contenthashes`, `_state_resolver_eth_addresses`, `_state_resolver_interfaces`, `_state_resolver_pubkeys`, `_state_resolver_reverse_names`, `_test_v1_full`, `_test_v1_registered`, `_test_v4_registered`, `_test_v5_registered`, `_tmp_registration_sample`, `historical_vickrey_registrations`, `labels`, `registration_periods`, `registration_periods_with_history`, `registry`, `resolutions`, `resolvers`, `resolvers_clustered`, `resolvers_extended`, `reverse_records`, `view_daily_summary`，同名结构有变 —，物理设计有变 —。
- **bigquery-public-data.goog_blockchain_ethereum_mainnet_us** ↔ **web3-publicgoods.mempool_dumpster**。仅左 `accounts`, `accounts_state`, `accounts_state_by_address`, `blocks`, `decoded_events`, `logs`, `receipts`, `token_transfers`, `traces`, `transactions_by_from_address`, `transactions_by_to_address`，仅右 —，同名结构有变 `transactions`，物理设计有变 —。
- **public-data-finance.crypto_ethereum2** ↔ **web3-publicgoods.ens**。仅左 `beacon_blocks`, `beacon_committees`, `beacon_validators_hourly`, `beacon_validators_latest`, `load_metadata`，仅右 `_agg_registry_activity`, `_agg_registry_hierarchy`, `_agg_resolver_activity`, `_agg_resolver_addresses`, `_agg_resolver_text_records`, `_agg_resolver_texts`, `_debug_reverse_records_unvalidated`, `_decoded_base_registrar_NameMigrated`, `_decoded_base_registrar_NameRegistered`, `_decoded_base_registrar_NameRenewed`, `_decoded_controller_NameRegistered`, `_decoded_controller_NameRegistered_v1`, `_decoded_controller_NameRegistered_v4`, `_decoded_controller_NameRegistered_v5`, `_decoded_controller_NameRenewed`, `_decoded_name_wrapper_ApprovalForAll`, `_decoded_name_wrapper_ExpiryExtended`, `_decoded_name_wrapper_FusesSet`, `_decoded_name_wrapper_NameUnwrapped`, `_decoded_name_wrapper_NameWrapped`, `_decoded_name_wrapper_TransferBatch`, `_decoded_name_wrapper_TransferSingle`, `_decoded_registry_NewOwner`, `_decoded_registry_NewResolver`, `_decoded_registry_Transfer`, `_decoded_resolver_ABIChanged`, `_decoded_resolver_AddrChanged`, `_decoded_resolver_AddressChanged`, `_decoded_resolver_AuthorisationChanged`, `_decoded_resolver_ContenthashChanged`, `_decoded_resolver_InterfaceChanged`, `_decoded_resolver_NameChanged`, `_decoded_resolver_PubkeyChanged`, `_decoded_resolver_TextChanged_v3`, `_decoded_resolver_TextChanged_v4`, `_decoded_resolver_VersionChanged`, `_historical_reverse_traces`, `_raw_base_registrar_events`, `_raw_controller_events`, `_raw_name_wrapper_events`, `_raw_registrar_events`, `_raw_registry_events`, `_raw_resolver_events`, `_resolvers_stats`, `_state_effective_owners`, `_state_name_wrapper_owners`, `_state_registry_labels`, `_state_registry_owners`, `_state_registry_resolvers`, `_state_resolver_abi`, `_state_resolver_authorizations`, `_state_resolver_contenthashes`, `_state_resolver_eth_addresses`, `_state_resolver_interfaces`, `_state_resolver_pubkeys`, `_state_resolver_reverse_names`, `_test_v1_full`, `_test_v1_registered`, `_test_v4_registered`, `_test_v5_registered`, `_tmp_registration_sample`, `historical_vickrey_registrations`, `labels`, `registration_periods`, `registration_periods_with_history`, `registry`, `resolutions`, `resolvers`, `resolvers_clustered`, `resolvers_extended`, `reverse_records`, `view_daily_summary`，同名结构有变 —，物理设计有变 —。
- **public-data-finance.crypto_ethereum2** ↔ **web3-publicgoods.mempool_dumpster**。仅左 `beacon_blocks`, `beacon_committees`, `beacon_validators_hourly`, `beacon_validators_latest`, `load_metadata`，仅右 `transactions`，同名结构有变 —，物理设计有变 —。
- **web3-publicgoods.ens** ↔ **web3-publicgoods.mempool_dumpster**。仅左 `_agg_registry_activity`, `_agg_registry_hierarchy`, `_agg_resolver_activity`, `_agg_resolver_addresses`, `_agg_resolver_text_records`, `_agg_resolver_texts`, `_debug_reverse_records_unvalidated`, `_decoded_base_registrar_NameMigrated`, `_decoded_base_registrar_NameRegistered`, `_decoded_base_registrar_NameRenewed`, `_decoded_controller_NameRegistered`, `_decoded_controller_NameRegistered_v1`, `_decoded_controller_NameRegistered_v4`, `_decoded_controller_NameRegistered_v5`, `_decoded_controller_NameRenewed`, `_decoded_name_wrapper_ApprovalForAll`, `_decoded_name_wrapper_ExpiryExtended`, `_decoded_name_wrapper_FusesSet`, `_decoded_name_wrapper_NameUnwrapped`, `_decoded_name_wrapper_NameWrapped`, `_decoded_name_wrapper_TransferBatch`, `_decoded_name_wrapper_TransferSingle`, `_decoded_registry_NewOwner`, `_decoded_registry_NewResolver`, `_decoded_registry_Transfer`, `_decoded_resolver_ABIChanged`, `_decoded_resolver_AddrChanged`, `_decoded_resolver_AddressChanged`, `_decoded_resolver_AuthorisationChanged`, `_decoded_resolver_ContenthashChanged`, `_decoded_resolver_InterfaceChanged`, `_decoded_resolver_NameChanged`, `_decoded_resolver_PubkeyChanged`, `_decoded_resolver_TextChanged_v3`, `_decoded_resolver_TextChanged_v4`, `_decoded_resolver_VersionChanged`, `_historical_reverse_traces`, `_raw_base_registrar_events`, `_raw_controller_events`, `_raw_name_wrapper_events`, `_raw_registrar_events`, `_raw_registry_events`, `_raw_resolver_events`, `_resolvers_stats`, `_state_effective_owners`, `_state_name_wrapper_owners`, `_state_registry_labels`, `_state_registry_owners`, `_state_registry_resolvers`, `_state_resolver_abi`, `_state_resolver_authorizations`, `_state_resolver_contenthashes`, `_state_resolver_eth_addresses`, `_state_resolver_interfaces`, `_state_resolver_pubkeys`, `_state_resolver_reverse_names`, `_test_v1_full`, `_test_v1_registered`, `_test_v4_registered`, `_test_v5_registered`, `_tmp_registration_sample`, `historical_vickrey_registrations`, `labels`, `registration_periods`, `registration_periods_with_history`, `registry`, `resolutions`, `resolvers`, `resolvers_clustered`, `resolvers_extended`, `reverse_records`, `view_daily_summary`，仅右 `transactions`，同名结构有变 —，物理设计有变 —。

## 已知限制

中文说明为 Atlas 术语解释。业务含义待核验的字段保留 API 类型与模式。同名字段可能具有不同业务语义。逻辑关联未用链上数据验证唯一性、引用完整性或基数。
