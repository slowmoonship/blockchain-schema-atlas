# NEAR · BigQuery 数据字典

快照 UTC **2026-11-26-review**。

架构标签 Account-based。Atlas 研究分类；支持重叠；所覆盖网络与数据范围见 dwd_datasets。

[返回全局目录](../index.md) · [分析口径](../data_dictionary.md)

## 数据集与表

### bigquery-public-data.crypto_near_mainnet

<!-- atlas-dataset bigquery-public-data.crypto_near_mainnet 0 0 0 -->

**Mainnet / mainnet** · GOOGLE_CATALOG · UNKNOWN · UNAVAILABLE

采集于 2026-11-26T11:46:52+00:00。位置 —。覆盖范围 —。

用途与来源说明 —。 [发现来源](https://cloud.google.com/application/web3/discover/realtime-blockchain-events-with-pubsub)

分类依据 数据集标识与链名称映射；Atlas 架构分类；侧链或执行子网按已采集范围标注；仅据 API 可访问性、结构与修订时间，生命周期待确认；公开目录上下文与数据集命名；未单列网络的链历史数据默认主网；Google 公共目录所有者；维护方未独立确认。

[逻辑 ER 图源](../../diagrams/er/bigquery-public-data.crypto_near_mainnet.mmd) · 已采集 0 表、0 字段路径。

采集反馈 get_dataset: notFound (HTTP 404)；list_tables: notFound (HTTP 404)。

### bigquery-public-data.crypto_near_mainnet_us

<!-- atlas-dataset bigquery-public-data.crypto_near_mainnet_us 16 191 195 -->

**Mainnet / mainnet** · GOOGLE_CATALOG · UNKNOWN · ACCESSIBLE

采集于 2026-11-26T11:46:52+00:00。位置 us-east1。覆盖范围 —。

用途与来源说明 Source listing: &#91;Near Protocol Bigquery Public Data&#93;(/bigquery;cameo=analyticshub;pageName=listing-detail;pageResource=221971855968.us-east1.near_protocol_1953d4af937.near_protocol_bigquery_public_data_1953d5040cd)。 [发现来源](https://bigquery.googleapis.com/bigquery/v2/projects/bigquery-public-data/datasets/crypto_near_mainnet_us)

分类依据 数据集标识与链名称映射；Atlas 架构分类；侧链或执行子网按已采集范围标注；仅据 API 可访问性、结构与修订时间，生命周期待确认；公开目录上下文与数据集命名；未单列网络的链历史数据默认主网；Google 公共目录所有者；维护方未独立确认。

[逻辑 ER 图源](../../diagrams/er/bigquery-public-data.crypto_near_mainnet_us.mmd) · 已采集 16 表、195 字段路径。

#### 逻辑关联

| 起始表和字段 | 目标表和字段 | 证据 | 说明 |
| --- | --- | --- | --- |
| bigquery-public-data.crypto_near_mainnet_us.receipt_actions block_hash | bigquery-public-data.crypto_near_mainnet_us.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_near_mainnet_us.transactions block_hash | bigquery-public-data.crypto_near_mainnet_us.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_near_mainnet_us.execution_outcomes block_hash | bigquery-public-data.crypto_near_mainnet_us.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_near_mainnet_us.account_changes block_hash | bigquery-public-data.crypto_near_mainnet_us.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_near_mainnet_us.ft_events block_hash | bigquery-public-data.crypto_near_mainnet_us.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_near_mainnet_us.nft_events block_hash | bigquery-public-data.crypto_near_mainnet_us.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_near_mainnet_us.transaction_actions transaction_hash | bigquery-public-data.crypto_near_mainnet_us.transactions transaction_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_near_mainnet_us.chunks block_hash | bigquery-public-data.crypto_near_mainnet_us.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_near_mainnet_us.accounts block_hash | bigquery-public-data.crypto_near_mainnet_us.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_near_mainnet_us.receipt_details block_hash | bigquery-public-data.crypto_near_mainnet_us.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |

#### account_changes

<!-- atlas-table "bigquery-public-data.crypto_near_mainnet_us.account_changes" -->

`TABLE` · 粒度 包含 block_height 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 Describes how account's state has changed and the reason.。

分区 TIME_UNIT_COLUMN / block_date / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| affected_account_id | — | 0 | 8 | STRING | NULLABLE | Account ID affected by the change | affected · 账户 · 标识（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| affected_account_nonstaked_balance | — | 0 | 12 | FLOAT | NULLABLE | Non stacked balance | affected · 账户 · nonstaked · 余额（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| affected_account_staked_balance | — | 0 | 13 | FLOAT | NULLABLE | Stacked balance | affected · 账户 · 已质押 · 余额（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| affected_account_storage_usage | — | 0 | 14 | FLOAT | NULLABLE | Storage usage | affected · 账户 · 存储 · usage（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| block_date | — | 0 | 1 | DATE | NULLABLE | The date of the Block. Used to partition the table | 区块 · 日期 <br>PUBLISHER_METADATA |
| block_hash | — | 0 | 5 | STRING | NULLABLE | The hash of the Block | 区块哈希 <br>PUBLISHER_METADATA |
| block_height | — | 0 | 2 | INTEGER | NULLABLE | The height of the Block | 区块 · 高度 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 3 | INTEGER | NULLABLE | The timestamp of the Block in nanoseconds | 区块时间戳 <br>PUBLISHER_METADATA |
| block_timestamp_utc | — | 0 | 4 | TIMESTAMP | NULLABLE | The timestamp of the Block in UTC | 区块 · 时间戳 · UTC <br>PUBLISHER_METADATA |
| caused_by_receipt_id | — | 0 | 10 | STRING | NULLABLE | The receipt ID that caused the change | caused · by · 回执 · 标识（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| caused_by_transaction_hash | — | 0 | 9 | STRING | NULLABLE | The transaction hash that caused the change | caused · by · 交易 · 哈希值（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| chunk_hash | — | 0 | 6 | STRING | NULLABLE | The hash of the Chunk | 分片块 · 哈希值 <br>PUBLISHER_METADATA |
| index_in_block | — | 0 | 7 | INTEGER | NULLABLE | The index in the Block | 索引 · in · 区块（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| update_reason | — | 0 | 11 | STRING | NULLABLE | The update reason | `update_reason` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |

#### accounts

<!-- atlas-table "bigquery-public-data.crypto_near_mainnet_us.accounts" -->

`VIEW` · 粒度 账户或账户观测记录（按表名语义推定，未验证唯一键）。

原始表说明 It's recomended to select only the columns and partitions (block_date) needed to avoid unecessary query costs. This view filters the receipt_actions table to have the latest account state based on action_kind CREATE_ACCOUNT, TRANSFER, and DELETE_ACCOUNT.。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| account_id | — | 0 | 10 | STRING | NULLABLE | 未提供 | 账户 · 标识 <br>INFERRED |
| action_kind | — | 0 | 11 | STRING | NULLABLE | 未提供 | 动作 · 种类 <br>INFERRED |
| block_date | — | 0 | 1 | DATE | NULLABLE | 未提供 | 区块 · 日期 <br>INFERRED |
| block_hash | — | 0 | 5 | STRING | NULLABLE | 未提供 | 区块哈希 <br>INFERRED |
| block_height | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 区块 · 高度 <br>INFERRED |
| block_timestamp | — | 0 | 3 | INTEGER | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| block_timestamp_utc | — | 0 | 4 | TIMESTAMP | NULLABLE | 未提供 | 区块 · 时间戳 · UTC <br>INFERRED |
| chunk_hash | — | 0 | 6 | STRING | NULLABLE | 未提供 | 分片块 · 哈希值 <br>INFERRED |
| index_in_action_receipt | — | 0 | 8 | INTEGER | NULLABLE | 未提供 | 索引 · in · 动作 · 回执（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| is_active | — | 0 | 12 | BOOLEAN | NULLABLE | 未提供 | 是否 · active（BOOLEAN）；部分术语和业务口径待核验。 <br>INFERRED |
| receipt_id | — | 0 | 9 | STRING | NULLABLE | 未提供 | 回执 · 标识 <br>INFERRED |
| shard_id | — | 0 | 7 | INTEGER | NULLABLE | 未提供 | 分片 · 标识 <br>INFERRED |

#### blocks

<!-- atlas-table "bigquery-public-data.crypto_near_mainnet_us.blocks" -->

`TABLE` · 粒度 区块（按表名语义推定，未验证唯一键）。

原始表说明 A structure that represents an entire block in the NEAR blockchain. Block is the main entity in NEAR Protocol blockchain. Blocks are produced in NEAR Protocol every second.。

分区 TIME_UNIT_COLUMN / block_date / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| author_account_id | — | 0 | 9 | STRING | NULLABLE | The AccountId of the author of the Block | author · 账户 · 标识（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| block_date | — | 0 | 1 | DATE | NULLABLE | The date of the Block. Used to partition the table | 区块 · 日期 <br>PUBLISHER_METADATA |
| block_hash | — | 0 | 5 | STRING | NULLABLE | The hash of the Block | 区块哈希 <br>PUBLISHER_METADATA |
| block_height | — | 0 | 2 | INTEGER | NULLABLE | The height of the Block | 区块 · 高度 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 3 | INTEGER | NULLABLE | The timestamp of the Block in nanoseconds | 区块时间戳 <br>PUBLISHER_METADATA |
| block_timestamp_utc | — | 0 | 4 | TIMESTAMP | NULLABLE | The timestamp of the Block in UTC | 区块 · 时间戳 · UTC <br>PUBLISHER_METADATA |
| gas_price | — | 0 | 8 | FLOAT | NULLABLE | The gas price of the Block | Gas 单价 <br>PUBLISHER_METADATA |
| prev_block_hash | — | 0 | 6 | STRING | NULLABLE | The hash of the previous Block | 前一项 · 区块 · 哈希值 <br>PUBLISHER_METADATA |
| total_supply | — | 0 | 7 | FLOAT | NULLABLE | The total supply of the Block | 总供应量 <br>PUBLISHER_METADATA |

#### chunks

<!-- atlas-table "bigquery-public-data.crypto_near_mainnet_us.chunks" -->

`TABLE` · 粒度 分片块（按表名语义推定，未验证唯一键）。

原始表说明 A structure that represents a chunk in the NEAR blockchain. Chunk of a Block is a part of a Block from a Shard. The collection of Chunks of the Block forms the NEAR Protocol Block. Chunk contains all the structures that make the Block: Transactions, Receipts, and Chunk Header.。

分区 TIME_UNIT_COLUMN / block_date / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| author_account_id | — | 0 | 11 | STRING | NULLABLE | The AccountId of the author of the Chunk | author · 账户 · 标识（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| block_date | — | 0 | 1 | DATE | NULLABLE | The date of the Block. Used to partition the table | 区块 · 日期 <br>PUBLISHER_METADATA |
| block_hash | — | 0 | 5 | STRING | NULLABLE | The hash of the Block | 区块哈希 <br>PUBLISHER_METADATA |
| block_height | — | 0 | 2 | INTEGER | NULLABLE | The height of the Block | 区块 · 高度 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 3 | INTEGER | NULLABLE | The timestamp of the Block in nanoseconds | 区块时间戳 <br>PUBLISHER_METADATA |
| block_timestamp_utc | — | 0 | 4 | TIMESTAMP | NULLABLE | The timestamp of the Block in UTC | 区块 · 时间戳 · UTC <br>PUBLISHER_METADATA |
| chunk_hash | — | 0 | 6 | STRING | NULLABLE | The hash of the Chunk | 分片块 · 哈希值 <br>PUBLISHER_METADATA |
| gas_limit | — | 0 | 9 | FLOAT | NULLABLE | The gas limit of the Chunk | Gas · 上限 <br>PUBLISHER_METADATA |
| gas_used | — | 0 | 10 | FLOAT | NULLABLE | The amount of gas spent on computations of the Chunk | 已消耗的 Gas <br>PUBLISHER_METADATA |
| shard_id | — | 0 | 7 | INTEGER | NULLABLE | The shard ID of the Chunk | 分片 · 标识 <br>PUBLISHER_METADATA |
| signature | — | 0 | 8 | STRING | NULLABLE | The signature of the Chunk | 签名 <br>PUBLISHER_METADATA |

#### circulating_supply

<!-- atlas-table "bigquery-public-data.crypto_near_mainnet_us.circulating_supply" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 Circulating supply。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_date | — | 0 | 1 | DATE | NULLABLE | Block Date | 区块 · 日期 <br>PUBLISHER_METADATA |
| circulating_tokens_supply | — | 0 | 5 | FLOAT | NULLABLE | Circulating supply | circulating · 代币 · 供应量（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| computed_at_block_hash | — | 0 | 3 | STRING | NULLABLE | Computed at the hash of the Block | computed · 发生时间 · 区块 · 哈希值（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| computed_at_block_height | — | 0 | 4 | INTEGER | NULLABLE | Computed at the height of the Block | computed · 发生时间 · 区块 · 高度（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| computed_at_block_timestamp | — | 0 | 2 | INTEGER | NULLABLE | Computed at the timestamp of the Block | computed · 发生时间 · 区块 · 时间戳（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| total_tokens_supply | — | 0 | 6 | FLOAT | NULLABLE | Total supply | 总计 · 代币 · 供应量 <br>PUBLISHER_METADATA |

#### execution_outcomes

<!-- atlas-table "bigquery-public-data.crypto_near_mainnet_us.execution_outcomes" -->

`TABLE` · 粒度 包含 block_height 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 ExecutionOutcome is the result of execution of Transaction or Receipt. In the result of the Transaction execution will always be a Receipt.。

分区 TIME_UNIT_COLUMN / block_date / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_date | — | 0 | 1 | DATE | NULLABLE | The date of the Block. Used to partition the table | 区块 · 日期 <br>PUBLISHER_METADATA |
| block_hash | — | 0 | 5 | STRING | NULLABLE | The hash of the Block | 区块哈希 <br>PUBLISHER_METADATA |
| block_height | — | 0 | 2 | INTEGER | NULLABLE | The height of the Block | 区块 · 高度 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 3 | INTEGER | NULLABLE | The timestamp of the Block in nanoseconds | 区块时间戳 <br>PUBLISHER_METADATA |
| block_timestamp_utc | — | 0 | 4 | TIMESTAMP | NULLABLE | The timestamp of the Block in UTC | 区块 · 时间戳 · UTC <br>PUBLISHER_METADATA |
| chunk_hash | — | 0 | 6 | STRING | NULLABLE | The hash of the Chunk | 分片块 · 哈希值 <br>PUBLISHER_METADATA |
| executed_in_block_hash | — | 0 | 9 | STRING | NULLABLE | The Block hash | executed · in · 区块 · 哈希值（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| executor_account_id | — | 0 | 14 | STRING | NULLABLE | The id of the account on which the execution happens. For transaction this is signer_id, for receipt this is receiver_id | executor · 账户 · 标识（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| gas_burnt | — | 0 | 12 | FLOAT | NULLABLE | The amount of the gas burnt by the given transaction or receipt | Gas · burnt（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| index_in_chunk | — | 0 | 11 | INTEGER | NULLABLE | The index in the Chunk | 索引 · in · 分片块（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| logs | — | 0 | 16 | RECORD | NULLABLE | Execution outcome logs | 日志 <br>PUBLISHER_METADATA |
| logs.list | logs | 1 | 1 | RECORD | REPEATED | 未提供 | 列表 <br>INFERRED |
| logs.list.element | logs.list | 2 | 1 | STRING | NULLABLE | 未提供 | 元素 <br>INFERRED |
| outcome_receipt_ids | — | 0 | 10 | RECORD | NULLABLE | Receipt IDs generated by this transaction or receipt | outcome · 回执 · ids（RECORD）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| outcome_receipt_ids.list | outcome_receipt_ids | 1 | 1 | RECORD | REPEATED | 未提供 | 列表 <br>INFERRED |
| outcome_receipt_ids.list.element | outcome_receipt_ids.list | 2 | 1 | STRING | NULLABLE | 未提供 | 元素 <br>INFERRED |
| receipt_id | — | 0 | 8 | STRING | NULLABLE | The receipt ID | 回执 · 标识 <br>PUBLISHER_METADATA |
| shard_id | — | 0 | 7 | INTEGER | NULLABLE | The shard ID of the Chunk | 分片 · 标识 <br>PUBLISHER_METADATA |
| status | — | 0 | 15 | STRING | NULLABLE | Execution status. Contains the result in case of successful execution | 状态码 <br>PUBLISHER_METADATA |
| tokens_burnt | — | 0 | 13 | FLOAT | NULLABLE | The amount of tokens burnt corresponding to the burnt gas amount. This value does not always equal to the `gas_burnt` multiplied by the gas price, because the prepaid gas price might be lower than the actual gas price and it creates a deficit | 代币 · burnt（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |

#### ft_balances_daily

<!-- atlas-table "bigquery-public-data.crypto_near_mainnet_us.ft_balances_daily" -->

`TABLE` · 粒度 包含 account_id 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 Fungible Tokens daily balances。

分区 TIME_UNIT_COLUMN / epoch_date / DAY。 分区过滤 —。 聚簇 account_id。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| account_id | — | 0 | 3 | STRING | NULLABLE | The delegator Account ID | 账户 · 标识 <br>PUBLISHER_METADATA |
| epoch_block_height | — | 0 | 2 | STRING | NULLABLE | The max height of the Block in the epoch | 纪元 · 区块 · 高度 <br>PUBLISHER_METADATA |
| epoch_date | — | 0 | 1 | DATE | NULLABLE | The date of the Epoch. Used to partition the table | 纪元 · 日期 <br>PUBLISHER_METADATA |
| liquid | — | 0 | 4 | FLOAT | NULLABLE | Liquid balance | `liquid` 字段（FLOAT，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| lockup_account_id | — | 0 | 9 | STRING | NULLABLE | The lockup delegator Account ID | lockup · 账户 · 标识（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| lockup_liquid | — | 0 | 10 | FLOAT | NULLABLE | Lockup liquid balance | `lockup_liquid` 字段（FLOAT，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| lockup_reward | — | 0 | 13 | FLOAT | NULLABLE | Lockup Reward | lockup · 奖励（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| lockup_staked | — | 0 | 12 | FLOAT | NULLABLE | Lockup staked balance | lockup · 已质押（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| lockup_unstaked_not_liquid | — | 0 | 11 | FLOAT | NULLABLE | Lockup unstaked balance | lockup · unstaked · 逻辑非 · liquid（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| reward | — | 0 | 8 | FLOAT | NULLABLE | Reward | 奖励 <br>PUBLISHER_METADATA |
| staked | — | 0 | 7 | FLOAT | NULLABLE | Staked balance | 已质押 <br>PUBLISHER_METADATA |
| storage_usage | — | 0 | 5 | INTEGER | NULLABLE | Storage Usage | 存储 · usage（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| unstaked_not_liquid | — | 0 | 6 | FLOAT | NULLABLE | Unstaked balance | unstaked · 逻辑非 · liquid（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |

#### ft_events

<!-- atlas-table "bigquery-public-data.crypto_near_mainnet_us.ft_events" -->

`TABLE` · 粒度 包含 block_height 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 NEAR Fungible Tokens event logs.。

分区 TIME_UNIT_COLUMN / block_date / DAY。 分区过滤 —。 聚簇 contract_account_id。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| affected_account_id | — | 0 | 11 | STRING | NULLABLE | Account ID affected by the change | affected · 账户 · 标识（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| block_date | — | 0 | 1 | DATE | NULLABLE | The date of the Block. Used to partition the table | 区块 · 日期 <br>PUBLISHER_METADATA |
| block_hash | — | 0 | 5 | STRING | NULLABLE | The hash of the Block | 区块哈希 <br>PUBLISHER_METADATA |
| block_height | — | 0 | 2 | INTEGER | NULLABLE | The height of the Block | 区块 · 高度 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 3 | INTEGER | NULLABLE | The timestamp of the Block | 区块时间戳 <br>PUBLISHER_METADATA |
| block_timestamp_utc | — | 0 | 4 | TIMESTAMP | NULLABLE | The timestamp of the Block in UTC | 区块 · 时间戳 · UTC <br>PUBLISHER_METADATA |
| cause | — | 0 | 14 | STRING | NULLABLE | The cause of the change | `cause` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| chunk_hash | — | 0 | 6 | STRING | NULLABLE | The hash of the Chunk | 分片块 · 哈希值 <br>PUBLISHER_METADATA |
| contract_account_id | — | 0 | 10 | STRING | NULLABLE | The contract account ID | 合约 · 账户 · 标识 <br>PUBLISHER_METADATA |
| delta_amount | — | 0 | 13 | STRING | NULLABLE | The delta amount | delta · 金额（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| event_index | — | 0 | 17 | STRING | NULLABLE | The event log index | 事件 · 索引 <br>PUBLISHER_METADATA |
| event_memo | — | 0 | 16 | STRING | NULLABLE | The event log memo | 事件 · 附言 <br>PUBLISHER_METADATA |
| involved_account_id | — | 0 | 12 | STRING | NULLABLE | Account ID involved | involved · 账户 · 标识（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| receipt_id | — | 0 | 9 | STRING | NULLABLE | An unique id for the receipt | 回执 · 标识 <br>PUBLISHER_METADATA |
| shard_id | — | 0 | 7 | INTEGER | NULLABLE | The shard ID of the Chunk | 分片 · 标识 <br>PUBLISHER_METADATA |
| standard | — | 0 | 8 | STRING | NULLABLE | The fungible tokens standard. e.g. nep141.  | `standard` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| status | — | 0 | 15 | STRING | NULLABLE | Execution status. Contains the result in case of successful execution | 状态码 <br>PUBLISHER_METADATA |
| token_id | — | 0 | 18 | STRING | NULLABLE | The token ID | 代币标识 <br>PUBLISHER_METADATA |

#### ft_events_contracts_by_account

<!-- atlas-table "bigquery-public-data.crypto_near_mainnet_us.ft_events_contracts_by_account" -->

`MATERIALIZED_VIEW` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 NEAR Fungible Tokens event logs contracts by account。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| affected_account_id | — | 0 | 1 | STRING | NULLABLE | 未提供 | affected · 账户 · 标识（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| contract_account_id | — | 0 | 2 | STRING | NULLABLE | 未提供 | 合约 · 账户 · 标识 <br>INFERRED |

#### nft_events

<!-- atlas-table "bigquery-public-data.crypto_near_mainnet_us.nft_events" -->

`TABLE` · 粒度 包含 block_height 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 NEAR Non Fungible Tokens event logs.。

分区 TIME_UNIT_COLUMN / block_date / DAY。 分区过滤 —。 聚簇 contract_account_id。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| authorized_account_id | — | 0 | 14 | STRING | NULLABLE | Authorized Account ID | 已授权 · 账户 · 标识 <br>PUBLISHER_METADATA |
| block_date | — | 0 | 1 | DATE | NULLABLE | The date of the Block. Used to partition the table | 区块 · 日期 <br>PUBLISHER_METADATA |
| block_hash | — | 0 | 5 | STRING | NULLABLE | The hash of the Block | 区块哈希 <br>PUBLISHER_METADATA |
| block_height | — | 0 | 2 | INTEGER | NULLABLE | The height of the Block | 区块 · 高度 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 3 | INTEGER | NULLABLE | The timestamp of the Block | 区块时间戳 <br>PUBLISHER_METADATA |
| block_timestamp_utc | — | 0 | 4 | TIMESTAMP | NULLABLE | The timestamp of the Block in UTC | 区块 · 时间戳 · UTC <br>PUBLISHER_METADATA |
| cause | — | 0 | 15 | STRING | NULLABLE | The cause of the change | `cause` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| chunk_hash | — | 0 | 6 | STRING | NULLABLE | The hash of the Chunk | 分片块 · 哈希值 <br>PUBLISHER_METADATA |
| contract_account_id | — | 0 | 10 | STRING | NULLABLE | The contract account ID | 合约 · 账户 · 标识 <br>PUBLISHER_METADATA |
| event_index | — | 0 | 18 | STRING | NULLABLE | The event log index | 事件 · 索引 <br>PUBLISHER_METADATA |
| event_memo | — | 0 | 17 | STRING | NULLABLE | The event log memo | 事件 · 附言 <br>PUBLISHER_METADATA |
| new_owner_account_id | — | 0 | 13 | STRING | NULLABLE | New Owner Account ID | new · 所有者 · 账户 · 标识（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| old_owner_account_id | — | 0 | 12 | STRING | NULLABLE | Old Owner Account ID | old · 所有者 · 账户 · 标识（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| receipt_id | — | 0 | 9 | STRING | NULLABLE | An unique id for the receipt | 回执 · 标识 <br>PUBLISHER_METADATA |
| shard_id | — | 0 | 7 | INTEGER | NULLABLE | The shard ID of the Chunk | 分片 · 标识 <br>PUBLISHER_METADATA |
| standard | — | 0 | 8 | STRING | NULLABLE | The fungible tokens standard. e.g. nep141.  | `standard` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| status | — | 0 | 16 | STRING | NULLABLE | Execution status. Contains the result in case of successful execution | 状态码 <br>PUBLISHER_METADATA |
| token_id | — | 0 | 11 | STRING | NULLABLE | The token ID | 代币标识 <br>PUBLISHER_METADATA |

#### nft_events_contracts_by_account

<!-- atlas-table "bigquery-public-data.crypto_near_mainnet_us.nft_events_contracts_by_account" -->

`MATERIALIZED_VIEW` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 NEAR Non Fungible Tokens event logs contracts by account。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| contract_account_id | — | 0 | 3 | STRING | NULLABLE | 未提供 | 合约 · 账户 · 标识 <br>INFERRED |
| new_owner_account_id | — | 0 | 2 | STRING | NULLABLE | 未提供 | new · 所有者 · 账户 · 标识（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| old_owner_account_id | — | 0 | 1 | STRING | NULLABLE | 未提供 | old · 所有者 · 账户 · 标识（STRING）；部分术语和业务口径待核验。 <br>INFERRED |

#### receipt_actions

<!-- atlas-table "bigquery-public-data.crypto_near_mainnet_us.receipt_actions" -->

`TABLE` · 粒度 包含 block_height 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 Action Receipt represents a request to apply actions on the receiver_id side. It could be derived as a result of a Transaction execution or another ACTION Receipt processing. Action kind can be: ADD_KEY, CREATE_ACCOUNT, DELEGATE_ACTION, DELETE_ACCOUNT, DELETE_KEY, DEPLOY_CONTRACT, FUNCTION_CALL, STAKE, TRANSFER。

分区 TIME_UNIT_COLUMN / block_date / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| action_kind | — | 0 | 15 | STRING | NULLABLE | The action kind: ADD_KEY, CREATE_ACCOUNT	, DELEGATE_ACTION, DELETE_ACCOUNT, DELETE_KEY, DEPLOY_CONTRACT, FUNCTION_CALL, STAKE, TRANSFER | 动作 · 种类 <br>PUBLISHER_METADATA |
| args | — | 0 | 13 | STRING | NULLABLE | Arguments | 参数 <br>PUBLISHER_METADATA |
| block_date | — | 0 | 1 | DATE | NULLABLE | The date of the Block. Used to partition the table | 区块 · 日期 <br>PUBLISHER_METADATA |
| block_hash | — | 0 | 5 | STRING | NULLABLE | The hash of the Block | 区块哈希 <br>PUBLISHER_METADATA |
| block_height | — | 0 | 2 | INTEGER | NULLABLE | The height of the Block | 区块 · 高度 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 3 | INTEGER | NULLABLE | The timestamp of the Block in nanoseconds | 区块时间戳 <br>PUBLISHER_METADATA |
| block_timestamp_utc | — | 0 | 4 | TIMESTAMP | NULLABLE | The timestamp of the Block in UTC | 区块 · 时间戳 · UTC <br>PUBLISHER_METADATA |
| chunk_hash | — | 0 | 6 | STRING | NULLABLE | The hash of the Chunk | 分片块 · 哈希值 <br>PUBLISHER_METADATA |
| gas_price | — | 0 | 10 | STRING | NULLABLE | The gas fee | Gas 单价 <br>PUBLISHER_METADATA |
| index_in_action_receipt | — | 0 | 8 | INTEGER | NULLABLE | The index in the ACTION receipt | 索引 · in · 动作 · 回执（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| is_delegate_action | — | 0 | 17 | BOOLEAN | NULLABLE | Flag for delegate action | 是否 · 受托方 · 动作 <br>PUBLISHER_METADATA |
| receipt_id | — | 0 | 9 | STRING | NULLABLE | An unique id for the receipt | 回执 · 标识 <br>PUBLISHER_METADATA |
| receipt_predecessor_account_id | — | 0 | 14 | STRING | NULLABLE | The account ID which issued a receipt. In case of a gas or deposit refund, the account ID is system | 回执 · predecessor · 账户 · 标识（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| receipt_receiver_account_id | — | 0 | 16 | STRING | NULLABLE | The destination account ID | 回执 · 接收方 · 账户 · 标识 <br>PUBLISHER_METADATA |
| shard_id | — | 0 | 7 | INTEGER | NULLABLE | The shard ID of the Chunk | 分片 · 标识 <br>PUBLISHER_METADATA |
| signer_account_id | — | 0 | 11 | STRING | NULLABLE | An account on which behalf the origin transaction is signed | 签名方 · 账户 · 标识 <br>PUBLISHER_METADATA |
| signer_public_key | — | 0 | 12 | STRING | NULLABLE | An access key which was used to sign the origin transaction | 签名方 · 公开 · 键 <br>PUBLISHER_METADATA |

#### receipt_details

<!-- atlas-table "bigquery-public-data.crypto_near_mainnet_us.receipt_details" -->

`TABLE` · 粒度 包含 block_height 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 All cross-contract (we assume that each account lives in its own shard) communication in Near happens through Receipts. Receipts are stateful in a sense that they serve not only as messages between accounts but also can be stored in the account storage to await DataReceipts. Each receipt has a predecessor_id (who sent it) and receiver_id the current account. 。

分区 TIME_UNIT_COLUMN / block_date / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_date | — | 0 | 1 | DATE | NULLABLE | The date of the Block. Used to partition the table | 区块 · 日期 <br>PUBLISHER_METADATA |
| block_hash | — | 0 | 5 | STRING | NULLABLE | The hash of the Block | 区块哈希 <br>PUBLISHER_METADATA |
| block_height | — | 0 | 2 | INTEGER | NULLABLE | The height of the Block | 区块 · 高度 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 3 | INTEGER | NULLABLE | The timestamp of the Block in nanoseconds | 区块时间戳 <br>PUBLISHER_METADATA |
| block_timestamp_utc | — | 0 | 4 | TIMESTAMP | NULLABLE | The timestamp of the Block in UTC | 区块 · 时间戳 · UTC <br>PUBLISHER_METADATA |
| chunk_hash | — | 0 | 6 | STRING | NULLABLE | The hash of the Chunk | 分片块 · 哈希值 <br>PUBLISHER_METADATA |
| data_id | — | 0 | 11 | STRING | NULLABLE | An unique DATA receipt identifier | 数据 · 标识 <br>PUBLISHER_METADATA |
| index_in_chunk | — | 0 | 8 | INTEGER | NULLABLE | The index in the Chunk | 索引 · in · 分片块（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| predecessor_account_id | — | 0 | 12 | STRING | NULLABLE | The account ID which issued a receipt. In case of a gas or deposit refund, the account ID is system | predecessor · 账户 · 标识（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| receipt | — | 0 | 14 | STRING | NULLABLE | Receipt details | 回执 <br>PUBLISHER_METADATA |
| receipt_id | — | 0 | 10 | STRING | NULLABLE | An unique id for the receipt | 回执 · 标识 <br>PUBLISHER_METADATA |
| receipt_kind | — | 0 | 9 | STRING | NULLABLE | There are 2 types of Receipt: ACTION and DATA. An ACTION receipt is a request to apply Actions, while a DATA receipt is a result of the application of these actions | 回执 · 种类 <br>PUBLISHER_METADATA |
| receiver_account_id | — | 0 | 13 | STRING | NULLABLE | The destination account ID | 接收方 · 账户 · 标识 <br>PUBLISHER_METADATA |
| shard_id | — | 0 | 7 | INTEGER | NULLABLE | The shard ID of the Chunk | 分片 · 标识 <br>PUBLISHER_METADATA |

#### receipt_origin_transaction

<!-- atlas-table "bigquery-public-data.crypto_near_mainnet_us.receipt_origin_transaction" -->

`TABLE` · 粒度 包含 block_height 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 Tracks the transaction that originated the receipt。

分区 TIME_UNIT_COLUMN / block_date / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| _record_last_updated_utc | — | 0 | 7 | TIMESTAMP | NULLABLE | 未提供 | record · 最近一次 · 更新 · UTC（TIMESTAMP）；部分术语和业务口径待核验。 <br>INFERRED |
| block_date | — | 0 | 1 | DATE | NULLABLE | The date of the Block. Used to partition the table | 区块 · 日期 <br>PUBLISHER_METADATA |
| block_height | — | 0 | 2 | INTEGER | NULLABLE | The height of the Block | 区块 · 高度 <br>PUBLISHER_METADATA |
| data_id | — | 0 | 5 | STRING | NULLABLE | An unique DATA receipt identifier | 数据 · 标识 <br>PUBLISHER_METADATA |
| originated_from_transaction_hash | — | 0 | 6 | STRING | NULLABLE | The transaction hash that originated the receipt | originated · 发出方 · 交易 · 哈希值（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| receipt_id | — | 0 | 4 | STRING | NULLABLE | An unique id for the receipt | 回执 · 标识 <br>PUBLISHER_METADATA |
| receipt_kind | — | 0 | 3 | STRING | NULLABLE | There are 2 types of Receipt: ACTION and DATA. An ACTION receipt is a request to apply Actions, while a DATA receipt is a result of the application of these actions | 回执 · 种类 <br>PUBLISHER_METADATA |

#### transaction_actions

<!-- atlas-table "bigquery-public-data.crypto_near_mainnet_us.transaction_actions" -->

`TABLE` · 粒度 交易动作条目（按表名语义推定，未验证唯一键）。

原始表说明 Each transaction can have one or multiple Actions, which are the actual operations to be performed on the Receiver account. Action kind can be: ADD_KEY, CREATE_ACCOUNT, DELEGATE_ACTION, DELETE_ACCOUNT, DELETE_KEY, DEPLOY_CONTRACT, FUNCTION_CALL, STAKE, TRANSFER。

分区 TIME_UNIT_COLUMN / block_date / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| action_kind | — | 0 | 12 | STRING | NULLABLE | The action kind: ADD_KEY, CREATE_ACCOUNT	, DELEGATE_ACTION, DELETE_ACCOUNT, DELETE_KEY, DEPLOY_CONTRACT, FUNCTION_CALL, STAKE, TRANSFER | 动作 · 种类 <br>PUBLISHER_METADATA |
| args | — | 0 | 13 | STRING | NULLABLE | Arguments | 参数 <br>PUBLISHER_METADATA |
| block_date | — | 0 | 1 | DATE | NULLABLE | The date of the Block. Used to partition the table | 区块 · 日期 <br>PUBLISHER_METADATA |
| block_height | — | 0 | 2 | INTEGER | NULLABLE | The height of the Block | 区块 · 高度 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 3 | INTEGER | NULLABLE | The timestamp of the Block in nanoseconds | 区块时间戳 <br>PUBLISHER_METADATA |
| block_timestamp_utc | — | 0 | 4 | TIMESTAMP | NULLABLE | The timestamp of the Block in UTC | 区块 · 时间戳 · UTC <br>PUBLISHER_METADATA |
| converted_into_receipt_id | — | 0 | 7 | STRING | NULLABLE | Receipt ID that the transaction was converted. | converted · into · 回执 · 标识（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| index_in_transaction | — | 0 | 11 | INTEGER | NULLABLE | The index in the transaction actions | 索引 · in · 交易（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| receiver_account_id | — | 0 | 10 | STRING | NULLABLE | Receiver account for this transaction | 接收方 · 账户 · 标识 <br>PUBLISHER_METADATA |
| signer_account_id | — | 0 | 8 | STRING | NULLABLE | An account on which behalf transaction is signed | 签名方 · 账户 · 标识 <br>PUBLISHER_METADATA |
| signer_public_key | — | 0 | 9 | STRING | NULLABLE | An access key which was used to sign a transaction | 签名方 · 公开 · 键 <br>PUBLISHER_METADATA |
| transaction_hash | — | 0 | 5 | STRING | NULLABLE | The transaction hash | 交易哈希 <br>PUBLISHER_METADATA |
| transaction_status | — | 0 | 6 | STRING | NULLABLE | Transaction status | 交易 · 状态码 <br>PUBLISHER_METADATA |

#### transactions

<!-- atlas-table "bigquery-public-data.crypto_near_mainnet_us.transactions" -->

`TABLE` · 粒度 交易（按表名语义推定，未验证唯一键）。

原始表说明 Transaction is the main way of interraction between a user and a blockchain. Transaction contains: Signer account ID, Receiver account ID, and Actions.。

分区 TIME_UNIT_COLUMN / block_date / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_date | — | 0 | 1 | DATE | NULLABLE | The date of the Block. Used to partition the table | 区块 · 日期 <br>PUBLISHER_METADATA |
| block_hash | — | 0 | 5 | STRING | NULLABLE | The hash of the Block | 区块哈希 <br>PUBLISHER_METADATA |
| block_height | — | 0 | 2 | INTEGER | NULLABLE | The height of the Block | 区块 · 高度 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 3 | INTEGER | NULLABLE | The timestamp of the Block in nanoseconds | 区块时间戳 <br>PUBLISHER_METADATA |
| block_timestamp_utc | — | 0 | 4 | TIMESTAMP | NULLABLE | The timestamp of the Block in UTC | 区块 · 时间戳 · UTC <br>PUBLISHER_METADATA |
| chunk_hash | — | 0 | 6 | STRING | NULLABLE | The hash of the Chunk | 分片块 · 哈希值 <br>PUBLISHER_METADATA |
| converted_into_receipt_id | — | 0 | 16 | STRING | NULLABLE | Receipt ID that the transaction was converted. | converted · into · 回执 · 标识（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| index_in_chunk | — | 0 | 9 | INTEGER | NULLABLE | The index in the Chunk | 索引 · in · 分片块（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| nonce | — | 0 | 12 | INTEGER | NULLABLE | Nonce is used to determine order of transaction in the pool. It increments for a combination of `signer_id` and `public_key` | 随机数或序号 <br>PUBLISHER_METADATA |
| receipt_conversion_gas_burnt | — | 0 | 17 | INTEGER | NULLABLE | Gas burnt in the receipt conversion | 回执 · conversion · Gas · burnt（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| receipt_conversion_tokens_burnt | — | 0 | 18 | FLOAT | NULLABLE | Tokens burnt in the receipt conversion | 回执 · conversion · 代币 · burnt（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| receiver_account_id | — | 0 | 13 | STRING | NULLABLE | Receiver account for this transaction | 接收方 · 账户 · 标识 <br>PUBLISHER_METADATA |
| shard_id | — | 0 | 7 | INTEGER | NULLABLE | The shard ID of the Chunk | 分片 · 标识 <br>PUBLISHER_METADATA |
| signature | — | 0 | 14 | STRING | NULLABLE | A signature of a hash of the Borsh-serialized Transaction | 签名 <br>PUBLISHER_METADATA |
| signer_account_id | — | 0 | 10 | STRING | NULLABLE | An account on which behalf transaction is signed | 签名方 · 账户 · 标识 <br>PUBLISHER_METADATA |
| signer_public_key | — | 0 | 11 | STRING | NULLABLE | An access key which was used to sign a transaction | 签名方 · 公开 · 键 <br>PUBLISHER_METADATA |
| status | — | 0 | 15 | STRING | NULLABLE | Transaction status | 状态码 <br>PUBLISHER_METADATA |
| transaction_hash | — | 0 | 8 | STRING | NULLABLE | The transaction hash | 交易哈希 <br>PUBLISHER_METADATA |

## 同链版本与跨链对照


当前同链版本或跨链数据集未达到比较条件。

## 已知限制

中文说明为 Atlas 术语解释。业务含义待核验的字段保留 API 类型与模式。同名字段可能具有不同业务语义。逻辑关联未用链上数据验证唯一性、引用完整性或基数。
