# Stellar · BigQuery 数据字典

快照 UTC **2026-11-26-review**。

架构标签 Account-based。Atlas 研究分类；支持重叠；所覆盖网络与数据范围见 dwd_datasets。

[返回全局目录](../index.md) · [分析口径](../data_dictionary.md)

## 数据集与表

### crypto-stellar.crypto_stellar

<!-- atlas-dataset crypto-stellar.crypto_stellar 40 1107 2115 -->

**Mainnet / mainnet** · THIRD_PARTY · UNKNOWN · ACCESSIBLE

采集于 2026-11-26T11:46:55+00:00。位置 US。覆盖范围 —。

用途与来源说明 Stellar is a layer-1 open-source, decentralized, peer-to-peer blockchain network that provides a framework for developers to create applications, issue assets, and connect to existing financial rails. Stellar is designed to enable creators, innovators, and developers to build projects on the network that can interoperate with each other.<br><br>This dataset is maintained by the Stellar Development Foundation and contains all historical transactions, operations and events since the genesis ledger. It is meant to be used as an analytics dataset and should not be used for real time operations.<br><br>For more information, use our Developer Docs: https://developers.stellar.org/docs/category/accessing-historical-data。 [发现来源](https://developers.stellar.org/docs/data/analytics/hubble/analyst-guide/viewing-metadata)

分类依据 发现来源中的链名称与数据集标识对照；Atlas 架构分类；侧链或执行子网按已采集范围标注；仅据 API 可访问性、结构与修订时间，生命周期待确认；公开目录上下文与数据集命名；未单列网络的链历史数据默认主网；项目所有者与发现来源。

[逻辑 ER 图源](../../diagrams/er/crypto-stellar.crypto_stellar.mmd) · 已采集 40 表、2115 字段路径。

#### 逻辑关联

| 起始表和字段 | 目标表和字段 | 证据 | 说明 |
| --- | --- | --- | --- |
| crypto-stellar.crypto_stellar.token_transfers_raw_v2 transaction_hash | crypto-stellar.crypto_stellar.history_transactions transaction_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| crypto-stellar.crypto_stellar.token_transfers_raw transaction_hash | crypto-stellar.crypto_stellar.history_transactions transaction_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| crypto-stellar.crypto_stellar.history_contract_events transaction_hash | crypto-stellar.crypto_stellar.history_transactions transaction_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| crypto-stellar.crypto_stellar.history_contract_events_v2 transaction_hash | crypto-stellar.crypto_stellar.history_transactions transaction_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| crypto-stellar.crypto_stellar.enriched_history_operations transaction_hash | crypto-stellar.crypto_stellar.history_transactions transaction_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |

#### account_signers

<!-- atlas-table "crypto-stellar.crypto_stellar.account_signers" -->

`TABLE` · 粒度 包含 ledger_sequence、account_id 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / batch_run_date / MONTH。 分区过滤 —。 聚簇 account_id, signer, last_modified_ledger。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| account_id | — | 0 | 1 | STRING | NULLABLE | The unique identifier of the account. | 账户 · 标识 <br>PUBLISHER_METADATA |
| batch_id | — | 0 | 8 | STRING | NULLABLE | String representation of the run id for a given DAG in Airflow. Takes the form of "scheduled__&lt;batch_end_date&gt;-&lt;dag_alias&gt;". Batch ids are unique to the batch and help with monitoring and rerun capabilities | 批次 · 标识 <br>PUBLISHER_METADATA |
| batch_insert_ts | — | 0 | 10 | TIMESTAMP | NULLABLE | The timestamp in UTC when a batch of records was inserted into the database. This field can help identify if a batch executed in real time or as part of a backfill. The timestamp should not be used during ad hoc analysis and is useful for data engineering purposes. | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA · 批次写入数据库的 UTC 时点，与账本关闭时间独立。 [依据](https://bigquery.googleapis.com/bigquery/v2/projects/crypto-stellar/datasets/crypto_stellar/tables/account_signers) |
| batch_run_date | — | 0 | 9 | DATETIME | NULLABLE | The start date for the batch interval. When taken with the date in the batch_id, the date represents the interval of ledgers processed. The batch run date can be seen as a proxy of closed_at for a ledger. | 批任务运行日期 <br>PUBLISHER_METADATA |
| closed_at | — | 0 | 11 | TIMESTAMP | NULLABLE | Timestamp in UTC when this ledger closed and committed to the network. Ledgers are expected to close ~every 5 seconds | 关闭时间 <br>PUBLISHER_METADATA |
| closed_at_ms | — | 0 | 12 | TIMESTAMP | NULLABLE | Ledger close time in milliseconds since the Unix epoch | 已关闭 · 发生时间 · 毫秒 <br>PUBLISHER_METADATA |
| deleted | — | 0 | 7 | BOOLEAN | NULLABLE | Indicates whether the ledger entry (account, claimable balance, trust line, offer, liquidity pool) has been deleted or not. Once an entry is deleted, it cannot be recovered. | `deleted` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA · 标志账本条目是否已删除。 [依据](https://bigquery.googleapis.com/bigquery/v2/projects/crypto-stellar/datasets/crypto_stellar/tables/account_signers) |
| last_modified_ledger | — | 0 | 5 | INTEGER | NULLABLE | The ledger sequence number when the ledger entry was last modified. Deletions do not count as a modification and will report the prior modification sequence number | 最近一次 · modified · 账本（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA · 账本条目最后修改时的账本序号。原定义不把删除作为修改。 [依据](https://bigquery.googleapis.com/bigquery/v2/projects/crypto-stellar/datasets/crypto_stellar/tables/account_signers) |
| ledger_entry_change | — | 0 | 6 | INTEGER | NULLABLE | Code that describes the ledger entry change type that was applied to the ledger entry. | 账本 · 条目 · 变动 <br>PUBLISHER_METADATA |
| ledger_sequence | — | 0 | 13 | INTEGER | NULLABLE | The sequence number of this ledger. It represents the order of the ledger within the Stellar blockchain. Each ledger has a unique sequence number that increments with every new ledger, ensuring that ledgers are processed in the correct order. | 账本序列号 <br>PUBLISHER_METADATA |
| signer | — | 0 | 2 | STRING | NULLABLE | The address of the account that is allowed to authorize (sign) transactions for another account. This process is called multi-sig. | 签名方 <br>PUBLISHER_METADATA |
| sponsor | — | 0 | 4 | STRING | NULLABLE | The account address of the sponsor who is paying the reserves for this ledger entry. | 赞助账户 <br>PUBLISHER_METADATA |
| weight | — | 0 | 3 | FLOAT | NULLABLE | The numeric weight of the signer. All weights on a transaction are added up and used to determine if a transaction meets the threshold requirements to complete the transaction. | 权重 <br>PUBLISHER_METADATA |

#### account_signers_v2

<!-- atlas-table "crypto-stellar.crypto_stellar.account_signers_v2" -->

`TABLE` · 粒度 包含 ledger_sequence、account_id 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / closed_at / DAY。 分区过滤 —。 聚簇 account_id, signer。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| account_id | — | 0 | 1 | STRING | NULLABLE | 未提供 | 账户 · 标识 <br>INFERRED |
| batch_id | — | 0 | 8 | STRING | NULLABLE | 未提供 | 批次 · 标识 <br>INFERRED |
| batch_insert_ts | — | 0 | 10 | TIMESTAMP | NULLABLE | 未提供 | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>INFERRED |
| batch_run_date | — | 0 | 9 | DATETIME | NULLABLE | 未提供 | 批任务运行日期 <br>INFERRED |
| closed_at | — | 0 | 11 | TIMESTAMP | NULLABLE | 未提供 | 关闭时间 <br>INFERRED |
| closed_at_ms | — | 0 | 12 | TIMESTAMP | NULLABLE | 未提供 | 已关闭 · 发生时间 · 毫秒 <br>INFERRED |
| deleted | — | 0 | 7 | BOOLEAN | NULLABLE | 未提供 | `deleted` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>UNKNOWN |
| last_modified_ledger | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 最近一次 · modified · 账本（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| ledger_entry_change | — | 0 | 6 | INTEGER | NULLABLE | 未提供 | 账本 · 条目 · 变动 <br>INFERRED |
| ledger_sequence | — | 0 | 13 | INTEGER | NULLABLE | 未提供 | 账本序列号 <br>INFERRED |
| signer | — | 0 | 2 | STRING | NULLABLE | 未提供 | 签名方 <br>INFERRED |
| sponsor | — | 0 | 4 | STRING | NULLABLE | 未提供 | 赞助账户 <br>INFERRED |
| weight | — | 0 | 3 | FLOAT | NULLABLE | 未提供 | 权重 <br>INFERRED |

#### accounts

<!-- atlas-table "crypto-stellar.crypto_stellar.accounts" -->

`TABLE` · 粒度 账户或账户观测记录（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / batch_run_date / MONTH。 分区过滤 —。 聚簇 account_id, last_modified_ledger。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| account_id | — | 0 | 1 | STRING | NULLABLE | The unique identifier of the account. | 账户 · 标识 <br>PUBLISHER_METADATA |
| balance | — | 0 | 2 | FLOAT | NULLABLE | The number of units of XLM held by the account | 余额 <br>PUBLISHER_METADATA |
| batch_id | — | 0 | 17 | STRING | NULLABLE | String representation of the run id for a given DAG in Airflow. Takes the form of "scheduled__&lt;batch_end_date&gt;-&lt;dag_alias&gt;". Batch ids are unique to the batch and help with monitoring and rerun capabilities | 批次 · 标识 <br>PUBLISHER_METADATA |
| batch_insert_ts | — | 0 | 19 | TIMESTAMP | NULLABLE | The timestamp in UTC when a batch of records was inserted into the database. This field can help identify if a batch executed in real time or as part of a backfill. The timestamp should not be used during ad hoc analysis and is useful for data engineering purposes. | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA · 批次写入数据库的 UTC 时点，与账本关闭时间独立。 [依据](https://bigquery.googleapis.com/bigquery/v2/projects/crypto-stellar/datasets/crypto_stellar/tables/accounts) |
| batch_run_date | — | 0 | 18 | DATETIME | NULLABLE | The start date for the batch interval. When taken with the date in the batch_id, the date represents the interval of ledgers processed. The batch run date can be seen as a proxy of closed_at for a ledger. | 批任务运行日期 <br>PUBLISHER_METADATA |
| buying_liabilities | — | 0 | 3 | FLOAT | NULLABLE | The sum of all buy offers owned by this account for XLM only | 买入 · liabilities（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA · 账户持有的 XLM 买单所产生的汇总买入负债。 [依据](https://bigquery.googleapis.com/bigquery/v2/projects/crypto-stellar/datasets/crypto_stellar/tables/accounts) |
| closed_at | — | 0 | 25 | TIMESTAMP | NULLABLE | Timestamp in UTC when this ledger closed and committed to the network. Ledgers are expected to close ~every 5 seconds | 关闭时间 <br>PUBLISHER_METADATA |
| closed_at_ms | — | 0 | 26 | TIMESTAMP | NULLABLE | Ledger close time in milliseconds since the Unix epoch | 已关闭 · 发生时间 · 毫秒 <br>PUBLISHER_METADATA |
| deleted | — | 0 | 16 | BOOLEAN | NULLABLE | Indicates whether the ledger entry (account, claimable balance, trust line, offer, liquidity pool) has been deleted or not. Once an entry is deleted, it cannot be recovered. | `deleted` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA · 标志账本条目是否已删除。 [依据](https://bigquery.googleapis.com/bigquery/v2/projects/crypto-stellar/datasets/crypto_stellar/tables/accounts) |
| flags | — | 0 | 8 | INTEGER | NULLABLE | Denotes the enabling and disabling of certain asset issuer privileges. | 标志位 <br>PUBLISHER_METADATA |
| home_domain | — | 0 | 9 | STRING | NULLABLE | URL of home domain linked to wallet | `home_domain` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| inflation_destination | — | 0 | 7 | STRING | NULLABLE | Deprecated: The account address to receive an inflation payment when they are disbursed on the network. | inflation · 目标（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| last_modified_ledger | — | 0 | 14 | INTEGER | NULLABLE | The ledger sequence number when the ledger entry was last modified. Deletions do not count as a modification and will report the prior modification sequence number | 最近一次 · modified · 账本（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA · 账本条目最后修改时的账本序号。原定义不把删除作为修改。 [依据](https://bigquery.googleapis.com/bigquery/v2/projects/crypto-stellar/datasets/crypto_stellar/tables/accounts) |
| ledger_entry_change | — | 0 | 15 | INTEGER | NULLABLE | Code that describes the ledger entry change type that was applied to the ledger entry. | 账本 · 条目 · 变动 <br>PUBLISHER_METADATA |
| ledger_sequence | — | 0 | 27 | INTEGER | NULLABLE | The sequence number of this ledger. It represents the order of the ledger within the Stellar blockchain. Each ledger has a unique sequence number that increments with every new ledger, ensuring that ledgers are processed in the correct order. | 账本序列号 <br>PUBLISHER_METADATA |
| master_weight | — | 0 | 10 | INTEGER | NULLABLE | The weight of the master key, which is the private key for this account. If a master key is '0', the account is locked and cannot be used. | master · 权重（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| num_sponsored | — | 0 | 21 | INTEGER | NULLABLE | The number of reserves sponsored for this account (meaning another account is paying for the minimum balance). Sponsored entries do not incur any reserve requirement on the account that owns the entry. | 数量或编号 · 受赞助 <br>PUBLISHER_METADATA |
| num_sponsoring | — | 0 | 22 | INTEGER | NULLABLE | The number of reserves sponsored by this account. Entries sponsored by this account incur a reserve requirement. | 数量或编号 · 赞助中的 <br>PUBLISHER_METADATA |
| num_subentries | — | 0 | 6 | INTEGER | NULLABLE | The total number of ledger entries connected to this account. Ledger entries include: trustlines, offers, signers, and data entries. (Claimable balances are counted under sponsoring entries, not subentries). Any newly created trustline, offer, signer or data entry will increase the number of subentries by 1. Accounts may have up to 1,000 subentries | 数量或编号 · subentries（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| selling_liabilities | — | 0 | 4 | FLOAT | NULLABLE | The sum of all sell offers owned by this account for XLM only | 卖出 · liabilities（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA · 账户持有的 XLM 卖单所产生的汇总卖出负债。 [依据](https://bigquery.googleapis.com/bigquery/v2/projects/crypto-stellar/datasets/crypto_stellar/tables/accounts) |
| sequence_ledger | — | 0 | 23 | INTEGER | NULLABLE | The unsigned 32-bit ledger number of the sequence number's age. | 序列号相关账本 <br>PUBLISHER_METADATA |
| sequence_number | — | 0 | 5 | INTEGER | NULLABLE | The account's current sequence number. The sequence number controls operations applied to an account. Operations must submit a unique sequence number that is incremented by 1 in order to apply the operation to the account so that account changes will not collide within a ledger. | 序列编号 <br>PUBLISHER_METADATA |
| sequence_time | — | 0 | 24 | TIMESTAMP | NULLABLE | The UNIX timestamp of the sequence number's age. | 序号 · 时间 <br>PUBLISHER_METADATA |
| sponsor | — | 0 | 20 | STRING | NULLABLE | The account address of the sponsor who is paying the reserves for this ledger entry. | 赞助账户 <br>PUBLISHER_METADATA |
| threshold_high | — | 0 | 13 | INTEGER | NULLABLE | The sum of the weight of all signatures that sign a transaction for the high threshold operation. The weight must exceed the set threshold for the operation to succeed. | 阈值 · 高 <br>PUBLISHER_METADATA |
| threshold_low | — | 0 | 11 | INTEGER | NULLABLE | The sum of the weight of all signatures that sign a transaction for the low threshold operation. The weight must exceed the set threshold for the operation to succeed. | 阈值 · 低 <br>PUBLISHER_METADATA |
| threshold_medium | — | 0 | 12 | INTEGER | NULLABLE | The sum of the weight of all signatures that sign a transaction for the medium threshold operation. The weight must exceed the set threshold for the operation to succeed. | 阈值 · 中 <br>PUBLISHER_METADATA |

#### accounts_v2

<!-- atlas-table "crypto-stellar.crypto_stellar.accounts_v2" -->

`TABLE` · 粒度 账户或账户观测记录（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / closed_at / DAY。 分区过滤 —。 聚簇 account_id。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| account_id | — | 0 | 1 | STRING | NULLABLE | 未提供 | 账户 · 标识 <br>INFERRED |
| balance | — | 0 | 2 | FLOAT | NULLABLE | 未提供 | 余额 <br>INFERRED |
| batch_id | — | 0 | 17 | STRING | NULLABLE | 未提供 | 批次 · 标识 <br>INFERRED |
| batch_insert_ts | — | 0 | 19 | TIMESTAMP | NULLABLE | 未提供 | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>INFERRED |
| batch_run_date | — | 0 | 18 | DATETIME | NULLABLE | 未提供 | 批任务运行日期 <br>INFERRED |
| buying_liabilities | — | 0 | 3 | FLOAT | NULLABLE | 未提供 | 买入 · liabilities（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| closed_at | — | 0 | 25 | TIMESTAMP | NULLABLE | 未提供 | 关闭时间 <br>INFERRED |
| closed_at_ms | — | 0 | 26 | TIMESTAMP | NULLABLE | 未提供 | 已关闭 · 发生时间 · 毫秒 <br>INFERRED |
| deleted | — | 0 | 16 | BOOLEAN | NULLABLE | 未提供 | `deleted` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>UNKNOWN |
| flags | — | 0 | 8 | INTEGER | NULLABLE | 未提供 | 标志位 <br>INFERRED |
| home_domain | — | 0 | 9 | STRING | NULLABLE | 未提供 | `home_domain` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| inflation_destination | — | 0 | 7 | STRING | NULLABLE | 未提供 | inflation · 目标（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| last_modified_ledger | — | 0 | 14 | INTEGER | NULLABLE | 未提供 | 最近一次 · modified · 账本（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| ledger_entry_change | — | 0 | 15 | INTEGER | NULLABLE | 未提供 | 账本 · 条目 · 变动 <br>INFERRED |
| ledger_sequence | — | 0 | 27 | INTEGER | NULLABLE | 未提供 | 账本序列号 <br>INFERRED |
| master_weight | — | 0 | 10 | INTEGER | NULLABLE | 未提供 | master · 权重（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| num_sponsored | — | 0 | 21 | INTEGER | NULLABLE | 未提供 | 数量或编号 · 受赞助 <br>INFERRED |
| num_sponsoring | — | 0 | 22 | INTEGER | NULLABLE | 未提供 | 数量或编号 · 赞助中的 <br>INFERRED |
| num_subentries | — | 0 | 6 | INTEGER | NULLABLE | 未提供 | 数量或编号 · subentries（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| selling_liabilities | — | 0 | 4 | FLOAT | NULLABLE | 未提供 | 卖出 · liabilities（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| sequence_ledger | — | 0 | 23 | INTEGER | NULLABLE | 未提供 | 序列号相关账本 <br>INFERRED |
| sequence_number | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 序列编号 <br>INFERRED |
| sequence_time | — | 0 | 24 | TIMESTAMP | NULLABLE | 未提供 | 序号 · 时间 <br>INFERRED |
| sponsor | — | 0 | 20 | STRING | NULLABLE | 未提供 | 赞助账户 <br>INFERRED |
| threshold_high | — | 0 | 13 | INTEGER | NULLABLE | 未提供 | 阈值 · 高 <br>INFERRED |
| threshold_low | — | 0 | 11 | INTEGER | NULLABLE | 未提供 | 阈值 · 低 <br>INFERRED |
| threshold_medium | — | 0 | 12 | INTEGER | NULLABLE | 未提供 | 阈值 · 中 <br>INFERRED |

#### claimable_balances

<!-- atlas-table "crypto-stellar.crypto_stellar.claimable_balances" -->

`TABLE` · 粒度 包含 ledger_sequence 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / batch_run_date / MONTH。 分区过滤 —。 聚簇 asset_id, last_modified_ledger。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| asset_amount | — | 0 | 7 | FLOAT | NULLABLE | The amount of the asset that can be claimed. | 资产 · 金额 <br>PUBLISHER_METADATA |
| asset_code | — | 0 | 4 | STRING | NULLABLE | The 4 or 12 character code representation of the asset on the network. | 资产 · 代码 <br>PUBLISHER_METADATA |
| asset_id | — | 0 | 6 | INTEGER | NULLABLE | The Farm Hash encoding of Asset Code + Asset Issuer + Asset Type. This field is optimized for cross table joins since integer joins are less expensive than the original asset id components. | 资产 · 标识 <br>PUBLISHER_METADATA |
| asset_issuer | — | 0 | 5 | STRING | NULLABLE | The account address of the original asset issuer that created the asset. | 资产 · 发行者 <br>PUBLISHER_METADATA |
| asset_type | — | 0 | 3 | STRING | NULLABLE | The identifier for type of asset code, can be an alphanumeric with 4 characters, 12 characters or the native asset to the network, XLM. | 资产 · 类型 <br>PUBLISHER_METADATA |
| balance_id | — | 0 | 1 | STRING | NULLABLE | A unique identifier for this claimable balance. The Balance id is a compilation of `Balance Type` + `SHA-256 hash history_operation_id` | 余额 · 标识 <br>PUBLISHER_METADATA |
| balance_id_strkey | — | 0 | 19 | STRING | NULLABLE | The claimable balance identifier encoded as a strkey, a base32 string starting with `B`. This is the form Horizon and the SDKs use; `balance_id` holds the same identifier as hex. | 余额 · 标识 · strkey（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| batch_id | — | 0 | 13 | STRING | NULLABLE | String representation of the run id for a given DAG in Airflow. Takes the form of "scheduled__&lt;batch_end_date&gt;-&lt;dag_alias&gt;". Batch ids are unique to the batch and help with monitoring and rerun capabilities | 批次 · 标识 <br>PUBLISHER_METADATA |
| batch_insert_ts | — | 0 | 15 | TIMESTAMP | NULLABLE | The timestamp in UTC when a batch of records was inserted into the database. This field can help identify if a batch executed in real time or as part of a backfill. The timestamp should not be used during ad hoc analysis and is useful for data engineering purposes. | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA · 批次写入数据库的 UTC 时点，与账本关闭时间独立。 [依据](https://bigquery.googleapis.com/bigquery/v2/projects/crypto-stellar/datasets/crypto_stellar/tables/claimable_balances) |
| batch_run_date | — | 0 | 14 | DATETIME | NULLABLE | The start date for the batch interval. When taken with the date in the batch_id, the date represents the interval of ledgers processed. The batch run date can be seen as a proxy of closed_at for a ledger. | 批任务运行日期 <br>PUBLISHER_METADATA |
| claimants | — | 0 | 2 | RECORD | REPEATED | The list of entries which are eligible to claim the balance and preconditions that must be fulfilled to claim. | 申领者 <br>PUBLISHER_METADATA |
| claimants.destination | claimants | 1 | 1 | STRING | NULLABLE | The account id who can claim the balance. | 目标 <br>PUBLISHER_METADATA |
| claimants.predicate | claimants | 1 | 2 | RECORD | REPEATED | The condition which must be satisfied so the destination can claim the balance. The predicate can include logical rules using AND, OR and NOT logic. | 条件 <br>PUBLISHER_METADATA |
| claimants.predicate.abs_before | claimants.predicate | 2 | 2 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.abs_before_epoch | claimants.predicate | 2 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.and | claimants.predicate | 2 | 5 | RECORD | REPEATED | 未提供 | 逻辑与 <br>INFERRED |
| claimants.predicate.and.abs_before | claimants.predicate.and | 3 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.and.abs_before_epoch | claimants.predicate.and | 3 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.and.and | claimants.predicate.and | 3 | 7 | RECORD | REPEATED | 未提供 | 逻辑与 <br>INFERRED |
| claimants.predicate.and.and.abs_before | claimants.predicate.and.and | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.and.and.abs_before_epoch | claimants.predicate.and.and | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.and.and.rel_before | claimants.predicate.and.and | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.and.and.unconditional | claimants.predicate.and.and | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.and.not | claimants.predicate.and | 3 | 5 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| claimants.predicate.and.not.abs_before | claimants.predicate.and.not | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.and.not.abs_before_epoch | claimants.predicate.and.not | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.and.not.rel_before | claimants.predicate.and.not | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.and.not.unconditional | claimants.predicate.and.not | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.and.or | claimants.predicate.and | 3 | 6 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| claimants.predicate.and.or.abs_before | claimants.predicate.and.or | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.and.or.abs_before_epoch | claimants.predicate.and.or | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.and.or.or | claimants.predicate.and.or | 4 | 5 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| claimants.predicate.and.or.or.abs_before | claimants.predicate.and.or.or | 5 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.and.or.or.abs_before_epoch | claimants.predicate.and.or.or | 5 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.and.or.or.rel_before | claimants.predicate.and.or.or | 5 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.and.or.or.unconditional | claimants.predicate.and.or.or | 5 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.and.or.rel_before | claimants.predicate.and.or | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.and.or.unconditional | claimants.predicate.and.or | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.and.rel_before | claimants.predicate.and | 3 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.and.unconditional | claimants.predicate.and | 3 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.not | claimants.predicate | 2 | 6 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| claimants.predicate.not.abs_before | claimants.predicate.not | 3 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.not.abs_before_epoch | claimants.predicate.not | 3 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.not.and | claimants.predicate.not | 3 | 5 | RECORD | REPEATED | 未提供 | 逻辑与 <br>INFERRED |
| claimants.predicate.not.and.abs_before | claimants.predicate.not.and | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.not.and.abs_before_epoch | claimants.predicate.not.and | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.not.and.rel_before | claimants.predicate.not.and | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.not.and.unconditional | claimants.predicate.not.and | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.not.not | claimants.predicate.not | 3 | 7 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| claimants.predicate.not.not.abs_before | claimants.predicate.not.not | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.not.not.abs_before_epoch | claimants.predicate.not.not | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.not.not.rel_before | claimants.predicate.not.not | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.not.not.unconditional | claimants.predicate.not.not | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.not.or | claimants.predicate.not | 3 | 6 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| claimants.predicate.not.or.abs_before | claimants.predicate.not.or | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.not.or.abs_before_epoch | claimants.predicate.not.or | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.not.or.rel_before | claimants.predicate.not.or | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.not.or.unconditional | claimants.predicate.not.or | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.not.rel_before | claimants.predicate.not | 3 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.not.unconditional | claimants.predicate.not | 3 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.or | claimants.predicate | 2 | 7 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| claimants.predicate.or.abs_before | claimants.predicate.or | 3 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.or.abs_before_epoch | claimants.predicate.or | 3 | 3 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.or.and | claimants.predicate.or | 3 | 7 | RECORD | REPEATED | 未提供 | 逻辑与 <br>INFERRED |
| claimants.predicate.or.and.abs_before | claimants.predicate.or.and | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.or.and.abs_before_epoch | claimants.predicate.or.and | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.or.and.not | claimants.predicate.or.and | 4 | 5 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| claimants.predicate.or.and.not.abs_before | claimants.predicate.or.and.not | 5 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.or.and.not.abs_before_epoch | claimants.predicate.or.and.not | 5 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.or.and.not.rel_before | claimants.predicate.or.and.not | 5 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.or.and.not.unconditional | claimants.predicate.or.and.not | 5 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.or.and.rel_before | claimants.predicate.or.and | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.or.and.unconditional | claimants.predicate.or.and | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.or.not | claimants.predicate.or | 3 | 4 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| claimants.predicate.or.not.abs_before | claimants.predicate.or.not | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.or.not.abs_before_epoch | claimants.predicate.or.not | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.or.not.rel_before | claimants.predicate.or.not | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.or.not.unconditional | claimants.predicate.or.not | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.or.or | claimants.predicate.or | 3 | 6 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| claimants.predicate.or.or.abs_before | claimants.predicate.or.or | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.or.or.abs_before_epoch | claimants.predicate.or.or | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.or.or.rel_before | claimants.predicate.or.or | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.or.or.unconditional | claimants.predicate.or.or | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.or.rel_before | claimants.predicate.or | 3 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.or.unconditional | claimants.predicate.or | 3 | 5 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.rel_before | claimants.predicate | 2 | 3 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.unconditional | claimants.predicate | 2 | 1 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| closed_at | — | 0 | 16 | TIMESTAMP | NULLABLE | Timestamp in UTC when this ledger closed and committed to the network. Ledgers are expected to close ~every 5 seconds | 关闭时间 <br>PUBLISHER_METADATA |
| closed_at_ms | — | 0 | 17 | TIMESTAMP | NULLABLE | Ledger close time in milliseconds since the Unix epoch | 已关闭 · 发生时间 · 毫秒 <br>PUBLISHER_METADATA |
| deleted | — | 0 | 12 | BOOLEAN | NULLABLE | Indicates whether the ledger entry (account, claimable balance, trust line, offer, liquidity pool) has been deleted or not. Once an entry is deleted, it cannot be recovered. | `deleted` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA · 标志账本条目是否已删除。 [依据](https://bigquery.googleapis.com/bigquery/v2/projects/crypto-stellar/datasets/crypto_stellar/tables/claimable_balances) |
| flags | — | 0 | 9 | INTEGER | NULLABLE | Denotes the enabling and disabling of certain asset issuer privileges. | 标志位 <br>PUBLISHER_METADATA |
| last_modified_ledger | — | 0 | 10 | INTEGER | NULLABLE | The ledger sequence number when the ledger entry was last modified. Deletions do not count as a modification and will report the prior modification sequence number | 最近一次 · modified · 账本（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA · 账本条目最后修改时的账本序号。原定义不把删除作为修改。 [依据](https://bigquery.googleapis.com/bigquery/v2/projects/crypto-stellar/datasets/crypto_stellar/tables/claimable_balances) |
| ledger_entry_change | — | 0 | 11 | INTEGER | NULLABLE | Code that describes the ledger entry change type that was applied to the ledger entry. | 账本 · 条目 · 变动 <br>PUBLISHER_METADATA |
| ledger_sequence | — | 0 | 18 | INTEGER | NULLABLE | The sequence number of this ledger. It represents the order of the ledger within the Stellar blockchain. Each ledger has a unique sequence number that increments with every new ledger, ensuring that ledgers are processed in the correct order. | 账本序列号 <br>PUBLISHER_METADATA |
| sponsor | — | 0 | 8 | STRING | NULLABLE | The account address of the sponsor who is paying the reserves for this ledger entry. | 赞助账户 <br>PUBLISHER_METADATA |

#### claimable_balances_v2

<!-- atlas-table "crypto-stellar.crypto_stellar.claimable_balances_v2" -->

`TABLE` · 粒度 包含 ledger_sequence 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / closed_at / DAY。 分区过滤 —。 聚簇 asset_id。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| asset_amount | — | 0 | 7 | FLOAT | NULLABLE | 未提供 | 资产 · 金额 <br>INFERRED |
| asset_code | — | 0 | 4 | STRING | NULLABLE | 未提供 | 资产 · 代码 <br>INFERRED |
| asset_id | — | 0 | 6 | INTEGER | NULLABLE | 未提供 | 资产 · 标识 <br>INFERRED |
| asset_issuer | — | 0 | 5 | STRING | NULLABLE | 未提供 | 资产 · 发行者 <br>INFERRED |
| asset_type | — | 0 | 3 | STRING | NULLABLE | 未提供 | 资产 · 类型 <br>INFERRED |
| balance_id | — | 0 | 1 | STRING | NULLABLE | 未提供 | 余额 · 标识 <br>INFERRED |
| balance_id_strkey | — | 0 | 19 | STRING | NULLABLE | 未提供 | 余额 · 标识 · strkey（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| batch_id | — | 0 | 13 | STRING | NULLABLE | 未提供 | 批次 · 标识 <br>INFERRED |
| batch_insert_ts | — | 0 | 15 | TIMESTAMP | NULLABLE | 未提供 | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>INFERRED |
| batch_run_date | — | 0 | 14 | DATETIME | NULLABLE | 未提供 | 批任务运行日期 <br>INFERRED |
| claimants | — | 0 | 2 | RECORD | REPEATED | 未提供 | 申领者 <br>INFERRED |
| claimants.destination | claimants | 1 | 1 | STRING | NULLABLE | 未提供 | 目标 <br>INFERRED |
| claimants.predicate | claimants | 1 | 2 | RECORD | REPEATED | 未提供 | 条件 <br>INFERRED |
| claimants.predicate.abs_before | claimants.predicate | 2 | 2 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.abs_before_epoch | claimants.predicate | 2 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.and | claimants.predicate | 2 | 5 | RECORD | REPEATED | 未提供 | 逻辑与 <br>INFERRED |
| claimants.predicate.and.abs_before | claimants.predicate.and | 3 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.and.abs_before_epoch | claimants.predicate.and | 3 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.and.and | claimants.predicate.and | 3 | 7 | RECORD | REPEATED | 未提供 | 逻辑与 <br>INFERRED |
| claimants.predicate.and.and.abs_before | claimants.predicate.and.and | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.and.and.abs_before_epoch | claimants.predicate.and.and | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.and.and.rel_before | claimants.predicate.and.and | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.and.and.unconditional | claimants.predicate.and.and | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.and.not | claimants.predicate.and | 3 | 5 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| claimants.predicate.and.not.abs_before | claimants.predicate.and.not | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.and.not.abs_before_epoch | claimants.predicate.and.not | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.and.not.rel_before | claimants.predicate.and.not | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.and.not.unconditional | claimants.predicate.and.not | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.and.or | claimants.predicate.and | 3 | 6 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| claimants.predicate.and.or.abs_before | claimants.predicate.and.or | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.and.or.abs_before_epoch | claimants.predicate.and.or | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.and.or.or | claimants.predicate.and.or | 4 | 5 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| claimants.predicate.and.or.or.abs_before | claimants.predicate.and.or.or | 5 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.and.or.or.abs_before_epoch | claimants.predicate.and.or.or | 5 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.and.or.or.rel_before | claimants.predicate.and.or.or | 5 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.and.or.or.unconditional | claimants.predicate.and.or.or | 5 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.and.or.rel_before | claimants.predicate.and.or | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.and.or.unconditional | claimants.predicate.and.or | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.and.rel_before | claimants.predicate.and | 3 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.and.unconditional | claimants.predicate.and | 3 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.not | claimants.predicate | 2 | 6 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| claimants.predicate.not.abs_before | claimants.predicate.not | 3 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.not.abs_before_epoch | claimants.predicate.not | 3 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.not.and | claimants.predicate.not | 3 | 5 | RECORD | REPEATED | 未提供 | 逻辑与 <br>INFERRED |
| claimants.predicate.not.and.abs_before | claimants.predicate.not.and | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.not.and.abs_before_epoch | claimants.predicate.not.and | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.not.and.rel_before | claimants.predicate.not.and | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.not.and.unconditional | claimants.predicate.not.and | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.not.not | claimants.predicate.not | 3 | 7 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| claimants.predicate.not.not.abs_before | claimants.predicate.not.not | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.not.not.abs_before_epoch | claimants.predicate.not.not | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.not.not.rel_before | claimants.predicate.not.not | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.not.not.unconditional | claimants.predicate.not.not | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.not.or | claimants.predicate.not | 3 | 6 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| claimants.predicate.not.or.abs_before | claimants.predicate.not.or | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.not.or.abs_before_epoch | claimants.predicate.not.or | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.not.or.rel_before | claimants.predicate.not.or | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.not.or.unconditional | claimants.predicate.not.or | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.not.rel_before | claimants.predicate.not | 3 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.not.unconditional | claimants.predicate.not | 3 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.or | claimants.predicate | 2 | 7 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| claimants.predicate.or.abs_before | claimants.predicate.or | 3 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.or.abs_before_epoch | claimants.predicate.or | 3 | 3 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.or.and | claimants.predicate.or | 3 | 7 | RECORD | REPEATED | 未提供 | 逻辑与 <br>INFERRED |
| claimants.predicate.or.and.abs_before | claimants.predicate.or.and | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.or.and.abs_before_epoch | claimants.predicate.or.and | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.or.and.not | claimants.predicate.or.and | 4 | 5 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| claimants.predicate.or.and.not.abs_before | claimants.predicate.or.and.not | 5 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.or.and.not.abs_before_epoch | claimants.predicate.or.and.not | 5 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.or.and.not.rel_before | claimants.predicate.or.and.not | 5 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.or.and.not.unconditional | claimants.predicate.or.and.not | 5 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.or.and.rel_before | claimants.predicate.or.and | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.or.and.unconditional | claimants.predicate.or.and | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.or.not | claimants.predicate.or | 3 | 4 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| claimants.predicate.or.not.abs_before | claimants.predicate.or.not | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.or.not.abs_before_epoch | claimants.predicate.or.not | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.or.not.rel_before | claimants.predicate.or.not | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.or.not.unconditional | claimants.predicate.or.not | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.or.or | claimants.predicate.or | 3 | 6 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| claimants.predicate.or.or.abs_before | claimants.predicate.or.or | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.or.or.abs_before_epoch | claimants.predicate.or.or | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.or.or.rel_before | claimants.predicate.or.or | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.or.or.unconditional | claimants.predicate.or.or | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.or.rel_before | claimants.predicate.or | 3 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.or.unconditional | claimants.predicate.or | 3 | 5 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.rel_before | claimants.predicate | 2 | 3 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.unconditional | claimants.predicate | 2 | 1 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| closed_at | — | 0 | 16 | TIMESTAMP | NULLABLE | 未提供 | 关闭时间 <br>INFERRED |
| closed_at_ms | — | 0 | 17 | TIMESTAMP | NULLABLE | 未提供 | 已关闭 · 发生时间 · 毫秒 <br>INFERRED |
| deleted | — | 0 | 12 | BOOLEAN | NULLABLE | 未提供 | `deleted` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>UNKNOWN |
| flags | — | 0 | 9 | INTEGER | NULLABLE | 未提供 | 标志位 <br>INFERRED |
| last_modified_ledger | — | 0 | 10 | INTEGER | NULLABLE | 未提供 | 最近一次 · modified · 账本（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| ledger_entry_change | — | 0 | 11 | INTEGER | NULLABLE | 未提供 | 账本 · 条目 · 变动 <br>INFERRED |
| ledger_sequence | — | 0 | 18 | INTEGER | NULLABLE | 未提供 | 账本序列号 <br>INFERRED |
| sponsor | — | 0 | 8 | STRING | NULLABLE | 未提供 | 赞助账户 <br>INFERRED |

#### config_settings

<!-- atlas-table "crypto-stellar.crypto_stellar.config_settings" -->

`TABLE` · 粒度 包含 ledger_sequence 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / closed_at / MONTH。 分区过滤 —。 聚簇 last_modified_ledger。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| auto_bump_ledgers | — | 0 | 35 | INTEGER | NULLABLE | Automatic bump ledgers amount | 自动 · 提高 · 账本 <br>PUBLISHER_METADATA |
| ballot_timeout_increment_milliseconds | — | 0 | 73 | INTEGER | NULLABLE | SCP ballot timeout increment in milliseconds (P23 SCP timing setting) | `ballot_timeout_increment_milliseconds` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| ballot_timeout_initial_milliseconds | — | 0 | 72 | INTEGER | NULLABLE | Initial SCP ballot timeout in milliseconds (P23 SCP timing setting) | ballot · timeout · 初始 · milliseconds（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| batch_id | — | 0 | 47 | STRING | NULLABLE | String representation of the run id for a given DAG in Airflow. Takes the form of "scheduled__&lt;batch_end_date&gt;-&lt;dag_alias&gt;". Batch ids are unique to the batch and help with monitoring and rerun capabilities | 批次 · 标识 <br>PUBLISHER_METADATA |
| batch_insert_ts | — | 0 | 49 | TIMESTAMP | NULLABLE | The timestamp in UTC when a batch of records was inserted into the database. This field can help identify if a batch executed in real time or as part of a backfill. The timestamp should not be used during ad hoc analysis and is useful for data engineering purposes. | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| batch_run_date | — | 0 | 48 | DATETIME | NULLABLE | The start date for the batch interval. When taken with the date in the batch_id, the date represents the interval of ledgers processed. The batch run date can be seen as a proxy of closed_at for a ledger. | 批任务运行日期 <br>PUBLISHER_METADATA |
| bucket_list_size_window | — | 0 | 43 | INTEGER | REPEATED | Bucket list size window | 桶 · 列表 · 大小 · window（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| bucket_list_size_window_sample_size | — | 0 | 39 | INTEGER | NULLABLE | Bucket list size window sample size | 桶 · 列表 · 大小 · window · sample · 大小（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| bucket_list_target_size_bytes | — | 0 | 18 | INTEGER | NULLABLE | bucket list target size | 桶 · 列表 · 目标 · 大小 · 字节 <br>PUBLISHER_METADATA |
| bucket_list_write_fee_growth_factor | — | 0 | 21 | INTEGER | NULLABLE | Write growth fee for bucket list | 桶 · 列表 · 写入 · 手续费 · growth · factor（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| closed_at | — | 0 | 50 | TIMESTAMP | NULLABLE | Timestamp in UTC when this ledger closed and committed to the network. Ledgers are expected to close ~every 5 seconds | 关闭时间 <br>PUBLISHER_METADATA |
| closed_at_ms | — | 0 | 51 | TIMESTAMP | NULLABLE | Ledger close time in milliseconds since the Unix epoch | 已关闭 · 发生时间 · 毫秒 <br>PUBLISHER_METADATA |
| config_setting_id | — | 0 | 1 | INTEGER | NULLABLE | Config setting id types | config · setting · 标识（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| contract_cost_params_cpu_insns | — | 0 | 28 | RECORD | REPEATED | Constant and linear model parameters for cost parameters for cpu | 合约 · cost · 参数 · cpu · insns（RECORD）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| contract_cost_params_cpu_insns.ConstTerm | contract_cost_params_cpu_insns | 1 | 2 | STRING | NULLABLE | 未提供 | `ConstTerm` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| contract_cost_params_cpu_insns.ExtV | contract_cost_params_cpu_insns | 1 | 1 | STRING | NULLABLE | 未提供 | ext · 签名恢复相关分量或协议专用字段，见原文（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| contract_cost_params_cpu_insns.LinearTerm | contract_cost_params_cpu_insns | 1 | 3 | STRING | NULLABLE | 未提供 | `LinearTerm` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| contract_cost_params_mem_bytes | — | 0 | 29 | RECORD | REPEATED | Constant and linear model parameters for cost parameters for memory | 合约 · cost · 参数 · mem · 字节（RECORD）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| contract_cost_params_mem_bytes.ConstTerm | contract_cost_params_mem_bytes | 1 | 2 | STRING | NULLABLE | 未提供 | `ConstTerm` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| contract_cost_params_mem_bytes.ExtV | contract_cost_params_mem_bytes | 1 | 1 | STRING | NULLABLE | 未提供 | ext · 签名恢复相关分量或协议专用字段，见原文（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| contract_cost_params_mem_bytes.LinearTerm | contract_cost_params_mem_bytes | 1 | 3 | STRING | NULLABLE | 未提供 | `LinearTerm` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| contract_data_entry_size_bytes | — | 0 | 31 | INTEGER | NULLABLE | Max size of contract data entries | 合约 · 数据 · 条目 · 大小 · 字节 <br>PUBLISHER_METADATA |
| contract_data_key_size_bytes | — | 0 | 30 | INTEGER | NULLABLE | Max size of contract data keys | 合约 · 数据 · 键 · 大小 · 字节 <br>PUBLISHER_METADATA |
| contract_max_size_bytes | — | 0 | 2 | INTEGER | NULLABLE | Max size of contract | 合约 · 最大 · 大小 · 字节 <br>PUBLISHER_METADATA |
| deleted | — | 0 | 46 | BOOLEAN | NULLABLE | Indicates whether the ledger entry (account, claimable balance, trust line, offer, liquidity pool) has been deleted or not. Once an entry is deleted, it cannot be recovered. | `deleted` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| eviction_scan_size | — | 0 | 40 | INTEGER | NULLABLE | Eviction scan size | eviction · scan · 大小（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| fee_contract_events_1kb | — | 0 | 24 | INTEGER | NULLABLE | Fee for contract event size per 1kb | 手续费 · 合约 · 事件 · 1kb（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| fee_disk_read_1kb | — | 0 | 59 | INTEGER | NULLABLE | Fee per 1kb read from disk. Protocol 23 successor of `fee_read_1kb`: reads of live in-memory Soroban state are free, only disk reads are charged. | 手续费 · disk · 读取 · 1kb（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| fee_disk_read_ledger_entry | — | 0 | 57 | INTEGER | NULLABLE | Fee per ledger entry read from disk (Protocol 23 successor of `fee_read_ledger_entry`). | 手续费 · disk · 读取 · 账本 · 条目（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| fee_historical_1kb | — | 0 | 22 | INTEGER | NULLABLE | Fee for historical storage per 1kb | 手续费 · historical · 1kb（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| fee_rate_per_instructions_increment | — | 0 | 5 | INTEGER | NULLABLE | Fee for instructions increment | 手续费 · rate · 每 · 指令 · increment（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| fee_read_1kb | — | 0 | 17 | INTEGER | NULLABLE | Fee per 1kb read | 手续费 · 读取 · 1kb（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| fee_read_ledger_entry | — | 0 | 15 | INTEGER | NULLABLE | Fee for read ledger entry | 手续费 · 读取 · 账本 · 条目 <br>PUBLISHER_METADATA |
| fee_tx_size_1kb | — | 0 | 27 | INTEGER | NULLABLE | Fee for transaction size per 1kb | 手续费 · 交易 · 大小 · 1kb（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| fee_write_1kb | — | 0 | 58 | INTEGER | NULLABLE | Fee per 1kb written to the ledger (Protocol 23 state-archival setting). | 手续费 · 写入 · 1kb（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| fee_write_ledger_entry | — | 0 | 16 | INTEGER | NULLABLE | Fee for write ledger entry | 手续费 · 写入 · 账本 · 条目 <br>PUBLISHER_METADATA |
| freeze_bypass_txs | — | 0 | 77 | STRING | REPEATED | Array of hex-encoded transaction hashes that bypass frozen key restrictions (P26 CAP-77) | `freeze_bypass_txs` 字段（STRING，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| freeze_bypass_txs_to_add | — | 0 | 78 | STRING | REPEATED | Array of hex-encoded transaction hashes to add to the freeze bypass list (P26 CAP-77) | freeze · bypass · txs · 接收方 · add（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| freeze_bypass_txs_to_remove | — | 0 | 79 | STRING | REPEATED | Array of hex-encoded transaction hashes to remove from the freeze bypass list (P26 CAP-77) | freeze · bypass · txs · 接收方 · remove（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| frozen_ledger_keys | — | 0 | 74 | STRING | REPEATED | Array of base64-encoded ledger keys frozen by validator governance (P26 CAP-77) | frozen · 账本 · 键（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| frozen_ledger_keys_to_freeze | — | 0 | 75 | STRING | REPEATED | Array of base64-encoded ledger keys to freeze in this delta update (P26 CAP-77) | frozen · 账本 · 键 · 接收方 · freeze（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| frozen_ledger_keys_to_unfreeze | — | 0 | 76 | STRING | REPEATED | Array of base64-encoded ledger keys to unfreeze in this delta update (P26 CAP-77) | frozen · 账本 · 键 · 接收方 · unfreeze（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| last_modified_ledger | — | 0 | 44 | INTEGER | NULLABLE | The ledger sequence number when the ledger entry was last modified. Deletions do not count as a modification and will report the prior modification sequence number | 最近一次 · modified · 账本（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| ledger_entry_change | — | 0 | 45 | INTEGER | NULLABLE | Code that describes the ledger entry change type that was applied to the ledger entry. | 账本 · 条目 · 变动 <br>PUBLISHER_METADATA |
| ledger_max_dependent_tx_clusters | — | 0 | 67 | INTEGER | NULLABLE | Maximum number of dependent transaction clusters per ledger (P23 parallel compute setting) | 账本 · 最大 · dependent · 交易 · clusters（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| ledger_max_disk_read_bytes | — | 0 | 54 | INTEGER | NULLABLE | Max bytes read from disk per ledger (Protocol 23 successor of `ledger_max_read_bytes`). | 账本 · 最大 · disk · 读取 · 字节（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| ledger_max_disk_read_entries | — | 0 | 53 | INTEGER | NULLABLE | Max ledger entries read from disk per ledger (Protocol 23 successor of `ledger_max_read_ledger_entries`). | 账本 · 最大 · disk · 读取 · entries（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| ledger_max_instructions | — | 0 | 3 | INTEGER | NULLABLE | Max instructions per ledger | 账本 · 最大 · 指令 <br>PUBLISHER_METADATA |
| ledger_max_read_bytes | — | 0 | 8 | INTEGER | NULLABLE | Max read bytes per ledger | 账本 · 最大 · 读取 · 字节 <br>PUBLISHER_METADATA |
| ledger_max_read_ledger_entries | — | 0 | 7 | INTEGER | NULLABLE | Max read ledger entries per ledger | 账本 · 最大 · 读取 · 账本 · entries（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| ledger_max_tx_count | — | 0 | 42 | INTEGER | NULLABLE | Max transactions in a ledger | 账本 · 最大 · 交易 · 数量 <br>PUBLISHER_METADATA |
| ledger_max_txs_size_bytes | — | 0 | 25 | INTEGER | NULLABLE | Max ledger transaction size | 账本 · 最大 · txs · 大小 · 字节（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| ledger_max_write_bytes | — | 0 | 10 | INTEGER | NULLABLE | Max write bytes per ledger | 账本 · 最大 · 写入 · 字节 <br>PUBLISHER_METADATA |
| ledger_max_write_ledger_entries | — | 0 | 9 | INTEGER | NULLABLE | Max write ledger entries per ledger | 账本 · 最大 · 写入 · 账本 · entries（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| ledger_sequence | — | 0 | 52 | INTEGER | NULLABLE | The sequence number of this ledger. It represents the order of the ledger within the Stellar blockchain. Each ledger has a unique sequence number that increments with every new ledger, ensuring that ledgers are processed in the correct order. | 账本序列号 <br>PUBLISHER_METADATA |
| ledger_target_close_time_milliseconds | — | 0 | 69 | INTEGER | NULLABLE | Target ledger close time in milliseconds (P23 SCP timing setting) | 账本 · 目标 · 关闭 · 时间 · milliseconds（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| live_soroban_state_size_window | — | 0 | 66 | INTEGER | REPEATED | Sliding window of live Soroban state size samples used to compute rent fees (Protocol 23 successor of `bucket_list_size_window`). | live · Soroban · 状态 · 大小 · window（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| live_soroban_state_size_window_sample_period | — | 0 | 65 | INTEGER | NULLABLE | Number of ledgers between samples of the live Soroban state size window. | live · Soroban · 状态 · 大小 · window · sample · 周期（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| live_soroban_state_size_window_sample_size | — | 0 | 64 | INTEGER | NULLABLE | Number of samples kept in the live Soroban state size window (Protocol 23 successor of `bucket_list_size_window_sample_size`). | live · Soroban · 状态 · 大小 · window · sample · 大小（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| max_entries_to_archive | — | 0 | 38 | INTEGER | NULLABLE | Maximum number of entries that emit archival meta in a single ledger | 最大 · entries · 接收方 · archive（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| max_entry_ttl | — | 0 | 32 | INTEGER | NULLABLE | Max ttl that can be set for an entry (sequence created at + this) | 最大 · 条目 · 生存时间 <br>PUBLISHER_METADATA |
| min_persistent_ttl | — | 0 | 34 | INTEGER | NULLABLE | The minimum number of entries for which a persisted entry can live on the ledger. | 最小 · persistent · 生存时间（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| min_temporary_ttl | — | 0 | 33 | INTEGER | NULLABLE | The minimum number of entries for which a temporary entry can live on the ledger. | 最小 · temporary · 生存时间（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| nomination_timeout_increment_milliseconds | — | 0 | 71 | INTEGER | NULLABLE | SCP nomination timeout increment in milliseconds (P23 SCP timing setting) | `nomination_timeout_increment_milliseconds` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| nomination_timeout_initial_milliseconds | — | 0 | 70 | INTEGER | NULLABLE | Initial SCP nomination timeout in milliseconds (P23 SCP timing setting) | nomination · timeout · 初始 · milliseconds（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| persistent_rent_rate_denominator | — | 0 | 36 | INTEGER | NULLABLE | Persistent entry rent rate denominator | persistent · rent · rate · 分母（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| rent_fee_1kb_soroban_state_size_high | — | 0 | 62 | INTEGER | NULLABLE | Rent fee per 1kb when live Soroban state is at the high size threshold (Protocol 23 successor of `write_fee_1kb_bucket_list_high`). | rent · 手续费 · 1kb · Soroban · 状态 · 大小 · 高（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| rent_fee_1kb_soroban_state_size_low | — | 0 | 61 | INTEGER | NULLABLE | Rent fee per 1kb when live Soroban state is at or below the target size (Protocol 23 successor of `write_fee_1kb_bucket_list_low`). | rent · 手续费 · 1kb · Soroban · 状态 · 大小 · 低（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_state_rent_fee_growth_factor | — | 0 | 63 | INTEGER | NULLABLE | Growth factor applied to the rent fee as live Soroban state grows past the target size (Protocol 23 successor of `bucket_list_write_fee_growth_factor`). | Soroban · 状态 · rent · 手续费 · growth · factor（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_state_target_size_bytes | — | 0 | 60 | INTEGER | NULLABLE | Target size in bytes of live Soroban state used in rent fee computation (Protocol 23 successor of `bucket_list_target_size_bytes`). | Soroban · 状态 · 目标 · 大小 · 字节 <br>PUBLISHER_METADATA |
| starting_eviction_scan_level | — | 0 | 41 | INTEGER | NULLABLE | Starting eviction scan level | starting · eviction · scan · 层级（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| temp_rent_rate_denominator | — | 0 | 37 | INTEGER | NULLABLE | Temporary entry rent rate denominator | temp · rent · rate · 分母（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| tx_max_contract_events_size_bytes | — | 0 | 23 | INTEGER | NULLABLE | Max transaction contract event size | 交易 · 最大 · 合约 · 事件 · 大小 · 字节 <br>PUBLISHER_METADATA |
| tx_max_disk_read_bytes | — | 0 | 56 | INTEGER | NULLABLE | Max bytes read from disk per transaction (Protocol 23 successor of `tx_max_read_bytes`). | 交易 · 最大 · disk · 读取 · 字节（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| tx_max_disk_read_entries | — | 0 | 55 | INTEGER | NULLABLE | Max ledger entries read from disk per transaction (Protocol 23 successor of `tx_max_read_ledger_entries`). | 交易 · 最大 · disk · 读取 · entries（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| tx_max_footprint_entries | — | 0 | 68 | INTEGER | NULLABLE | Maximum number of footprint entries per transaction (P23 ledger cost extension) | 交易 · 最大 · footprint · entries（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| tx_max_instructions | — | 0 | 4 | INTEGER | NULLABLE | Max instructions per transaction | 交易 · 最大 · 指令 <br>PUBLISHER_METADATA |
| tx_max_read_bytes | — | 0 | 12 | INTEGER | NULLABLE | Max read bytes per transaction | 交易 · 最大 · 读取 · 字节 <br>PUBLISHER_METADATA |
| tx_max_read_ledger_entries | — | 0 | 11 | INTEGER | NULLABLE | Max read ledger entries per transaction | 交易 · 最大 · 读取 · 账本 · entries（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| tx_max_size_bytes | — | 0 | 26 | INTEGER | NULLABLE | Max transaction size | 交易 · 最大 · 大小 · 字节 <br>PUBLISHER_METADATA |
| tx_max_write_bytes | — | 0 | 14 | INTEGER | NULLABLE | Max write bytes per transaction | 交易 · 最大 · 写入 · 字节 <br>PUBLISHER_METADATA |
| tx_max_write_ledger_entries | — | 0 | 13 | INTEGER | NULLABLE | Max write ledger entries per transaction | 交易 · 最大 · 写入 · 账本 · entries（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| tx_memory_limit | — | 0 | 6 | INTEGER | NULLABLE | Transaction memory limit | 交易 · memory · 上限（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| write_fee_1kb_bucket_list_high | — | 0 | 20 | INTEGER | NULLABLE | Write fee for bucket list per 1kb | 写入 · 手续费 · 1kb · 桶 · 列表 · 高（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| write_fee_1kb_bucket_list_low | — | 0 | 19 | INTEGER | NULLABLE | Write fee for bucket list per 1kb | 写入 · 手续费 · 1kb · 桶 · 列表 · 低（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |

#### config_settings_v2

<!-- atlas-table "crypto-stellar.crypto_stellar.config_settings_v2" -->

`TABLE` · 粒度 包含 ledger_sequence 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / closed_at / DAY。 分区过滤 —。 聚簇 last_modified_ledger。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| auto_bump_ledgers | — | 0 | 35 | INTEGER | NULLABLE | 未提供 | 自动 · 提高 · 账本 <br>INFERRED |
| ballot_timeout_increment_milliseconds | — | 0 | 73 | INTEGER | NULLABLE | 未提供 | `ballot_timeout_increment_milliseconds` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| ballot_timeout_initial_milliseconds | — | 0 | 72 | INTEGER | NULLABLE | 未提供 | ballot · timeout · 初始 · milliseconds（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| batch_id | — | 0 | 47 | STRING | NULLABLE | 未提供 | 批次 · 标识 <br>INFERRED |
| batch_insert_ts | — | 0 | 49 | TIMESTAMP | NULLABLE | 未提供 | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>INFERRED |
| batch_run_date | — | 0 | 48 | DATETIME | NULLABLE | 未提供 | 批任务运行日期 <br>INFERRED |
| bucket_list_size_window | — | 0 | 43 | INTEGER | REPEATED | 未提供 | 桶 · 列表 · 大小 · window（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| bucket_list_size_window_sample_size | — | 0 | 39 | INTEGER | NULLABLE | 未提供 | 桶 · 列表 · 大小 · window · sample · 大小（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| bucket_list_target_size_bytes | — | 0 | 18 | INTEGER | NULLABLE | 未提供 | 桶 · 列表 · 目标 · 大小 · 字节 <br>INFERRED |
| bucket_list_write_fee_growth_factor | — | 0 | 21 | INTEGER | NULLABLE | 未提供 | 桶 · 列表 · 写入 · 手续费 · growth · factor（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| closed_at | — | 0 | 50 | TIMESTAMP | NULLABLE | 未提供 | 关闭时间 <br>INFERRED |
| closed_at_ms | — | 0 | 51 | TIMESTAMP | NULLABLE | 未提供 | 已关闭 · 发生时间 · 毫秒 <br>INFERRED |
| config_setting_id | — | 0 | 1 | INTEGER | NULLABLE | 未提供 | config · setting · 标识（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| contract_cost_params_cpu_insns | — | 0 | 28 | RECORD | REPEATED | 未提供 | 合约 · cost · 参数 · cpu · insns（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| contract_cost_params_cpu_insns.ConstTerm | contract_cost_params_cpu_insns | 1 | 2 | STRING | NULLABLE | 未提供 | `ConstTerm` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| contract_cost_params_cpu_insns.ExtV | contract_cost_params_cpu_insns | 1 | 1 | STRING | NULLABLE | 未提供 | ext · 签名恢复相关分量或协议专用字段，见原文（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| contract_cost_params_cpu_insns.LinearTerm | contract_cost_params_cpu_insns | 1 | 3 | STRING | NULLABLE | 未提供 | `LinearTerm` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| contract_cost_params_mem_bytes | — | 0 | 29 | RECORD | REPEATED | 未提供 | 合约 · cost · 参数 · mem · 字节（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| contract_cost_params_mem_bytes.ConstTerm | contract_cost_params_mem_bytes | 1 | 2 | STRING | NULLABLE | 未提供 | `ConstTerm` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| contract_cost_params_mem_bytes.ExtV | contract_cost_params_mem_bytes | 1 | 1 | STRING | NULLABLE | 未提供 | ext · 签名恢复相关分量或协议专用字段，见原文（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| contract_cost_params_mem_bytes.LinearTerm | contract_cost_params_mem_bytes | 1 | 3 | STRING | NULLABLE | 未提供 | `LinearTerm` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| contract_data_entry_size_bytes | — | 0 | 31 | INTEGER | NULLABLE | 未提供 | 合约 · 数据 · 条目 · 大小 · 字节 <br>INFERRED |
| contract_data_key_size_bytes | — | 0 | 30 | INTEGER | NULLABLE | 未提供 | 合约 · 数据 · 键 · 大小 · 字节 <br>INFERRED |
| contract_max_size_bytes | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 合约 · 最大 · 大小 · 字节 <br>INFERRED |
| deleted | — | 0 | 46 | BOOLEAN | NULLABLE | 未提供 | `deleted` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>UNKNOWN |
| eviction_scan_size | — | 0 | 40 | INTEGER | NULLABLE | 未提供 | eviction · scan · 大小（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| fee_contract_events_1kb | — | 0 | 24 | INTEGER | NULLABLE | 未提供 | 手续费 · 合约 · 事件 · 1kb（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| fee_disk_read_1kb | — | 0 | 59 | INTEGER | NULLABLE | 未提供 | 手续费 · disk · 读取 · 1kb（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| fee_disk_read_ledger_entry | — | 0 | 57 | INTEGER | NULLABLE | 未提供 | 手续费 · disk · 读取 · 账本 · 条目（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| fee_historical_1kb | — | 0 | 22 | INTEGER | NULLABLE | 未提供 | 手续费 · historical · 1kb（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| fee_rate_per_instructions_increment | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 手续费 · rate · 每 · 指令 · increment（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| fee_read_1kb | — | 0 | 17 | INTEGER | NULLABLE | 未提供 | 手续费 · 读取 · 1kb（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| fee_read_ledger_entry | — | 0 | 15 | INTEGER | NULLABLE | 未提供 | 手续费 · 读取 · 账本 · 条目 <br>INFERRED |
| fee_tx_size_1kb | — | 0 | 27 | INTEGER | NULLABLE | 未提供 | 手续费 · 交易 · 大小 · 1kb（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| fee_write_1kb | — | 0 | 58 | INTEGER | NULLABLE | 未提供 | 手续费 · 写入 · 1kb（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| fee_write_ledger_entry | — | 0 | 16 | INTEGER | NULLABLE | 未提供 | 手续费 · 写入 · 账本 · 条目 <br>INFERRED |
| freeze_bypass_txs | — | 0 | 77 | STRING | REPEATED | 未提供 | `freeze_bypass_txs` 字段（STRING，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| freeze_bypass_txs_to_add | — | 0 | 78 | STRING | REPEATED | 未提供 | freeze · bypass · txs · 接收方 · add（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| freeze_bypass_txs_to_remove | — | 0 | 79 | STRING | REPEATED | 未提供 | freeze · bypass · txs · 接收方 · remove（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| frozen_ledger_keys | — | 0 | 74 | STRING | REPEATED | 未提供 | frozen · 账本 · 键（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| frozen_ledger_keys_to_freeze | — | 0 | 75 | STRING | REPEATED | 未提供 | frozen · 账本 · 键 · 接收方 · freeze（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| frozen_ledger_keys_to_unfreeze | — | 0 | 76 | STRING | REPEATED | 未提供 | frozen · 账本 · 键 · 接收方 · unfreeze（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| last_modified_ledger | — | 0 | 44 | INTEGER | NULLABLE | 未提供 | 最近一次 · modified · 账本（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| ledger_entry_change | — | 0 | 45 | INTEGER | NULLABLE | 未提供 | 账本 · 条目 · 变动 <br>INFERRED |
| ledger_max_dependent_tx_clusters | — | 0 | 67 | INTEGER | NULLABLE | 未提供 | 账本 · 最大 · dependent · 交易 · clusters（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| ledger_max_disk_read_bytes | — | 0 | 54 | INTEGER | NULLABLE | 未提供 | 账本 · 最大 · disk · 读取 · 字节（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| ledger_max_disk_read_entries | — | 0 | 53 | INTEGER | NULLABLE | 未提供 | 账本 · 最大 · disk · 读取 · entries（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| ledger_max_instructions | — | 0 | 3 | INTEGER | NULLABLE | 未提供 | 账本 · 最大 · 指令 <br>INFERRED |
| ledger_max_read_bytes | — | 0 | 8 | INTEGER | NULLABLE | 未提供 | 账本 · 最大 · 读取 · 字节 <br>INFERRED |
| ledger_max_read_ledger_entries | — | 0 | 7 | INTEGER | NULLABLE | 未提供 | 账本 · 最大 · 读取 · 账本 · entries（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| ledger_max_tx_count | — | 0 | 42 | INTEGER | NULLABLE | 未提供 | 账本 · 最大 · 交易 · 数量 <br>INFERRED |
| ledger_max_txs_size_bytes | — | 0 | 25 | INTEGER | NULLABLE | 未提供 | 账本 · 最大 · txs · 大小 · 字节（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| ledger_max_write_bytes | — | 0 | 10 | INTEGER | NULLABLE | 未提供 | 账本 · 最大 · 写入 · 字节 <br>INFERRED |
| ledger_max_write_ledger_entries | — | 0 | 9 | INTEGER | NULLABLE | 未提供 | 账本 · 最大 · 写入 · 账本 · entries（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| ledger_sequence | — | 0 | 52 | INTEGER | NULLABLE | 未提供 | 账本序列号 <br>INFERRED |
| ledger_target_close_time_milliseconds | — | 0 | 69 | INTEGER | NULLABLE | 未提供 | 账本 · 目标 · 关闭 · 时间 · milliseconds（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| live_soroban_state_size_window | — | 0 | 66 | INTEGER | REPEATED | 未提供 | live · Soroban · 状态 · 大小 · window（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| live_soroban_state_size_window_sample_period | — | 0 | 65 | INTEGER | NULLABLE | 未提供 | live · Soroban · 状态 · 大小 · window · sample · 周期（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| live_soroban_state_size_window_sample_size | — | 0 | 64 | INTEGER | NULLABLE | 未提供 | live · Soroban · 状态 · 大小 · window · sample · 大小（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| max_entries_to_archive | — | 0 | 38 | INTEGER | NULLABLE | 未提供 | 最大 · entries · 接收方 · archive（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| max_entry_ttl | — | 0 | 32 | INTEGER | NULLABLE | 未提供 | 最大 · 条目 · 生存时间 <br>INFERRED |
| min_persistent_ttl | — | 0 | 34 | INTEGER | NULLABLE | 未提供 | 最小 · persistent · 生存时间（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| min_temporary_ttl | — | 0 | 33 | INTEGER | NULLABLE | 未提供 | 最小 · temporary · 生存时间（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| nomination_timeout_increment_milliseconds | — | 0 | 71 | INTEGER | NULLABLE | 未提供 | `nomination_timeout_increment_milliseconds` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| nomination_timeout_initial_milliseconds | — | 0 | 70 | INTEGER | NULLABLE | 未提供 | nomination · timeout · 初始 · milliseconds（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| persistent_rent_rate_denominator | — | 0 | 36 | INTEGER | NULLABLE | 未提供 | persistent · rent · rate · 分母（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| rent_fee_1kb_soroban_state_size_high | — | 0 | 62 | INTEGER | NULLABLE | 未提供 | rent · 手续费 · 1kb · Soroban · 状态 · 大小 · 高（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| rent_fee_1kb_soroban_state_size_low | — | 0 | 61 | INTEGER | NULLABLE | 未提供 | rent · 手续费 · 1kb · Soroban · 状态 · 大小 · 低（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| soroban_state_rent_fee_growth_factor | — | 0 | 63 | INTEGER | NULLABLE | 未提供 | Soroban · 状态 · rent · 手续费 · growth · factor（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| soroban_state_target_size_bytes | — | 0 | 60 | INTEGER | NULLABLE | 未提供 | Soroban · 状态 · 目标 · 大小 · 字节 <br>INFERRED |
| starting_eviction_scan_level | — | 0 | 41 | INTEGER | NULLABLE | 未提供 | starting · eviction · scan · 层级（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| temp_rent_rate_denominator | — | 0 | 37 | INTEGER | NULLABLE | 未提供 | temp · rent · rate · 分母（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| tx_max_contract_events_size_bytes | — | 0 | 23 | INTEGER | NULLABLE | 未提供 | 交易 · 最大 · 合约 · 事件 · 大小 · 字节 <br>INFERRED |
| tx_max_disk_read_bytes | — | 0 | 56 | INTEGER | NULLABLE | 未提供 | 交易 · 最大 · disk · 读取 · 字节（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| tx_max_disk_read_entries | — | 0 | 55 | INTEGER | NULLABLE | 未提供 | 交易 · 最大 · disk · 读取 · entries（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| tx_max_footprint_entries | — | 0 | 68 | INTEGER | NULLABLE | 未提供 | 交易 · 最大 · footprint · entries（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| tx_max_instructions | — | 0 | 4 | INTEGER | NULLABLE | 未提供 | 交易 · 最大 · 指令 <br>INFERRED |
| tx_max_read_bytes | — | 0 | 12 | INTEGER | NULLABLE | 未提供 | 交易 · 最大 · 读取 · 字节 <br>INFERRED |
| tx_max_read_ledger_entries | — | 0 | 11 | INTEGER | NULLABLE | 未提供 | 交易 · 最大 · 读取 · 账本 · entries（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| tx_max_size_bytes | — | 0 | 26 | INTEGER | NULLABLE | 未提供 | 交易 · 最大 · 大小 · 字节 <br>INFERRED |
| tx_max_write_bytes | — | 0 | 14 | INTEGER | NULLABLE | 未提供 | 交易 · 最大 · 写入 · 字节 <br>INFERRED |
| tx_max_write_ledger_entries | — | 0 | 13 | INTEGER | NULLABLE | 未提供 | 交易 · 最大 · 写入 · 账本 · entries（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| tx_memory_limit | — | 0 | 6 | INTEGER | NULLABLE | 未提供 | 交易 · memory · 上限（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| write_fee_1kb_bucket_list_high | — | 0 | 20 | INTEGER | NULLABLE | 未提供 | 写入 · 手续费 · 1kb · 桶 · 列表 · 高（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| write_fee_1kb_bucket_list_low | — | 0 | 19 | INTEGER | NULLABLE | 未提供 | 写入 · 手续费 · 1kb · 桶 · 列表 · 低（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |

#### contract_code

<!-- atlas-table "crypto-stellar.crypto_stellar.contract_code" -->

`TABLE` · 粒度 包含 ledger_sequence 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / closed_at / MONTH。 分区过滤 —。 聚簇 last_modified_ledger, contract_code_hash。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| batch_id | — | 0 | 6 | STRING | NULLABLE | String representation of the run id for a given DAG in Airflow. Takes the form of "scheduled__&lt;batch_end_date&gt;-&lt;dag_alias&gt;". Batch ids are unique to the batch and help with monitoring and rerun capabilities | 批次 · 标识 <br>PUBLISHER_METADATA |
| batch_insert_ts | — | 0 | 8 | TIMESTAMP | NULLABLE | The timestamp in UTC when a batch of records was inserted into the database. This field can help identify if a batch executed in real time or as part of a backfill. The timestamp should not be used during ad hoc analysis and is useful for data engineering purposes. | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| batch_run_date | — | 0 | 7 | DATETIME | NULLABLE | The start date for the batch interval. When taken with the date in the batch_id, the date represents the interval of ledgers processed. The batch run date can be seen as a proxy of closed_at for a ledger. | 批任务运行日期 <br>PUBLISHER_METADATA |
| closed_at | — | 0 | 9 | TIMESTAMP | NULLABLE | Timestamp in UTC when this ledger closed and committed to the network. Ledgers are expected to close ~every 5 seconds | 关闭时间 <br>PUBLISHER_METADATA |
| closed_at_ms | — | 0 | 10 | TIMESTAMP | NULLABLE | Ledger close time in milliseconds since the Unix epoch | 已关闭 · 发生时间 · 毫秒 <br>PUBLISHER_METADATA |
| contract_code_ext_v | — | 0 | 2 | INTEGER | NULLABLE | Contract code extention version | 合约 · 代码 · ext · 签名恢复相关分量或协议专用字段，见原文（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| contract_code_hash | — | 0 | 1 | STRING | NULLABLE | Soroban contract code hash | 合约 · 代码 · 哈希值 <br>PUBLISHER_METADATA |
| deleted | — | 0 | 5 | BOOLEAN | NULLABLE | Indicates whether the ledger entry (account, claimable balance, trust line, offer, liquidity pool) has been deleted or not. Once an entry is deleted, it cannot be recovered. | `deleted` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| last_modified_ledger | — | 0 | 3 | INTEGER | NULLABLE | The ledger sequence number when the ledger entry was last modified. Deletions do not count as a modification and will report the prior modification sequence number | 最近一次 · modified · 账本（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| ledger_entry_change | — | 0 | 4 | INTEGER | NULLABLE | Code that describes the ledger entry change type that was applied to the ledger entry. | 账本 · 条目 · 变动 <br>PUBLISHER_METADATA |
| ledger_key_hash | — | 0 | 12 | STRING | NULLABLE | Hash of the ledgerKey which is a subset of the ledgerEntry. The subset of ledgerEntry fields depends on ledgerEntryType. | 账本 · 键 · 哈希值 <br>PUBLISHER_METADATA |
| ledger_key_hash_base_64 | — | 0 | 23 | STRING | NULLABLE | The ledger key of the entry as base64-encoded XDR, the form Soroban RPC's `getLedgerEntries` accepts. `ledger_key_hash` is the hex hash of this same key. | 账本 · 键 · 哈希值 · 基础 · 64（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| ledger_sequence | — | 0 | 11 | INTEGER | NULLABLE | The sequence number of this ledger. It represents the order of the ledger within the Stellar blockchain. Each ledger has a unique sequence number that increments with every new ledger, ensuring that ledgers are processed in the correct order. | 账本序列号 <br>PUBLISHER_METADATA |
| n_data_segment_bytes | — | 0 | 22 | INTEGER | NULLABLE | The total number of bytes used by the data segments in the contract code. Data segments are used to initialize the linear memory of a WebAssembly (WASM) module. | n · 数据 · segment · 字节（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| n_data_segments | — | 0 | 18 | INTEGER | NULLABLE | The number of data segments in the contract code. Data segments define the sections of memory that are initialized with specific values when the WebAssembly module is instantiated. | n · 数据 · segments（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| n_elem_segments | — | 0 | 19 | INTEGER | NULLABLE | The number of element segments in the contract code. Element segments are used to initialize the tables in a WebAssembly (WASM) module, typically used for functions. | `n_elem_segments` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| n_exports | — | 0 | 21 | INTEGER | NULLABLE | The number of exports in the contract code. Exports are functions, memories, tables, or globals that are made available to the host environment by the WebAssembly module. | `n_exports` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| n_functions | — | 0 | 14 | INTEGER | NULLABLE | The number of functions defined in the contract code. This includes all the functions that can be executed within the WebAssembly (WASM) module. | `n_functions` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| n_globals | — | 0 | 15 | INTEGER | NULLABLE | The number of global variables in the contract code. Globals are variables that hold a single value and can be accessed and modified by the WebAssembly module. | `n_globals` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| n_imports | — | 0 | 20 | INTEGER | NULLABLE | The number of imports in the contract code. Imports are functions, memories, tables, or globals that the WebAssembly module requires from the host environment. | `n_imports` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| n_instructions | — | 0 | 13 | INTEGER | NULLABLE | The total number of instructions in the contract code. Instructions are the individual operations that the WebAssembly module can execute. | n · 指令（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| n_table_entries | — | 0 | 16 | INTEGER | NULLABLE | The number of entries in the tables defined by the contract code. Tables are used to store function references in WebAssembly (WASM) modules. | `n_table_entries` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| n_types | — | 0 | 17 | INTEGER | NULLABLE | The number of types defined in the contract code. Types define the signatures of functions, including the number and type of arguments and return values. | `n_types` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |

#### contract_code_v2

<!-- atlas-table "crypto-stellar.crypto_stellar.contract_code_v2" -->

`TABLE` · 粒度 包含 ledger_sequence 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / closed_at / DAY。 分区过滤 —。 聚簇 last_modified_ledger, contract_code_hash。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| batch_id | — | 0 | 6 | STRING | NULLABLE | 未提供 | 批次 · 标识 <br>INFERRED |
| batch_insert_ts | — | 0 | 8 | TIMESTAMP | NULLABLE | 未提供 | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>INFERRED |
| batch_run_date | — | 0 | 7 | DATETIME | NULLABLE | 未提供 | 批任务运行日期 <br>INFERRED |
| closed_at | — | 0 | 9 | TIMESTAMP | NULLABLE | 未提供 | 关闭时间 <br>INFERRED |
| closed_at_ms | — | 0 | 10 | TIMESTAMP | NULLABLE | 未提供 | 已关闭 · 发生时间 · 毫秒 <br>INFERRED |
| contract_code_ext_v | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 合约 · 代码 · ext · 签名恢复相关分量或协议专用字段，见原文（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| contract_code_hash | — | 0 | 1 | STRING | NULLABLE | 未提供 | 合约 · 代码 · 哈希值 <br>INFERRED |
| deleted | — | 0 | 5 | BOOLEAN | NULLABLE | 未提供 | `deleted` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>UNKNOWN |
| last_modified_ledger | — | 0 | 3 | INTEGER | NULLABLE | 未提供 | 最近一次 · modified · 账本（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| ledger_entry_change | — | 0 | 4 | INTEGER | NULLABLE | 未提供 | 账本 · 条目 · 变动 <br>INFERRED |
| ledger_key_hash | — | 0 | 12 | STRING | NULLABLE | 未提供 | 账本 · 键 · 哈希值 <br>INFERRED |
| ledger_key_hash_base_64 | — | 0 | 23 | STRING | NULLABLE | 未提供 | 账本 · 键 · 哈希值 · 基础 · 64（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| ledger_sequence | — | 0 | 11 | INTEGER | NULLABLE | 未提供 | 账本序列号 <br>INFERRED |
| n_data_segment_bytes | — | 0 | 22 | INTEGER | NULLABLE | 未提供 | n · 数据 · segment · 字节（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| n_data_segments | — | 0 | 18 | INTEGER | NULLABLE | 未提供 | n · 数据 · segments（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| n_elem_segments | — | 0 | 19 | INTEGER | NULLABLE | 未提供 | `n_elem_segments` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| n_exports | — | 0 | 21 | INTEGER | NULLABLE | 未提供 | `n_exports` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| n_functions | — | 0 | 14 | INTEGER | NULLABLE | 未提供 | `n_functions` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| n_globals | — | 0 | 15 | INTEGER | NULLABLE | 未提供 | `n_globals` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| n_imports | — | 0 | 20 | INTEGER | NULLABLE | 未提供 | `n_imports` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| n_instructions | — | 0 | 13 | INTEGER | NULLABLE | 未提供 | n · 指令（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| n_table_entries | — | 0 | 16 | INTEGER | NULLABLE | 未提供 | `n_table_entries` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| n_types | — | 0 | 17 | INTEGER | NULLABLE | 未提供 | `n_types` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |

#### contract_data

<!-- atlas-table "crypto-stellar.crypto_stellar.contract_data" -->

`TABLE` · 粒度 包含 ledger_sequence 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / closed_at / MONTH。 分区过滤 —。 聚簇 last_modified_ledger, contract_id。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| asset_code | — | 0 | 4 | STRING | NULLABLE | The 4 or 12 character code representation of the asset on the network. | 资产 · 代码 <br>PUBLISHER_METADATA |
| asset_issuer | — | 0 | 5 | STRING | NULLABLE | The account address of the original asset issuer that created the asset. | 资产 · 发行者 <br>PUBLISHER_METADATA |
| asset_type | — | 0 | 6 | STRING | NULLABLE | The identifier for type of asset code, can be an alphanumeric with 4 characters, 12 characters or the native asset to the network, XLM. | 资产 · 类型 <br>PUBLISHER_METADATA |
| balance | — | 0 | 8 | STRING | NULLABLE | The number of units of XLM held by the account | 余额 <br>PUBLISHER_METADATA |
| balance_holder | — | 0 | 7 | STRING | NULLABLE | The address/account that holds the balance of the asset in contract data | 余额 · holder（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| batch_id | — | 0 | 12 | STRING | NULLABLE | String representation of the run id for a given DAG in Airflow. Takes the form of "scheduled__&lt;batch_end_date&gt;-&lt;dag_alias&gt;". Batch ids are unique to the batch and help with monitoring and rerun capabilities | 批次 · 标识 <br>PUBLISHER_METADATA |
| batch_insert_ts | — | 0 | 14 | TIMESTAMP | NULLABLE | The timestamp in UTC when a batch of records was inserted into the database. This field can help identify if a batch executed in real time or as part of a backfill. The timestamp should not be used during ad hoc analysis and is useful for data engineering purposes. | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| batch_run_date | — | 0 | 13 | DATETIME | NULLABLE | The start date for the batch interval. When taken with the date in the batch_id, the date represents the interval of ledgers processed. The batch run date can be seen as a proxy of closed_at for a ledger. | 批任务运行日期 <br>PUBLISHER_METADATA |
| closed_at | — | 0 | 15 | TIMESTAMP | NULLABLE | Timestamp in UTC when this ledger closed and committed to the network. Ledgers are expected to close ~every 5 seconds | 关闭时间 <br>PUBLISHER_METADATA |
| closed_at_ms | — | 0 | 16 | TIMESTAMP | NULLABLE | Ledger close time in milliseconds since the Unix epoch | 已关闭 · 发生时间 · 毫秒 <br>PUBLISHER_METADATA |
| contract_data_xdr | — | 0 | 23 | STRING | NULLABLE | The XDR (External Data Representation) encoding of the contract data. XDR is a standard format used to serialize and deserialize data, ensuring interoperability across different systems. This field contains the raw, serialized contract data in XDR format. | 合约 · 数据 · XDR 编码 <br>PUBLISHER_METADATA |
| contract_durability | — | 0 | 3 | STRING | NULLABLE | Contract can either be temporary or persistent | 合约 · 持久性类别 <br>PUBLISHER_METADATA |
| contract_id | — | 0 | 1 | STRING | NULLABLE | Soroban contract id | 合约标识 <br>PUBLISHER_METADATA |
| contract_key_type | — | 0 | 2 | STRING | NULLABLE | Contract key type which is an ScVal that can have the following values | 合约 · 键 · 类型 <br>PUBLISHER_METADATA |
| deleted | — | 0 | 11 | BOOLEAN | NULLABLE | Indicates whether the ledger entry (account, claimable balance, trust line, offer, liquidity pool) has been deleted or not. Once an entry is deleted, it cannot be recovered. | `deleted` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| key | — | 0 | 19 | JSON | NULLABLE | The encoded key used to identify a specific piece of contract data. The encoded key has two components (type and value) where type describes the data type and the value describes the encoded value of the data type for the contract data. | 键 <br>PUBLISHER_METADATA |
| key_decoded | — | 0 | 20 | JSON | NULLABLE | The human-readable or decoded version of the key. This provides an understandable format of the key, making it easier to interpret and use in analysis. | 键 · 已解码 <br>PUBLISHER_METADATA |
| last_modified_ledger | — | 0 | 9 | INTEGER | NULLABLE | The ledger sequence number when the ledger entry was last modified. Deletions do not count as a modification and will report the prior modification sequence number | 最近一次 · modified · 账本（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| ledger_entry_change | — | 0 | 10 | INTEGER | NULLABLE | Code that describes the ledger entry change type that was applied to the ledger entry. | 账本 · 条目 · 变动 <br>PUBLISHER_METADATA |
| ledger_key_hash | — | 0 | 18 | STRING | NULLABLE | Hash of the ledgerKey which is a subset of the ledgerEntry. The subset of ledgerEntry fields depends on ledgerEntryType. | 账本 · 键 · 哈希值 <br>PUBLISHER_METADATA |
| ledger_key_hash_base_64 | — | 0 | 24 | STRING | NULLABLE | The ledger key of the entry as base64-encoded XDR, the form Soroban RPC's `getLedgerEntries` accepts. `ledger_key_hash` is the hex hash of this same key. | 账本 · 键 · 哈希值 · 基础 · 64（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| ledger_sequence | — | 0 | 17 | INTEGER | NULLABLE | The sequence number of this ledger. It represents the order of the ledger within the Stellar blockchain. Each ledger has a unique sequence number that increments with every new ledger, ensuring that ledgers are processed in the correct order. | 账本序列号 <br>PUBLISHER_METADATA |
| val | — | 0 | 21 | JSON | NULLABLE | The encoded value associated with the key in the contract data. The encoded val has two components (type and value) where type describes the data type and the value describes the encoded value of the data type for the contract data. | `val` 字段（JSON，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| val_decoded | — | 0 | 22 | JSON | NULLABLE | The human-readable or decoded version of the value. This provides a clear and understandable representation of the value, making it easier to interpret and use in analysis. | val · 已解码（JSON）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |

#### contract_data_v2

<!-- atlas-table "crypto-stellar.crypto_stellar.contract_data_v2" -->

`TABLE` · 粒度 包含 ledger_sequence 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / closed_at / DAY。 分区过滤 —。 聚簇 contract_id。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| asset_code | — | 0 | 4 | STRING | NULLABLE | 未提供 | 资产 · 代码 <br>INFERRED |
| asset_issuer | — | 0 | 5 | STRING | NULLABLE | 未提供 | 资产 · 发行者 <br>INFERRED |
| asset_type | — | 0 | 6 | STRING | NULLABLE | 未提供 | 资产 · 类型 <br>INFERRED |
| balance | — | 0 | 8 | STRING | NULLABLE | 未提供 | 余额 <br>INFERRED |
| balance_holder | — | 0 | 7 | STRING | NULLABLE | 未提供 | 余额 · holder（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| batch_id | — | 0 | 12 | STRING | NULLABLE | 未提供 | 批次 · 标识 <br>INFERRED |
| batch_insert_ts | — | 0 | 14 | TIMESTAMP | NULLABLE | 未提供 | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>INFERRED |
| batch_run_date | — | 0 | 13 | DATETIME | NULLABLE | 未提供 | 批任务运行日期 <br>INFERRED |
| closed_at | — | 0 | 15 | TIMESTAMP | NULLABLE | 未提供 | 关闭时间 <br>INFERRED |
| closed_at_ms | — | 0 | 16 | TIMESTAMP | NULLABLE | 未提供 | 已关闭 · 发生时间 · 毫秒 <br>INFERRED |
| contract_data_xdr | — | 0 | 23 | STRING | NULLABLE | 未提供 | 合约 · 数据 · XDR 编码 <br>INFERRED |
| contract_durability | — | 0 | 3 | STRING | NULLABLE | 未提供 | 合约 · 持久性类别 <br>INFERRED |
| contract_id | — | 0 | 1 | STRING | NULLABLE | 未提供 | 合约标识 <br>INFERRED |
| contract_key_type | — | 0 | 2 | STRING | NULLABLE | 未提供 | 合约 · 键 · 类型 <br>INFERRED |
| deleted | — | 0 | 11 | BOOLEAN | NULLABLE | 未提供 | `deleted` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>UNKNOWN |
| key | — | 0 | 19 | JSON | NULLABLE | 未提供 | 键 <br>INFERRED |
| key_decoded | — | 0 | 20 | JSON | NULLABLE | 未提供 | 键 · 已解码 <br>INFERRED |
| last_modified_ledger | — | 0 | 9 | INTEGER | NULLABLE | 未提供 | 最近一次 · modified · 账本（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| ledger_entry_change | — | 0 | 10 | INTEGER | NULLABLE | 未提供 | 账本 · 条目 · 变动 <br>INFERRED |
| ledger_key_hash | — | 0 | 18 | STRING | NULLABLE | 未提供 | 账本 · 键 · 哈希值 <br>INFERRED |
| ledger_key_hash_base_64 | — | 0 | 24 | STRING | NULLABLE | 未提供 | 账本 · 键 · 哈希值 · 基础 · 64（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| ledger_sequence | — | 0 | 17 | INTEGER | NULLABLE | 未提供 | 账本序列号 <br>INFERRED |
| val | — | 0 | 21 | JSON | NULLABLE | 未提供 | `val` 字段（JSON，单值）；中文业务含义待核验。 <br>UNKNOWN |
| val_decoded | — | 0 | 22 | JSON | NULLABLE | 未提供 | val · 已解码（JSON）；部分术语和业务口径待核验。 <br>INFERRED |

#### enriched_history_operations

<!-- atlas-table "crypto-stellar.crypto_stellar.enriched_history_operations" -->

`VIEW` · 粒度 包含 ledger_sequence、transaction_hash、address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| account | — | 0 | 7 | STRING | NULLABLE | 未提供 | 账户 <br>INFERRED |
| account_muxed | — | 0 | 120 | STRING | NULLABLE | 未提供 | 账户 · 复用 <br>INFERRED |
| account_sequence | — | 0 | 109 | INTEGER | NULLABLE | 未提供 | 账户 · 序号 <br>INFERRED |
| address | — | 0 | 149 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| airflow_start_ts | — | 0 | 165 | STRING | NULLABLE | 未提供 | `airflow_start_ts` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| amount | — | 0 | 11 | FLOAT | NULLABLE | 未提供 | 金额 <br>INFERRED |
| asset | — | 0 | 12 | STRING | NULLABLE | 未提供 | 资产 <br>INFERRED |
| asset_balance_changes | — | 0 | 145 | RECORD | REPEATED | 未提供 | 资产 · 余额 · 变动 <br>INFERRED |
| asset_balance_changes.amount | asset_balance_changes | 1 | 1 | FLOAT | NULLABLE | 未提供 | 金额 <br>INFERRED |
| asset_balance_changes.asset_code | asset_balance_changes | 1 | 2 | STRING | NULLABLE | 未提供 | 资产 · 代码 <br>INFERRED |
| asset_balance_changes.asset_issuer | asset_balance_changes | 1 | 3 | STRING | NULLABLE | 未提供 | 资产 · 发行者 <br>INFERRED |
| asset_balance_changes.asset_type | asset_balance_changes | 1 | 4 | STRING | NULLABLE | 未提供 | 资产 · 类型 <br>INFERRED |
| asset_balance_changes.from | asset_balance_changes | 1 | 5 | STRING | NULLABLE | 未提供 | 发出方 <br>INFERRED |
| asset_balance_changes.to | asset_balance_changes | 1 | 6 | STRING | NULLABLE | 未提供 | 接收方 <br>INFERRED |
| asset_balance_changes.type | asset_balance_changes | 1 | 7 | STRING | NULLABLE | 未提供 | 类型 <br>INFERRED |
| asset_code | — | 0 | 13 | STRING | NULLABLE | 未提供 | 资产 · 代码 <br>INFERRED |
| asset_issuer | — | 0 | 14 | STRING | NULLABLE | 未提供 | 资产 · 发行者 <br>INFERRED |
| asset_type | — | 0 | 15 | STRING | NULLABLE | 未提供 | 资产 · 类型 <br>INFERRED |
| authorize | — | 0 | 16 | BOOLEAN | NULLABLE | 未提供 | `authorize` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>UNKNOWN |
| authorize_to_maintain_liabilities | — | 0 | 83 | BOOLEAN | NULLABLE | 未提供 | authorize · 接收方 · maintain · liabilities（BOOLEAN）；部分术语和业务口径待核验。 <br>INFERRED |
| balance_id | — | 0 | 17 | STRING | NULLABLE | 未提供 | 余额 · 标识 <br>INFERRED |
| base_fee | — | 0 | 135 | INTEGER | NULLABLE | 未提供 | 基础 · 手续费 <br>INFERRED |
| base_reserve | — | 0 | 136 | INTEGER | NULLABLE | 未提供 | 基础储备额 <br>INFERRED |
| batch_id | — | 0 | 141 | STRING | NULLABLE | 未提供 | 批次 · 标识 <br>INFERRED |
| batch_insert_ts | — | 0 | 143 | TIMESTAMP | NULLABLE | 未提供 | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>INFERRED |
| batch_run_date | — | 0 | 142 | DATETIME | NULLABLE | 未提供 | 批任务运行日期 <br>INFERRED |
| begin_sponsor | — | 0 | 80 | STRING | NULLABLE | 未提供 | begin · 赞助账户（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| begin_sponsor_muxed | — | 0 | 81 | STRING | NULLABLE | 未提供 | begin · 赞助账户 · 复用（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| begin_sponsor_muxed_id | — | 0 | 82 | STRING | NULLABLE | 未提供 | begin · 赞助账户 · 复用 · 标识（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| bump_to | — | 0 | 77 | STRING | NULLABLE | 未提供 | 提高 · 接收方 <br>INFERRED |
| buying_asset_code | — | 0 | 23 | STRING | NULLABLE | 未提供 | 买入 · 资产 · 代码 <br>INFERRED |
| buying_asset_issuer | — | 0 | 24 | STRING | NULLABLE | 未提供 | 买入 · 资产 · 发行者 <br>INFERRED |
| buying_asset_type | — | 0 | 25 | STRING | NULLABLE | 未提供 | 买入 · 资产 · 类型 <br>INFERRED |
| claimant | — | 0 | 18 | STRING | NULLABLE | 未提供 | 申领者 <br>INFERRED |
| claimant_muxed | — | 0 | 19 | STRING | NULLABLE | 未提供 | 申领者 · 复用 <br>INFERRED |
| claimant_muxed_id | — | 0 | 20 | STRING | NULLABLE | 未提供 | 申领者 · 复用 · 标识 <br>INFERRED |
| claimants | — | 0 | 144 | RECORD | REPEATED | 未提供 | 申领者 <br>INFERRED |
| claimants.destination | claimants | 1 | 1 | STRING | NULLABLE | 未提供 | 目标 <br>INFERRED |
| claimants.predicate | claimants | 1 | 2 | RECORD | REPEATED | 未提供 | 条件 <br>INFERRED |
| claimants.predicate.abs_before | claimants.predicate | 2 | 2 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.abs_before_epoch | claimants.predicate | 2 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.and | claimants.predicate | 2 | 5 | RECORD | REPEATED | 未提供 | 逻辑与 <br>INFERRED |
| claimants.predicate.and.abs_before | claimants.predicate.and | 3 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.and.abs_before_epoch | claimants.predicate.and | 3 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.and.and | claimants.predicate.and | 3 | 7 | RECORD | REPEATED | 未提供 | 逻辑与 <br>INFERRED |
| claimants.predicate.and.and.abs_before | claimants.predicate.and.and | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.and.and.abs_before_epoch | claimants.predicate.and.and | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.and.and.rel_before | claimants.predicate.and.and | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.and.and.unconditional | claimants.predicate.and.and | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.and.not | claimants.predicate.and | 3 | 5 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| claimants.predicate.and.not.abs_before | claimants.predicate.and.not | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.and.not.abs_before_epoch | claimants.predicate.and.not | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.and.not.rel_before | claimants.predicate.and.not | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.and.not.unconditional | claimants.predicate.and.not | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.and.or | claimants.predicate.and | 3 | 6 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| claimants.predicate.and.or.abs_before | claimants.predicate.and.or | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.and.or.abs_before_epoch | claimants.predicate.and.or | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.and.or.or | claimants.predicate.and.or | 4 | 5 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| claimants.predicate.and.or.or.abs_before | claimants.predicate.and.or.or | 5 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.and.or.or.abs_before_epoch | claimants.predicate.and.or.or | 5 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.and.or.or.rel_before | claimants.predicate.and.or.or | 5 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.and.or.or.unconditional | claimants.predicate.and.or.or | 5 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.and.or.rel_before | claimants.predicate.and.or | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.and.or.unconditional | claimants.predicate.and.or | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.and.rel_before | claimants.predicate.and | 3 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.and.unconditional | claimants.predicate.and | 3 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.not | claimants.predicate | 2 | 6 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| claimants.predicate.not.abs_before | claimants.predicate.not | 3 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.not.abs_before_epoch | claimants.predicate.not | 3 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.not.and | claimants.predicate.not | 3 | 5 | RECORD | REPEATED | 未提供 | 逻辑与 <br>INFERRED |
| claimants.predicate.not.and.abs_before | claimants.predicate.not.and | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.not.and.abs_before_epoch | claimants.predicate.not.and | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.not.and.rel_before | claimants.predicate.not.and | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.not.and.unconditional | claimants.predicate.not.and | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.not.not | claimants.predicate.not | 3 | 7 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| claimants.predicate.not.not.abs_before | claimants.predicate.not.not | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.not.not.abs_before_epoch | claimants.predicate.not.not | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.not.not.rel_before | claimants.predicate.not.not | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.not.not.unconditional | claimants.predicate.not.not | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.not.or | claimants.predicate.not | 3 | 6 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| claimants.predicate.not.or.abs_before | claimants.predicate.not.or | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.not.or.abs_before_epoch | claimants.predicate.not.or | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.not.or.rel_before | claimants.predicate.not.or | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.not.or.unconditional | claimants.predicate.not.or | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.not.rel_before | claimants.predicate.not | 3 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.not.unconditional | claimants.predicate.not | 3 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.or | claimants.predicate | 2 | 7 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| claimants.predicate.or.abs_before | claimants.predicate.or | 3 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.or.abs_before_epoch | claimants.predicate.or | 3 | 3 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.or.and | claimants.predicate.or | 3 | 7 | RECORD | REPEATED | 未提供 | 逻辑与 <br>INFERRED |
| claimants.predicate.or.and.abs_before | claimants.predicate.or.and | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.or.and.abs_before_epoch | claimants.predicate.or.and | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.or.and.not | claimants.predicate.or.and | 4 | 5 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| claimants.predicate.or.and.not.abs_before | claimants.predicate.or.and.not | 5 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.or.and.not.abs_before_epoch | claimants.predicate.or.and.not | 5 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.or.and.not.rel_before | claimants.predicate.or.and.not | 5 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.or.and.not.unconditional | claimants.predicate.or.and.not | 5 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.or.and.rel_before | claimants.predicate.or.and | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.or.and.unconditional | claimants.predicate.or.and | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.or.not | claimants.predicate.or | 3 | 4 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| claimants.predicate.or.not.abs_before | claimants.predicate.or.not | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.or.not.abs_before_epoch | claimants.predicate.or.not | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.or.not.rel_before | claimants.predicate.or.not | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.or.not.unconditional | claimants.predicate.or.not | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.or.or | claimants.predicate.or | 3 | 6 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| claimants.predicate.or.or.abs_before | claimants.predicate.or.or | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.or.or.abs_before_epoch | claimants.predicate.or.or | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.or.or.rel_before | claimants.predicate.or.or | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.or.or.unconditional | claimants.predicate.or.or | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.or.rel_before | claimants.predicate.or | 3 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.or.unconditional | claimants.predicate.or | 3 | 5 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.rel_before | claimants.predicate | 2 | 3 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.unconditional | claimants.predicate | 2 | 1 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| clawback_enabled | — | 0 | 84 | BOOLEAN | NULLABLE | 未提供 | `clawback_enabled` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>UNKNOWN |
| clear_flags | — | 0 | 74 | INTEGER | REPEATED | 未提供 | clear · 标志位（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| clear_flags_s | — | 0 | 75 | STRING | REPEATED | 未提供 | clear · 标志位 · 签名的 s 分量或协议专用字段，见原文（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| closed_at | — | 0 | 131 | TIMESTAMP | NULLABLE | 未提供 | 关闭时间 <br>INFERRED |
| contract_code_hash | — | 0 | 153 | STRING | NULLABLE | 未提供 | 合约 · 代码 · 哈希值 <br>INFERRED |
| contract_id | — | 0 | 152 | STRING | NULLABLE | 未提供 | 合约标识 <br>INFERRED |
| d | — | 0 | 46 | INTEGER | NULLABLE | 未提供 | `d` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| data_account_id | — | 0 | 21 | STRING | NULLABLE | 未提供 | 数据 · 账户 · 标识 <br>INFERRED |
| data_name | — | 0 | 22 | STRING | NULLABLE | 未提供 | 数据 · 名称 <br>INFERRED |
| destination_min | — | 0 | 76 | STRING | NULLABLE | 未提供 | 目标 · 最小 <br>INFERRED |
| details_json | — | 0 | 164 | JSON | NULLABLE | 未提供 | details · JSON（JSON）；部分术语和业务口径待核验。 <br>INFERRED |
| extend_to | — | 0 | 151 | INTEGER | NULLABLE | 未提供 | extend · 接收方（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| extra_signers | — | 0 | 126 | STRING | REPEATED | 未提供 | 额外 · signers（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| failed_transaction_count | — | 0 | 140 | INTEGER | NULLABLE | 未提供 | failed · 交易 · 数量（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| fee_account | — | 0 | 118 | STRING | NULLABLE | 未提供 | 手续费 · 账户 <br>INFERRED |
| fee_account_muxed | — | 0 | 121 | STRING | NULLABLE | 未提供 | 手续费 · 账户 · 复用 <br>INFERRED |
| fee_charged | — | 0 | 117 | INTEGER | NULLABLE | 未提供 | 实际收取的手续费 <br>INFERRED |
| fee_pool | — | 0 | 134 | INTEGER | NULLABLE | 未提供 | 手续费 · 资金池 <br>INFERRED |
| from | — | 0 | 26 | STRING | NULLABLE | 未提供 | 发出方 <br>INFERRED |
| from_muxed | — | 0 | 27 | STRING | NULLABLE | 未提供 | 发出方 · 复用 <br>INFERRED |
| from_muxed_id | — | 0 | 28 | STRING | NULLABLE | 未提供 | 发出方 · 复用 · 标识 <br>INFERRED |
| function | — | 0 | 148 | STRING | NULLABLE | 未提供 | 函数 <br>INFERRED |
| funder | — | 0 | 29 | STRING | NULLABLE | 未提供 | `funder` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| funder_muxed | — | 0 | 30 | STRING | NULLABLE | 未提供 | funder · 复用（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| funder_muxed_id | — | 0 | 31 | STRING | NULLABLE | 未提供 | funder · 复用 · 标识（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| high_threshold | — | 0 | 32 | INTEGER | NULLABLE | 未提供 | 高 · 阈值 <br>INFERRED |
| home_domain | — | 0 | 33 | STRING | NULLABLE | 未提供 | `home_domain` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| inclusion_fee_bid | — | 0 | 159 | INTEGER | NULLABLE | 未提供 | inclusion · 手续费 · bid（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| inclusion_fee_charged | — | 0 | 160 | INTEGER | NULLABLE | 未提供 | inclusion · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| inflation_dest | — | 0 | 34 | STRING | NULLABLE | 未提供 | `inflation_dest` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| into | — | 0 | 35 | STRING | NULLABLE | 未提供 | `into` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| into_muxed | — | 0 | 36 | STRING | NULLABLE | 未提供 | into · 复用（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| into_muxed_id | — | 0 | 37 | STRING | NULLABLE | 未提供 | into · 复用 · 标识（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| ledger_bounds | — | 0 | 122 | STRING | NULLABLE | 未提供 | 账本 · bounds（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| ledger_hash | — | 0 | 127 | STRING | NULLABLE | 未提供 | 账本 · 哈希值 <br>INFERRED |
| ledger_id | — | 0 | 132 | INTEGER | NULLABLE | 未提供 | 账本 · 标识 <br>INFERRED |
| ledger_operation_count | — | 0 | 130 | INTEGER | NULLABLE | 未提供 | 账本 · 操作 · 数量 <br>INFERRED |
| ledger_sequence | — | 0 | 107 | INTEGER | NULLABLE | 未提供 | 账本序列号 <br>INFERRED |
| limit | — | 0 | 38 | FLOAT | NULLABLE | 未提供 | 上限 <br>INFERRED |
| liquidity_pool_id | — | 0 | 85 | STRING | NULLABLE | 未提供 | 流动性 · 资金池 · 标识 <br>INFERRED |
| low_threshold | — | 0 | 39 | INTEGER | NULLABLE | 未提供 | 低 · 阈值 <br>INFERRED |
| master_key_weight | — | 0 | 40 | INTEGER | NULLABLE | 未提供 | master · 键 · 权重（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| max_fee | — | 0 | 110 | INTEGER | NULLABLE | 未提供 | 最大 · 手续费 <br>INFERRED |
| max_price | — | 0 | 98 | FLOAT | NULLABLE | 未提供 | 最大 · 价格 <br>INFERRED |
| max_price_r | — | 0 | 99 | RECORD | REPEATED | 未提供 | 最大 · 价格 · 签名的 r 分量或协议专用字段，见原文 <br>INFERRED |
| max_price_r.d | max_price_r | 1 | 1 | INTEGER | NULLABLE | 未提供 | `d` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| max_price_r.n | max_price_r | 1 | 2 | INTEGER | NULLABLE | 未提供 | `n` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| max_tx_set_size | — | 0 | 137 | INTEGER | NULLABLE | 未提供 | 最大 · 交易 · set · 大小（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| med_threshold | — | 0 | 41 | INTEGER | NULLABLE | 未提供 | med · 阈值（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| memo | — | 0 | 114 | STRING | NULLABLE | 未提供 | 附言 <br>INFERRED |
| memo_type | — | 0 | 113 | STRING | NULLABLE | 未提供 | 附言 · 类型 <br>INFERRED |
| min_account_sequence | — | 0 | 123 | INTEGER | NULLABLE | 未提供 | 最小 · 账户 · 序号 <br>INFERRED |
| min_account_sequence_age | — | 0 | 124 | INTEGER | NULLABLE | 未提供 | 最小 · 账户 · 序号 · age（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| min_account_sequence_ledger_gap | — | 0 | 125 | INTEGER | NULLABLE | 未提供 | 最小 · 账户 · 序号 · 账本 · gap（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| min_price | — | 0 | 96 | FLOAT | NULLABLE | 未提供 | 最小 · 价格 <br>INFERRED |
| min_price_r | — | 0 | 97 | RECORD | REPEATED | 未提供 | 最小 · 价格 · 签名的 r 分量或协议专用字段，见原文 <br>INFERRED |
| min_price_r.d | min_price_r | 1 | 1 | INTEGER | NULLABLE | 未提供 | `d` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| min_price_r.n | min_price_r | 1 | 2 | INTEGER | NULLABLE | 未提供 | `n` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| n | — | 0 | 47 | INTEGER | NULLABLE | 未提供 | `n` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| name | — | 0 | 42 | STRING | NULLABLE | 未提供 | 名称 <br>INFERRED |
| new_max_fee | — | 0 | 119 | INTEGER | NULLABLE | 未提供 | new · 最大 · 手续费（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| node_id | — | 0 | 167 | STRING | NULLABLE | 未提供 | node · 标识（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| non_refundable_resource_fee_charged | — | 0 | 170 | INTEGER | NULLABLE | 未提供 | non · refundable · 资源 · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| offer_id | — | 0 | 43 | INTEGER | NULLABLE | 未提供 | 委托单 · 标识 <br>INFERRED |
| op_account_id | — | 0 | 9 | STRING | NULLABLE | 未提供 | 操作 · 账户 · 标识 <br>INFERRED |
| op_account_muxed | — | 0 | 8 | STRING | NULLABLE | 未提供 | 操作 · 账户 · 复用 <br>INFERRED |
| op_account_muxed_id | — | 0 | 10 | STRING | NULLABLE | 未提供 | 操作 · 账户 · 复用 · 标识 <br>INFERRED |
| op_id | — | 0 | 1 | INTEGER | NULLABLE | 未提供 | 操作 · 标识 <br>INFERRED |
| op_source_account | — | 0 | 2 | STRING | NULLABLE | 未提供 | 操作 · 来源 · 账户 <br>INFERRED |
| op_source_account_muxed | — | 0 | 3 | STRING | NULLABLE | 未提供 | 操作 · 来源 · 账户 · 复用 <br>INFERRED |
| operation_result_code | — | 0 | 162 | STRING | NULLABLE | 未提供 | 操作 · 结果 · 代码 <br>INFERRED |
| operation_trace_code | — | 0 | 163 | STRING | NULLABLE | 未提供 | 操作 · 执行轨迹 · 代码 <br>INFERRED |
| parameters | — | 0 | 146 | RECORD | REPEATED | 未提供 | `parameters` 字段（RECORD，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| parameters.type | parameters | 1 | 1 | STRING | NULLABLE | 未提供 | 类型 <br>INFERRED |
| parameters.value | parameters | 1 | 2 | STRING | NULLABLE | 未提供 | 值 <br>INFERRED |
| parameters_decoded | — | 0 | 147 | RECORD | REPEATED | 未提供 | parameters · 已解码（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| parameters_decoded.type | parameters_decoded | 1 | 1 | STRING | NULLABLE | 未提供 | 类型 <br>INFERRED |
| parameters_decoded.value | parameters_decoded | 1 | 2 | STRING | NULLABLE | 未提供 | 值 <br>INFERRED |
| path | — | 0 | 44 | RECORD | REPEATED | 未提供 | `path` 字段（RECORD，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| path.asset_code | path | 1 | 1 | STRING | NULLABLE | 未提供 | 资产 · 代码 <br>INFERRED |
| path.asset_issuer | path | 1 | 2 | STRING | NULLABLE | 未提供 | 资产 · 发行者 <br>INFERRED |
| path.asset_type | path | 1 | 3 | STRING | NULLABLE | 未提供 | 资产 · 类型 <br>INFERRED |
| previous_ledger_hash | — | 0 | 128 | STRING | NULLABLE | 未提供 | 前一账本的哈希 <br>INFERRED |
| price | — | 0 | 45 | FLOAT | NULLABLE | 未提供 | 价格 <br>INFERRED |
| protocol_version | — | 0 | 138 | INTEGER | NULLABLE | 未提供 | 协议 · 版本 <br>INFERRED |
| refundable_fee | — | 0 | 174 | INTEGER | NULLABLE | 未提供 | refundable · 手续费（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| refundable_resource_fee_charged | — | 0 | 171 | INTEGER | NULLABLE | 未提供 | refundable · 资源 · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| rent_fee_charged | — | 0 | 172 | INTEGER | NULLABLE | 未提供 | rent · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| reserve_a_asset_code | — | 0 | 87 | STRING | NULLABLE | 未提供 | reserve · a · 资产 · 代码（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| reserve_a_asset_issuer | — | 0 | 88 | STRING | NULLABLE | 未提供 | reserve · a · 资产 · 发行者（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| reserve_a_asset_type | — | 0 | 86 | STRING | NULLABLE | 未提供 | reserve · a · 资产 · 类型（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| reserve_a_deposit_amount | — | 0 | 90 | FLOAT | NULLABLE | 未提供 | reserve · a · 存入 · 金额（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| reserve_a_max_amount | — | 0 | 89 | FLOAT | NULLABLE | 未提供 | reserve · a · 最大 · 金额（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| reserve_a_min_amount | — | 0 | 101 | FLOAT | NULLABLE | 未提供 | reserve · a · 最小 · 金额（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| reserve_a_withdraw_amount | — | 0 | 104 | FLOAT | NULLABLE | 未提供 | reserve · a · withdraw · 金额（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| reserve_b_asset_code | — | 0 | 92 | STRING | NULLABLE | 未提供 | reserve · b · 资产 · 代码（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| reserve_b_asset_issuer | — | 0 | 93 | STRING | NULLABLE | 未提供 | reserve · b · 资产 · 发行者（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| reserve_b_asset_type | — | 0 | 91 | STRING | NULLABLE | 未提供 | reserve · b · 资产 · 类型（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| reserve_b_deposit_amount | — | 0 | 95 | FLOAT | NULLABLE | 未提供 | reserve · b · 存入 · 金额（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| reserve_b_max_amount | — | 0 | 94 | FLOAT | NULLABLE | 未提供 | reserve · b · 最大 · 金额（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| reserve_b_min_amount | — | 0 | 102 | FLOAT | NULLABLE | 未提供 | reserve · b · 最小 · 金额（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| reserve_b_withdraw_amount | — | 0 | 105 | FLOAT | NULLABLE | 未提供 | reserve · b · withdraw · 金额（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| resource_fee | — | 0 | 154 | INTEGER | NULLABLE | 未提供 | 资源 · 手续费 <br>INFERRED |
| resource_fee_refund | — | 0 | 161 | INTEGER | NULLABLE | 未提供 | 资源 · 手续费 · refund（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| selling_asset_code | — | 0 | 48 | STRING | NULLABLE | 未提供 | 卖出 · 资产 · 代码 <br>INFERRED |
| selling_asset_issuer | — | 0 | 49 | STRING | NULLABLE | 未提供 | 卖出 · 资产 · 发行者 <br>INFERRED |
| selling_asset_type | — | 0 | 50 | STRING | NULLABLE | 未提供 | 卖出 · 资产 · 类型 <br>INFERRED |
| set_flags | — | 0 | 51 | INTEGER | REPEATED | 未提供 | set · 标志位（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| set_flags_s | — | 0 | 52 | STRING | REPEATED | 未提供 | set · 标志位 · 签名的 s 分量或协议专用字段，见原文（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| shares | — | 0 | 103 | FLOAT | NULLABLE | 未提供 | `shares` 字段（FLOAT，单值）；中文业务含义待核验。 <br>UNKNOWN |
| shares_received | — | 0 | 100 | FLOAT | NULLABLE | 未提供 | `shares_received` 字段（FLOAT，单值）；中文业务含义待核验。 <br>UNKNOWN |
| signature | — | 0 | 168 | STRING | NULLABLE | 未提供 | 签名 <br>INFERRED |
| signer_account_id | — | 0 | 53 | STRING | NULLABLE | 未提供 | 签名方 · 账户 · 标识 <br>INFERRED |
| signer_key | — | 0 | 54 | STRING | NULLABLE | 未提供 | 签名方 · 键 <br>INFERRED |
| signer_weight | — | 0 | 55 | INTEGER | NULLABLE | 未提供 | 签名方 · 权重 <br>INFERRED |
| soroban_fee_write_1kb | — | 0 | 166 | INTEGER | NULLABLE | 未提供 | Soroban · 手续费 · 写入 · 1kb（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| soroban_operation_type | — | 0 | 150 | STRING | NULLABLE | 未提供 | Soroban · 操作 · 类型 <br>INFERRED |
| soroban_resources_instructions | — | 0 | 155 | INTEGER | NULLABLE | 未提供 | Soroban · resources · 指令（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| soroban_resources_read_bytes | — | 0 | 156 | INTEGER | NULLABLE | 未提供 | Soroban · resources · 读取 · 字节（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| soroban_resources_write_bytes | — | 0 | 157 | INTEGER | NULLABLE | 未提供 | Soroban · resources · 写入 · 字节（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| source_amount | — | 0 | 56 | FLOAT | NULLABLE | 未提供 | 来源 · 金额 <br>INFERRED |
| source_asset_code | — | 0 | 57 | STRING | NULLABLE | 未提供 | 来源 · 资产 · 代码 <br>INFERRED |
| source_asset_issuer | — | 0 | 58 | STRING | NULLABLE | 未提供 | 来源 · 资产 · 发行者 <br>INFERRED |
| source_asset_type | — | 0 | 59 | STRING | NULLABLE | 未提供 | 来源 · 资产 · 类型 <br>INFERRED |
| source_max | — | 0 | 60 | FLOAT | NULLABLE | 未提供 | 来源 · 最大 <br>INFERRED |
| sponsor | — | 0 | 78 | STRING | NULLABLE | 未提供 | 赞助账户 <br>INFERRED |
| sponsored_id | — | 0 | 79 | STRING | NULLABLE | 未提供 | 受赞助 · 标识 <br>INFERRED |
| starting_balance | — | 0 | 61 | FLOAT | NULLABLE | 未提供 | starting · 余额（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| successful | — | 0 | 116 | BOOLEAN | NULLABLE | 未提供 | `successful` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>UNKNOWN |
| successful_transaction_count | — | 0 | 139 | INTEGER | NULLABLE | 未提供 | successful · 交易 · 数量（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| time_bounds | — | 0 | 115 | STRING | NULLABLE | 未提供 | 时间 · bounds（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| to | — | 0 | 62 | STRING | NULLABLE | 未提供 | 接收方 <br>INFERRED |
| to_muxed | — | 0 | 63 | STRING | NULLABLE | 未提供 | 接收方 · 复用 <br>INFERRED |
| to_muxed_id | — | 0 | 64 | STRING | NULLABLE | 未提供 | 接收方 · 复用 · 标识 <br>INFERRED |
| total_byte_size_of_bucket_list | — | 0 | 169 | INTEGER | NULLABLE | 未提供 | 总计 · 字节 · 大小 · 的 · 桶 · 列表 <br>INFERRED |
| total_coins | — | 0 | 133 | INTEGER | NULLABLE | 未提供 | 币总量 <br>INFERRED |
| transaction_count | — | 0 | 129 | INTEGER | NULLABLE | 未提供 | 交易 · 数量 <br>INFERRED |
| transaction_hash | — | 0 | 106 | STRING | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |
| transaction_id | — | 0 | 4 | INTEGER | NULLABLE | 未提供 | 交易 · 标识 <br>INFERRED |
| transaction_result_code | — | 0 | 158 | STRING | NULLABLE | 未提供 | 交易 · 结果 · 代码 <br>INFERRED |
| trustee | — | 0 | 65 | STRING | NULLABLE | 未提供 | `trustee` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| trustee_muxed | — | 0 | 66 | STRING | NULLABLE | 未提供 | trustee · 复用（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| trustee_muxed_id | — | 0 | 67 | STRING | NULLABLE | 未提供 | trustee · 复用 · 标识（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| trustline_account_id | — | 0 | 71 | STRING | NULLABLE | 未提供 | 信任线 · 账户 · 标识 <br>INFERRED |
| trustline_asset | — | 0 | 72 | STRING | NULLABLE | 未提供 | 信任线 · 资产 <br>INFERRED |
| trustor | — | 0 | 68 | STRING | NULLABLE | 未提供 | `trustor` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| trustor_muxed | — | 0 | 69 | STRING | NULLABLE | 未提供 | trustor · 复用（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| trustor_muxed_id | — | 0 | 70 | STRING | NULLABLE | 未提供 | trustor · 复用 · 标识（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| tx_signers | — | 0 | 173 | STRING | REPEATED | 未提供 | 交易 · signers（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| txn_account | — | 0 | 108 | STRING | NULLABLE | 未提供 | txn · 账户（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| txn_created_at | — | 0 | 112 | TIMESTAMP | NULLABLE | 未提供 | txn · 创建 · 发生时间（TIMESTAMP）；部分术语和业务口径待核验。 <br>INFERRED |
| txn_operation_count | — | 0 | 111 | INTEGER | NULLABLE | 未提供 | txn · 操作 · 数量（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| type | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 类型 <br>INFERRED |
| type_string | — | 0 | 6 | STRING | NULLABLE | 未提供 | 类型 · 字符串 <br>INFERRED |
| value | — | 0 | 73 | STRING | NULLABLE | 未提供 | 值 <br>INFERRED |

#### history_assets

<!-- atlas-table "crypto-stellar.crypto_stellar.history_assets" -->

`VIEW` · 粒度 资产条目（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| airflow_start_ts | — | 0 | 8 | STRING | NULLABLE | 未提供 | `airflow_start_ts` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| asset_code | — | 0 | 3 | STRING | NULLABLE | 未提供 | 资产 · 代码 <br>INFERRED |
| asset_id | — | 0 | 1 | INTEGER | NULLABLE | 未提供 | 资产 · 标识 <br>INFERRED |
| asset_issuer | — | 0 | 4 | STRING | NULLABLE | 未提供 | 资产 · 发行者 <br>INFERRED |
| asset_type | — | 0 | 2 | STRING | NULLABLE | 未提供 | 资产 · 类型 <br>INFERRED |
| batch_id | — | 0 | 5 | STRING | NULLABLE | 未提供 | 批次 · 标识 <br>INFERRED |
| batch_insert_ts | — | 0 | 7 | TIMESTAMP | NULLABLE | 未提供 | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>INFERRED |
| batch_run_date | — | 0 | 6 | DATETIME | NULLABLE | 未提供 | 批任务运行日期 <br>INFERRED |

#### history_assets_staging

<!-- atlas-table "crypto-stellar.crypto_stellar.history_assets_staging" -->

`TABLE` · 粒度 包含 ledger_sequence 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / batch_run_date / MONTH。 分区过滤 —。 聚簇 asset_code, asset_issuer, asset_type。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| asset_code | — | 0 | 2 | STRING | NULLABLE | The 4 or 12 character code representation of the asset on the network. | 资产 · 代码 <br>PUBLISHER_METADATA |
| asset_id | — | 0 | 4 | INTEGER | NULLABLE | The Farm Hash encoding of Asset Code + Asset Issuer + Asset Type. This field is optimized for cross table joins since integer joins are less expensive than the original asset id components. | 资产 · 标识 <br>PUBLISHER_METADATA |
| asset_issuer | — | 0 | 3 | STRING | NULLABLE | The account address of the original asset issuer that created the asset. | 资产 · 发行者 <br>PUBLISHER_METADATA |
| asset_type | — | 0 | 1 | STRING | NULLABLE | The identifier for type of asset code, can be an alphanumeric with 4 characters, 12 characters or the native asset to the network, XLM. | 资产 · 类型 <br>PUBLISHER_METADATA |
| batch_id | — | 0 | 5 | STRING | NULLABLE | String representation of the run id for a given DAG in Airflow. Takes the form of "scheduled__&lt;batch_end_date&gt;-&lt;dag_alias&gt;". Batch ids are unique to the batch and help with monitoring and rerun capabilities | 批次 · 标识 <br>PUBLISHER_METADATA |
| batch_insert_ts | — | 0 | 7 | TIMESTAMP | NULLABLE | The timestamp in UTC when a batch of records was inserted into the database. This field can help identify if a batch executed in real time or as part of a backfill. The timestamp should not be used during ad hoc analysis and is useful for data engineering purposes. | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| batch_run_date | — | 0 | 6 | DATETIME | NULLABLE | The start date for the batch interval. When taken with the date in the batch_id, the date represents the interval of ledgers processed. The batch run date can be seen as a proxy of closed_at for a ledger. | 批任务运行日期 <br>PUBLISHER_METADATA |
| closed_at | — | 0 | 9 | TIMESTAMP | NULLABLE | Timestamp in UTC when this ledger closed and committed to the network. Ledgers are expected to close ~every 5 seconds | 关闭时间 <br>PUBLISHER_METADATA |
| closed_at_ms | — | 0 | 10 | TIMESTAMP | NULLABLE | Ledger close time in milliseconds since the Unix epoch | 已关闭 · 发生时间 · 毫秒 <br>PUBLISHER_METADATA |
| ledger_sequence | — | 0 | 8 | INTEGER | NULLABLE | The sequence number of this ledger. It represents the order of the ledger within the Stellar blockchain. Each ledger has a unique sequence number that increments with every new ledger, ensuring that ledgers are processed in the correct order. | 账本序列号 <br>PUBLISHER_METADATA |

#### history_assets_staging_v2

<!-- atlas-table "crypto-stellar.crypto_stellar.history_assets_staging_v2" -->

`TABLE` · 粒度 包含 ledger_sequence 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / closed_at / DAY。 分区过滤 —。 聚簇 asset_code, asset_issuer, asset_type。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| asset_code | — | 0 | 2 | STRING | NULLABLE | 未提供 | 资产 · 代码 <br>INFERRED |
| asset_id | — | 0 | 4 | INTEGER | NULLABLE | 未提供 | 资产 · 标识 <br>INFERRED |
| asset_issuer | — | 0 | 3 | STRING | NULLABLE | 未提供 | 资产 · 发行者 <br>INFERRED |
| asset_type | — | 0 | 1 | STRING | NULLABLE | 未提供 | 资产 · 类型 <br>INFERRED |
| batch_id | — | 0 | 5 | STRING | NULLABLE | 未提供 | 批次 · 标识 <br>INFERRED |
| batch_insert_ts | — | 0 | 7 | TIMESTAMP | NULLABLE | 未提供 | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>INFERRED |
| batch_run_date | — | 0 | 6 | DATETIME | NULLABLE | 未提供 | 批任务运行日期 <br>INFERRED |
| closed_at | — | 0 | 9 | TIMESTAMP | NULLABLE | 未提供 | 关闭时间 <br>INFERRED |
| closed_at_ms | — | 0 | 10 | TIMESTAMP | NULLABLE | 未提供 | 已关闭 · 发生时间 · 毫秒 <br>INFERRED |
| ledger_sequence | — | 0 | 8 | INTEGER | NULLABLE | 未提供 | 账本序列号 <br>INFERRED |

#### history_contract_events

<!-- atlas-table "crypto-stellar.crypto_stellar.history_contract_events" -->

`TABLE` · 粒度 包含 ledger_sequence、operation_id、transaction_hash 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / closed_at / MONTH。 分区过滤 —。 聚簇 contract_id。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| batch_id | — | 0 | 13 | STRING | NULLABLE | String representation of the run id for a given DAG in Airflow. Takes the form of "scheduled__&lt;batch_end_date&gt;-&lt;dag_alias&gt;". Batch ids are unique to the batch and help with monitoring and rerun capabilities | 批次 · 标识 <br>PUBLISHER_METADATA |
| batch_insert_ts | — | 0 | 15 | TIMESTAMP | NULLABLE | The timestamp in UTC when a batch of records was inserted into the database. This field can help identify if a batch executed in real time or as part of a backfill. The timestamp should not be used during ad hoc analysis and is useful for data engineering purposes. | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| batch_run_date | — | 0 | 14 | DATETIME | NULLABLE | The start date for the batch interval. When taken with the date in the batch_id, the date represents the interval of ledgers processed. The batch run date can be seen as a proxy of closed_at for a ledger. | 批任务运行日期 <br>PUBLISHER_METADATA |
| closed_at | — | 0 | 16 | TIMESTAMP | NULLABLE | Timestamp in UTC when this ledger closed and committed to the network. Ledgers are expected to close ~every 5 seconds | 关闭时间 <br>PUBLISHER_METADATA |
| closed_at_ms | — | 0 | 17 | TIMESTAMP | NULLABLE | Ledger close time in milliseconds since the Unix epoch | 已关闭 · 发生时间 · 毫秒 <br>PUBLISHER_METADATA |
| contract_event_xdr | — | 0 | 12 | STRING | NULLABLE | The base64 encoded XDR of the event | 合约 · 事件 · XDR 编码 <br>PUBLISHER_METADATA |
| contract_id | — | 0 | 5 | STRING | NULLABLE | Soroban contract id | 合约标识 <br>PUBLISHER_METADATA |
| data | — | 0 | 10 | JSON | NULLABLE | The data part of an event is an object that contains the value(s) significant to an event. For example, for SAC this could be the "amount" of the token movement from a "transfer" event. | 数据 <br>PUBLISHER_METADATA |
| data_decoded | — | 0 | 11 | JSON | NULLABLE | Decoded, human readable version of the event data object | 数据 · 已解码 <br>PUBLISHER_METADATA |
| in_successful_contract_call | — | 0 | 4 | BOOLEAN | NULLABLE | Indicates whether or not the event is in a successful contract call | in · successful · 合约 · 调用（BOOLEAN）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| ledger_sequence | — | 0 | 18 | INTEGER | NULLABLE | The sequence number of this ledger. It represents the order of the ledger within the Stellar blockchain. Each ledger has a unique sequence number that increments with every new ledger, ensuring that ledgers are processed in the correct order. | 账本序列号 <br>PUBLISHER_METADATA |
| operation_id | — | 0 | 19 | INTEGER | NULLABLE | Unique identifier for an operation. | 操作 · 标识 <br>PUBLISHER_METADATA |
| successful | — | 0 | 3 | BOOLEAN | NULLABLE | Indicates if this transaction was successful or not | `successful` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| topics | — | 0 | 8 | JSON | NULLABLE | The topics part of an event contains identifying information and metadata for the event and generally what the event signifies. For example, for SAC this could be a "transfer" event signifying token value movement. The addresses that the token value is being transferred between will also be within the topics as 'to' and 'from' fields. | 主题 <br>PUBLISHER_METADATA |
| topics_decoded | — | 0 | 9 | JSON | NULLABLE | Decoded, human readable version of the event topic | 主题 · 已解码 <br>PUBLISHER_METADATA |
| transaction_hash | — | 0 | 1 | STRING | NULLABLE | A hex-encoded SHA-256 hash of this transaction's XDR-encoded form. | 交易哈希 <br>PUBLISHER_METADATA |
| transaction_id | — | 0 | 2 | INTEGER | NULLABLE | A unique identifier for this transaction. | 交易 · 标识 <br>PUBLISHER_METADATA |
| type | — | 0 | 6 | INTEGER | NULLABLE | The operation type that caused the event to be emitted. Check &#91;hubble-docs&#93;(https://developers.stellar.org/docs/data/analytics/hubble/data-catalog/data-dictionary/history-operations#column-details) to get list of operation types. | 类型 <br>PUBLISHER_METADATA |
| type_string | — | 0 | 7 | STRING | NULLABLE | The string event type | 类型 · 字符串 <br>PUBLISHER_METADATA |

#### history_contract_events_v2

<!-- atlas-table "crypto-stellar.crypto_stellar.history_contract_events_v2" -->

`TABLE` · 粒度 包含 ledger_sequence、operation_id、transaction_hash 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / closed_at / DAY。 分区过滤 —。 聚簇 contract_id。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| batch_id | — | 0 | 13 | STRING | NULLABLE | 未提供 | 批次 · 标识 <br>INFERRED |
| batch_insert_ts | — | 0 | 15 | TIMESTAMP | NULLABLE | 未提供 | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>INFERRED |
| batch_run_date | — | 0 | 14 | DATETIME | NULLABLE | 未提供 | 批任务运行日期 <br>INFERRED |
| closed_at | — | 0 | 16 | TIMESTAMP | NULLABLE | 未提供 | 关闭时间 <br>INFERRED |
| closed_at_ms | — | 0 | 17 | TIMESTAMP | NULLABLE | 未提供 | 已关闭 · 发生时间 · 毫秒 <br>INFERRED |
| contract_event_xdr | — | 0 | 12 | STRING | NULLABLE | 未提供 | 合约 · 事件 · XDR 编码 <br>INFERRED |
| contract_id | — | 0 | 5 | STRING | NULLABLE | 未提供 | 合约标识 <br>INFERRED |
| data | — | 0 | 10 | JSON | NULLABLE | 未提供 | 数据 <br>INFERRED |
| data_decoded | — | 0 | 11 | JSON | NULLABLE | 未提供 | 数据 · 已解码 <br>INFERRED |
| in_successful_contract_call | — | 0 | 4 | BOOLEAN | NULLABLE | 未提供 | in · successful · 合约 · 调用（BOOLEAN）；部分术语和业务口径待核验。 <br>INFERRED |
| ledger_sequence | — | 0 | 18 | INTEGER | NULLABLE | 未提供 | 账本序列号 <br>INFERRED |
| operation_id | — | 0 | 19 | INTEGER | NULLABLE | 未提供 | 操作 · 标识 <br>INFERRED |
| successful | — | 0 | 3 | BOOLEAN | NULLABLE | 未提供 | `successful` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>UNKNOWN |
| topics | — | 0 | 8 | JSON | NULLABLE | 未提供 | 主题 <br>INFERRED |
| topics_decoded | — | 0 | 9 | JSON | NULLABLE | 未提供 | 主题 · 已解码 <br>INFERRED |
| transaction_hash | — | 0 | 1 | STRING | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |
| transaction_id | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 交易 · 标识 <br>INFERRED |
| type | — | 0 | 6 | INTEGER | NULLABLE | 未提供 | 类型 <br>INFERRED |
| type_string | — | 0 | 7 | STRING | NULLABLE | 未提供 | 类型 · 字符串 <br>INFERRED |

#### history_effects

<!-- atlas-table "crypto-stellar.crypto_stellar.history_effects" -->

`TABLE` · 粒度 操作产生的影响（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / batch_run_date / MONTH。 分区过滤 —。 聚簇 address, operation_id, type。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 1 | STRING | NULLABLE | The address of the account. The address is the account's public key encoded in base32. All account addresses start with a `G` | 地址 <br>PUBLISHER_METADATA |
| address_muxed | — | 0 | 2 | STRING | NULLABLE | Muxed accounts are embedded into the protocol for convenience and standardization. They distinguish individual accounts that all exist under a single, traditional Stellar account. They combine the familiar GABC… address with a 64-bit integer ID. More info can be found on &#91;Stellar Docs&#93;(https://developers.stellar.org/docs/encyclopedia/pooled-accounts-muxed-accounts-memos#muxed-accounts) | 地址 · 复用 <br>PUBLISHER_METADATA |
| batch_id | — | 0 | 7 | STRING | NULLABLE | String representation of the run id for a given DAG in Airflow. Takes the form of "scheduled__&lt;batch_end_date&gt;-&lt;dag_alias&gt;". Batch ids are unique to the batch and help with monitoring and rerun capabilities | 批次 · 标识 <br>PUBLISHER_METADATA |
| batch_insert_ts | — | 0 | 9 | TIMESTAMP | NULLABLE | The timestamp in UTC when a batch of records was inserted into the database. This field can help identify if a batch executed in real time or as part of a backfill. The timestamp should not be used during ad hoc analysis and is useful for data engineering purposes. | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| batch_run_date | — | 0 | 8 | DATETIME | NULLABLE | The start date for the batch interval. When taken with the date in the batch_id, the date represents the interval of ledgers processed. The batch run date can be seen as a proxy of closed_at for a ledger. | 批任务运行日期 <br>PUBLISHER_METADATA |
| closed_at | — | 0 | 10 | TIMESTAMP | NULLABLE | Timestamp in UTC when this ledger closed and committed to the network. Ledgers are expected to close ~every 5 seconds | 关闭时间 <br>PUBLISHER_METADATA |
| closed_at_ms | — | 0 | 11 | TIMESTAMP | NULLABLE | Ledger close time in milliseconds since the Unix epoch | 已关闭 · 发生时间 · 毫秒 <br>PUBLISHER_METADATA |
| details | — | 0 | 6 | RECORD | NULLABLE | Record that contains details based on the type of effect. Each effect will return its own relevant details, with the rest of the details as null | `details` 字段（RECORD，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| details.amount | details | 1 | 42 | NUMERIC | NULLABLE | Float representation of the amount of an asset sent/offered/etc | 金额 <br>PUBLISHER_METADATA |
| details.asset | details | 1 | 33 | STRING | NULLABLE | The asset available to be claimed in the form of "asset_code:issuing_address". If the claimable balance is in XLM, it is reported as "native" | 资产 <br>PUBLISHER_METADATA |
| details.asset_code | details | 1 | 34 | STRING | NULLABLE | The 4 or 12 character code representation of the asset on the network | 资产 · 代码 <br>PUBLISHER_METADATA |
| details.asset_issuer | details | 1 | 32 | STRING | NULLABLE | The account address of the original asset issuer that created the asset | 资产 · 发行者 <br>PUBLISHER_METADATA |
| details.asset_type | details | 1 | 41 | STRING | NULLABLE | The identifier for type of asset code, can be a alphanumeric with 4 characters, 12 characters or the native asset to the network, XLM. | 资产 · 类型 <br>PUBLISHER_METADATA |
| details.auth_clawback_enabled_flag | details | 1 | 25 | BOOLEAN | NULLABLE | Auth value for set trustline flags | 授权 · clawback · enabled · flag（BOOLEAN）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.auth_immutable_flag | details | 1 | 21 | BOOLEAN | NULLABLE | Auth value for set trustline flags | 授权 · immutable · flag（BOOLEAN）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.auth_required_flag | details | 1 | 24 | BOOLEAN | NULLABLE | Auth value for set trustline flags | 授权 · 所需 · flag（BOOLEAN）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.auth_revocable_flag | details | 1 | 23 | BOOLEAN | NULLABLE | Auth value for set trustline flags | 授权 · revocable · flag（BOOLEAN）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.authorized_flag | details | 1 | 20 | BOOLEAN | NULLABLE | Auth value for set trustline flags | 已授权 · flag（BOOLEAN）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.authorized_to_maintain_liabilites | details | 1 | 22 | BOOLEAN | NULLABLE | Auth value for set trustline flags | 已授权 · 接收方 · maintain · liabilites（BOOLEAN）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.balance_id | details | 1 | 12 | STRING | NULLABLE | The balance id of the claimable balance which is claimed or no longer sponsored | 余额 · 标识 <br>PUBLISHER_METADATA |
| details.balance_id_strkey | details | 1 | 13 | STRING | NULLABLE | The claimable balance identifier encoded as a strkey, a base32 string starting with `B`. This is the form Horizon and the SDKs use; `balance_id` holds the same identifier as hex. | 余额 · 标识 · strkey（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.bought | details | 1 | 5 | RECORD | REPEATED | Asset bought from trade. Reported in the format {asset: "asset_code:asset_issuer", amount: Number} | `bought` 字段（RECORD，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| details.bought.amount | details.bought | 2 | 2 | NUMERIC | NULLABLE | 未提供 | 金额 <br>INFERRED |
| details.bought.asset | details.bought | 2 | 1 | STRING | NULLABLE | 未提供 | 资产 <br>INFERRED |
| details.bought_amount | details | 1 | 52 | NUMERIC | NULLABLE | Float representation of the amount of an asset sent/offered/etc | bought · 金额（NUMERIC）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.bought_asset_code | details | 1 | 54 | STRING | NULLABLE | The 4 or 12 character code representation of the asset on the network | bought · 资产 · 代码（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.bought_asset_issuer | details | 1 | 57 | STRING | NULLABLE | The account address of the original asset issuer that created the asset | bought · 资产 · 发行者（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.bought_asset_type | details | 1 | 53 | STRING | NULLABLE | The identifier for type of asset code, can be a alphanumeric with 4 characters, 12 characters or the native asset to the network, XLM. | bought · 资产 · 类型（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.claimable_balance_clawback_enabled_flag | details | 1 | 26 | BOOLEAN | NULLABLE | Auth value for set trustline flags | 可申领 · 余额 · clawback · enabled · flag（BOOLEAN）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.clawback_enabled_flag | details | 1 | 27 | BOOLEAN | NULLABLE | Auth value for set trustline flags | `clawback_enabled_flag` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| details.contract | details | 1 | 60 | STRING | NULLABLE | Soroban contract id | 合约 <br>PUBLISHER_METADATA |
| details.contract_event_type | details | 1 | 61 | STRING | NULLABLE | Soroban contract invoke host function event type: transfer, mint, clawback, or burn | 合约 · 事件 · 类型 <br>PUBLISHER_METADATA |
| details.data_name | details | 1 | 56 | STRING | NULLABLE | The name of the data entry which is no longer sponsored | 数据 · 名称 <br>PUBLISHER_METADATA |
| details.entries | details | 1 | 58 | STRING | REPEATED | Soroban ledger change entries related to contract extension | `entries` 字段（STRING，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| details.extend_to | details | 1 | 59 | INTEGER | NULLABLE | Soroban field - ledger extended to | extend · 接收方（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.former_sponsor | details | 1 | 38 | STRING | NULLABLE | The former account address of the sponsor who is paying the reserves for this signer | former · 赞助账户（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.high_threshold | details | 1 | 28 | INTEGER | NULLABLE | The sum of the weight of all signatures that sign a transaction for the high threshold operation. The weight must exceed the set threshold for the operation to succeed. | 高 · 阈值 <br>PUBLISHER_METADATA |
| details.home_domain | details | 1 | 31 | STRING | NULLABLE | The home domain used for the stellar.toml file discovery | `home_domain` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| details.inflation_destination | details | 1 | 19 | STRING | NULLABLE | Inflation destination account id | inflation · 目标（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.ledgers_to_expire | details | 1 | 62 | INTEGER | NULLABLE | 未提供 | 账本 · 接收方 · 到期 <br>INFERRED |
| details.limit | details | 1 | 18 | NUMERIC | NULLABLE | The upper bound amount of an asset that an account can hold | 上限 <br>PUBLISHER_METADATA |
| details.liquidity_pool | details | 1 | 1 | RECORD | NULLABLE | Liquidity pools provide a simple, non-interactive way to trade large amounts of capital and enable high volumes of trading | 流动性池 <br>PUBLISHER_METADATA |
| details.liquidity_pool.fee_bp | details.liquidity_pool | 2 | 1 | INTEGER | NULLABLE | 未提供 | 手续费 · bp（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| details.liquidity_pool.id | details.liquidity_pool | 2 | 2 | STRING | NULLABLE | 未提供 | 标识 <br>INFERRED |
| details.liquidity_pool.id_strkey | details.liquidity_pool | 2 | 3 | STRING | NULLABLE | 未提供 | 标识 · strkey（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.liquidity_pool.reserves | details.liquidity_pool | 2 | 7 | RECORD | REPEATED | 未提供 | `reserves` 字段（RECORD，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| details.liquidity_pool.reserves.amount | details.liquidity_pool.reserves | 3 | 2 | NUMERIC | NULLABLE | 未提供 | 金额 <br>INFERRED |
| details.liquidity_pool.reserves.asset | details.liquidity_pool.reserves | 3 | 1 | STRING | NULLABLE | 未提供 | 资产 <br>INFERRED |
| details.liquidity_pool.total_shares | details.liquidity_pool | 2 | 4 | NUMERIC | NULLABLE | 未提供 | 总计 · shares（NUMERIC）；部分术语和业务口径待核验。 <br>INFERRED |
| details.liquidity_pool.total_trustlines | details.liquidity_pool | 2 | 5 | INTEGER | NULLABLE | 未提供 | 总计 · 信任线 <br>INFERRED |
| details.liquidity_pool.type | details.liquidity_pool | 2 | 6 | STRING | NULLABLE | 未提供 | 类型 <br>INFERRED |
| details.liquidity_pool_id | details | 1 | 10 | STRING | NULLABLE | Unique identifier for a liquidity pool | 流动性 · 资金池 · 标识 <br>PUBLISHER_METADATA |
| details.liquidity_pool_id_strkey | details | 1 | 11 | STRING | NULLABLE | The liquidity pool identifier encoded as a strkey, a base32 string starting with `L`. This is the form Horizon and the SDKs use; `liquidity_pool_id` holds the same identifier as hex. | 流动性 · 资金池 · 标识 · strkey（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.low_threshold | details | 1 | 30 | INTEGER | NULLABLE | The sum of the weight of all signatures that sign a transaction for the low threshold operation. The weight must exceed the set threshold for the operation to succeed. | 低 · 阈值 <br>PUBLISHER_METADATA |
| details.med_threshold | details | 1 | 29 | INTEGER | NULLABLE | The sum of the weight of all signatures that sign a transaction for the medium threshold operation. The weight must exceed the set threshold for the operation to succeed. | med · 阈值（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.name | details | 1 | 15 | STRING | NULLABLE | The manage data operation allows an account to write and store data directly on the ledger in a key value pair format. The name is the key for a data entry. | 名称 <br>PUBLISHER_METADATA |
| details.new_seq | details | 1 | 14 | INTEGER | NULLABLE | New sequence number after bump sequence | `new_seq` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| details.new_sponsor | details | 1 | 37 | STRING | NULLABLE | The new account address of the sponsor who is paying the reserves for this signer | new · 赞助账户（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.offer_id | details | 1 | 47 | INTEGER | NULLABLE | The unique id for the offer. This id can be joined with the 'offers' table | 委托单 · 标识 <br>PUBLISHER_METADATA |
| details.predicate | details | 1 | 55 | RECORD | REPEATED | The condition which must be satisfied so the destination can claim the balance. The predicate can include logical rules using AND, OR and NOT logic. | 条件 <br>PUBLISHER_METADATA |
| details.predicate.abs_before | details.predicate | 2 | 3 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.predicate.abs_before_epoch | details.predicate | 2 | 5 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.predicate.and | details.predicate | 2 | 6 | RECORD | REPEATED | 未提供 | 逻辑与 <br>INFERRED |
| details.predicate.and.abs_before | details.predicate.and | 3 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.predicate.and.abs_before_epoch | details.predicate.and | 3 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.predicate.and.and | details.predicate.and | 3 | 7 | RECORD | REPEATED | 未提供 | 逻辑与 <br>INFERRED |
| details.predicate.and.and.abs_before | details.predicate.and.and | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.predicate.and.and.abs_before_epoch | details.predicate.and.and | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.predicate.and.and.rel_before | details.predicate.and.and | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.predicate.and.and.unconditional | details.predicate.and.and | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.predicate.and.not | details.predicate.and | 3 | 5 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| details.predicate.and.not.abs_before | details.predicate.and.not | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.predicate.and.not.abs_before_epoch | details.predicate.and.not | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.predicate.and.not.rel_before | details.predicate.and.not | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.predicate.and.not.unconditional | details.predicate.and.not | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.predicate.and.or | details.predicate.and | 3 | 6 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| details.predicate.and.or.abs_before | details.predicate.and.or | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.predicate.and.or.abs_before_epoch | details.predicate.and.or | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.predicate.and.or.or | details.predicate.and.or | 4 | 5 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| details.predicate.and.or.or.abs_before | details.predicate.and.or.or | 5 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.predicate.and.or.or.abs_before_epoch | details.predicate.and.or.or | 5 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.predicate.and.or.or.rel_before | details.predicate.and.or.or | 5 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.predicate.and.or.or.unconditional | details.predicate.and.or.or | 5 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.predicate.and.or.rel_before | details.predicate.and.or | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.predicate.and.or.unconditional | details.predicate.and.or | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.predicate.and.rel_before | details.predicate.and | 3 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.predicate.and.unconditional | details.predicate.and | 3 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.predicate.not | details.predicate | 2 | 7 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| details.predicate.not.abs_before | details.predicate.not | 3 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.predicate.not.abs_before_epoch | details.predicate.not | 3 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.predicate.not.and | details.predicate.not | 3 | 5 | RECORD | REPEATED | 未提供 | 逻辑与 <br>INFERRED |
| details.predicate.not.and.abs_before | details.predicate.not.and | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.predicate.not.and.abs_before_epoch | details.predicate.not.and | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.predicate.not.and.rel_before | details.predicate.not.and | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.predicate.not.and.unconditional | details.predicate.not.and | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.predicate.not.not | details.predicate.not | 3 | 7 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| details.predicate.not.not.abs_before | details.predicate.not.not | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.predicate.not.not.abs_before_epoch | details.predicate.not.not | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.predicate.not.not.rel_before | details.predicate.not.not | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.predicate.not.not.unconditional | details.predicate.not.not | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.predicate.not.or | details.predicate.not | 3 | 6 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| details.predicate.not.or.abs_before | details.predicate.not.or | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.predicate.not.or.abs_before_epoch | details.predicate.not.or | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.predicate.not.or.rel_before | details.predicate.not.or | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.predicate.not.or.unconditional | details.predicate.not.or | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.predicate.not.rel_before | details.predicate.not | 3 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.predicate.not.unconditional | details.predicate.not | 3 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.predicate.or | details.predicate | 2 | 8 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| details.predicate.or.abs_before | details.predicate.or | 3 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.predicate.or.abs_before_epoch | details.predicate.or | 3 | 3 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.predicate.or.and | details.predicate.or | 3 | 7 | RECORD | REPEATED | 未提供 | 逻辑与 <br>INFERRED |
| details.predicate.or.and.abs_before | details.predicate.or.and | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.predicate.or.and.abs_before_epoch | details.predicate.or.and | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.predicate.or.and.not | details.predicate.or.and | 4 | 5 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| details.predicate.or.and.not.abs_before | details.predicate.or.and.not | 5 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.predicate.or.and.not.abs_before_epoch | details.predicate.or.and.not | 5 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.predicate.or.and.not.rel_before | details.predicate.or.and.not | 5 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.predicate.or.and.not.unconditional | details.predicate.or.and.not | 5 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.predicate.or.and.rel_before | details.predicate.or.and | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.predicate.or.and.unconditional | details.predicate.or.and | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.predicate.or.not | details.predicate.or | 3 | 4 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| details.predicate.or.not.abs_before | details.predicate.or.not | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.predicate.or.not.abs_before_epoch | details.predicate.or.not | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.predicate.or.not.rel_before | details.predicate.or.not | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.predicate.or.not.unconditional | details.predicate.or.not | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.predicate.or.or | details.predicate.or | 3 | 6 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| details.predicate.or.or.abs_before | details.predicate.or.or | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.predicate.or.or.abs_before_epoch | details.predicate.or.or | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.predicate.or.or.rel_before | details.predicate.or.or | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.predicate.or.or.unconditional | details.predicate.or.or | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.predicate.or.rel_before | details.predicate.or | 3 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.predicate.or.unconditional | details.predicate.or | 3 | 5 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.predicate.rel_before | details.predicate | 2 | 4 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.predicate.type | details.predicate | 2 | 1 | INTEGER | NULLABLE | 未提供 | 类型 <br>INFERRED |
| details.predicate.unconditional | details.predicate | 2 | 2 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.public_key | details | 1 | 40 | STRING | NULLABLE | Signer public key | 公开 · 键 <br>PUBLISHER_METADATA |
| details.reserves_deposited | details | 1 | 3 | RECORD | REPEATED | Asset amount deposited for reserves from liquidity pool deposit. Reported in the format {asset: "asset_code:asset_issuer", amount: Number} | `reserves_deposited` 字段（RECORD，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| details.reserves_deposited.amount | details.reserves_deposited | 2 | 2 | NUMERIC | NULLABLE | 未提供 | 金额 <br>INFERRED |
| details.reserves_deposited.asset | details.reserves_deposited | 2 | 1 | STRING | NULLABLE | 未提供 | 资产 <br>INFERRED |
| details.reserves_received | details | 1 | 2 | RECORD | REPEATED | Asset amount received for reserves from liquidity pool withdraw. Reported in the format {asset: "asset_code:asset_issuer", amount: Number} | `reserves_received` 字段（RECORD，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| details.reserves_received.amount | details.reserves_received | 2 | 2 | NUMERIC | NULLABLE | 未提供 | 金额 <br>INFERRED |
| details.reserves_received.asset | details.reserves_received | 2 | 1 | STRING | NULLABLE | 未提供 | 资产 <br>INFERRED |
| details.reserves_revoked | details | 1 | 4 | RECORD | REPEATED | Asset amount revoked for reserves from liquidity pool revoke. Reported in the format {asset: "asset_code:asset_issuer", amount: Number} | reserves · 已撤销（RECORD）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.reserves_revoked.amount | details.reserves_revoked | 2 | 2 | NUMERIC | NULLABLE | 未提供 | 金额 <br>INFERRED |
| details.reserves_revoked.asset | details.reserves_revoked | 2 | 1 | STRING | NULLABLE | 未提供 | 资产 <br>INFERRED |
| details.reserves_revoked.claimable_balance_id | details.reserves_revoked | 2 | 3 | STRING | NULLABLE | 未提供 | 可申领 · 余额 · 标识 <br>INFERRED |
| details.reserves_revoked.claimable_balance_id_strkey | details.reserves_revoked | 2 | 4 | STRING | NULLABLE | 未提供 | 可申领 · 余额 · 标识 · strkey（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.seller | details | 1 | 44 | STRING | NULLABLE | Selling account | 卖方 <br>PUBLISHER_METADATA |
| details.seller_muxed | details | 1 | 45 | STRING | NULLABLE | Account multiplexed | 卖方 · 复用 <br>PUBLISHER_METADATA |
| details.seller_muxed_id | details | 1 | 46 | STRING | NULLABLE | Account multiplexed id | 卖方 · 复用 · 标识 <br>PUBLISHER_METADATA |
| details.shares_received | details | 1 | 8 | NUMERIC | NULLABLE | A floating point number representing the number of pool shares received for this deposit. A pool share is a compilation of both asset a and asset b reserves. It is not possible to own only asset a or asset b in a pool. | `shares_received` 字段（NUMERIC，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| details.shares_redeemed | details | 1 | 9 | NUMERIC | NULLABLE | Shares redeemed from liquidity pool withrdaw | `shares_redeemed` 字段（NUMERIC，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| details.shares_revoked | details | 1 | 7 | NUMERIC | NULLABLE | Shares revoked from liquidity pool revoke | shares · 已撤销（NUMERIC）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.signer | details | 1 | 35 | STRING | NULLABLE | The address of the account that is allowed to authorize (sign) transactions for another account. This process is called multi-sig | 签名方 <br>PUBLISHER_METADATA |
| details.sold | details | 1 | 6 | RECORD | REPEATED | Asset sold from trade. Reported in the format {asset: "asset_code:asset_issuer", amount: Number} | `sold` 字段（RECORD，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| details.sold.amount | details.sold | 2 | 2 | NUMERIC | NULLABLE | 未提供 | 金额 <br>INFERRED |
| details.sold.asset | details.sold | 2 | 1 | STRING | NULLABLE | 未提供 | 资产 <br>INFERRED |
| details.sold_amount | details | 1 | 48 | NUMERIC | NULLABLE | Float representation of the amount of an asset sent/offered/etc | sold · 金额（NUMERIC）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.sold_asset_code | details | 1 | 50 | STRING | NULLABLE | The 4 or 12 character code representation of the asset on the network | sold · 资产 · 代码（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.sold_asset_issuer | details | 1 | 51 | STRING | NULLABLE | The account address of the original asset issuer that created the asset | sold · 资产 · 发行者（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.sold_asset_type | details | 1 | 49 | STRING | NULLABLE | The identifier for type of asset code, can be a alphanumeric with 4 characters, 12 characters or the native asset to the network, XLM. | sold · 资产 · 类型（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.sponsor | details | 1 | 36 | STRING | NULLABLE | The account address of another account that maintains the minimum balance in XLM for the source account to complete operations | 赞助账户 <br>PUBLISHER_METADATA |
| details.starting_balance | details | 1 | 43 | NUMERIC | NULLABLE | The amount of XLM to send to the newly created account. | starting · 余额（NUMERIC）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.trustor | details | 1 | 17 | STRING | NULLABLE | The trusting account address, or the account being authorized or unauthorized | `trustor` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| details.value | details | 1 | 16 | STRING | NULLABLE | The manage data operation allows an account to write and store data directly on the ledger in a key value pair format. The value is the value of a key for a data entry. | 值 <br>PUBLISHER_METADATA |
| details.weight | details | 1 | 39 | INTEGER | NULLABLE | Signer weight | 权重 <br>PUBLISHER_METADATA |
| id | — | 0 | 14 | STRING | NULLABLE | This unique effect id is the concatenation of the operation id and the effect index | 标识 <br>PUBLISHER_METADATA |
| index | — | 0 | 13 | INTEGER | NULLABLE | A unique index or ordering identifier for the node. | 索引 <br>PUBLISHER_METADATA |
| ledger_sequence | — | 0 | 12 | INTEGER | NULLABLE | The sequence number of this ledger. It represents the order of the ledger within the Stellar blockchain. Each ledger has a unique sequence number that increments with every new ledger, ensuring that ledgers are processed in the correct order. | 账本序列号 <br>PUBLISHER_METADATA |
| operation_id | — | 0 | 3 | INTEGER | NULLABLE | Unique identifier for an operation. | 操作 · 标识 <br>PUBLISHER_METADATA |
| type | — | 0 | 4 | INTEGER | NULLABLE | The number indicating which type of operation this operation executes | 类型 <br>PUBLISHER_METADATA |
| type_string | — | 0 | 5 | STRING | NULLABLE | The type of operation this operation executes | 类型 · 字符串 <br>PUBLISHER_METADATA |

#### history_effects_v2

<!-- atlas-table "crypto-stellar.crypto_stellar.history_effects_v2" -->

`TABLE` · 粒度 包含 ledger_sequence、operation_id、address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / closed_at / DAY。 分区过滤 —。 聚簇 address, operation_id, type。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 1 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| address_muxed | — | 0 | 2 | STRING | NULLABLE | 未提供 | 地址 · 复用 <br>INFERRED |
| batch_id | — | 0 | 7 | STRING | NULLABLE | 未提供 | 批次 · 标识 <br>INFERRED |
| batch_insert_ts | — | 0 | 9 | TIMESTAMP | NULLABLE | 未提供 | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>INFERRED |
| batch_run_date | — | 0 | 8 | DATETIME | NULLABLE | 未提供 | 批任务运行日期 <br>INFERRED |
| closed_at | — | 0 | 10 | TIMESTAMP | NULLABLE | 未提供 | 关闭时间 <br>INFERRED |
| closed_at_ms | — | 0 | 11 | TIMESTAMP | NULLABLE | 未提供 | 已关闭 · 发生时间 · 毫秒 <br>INFERRED |
| details | — | 0 | 6 | RECORD | NULLABLE | 未提供 | `details` 字段（RECORD，单值）；中文业务含义待核验。 <br>UNKNOWN |
| details.amount | details | 1 | 42 | NUMERIC | NULLABLE | 未提供 | 金额 <br>INFERRED |
| details.asset | details | 1 | 33 | STRING | NULLABLE | 未提供 | 资产 <br>INFERRED |
| details.asset_code | details | 1 | 34 | STRING | NULLABLE | 未提供 | 资产 · 代码 <br>INFERRED |
| details.asset_issuer | details | 1 | 32 | STRING | NULLABLE | 未提供 | 资产 · 发行者 <br>INFERRED |
| details.asset_type | details | 1 | 41 | STRING | NULLABLE | 未提供 | 资产 · 类型 <br>INFERRED |
| details.auth_clawback_enabled_flag | details | 1 | 25 | BOOLEAN | NULLABLE | 未提供 | 授权 · clawback · enabled · flag（BOOLEAN）；部分术语和业务口径待核验。 <br>INFERRED |
| details.auth_immutable_flag | details | 1 | 21 | BOOLEAN | NULLABLE | 未提供 | 授权 · immutable · flag（BOOLEAN）；部分术语和业务口径待核验。 <br>INFERRED |
| details.auth_required_flag | details | 1 | 24 | BOOLEAN | NULLABLE | 未提供 | 授权 · 所需 · flag（BOOLEAN）；部分术语和业务口径待核验。 <br>INFERRED |
| details.auth_revocable_flag | details | 1 | 23 | BOOLEAN | NULLABLE | 未提供 | 授权 · revocable · flag（BOOLEAN）；部分术语和业务口径待核验。 <br>INFERRED |
| details.authorized_flag | details | 1 | 20 | BOOLEAN | NULLABLE | 未提供 | 已授权 · flag（BOOLEAN）；部分术语和业务口径待核验。 <br>INFERRED |
| details.authorized_to_maintain_liabilites | details | 1 | 22 | BOOLEAN | NULLABLE | 未提供 | 已授权 · 接收方 · maintain · liabilites（BOOLEAN）；部分术语和业务口径待核验。 <br>INFERRED |
| details.balance_id | details | 1 | 12 | STRING | NULLABLE | 未提供 | 余额 · 标识 <br>INFERRED |
| details.balance_id_strkey | details | 1 | 13 | STRING | NULLABLE | 未提供 | 余额 · 标识 · strkey（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.bought | details | 1 | 5 | RECORD | REPEATED | 未提供 | `bought` 字段（RECORD，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| details.bought.amount | details.bought | 2 | 2 | NUMERIC | NULLABLE | 未提供 | 金额 <br>INFERRED |
| details.bought.asset | details.bought | 2 | 1 | STRING | NULLABLE | 未提供 | 资产 <br>INFERRED |
| details.bought_amount | details | 1 | 52 | NUMERIC | NULLABLE | 未提供 | bought · 金额（NUMERIC）；部分术语和业务口径待核验。 <br>INFERRED |
| details.bought_asset_code | details | 1 | 54 | STRING | NULLABLE | 未提供 | bought · 资产 · 代码（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.bought_asset_issuer | details | 1 | 57 | STRING | NULLABLE | 未提供 | bought · 资产 · 发行者（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.bought_asset_type | details | 1 | 53 | STRING | NULLABLE | 未提供 | bought · 资产 · 类型（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.claimable_balance_clawback_enabled_flag | details | 1 | 26 | BOOLEAN | NULLABLE | 未提供 | 可申领 · 余额 · clawback · enabled · flag（BOOLEAN）；部分术语和业务口径待核验。 <br>INFERRED |
| details.clawback_enabled_flag | details | 1 | 27 | BOOLEAN | NULLABLE | 未提供 | `clawback_enabled_flag` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>UNKNOWN |
| details.contract | details | 1 | 60 | STRING | NULLABLE | 未提供 | 合约 <br>INFERRED |
| details.contract_event_type | details | 1 | 61 | STRING | NULLABLE | 未提供 | 合约 · 事件 · 类型 <br>INFERRED |
| details.data_name | details | 1 | 56 | STRING | NULLABLE | 未提供 | 数据 · 名称 <br>INFERRED |
| details.entries | details | 1 | 58 | STRING | REPEATED | 未提供 | `entries` 字段（STRING，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| details.extend_to | details | 1 | 59 | INTEGER | NULLABLE | 未提供 | extend · 接收方（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| details.former_sponsor | details | 1 | 38 | STRING | NULLABLE | 未提供 | former · 赞助账户（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.high_threshold | details | 1 | 28 | INTEGER | NULLABLE | 未提供 | 高 · 阈值 <br>INFERRED |
| details.home_domain | details | 1 | 31 | STRING | NULLABLE | 未提供 | `home_domain` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| details.inflation_destination | details | 1 | 19 | STRING | NULLABLE | 未提供 | inflation · 目标（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.limit | details | 1 | 18 | NUMERIC | NULLABLE | 未提供 | 上限 <br>INFERRED |
| details.liquidity_pool | details | 1 | 1 | RECORD | NULLABLE | 未提供 | 流动性池 <br>INFERRED |
| details.liquidity_pool.fee_bp | details.liquidity_pool | 2 | 1 | INTEGER | NULLABLE | 未提供 | 手续费 · bp（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| details.liquidity_pool.id | details.liquidity_pool | 2 | 2 | STRING | NULLABLE | 未提供 | 标识 <br>INFERRED |
| details.liquidity_pool.id_strkey | details.liquidity_pool | 2 | 3 | STRING | NULLABLE | 未提供 | 标识 · strkey（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.liquidity_pool.reserves | details.liquidity_pool | 2 | 7 | RECORD | REPEATED | 未提供 | `reserves` 字段（RECORD，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| details.liquidity_pool.reserves.amount | details.liquidity_pool.reserves | 3 | 2 | NUMERIC | NULLABLE | 未提供 | 金额 <br>INFERRED |
| details.liquidity_pool.reserves.asset | details.liquidity_pool.reserves | 3 | 1 | STRING | NULLABLE | 未提供 | 资产 <br>INFERRED |
| details.liquidity_pool.total_shares | details.liquidity_pool | 2 | 4 | NUMERIC | NULLABLE | 未提供 | 总计 · shares（NUMERIC）；部分术语和业务口径待核验。 <br>INFERRED |
| details.liquidity_pool.total_trustlines | details.liquidity_pool | 2 | 5 | INTEGER | NULLABLE | 未提供 | 总计 · 信任线 <br>INFERRED |
| details.liquidity_pool.type | details.liquidity_pool | 2 | 6 | STRING | NULLABLE | 未提供 | 类型 <br>INFERRED |
| details.liquidity_pool_id | details | 1 | 10 | STRING | NULLABLE | 未提供 | 流动性 · 资金池 · 标识 <br>INFERRED |
| details.liquidity_pool_id_strkey | details | 1 | 11 | STRING | NULLABLE | 未提供 | 流动性 · 资金池 · 标识 · strkey（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.low_threshold | details | 1 | 30 | INTEGER | NULLABLE | 未提供 | 低 · 阈值 <br>INFERRED |
| details.med_threshold | details | 1 | 29 | INTEGER | NULLABLE | 未提供 | med · 阈值（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| details.name | details | 1 | 15 | STRING | NULLABLE | 未提供 | 名称 <br>INFERRED |
| details.new_seq | details | 1 | 14 | INTEGER | NULLABLE | 未提供 | `new_seq` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| details.new_sponsor | details | 1 | 37 | STRING | NULLABLE | 未提供 | new · 赞助账户（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.offer_id | details | 1 | 47 | INTEGER | NULLABLE | 未提供 | 委托单 · 标识 <br>INFERRED |
| details.predicate | details | 1 | 55 | RECORD | REPEATED | 未提供 | 条件 <br>INFERRED |
| details.predicate.abs_before | details.predicate | 2 | 3 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.predicate.abs_before_epoch | details.predicate | 2 | 5 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.predicate.and | details.predicate | 2 | 6 | RECORD | REPEATED | 未提供 | 逻辑与 <br>INFERRED |
| details.predicate.and.abs_before | details.predicate.and | 3 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.predicate.and.abs_before_epoch | details.predicate.and | 3 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.predicate.and.and | details.predicate.and | 3 | 7 | RECORD | REPEATED | 未提供 | 逻辑与 <br>INFERRED |
| details.predicate.and.and.abs_before | details.predicate.and.and | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.predicate.and.and.abs_before_epoch | details.predicate.and.and | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.predicate.and.and.rel_before | details.predicate.and.and | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.predicate.and.and.unconditional | details.predicate.and.and | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.predicate.and.not | details.predicate.and | 3 | 5 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| details.predicate.and.not.abs_before | details.predicate.and.not | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.predicate.and.not.abs_before_epoch | details.predicate.and.not | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.predicate.and.not.rel_before | details.predicate.and.not | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.predicate.and.not.unconditional | details.predicate.and.not | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.predicate.and.or | details.predicate.and | 3 | 6 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| details.predicate.and.or.abs_before | details.predicate.and.or | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.predicate.and.or.abs_before_epoch | details.predicate.and.or | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.predicate.and.or.or | details.predicate.and.or | 4 | 5 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| details.predicate.and.or.or.abs_before | details.predicate.and.or.or | 5 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.predicate.and.or.or.abs_before_epoch | details.predicate.and.or.or | 5 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.predicate.and.or.or.rel_before | details.predicate.and.or.or | 5 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.predicate.and.or.or.unconditional | details.predicate.and.or.or | 5 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.predicate.and.or.rel_before | details.predicate.and.or | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.predicate.and.or.unconditional | details.predicate.and.or | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.predicate.and.rel_before | details.predicate.and | 3 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.predicate.and.unconditional | details.predicate.and | 3 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.predicate.not | details.predicate | 2 | 7 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| details.predicate.not.abs_before | details.predicate.not | 3 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.predicate.not.abs_before_epoch | details.predicate.not | 3 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.predicate.not.and | details.predicate.not | 3 | 5 | RECORD | REPEATED | 未提供 | 逻辑与 <br>INFERRED |
| details.predicate.not.and.abs_before | details.predicate.not.and | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.predicate.not.and.abs_before_epoch | details.predicate.not.and | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.predicate.not.and.rel_before | details.predicate.not.and | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.predicate.not.and.unconditional | details.predicate.not.and | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.predicate.not.not | details.predicate.not | 3 | 7 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| details.predicate.not.not.abs_before | details.predicate.not.not | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.predicate.not.not.abs_before_epoch | details.predicate.not.not | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.predicate.not.not.rel_before | details.predicate.not.not | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.predicate.not.not.unconditional | details.predicate.not.not | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.predicate.not.or | details.predicate.not | 3 | 6 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| details.predicate.not.or.abs_before | details.predicate.not.or | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.predicate.not.or.abs_before_epoch | details.predicate.not.or | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.predicate.not.or.rel_before | details.predicate.not.or | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.predicate.not.or.unconditional | details.predicate.not.or | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.predicate.not.rel_before | details.predicate.not | 3 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.predicate.not.unconditional | details.predicate.not | 3 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.predicate.or | details.predicate | 2 | 8 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| details.predicate.or.abs_before | details.predicate.or | 3 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.predicate.or.abs_before_epoch | details.predicate.or | 3 | 3 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.predicate.or.and | details.predicate.or | 3 | 7 | RECORD | REPEATED | 未提供 | 逻辑与 <br>INFERRED |
| details.predicate.or.and.abs_before | details.predicate.or.and | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.predicate.or.and.abs_before_epoch | details.predicate.or.and | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.predicate.or.and.not | details.predicate.or.and | 4 | 5 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| details.predicate.or.and.not.abs_before | details.predicate.or.and.not | 5 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.predicate.or.and.not.abs_before_epoch | details.predicate.or.and.not | 5 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.predicate.or.and.not.rel_before | details.predicate.or.and.not | 5 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.predicate.or.and.not.unconditional | details.predicate.or.and.not | 5 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.predicate.or.and.rel_before | details.predicate.or.and | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.predicate.or.and.unconditional | details.predicate.or.and | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.predicate.or.not | details.predicate.or | 3 | 4 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| details.predicate.or.not.abs_before | details.predicate.or.not | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.predicate.or.not.abs_before_epoch | details.predicate.or.not | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.predicate.or.not.rel_before | details.predicate.or.not | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.predicate.or.not.unconditional | details.predicate.or.not | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.predicate.or.or | details.predicate.or | 3 | 6 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| details.predicate.or.or.abs_before | details.predicate.or.or | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.predicate.or.or.abs_before_epoch | details.predicate.or.or | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.predicate.or.or.rel_before | details.predicate.or.or | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.predicate.or.or.unconditional | details.predicate.or.or | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.predicate.or.rel_before | details.predicate.or | 3 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.predicate.or.unconditional | details.predicate.or | 3 | 5 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.predicate.rel_before | details.predicate | 2 | 4 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.predicate.type | details.predicate | 2 | 1 | INTEGER | NULLABLE | 未提供 | 类型 <br>INFERRED |
| details.predicate.unconditional | details.predicate | 2 | 2 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.public_key | details | 1 | 40 | STRING | NULLABLE | 未提供 | 公开 · 键 <br>INFERRED |
| details.reserves_deposited | details | 1 | 3 | RECORD | REPEATED | 未提供 | `reserves_deposited` 字段（RECORD，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| details.reserves_deposited.amount | details.reserves_deposited | 2 | 2 | NUMERIC | NULLABLE | 未提供 | 金额 <br>INFERRED |
| details.reserves_deposited.asset | details.reserves_deposited | 2 | 1 | STRING | NULLABLE | 未提供 | 资产 <br>INFERRED |
| details.reserves_received | details | 1 | 2 | RECORD | REPEATED | 未提供 | `reserves_received` 字段（RECORD，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| details.reserves_received.amount | details.reserves_received | 2 | 2 | NUMERIC | NULLABLE | 未提供 | 金额 <br>INFERRED |
| details.reserves_received.asset | details.reserves_received | 2 | 1 | STRING | NULLABLE | 未提供 | 资产 <br>INFERRED |
| details.reserves_revoked | details | 1 | 4 | RECORD | REPEATED | 未提供 | reserves · 已撤销（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| details.reserves_revoked.amount | details.reserves_revoked | 2 | 2 | NUMERIC | NULLABLE | 未提供 | 金额 <br>INFERRED |
| details.reserves_revoked.asset | details.reserves_revoked | 2 | 1 | STRING | NULLABLE | 未提供 | 资产 <br>INFERRED |
| details.reserves_revoked.claimable_balance_id | details.reserves_revoked | 2 | 3 | STRING | NULLABLE | 未提供 | 可申领 · 余额 · 标识 <br>INFERRED |
| details.reserves_revoked.claimable_balance_id_strkey | details.reserves_revoked | 2 | 4 | STRING | NULLABLE | 未提供 | 可申领 · 余额 · 标识 · strkey（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.seller | details | 1 | 44 | STRING | NULLABLE | 未提供 | 卖方 <br>INFERRED |
| details.seller_muxed | details | 1 | 45 | STRING | NULLABLE | 未提供 | 卖方 · 复用 <br>INFERRED |
| details.seller_muxed_id | details | 1 | 46 | STRING | NULLABLE | 未提供 | 卖方 · 复用 · 标识 <br>INFERRED |
| details.shares_received | details | 1 | 8 | NUMERIC | NULLABLE | 未提供 | `shares_received` 字段（NUMERIC，单值）；中文业务含义待核验。 <br>UNKNOWN |
| details.shares_redeemed | details | 1 | 9 | NUMERIC | NULLABLE | 未提供 | `shares_redeemed` 字段（NUMERIC，单值）；中文业务含义待核验。 <br>UNKNOWN |
| details.shares_revoked | details | 1 | 7 | NUMERIC | NULLABLE | 未提供 | shares · 已撤销（NUMERIC）；部分术语和业务口径待核验。 <br>INFERRED |
| details.signer | details | 1 | 35 | STRING | NULLABLE | 未提供 | 签名方 <br>INFERRED |
| details.sold | details | 1 | 6 | RECORD | REPEATED | 未提供 | `sold` 字段（RECORD，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| details.sold.amount | details.sold | 2 | 2 | NUMERIC | NULLABLE | 未提供 | 金额 <br>INFERRED |
| details.sold.asset | details.sold | 2 | 1 | STRING | NULLABLE | 未提供 | 资产 <br>INFERRED |
| details.sold_amount | details | 1 | 48 | NUMERIC | NULLABLE | 未提供 | sold · 金额（NUMERIC）；部分术语和业务口径待核验。 <br>INFERRED |
| details.sold_asset_code | details | 1 | 50 | STRING | NULLABLE | 未提供 | sold · 资产 · 代码（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.sold_asset_issuer | details | 1 | 51 | STRING | NULLABLE | 未提供 | sold · 资产 · 发行者（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.sold_asset_type | details | 1 | 49 | STRING | NULLABLE | 未提供 | sold · 资产 · 类型（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.sponsor | details | 1 | 36 | STRING | NULLABLE | 未提供 | 赞助账户 <br>INFERRED |
| details.starting_balance | details | 1 | 43 | NUMERIC | NULLABLE | 未提供 | starting · 余额（NUMERIC）；部分术语和业务口径待核验。 <br>INFERRED |
| details.trustor | details | 1 | 17 | STRING | NULLABLE | 未提供 | `trustor` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| details.value | details | 1 | 16 | STRING | NULLABLE | 未提供 | 值 <br>INFERRED |
| details.weight | details | 1 | 39 | INTEGER | NULLABLE | 未提供 | 权重 <br>INFERRED |
| id | — | 0 | 14 | STRING | NULLABLE | 未提供 | 标识 <br>INFERRED |
| index | — | 0 | 13 | INTEGER | NULLABLE | 未提供 | 索引 <br>INFERRED |
| ledger_sequence | — | 0 | 12 | INTEGER | NULLABLE | 未提供 | 账本序列号 <br>INFERRED |
| operation_id | — | 0 | 3 | INTEGER | NULLABLE | 未提供 | 操作 · 标识 <br>INFERRED |
| type | — | 0 | 4 | INTEGER | NULLABLE | 未提供 | 类型 <br>INFERRED |
| type_string | — | 0 | 5 | STRING | NULLABLE | 未提供 | 类型 · 字符串 <br>INFERRED |

#### history_ledgers

<!-- atlas-table "crypto-stellar.crypto_stellar.history_ledgers" -->

`TABLE` · 粒度 账本关闭历史中的账本记录。v2 的唯一键与重复写入仍待核验。（文档支持 https://developers.stellar.org/docs/data/analytics/hubble/developer-guide/scheduling-and-orchestration/getting-started）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / closed_at / MONTH。 分区过滤 —。 聚簇 sequence, closed_at。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| base_fee | — | 0 | 11 | INTEGER | NULLABLE | The fee (in stroops) the network charges per operation in a transaction for the given ledger. The minimum base fee is 100, with the ability to increase if transaction demand exceeds ledger capacity. When this occurs, the ledger enters surge pricing. | 基础 · 手续费 <br>PUBLISHER_METADATA |
| base_reserve | — | 0 | 12 | INTEGER | NULLABLE | The reserve (in stroops) the network requires an account to retain as a minimum balance in order to be a valid account on the network. The current minimum reserve is 10 XLM. | 基础储备额 <br>PUBLISHER_METADATA |
| batch_id | — | 0 | 19 | STRING | NULLABLE | String representation of the run id for a given DAG in Airflow. Takes the form of "scheduled__&lt;batch_end_date&gt;-&lt;dag_alias&gt;". Batch ids are unique to the batch and help with monitoring and rerun capabilities | 批次 · 标识 <br>PUBLISHER_METADATA |
| batch_insert_ts | — | 0 | 21 | TIMESTAMP | NULLABLE | The timestamp in UTC when a batch of records was inserted into the database. This field can help identify if a batch executed in real time or as part of a backfill. The timestamp should not be used during ad hoc analysis and is useful for data engineering purposes. | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| batch_run_date | — | 0 | 20 | DATETIME | NULLABLE | The start date for the batch interval. When taken with the date in the batch_id, the date represents the interval of ledgers processed. The batch run date can be seen as a proxy of closed_at for a ledger. | 批任务运行日期 <br>PUBLISHER_METADATA |
| closed_at | — | 0 | 6 | TIMESTAMP | NULLABLE | Timestamp in UTC when this ledger closed and committed to the network. Ledgers are expected to close ~every 5 seconds | 关闭时间 <br>PUBLISHER_METADATA |
| closed_at_ms | — | 0 | 7 | TIMESTAMP | NULLABLE | Ledger close time in milliseconds since the Unix epoch | 已关闭 · 发生时间 · 毫秒 <br>PUBLISHER_METADATA |
| evicted_ledger_keys_hash | — | 0 | 28 | STRING | REPEATED | The list of keys hash which have been evicted in a given ledger entry. | evicted · 账本 · 键 · 哈希值（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| evicted_ledger_keys_type | — | 0 | 27 | STRING | REPEATED | The list of type of keys which have been evicted in a given ledger entry. | evicted · 账本 · 键 · 类型（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| failed_transaction_count | — | 0 | 17 | INTEGER | NULLABLE | The number of failed transactions submitted to the network in this ledger. The transaction was still paid for but contained an error that prevented it from executing | failed · 交易 · 数量（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| fee_pool | — | 0 | 10 | INTEGER | NULLABLE | The cumulative sum of all transaction fees (in stroops) ever collected by the network as of this ledger's close. This is a running balance stored in the ledger header, not the fees for a single ledger. | 手续费 · 资金池 <br>PUBLISHER_METADATA |
| id | — | 0 | 8 | INTEGER | NULLABLE | Unique identifier for the ledger | 标识 <br>PUBLISHER_METADATA |
| ledger_hash | — | 0 | 2 | STRING | NULLABLE | The hex-encoded SHA-256 hash that represents the ledger's XDR-encoded form | 账本 · 哈希值 <br>PUBLISHER_METADATA |
| ledger_header | — | 0 | 15 | BYTES | NULLABLE | A base64-encoded string of the raw LedgerHeader xdr struct for this ledger | 账本 · header（BYTES）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| max_tx_set_size | — | 0 | 13 | INTEGER | NULLABLE | The maximum number of operations that Stellar validator nodes have agreed to process in a given ledger. Since Protocol 11, ledger capacity has been measured in operations rather than transactions. | 最大 · 交易 · set · 大小（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| node_id | — | 0 | 23 | STRING | NULLABLE | The id of winning validator node which is allowed to write transaction set to the network. The winning validator is decided by the network. | node · 标识（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| operation_count | — | 0 | 5 | INTEGER | NULLABLE | The total number of successful operations applied to this ledger | 操作 · 数量 <br>PUBLISHER_METADATA |
| previous_ledger_hash | — | 0 | 3 | STRING | NULLABLE | The hex-encoded SHA-256 hash of the ledger that immediately precedes this ledger | 前一账本的哈希 <br>PUBLISHER_METADATA |
| protocol_version | — | 0 | 14 | INTEGER | NULLABLE | The protocol verstion that the Stellar network was running when this ledger was committed. Protocol versions are released ~every 6 months. | 协议 · 版本 <br>PUBLISHER_METADATA |
| sequence | — | 0 | 1 | INTEGER | NULLABLE | The sequence number that corresponds to the individual ledgers. As ledgers are written to the network, the sequence is incremented by 1 | 序号 <br>PUBLISHER_METADATA |
| signature | — | 0 | 24 | STRING | NULLABLE | The signing hash of the validator node which writes the transaction set to the network.This signature ensures the integrity and authenticity of the ledger, confirming that it has not been tampered with. | 签名 <br>PUBLISHER_METADATA |
| soroban_fee_write_1kb | — | 0 | 22 | INTEGER | NULLABLE | The fee associated with writing 1KB of data to the Soroban ledger.The write fee is dynamic fee that grows linearly with the size of the ledger. The write fee for a given ledger is recorded in the ledger header and has a direct relationship to the bucketlist size of the ledger db. | Soroban · 手续费 · 写入 · 1kb（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| successful_transaction_count | — | 0 | 16 | INTEGER | NULLABLE | The number of successful transactions submitted and completed by the network in this ledger | successful · 交易 · 数量（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| total_byte_size_of_bucket_list | — | 0 | 25 | INTEGER | NULLABLE | Size of BucketListDB DB, which is used to store flat XDR files. | 总计 · 字节 · 大小 · 的 · 桶 · 列表 <br>PUBLISHER_METADATA |
| total_byte_size_of_live_soroban_state | — | 0 | 26 | INTEGER | NULLABLE | The total size, in bytes, of the live Soroban state: the in-memory ledger state introduced in Protocol 23 that replaced the bucket list as the input to Soroban rent fees. Reported by Stellar Core at each ledger close. | 总计 · 字节 · 大小 · 的 · live · Soroban · 状态（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| total_coins | — | 0 | 9 | INTEGER | NULLABLE | Total number of lumens in circulation | 币总量 <br>PUBLISHER_METADATA |
| transaction_count | — | 0 | 4 | INTEGER | NULLABLE | The number of successful transactions submitted and completed by the network in this ledger | 交易 · 数量 <br>PUBLISHER_METADATA |
| tx_set_operation_count | — | 0 | 18 | INTEGER | NULLABLE | The total number of operations in the transaction set for this ledger, including failed transactions. | 交易 · set · 操作 · 数量（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |

#### history_ledgers_v2

<!-- atlas-table "crypto-stellar.crypto_stellar.history_ledgers_v2" -->

`TABLE` · 粒度 账本关闭历史中的账本记录。v2 的唯一键与重复写入仍待核验。（文档支持 https://developers.stellar.org/docs/data/analytics/hubble/developer-guide/scheduling-and-orchestration/getting-started）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / closed_at / DAY。 分区过滤 —。 聚簇 sequence。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| base_fee | — | 0 | 11 | INTEGER | NULLABLE | 未提供 | 基础 · 手续费 <br>INFERRED |
| base_reserve | — | 0 | 12 | INTEGER | NULLABLE | 未提供 | 基础储备额 <br>INFERRED |
| batch_id | — | 0 | 19 | STRING | NULLABLE | 未提供 | 批次 · 标识 <br>INFERRED |
| batch_insert_ts | — | 0 | 21 | TIMESTAMP | NULLABLE | 未提供 | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>INFERRED |
| batch_run_date | — | 0 | 20 | DATETIME | NULLABLE | 未提供 | 批任务运行日期 <br>INFERRED |
| closed_at | — | 0 | 6 | TIMESTAMP | NULLABLE | 未提供 | 关闭时间 <br>INFERRED |
| closed_at_ms | — | 0 | 7 | TIMESTAMP | NULLABLE | 未提供 | 已关闭 · 发生时间 · 毫秒 <br>INFERRED |
| evicted_ledger_keys_hash | — | 0 | 28 | STRING | REPEATED | 未提供 | evicted · 账本 · 键 · 哈希值（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| evicted_ledger_keys_type | — | 0 | 27 | STRING | REPEATED | 未提供 | evicted · 账本 · 键 · 类型（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| failed_transaction_count | — | 0 | 17 | INTEGER | NULLABLE | 未提供 | failed · 交易 · 数量（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| fee_pool | — | 0 | 10 | INTEGER | NULLABLE | 未提供 | 手续费 · 资金池 <br>INFERRED |
| id | — | 0 | 8 | INTEGER | NULLABLE | 未提供 | 标识 <br>INFERRED |
| ledger_hash | — | 0 | 2 | STRING | NULLABLE | 未提供 | 账本 · 哈希值 <br>INFERRED |
| ledger_header | — | 0 | 15 | BYTES | NULLABLE | 未提供 | 账本 · header（BYTES）；部分术语和业务口径待核验。 <br>INFERRED |
| max_tx_set_size | — | 0 | 13 | INTEGER | NULLABLE | 未提供 | 最大 · 交易 · set · 大小（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| node_id | — | 0 | 23 | STRING | NULLABLE | 未提供 | node · 标识（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| operation_count | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 操作 · 数量 <br>INFERRED |
| previous_ledger_hash | — | 0 | 3 | STRING | NULLABLE | 未提供 | 前一账本的哈希 <br>INFERRED |
| protocol_version | — | 0 | 14 | INTEGER | NULLABLE | 未提供 | 协议 · 版本 <br>INFERRED |
| sequence | — | 0 | 1 | INTEGER | NULLABLE | 未提供 | 序号 <br>INFERRED |
| signature | — | 0 | 24 | STRING | NULLABLE | 未提供 | 签名 <br>INFERRED |
| soroban_fee_write_1kb | — | 0 | 22 | INTEGER | NULLABLE | 未提供 | Soroban · 手续费 · 写入 · 1kb（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| successful_transaction_count | — | 0 | 16 | INTEGER | NULLABLE | 未提供 | successful · 交易 · 数量（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| total_byte_size_of_bucket_list | — | 0 | 25 | INTEGER | NULLABLE | 未提供 | 总计 · 字节 · 大小 · 的 · 桶 · 列表 <br>INFERRED |
| total_byte_size_of_live_soroban_state | — | 0 | 26 | INTEGER | NULLABLE | 未提供 | 总计 · 字节 · 大小 · 的 · live · Soroban · 状态（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| total_coins | — | 0 | 9 | INTEGER | NULLABLE | 未提供 | 币总量 <br>INFERRED |
| transaction_count | — | 0 | 4 | INTEGER | NULLABLE | 未提供 | 交易 · 数量 <br>INFERRED |
| tx_set_operation_count | — | 0 | 18 | INTEGER | NULLABLE | 未提供 | 交易 · set · 操作 · 数量（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |

#### history_operations

<!-- atlas-table "crypto-stellar.crypto_stellar.history_operations" -->

`TABLE` · 粒度 操作记录（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / batch_run_date / MONTH。 分区过滤 —。 聚簇 transaction_id, source_account, type。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| batch_id | — | 0 | 8 | STRING | NULLABLE | String representation of the run id for a given DAG in Airflow. Takes the form of "scheduled__&lt;batch_end_date&gt;-&lt;dag_alias&gt;". Batch ids are unique to the batch and help with monitoring and rerun capabilities | 批次 · 标识 <br>PUBLISHER_METADATA |
| batch_insert_ts | — | 0 | 10 | TIMESTAMP | NULLABLE | The timestamp in UTC when a batch of records was inserted into the database. This field can help identify if a batch executed in real time or as part of a backfill. The timestamp should not be used during ad hoc analysis and is useful for data engineering purposes. | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| batch_run_date | — | 0 | 9 | DATETIME | NULLABLE | The start date for the batch interval. When taken with the date in the batch_id, the date represents the interval of ledgers processed. The batch run date can be seen as a proxy of closed_at for a ledger. | 批任务运行日期 <br>PUBLISHER_METADATA |
| closed_at | — | 0 | 11 | TIMESTAMP | NULLABLE | Timestamp in UTC when this ledger closed and committed to the network. Ledgers are expected to close ~every 5 seconds | 关闭时间 <br>PUBLISHER_METADATA |
| closed_at_ms | — | 0 | 12 | TIMESTAMP | NULLABLE | Ledger close time in milliseconds since the Unix epoch | 已关闭 · 发生时间 · 毫秒 <br>PUBLISHER_METADATA |
| details | — | 0 | 1 | RECORD | NULLABLE | Record that contains details based on the type of operation executed. Each operation will return its own relevant details, with the rest of the details as null | `details` 字段（RECORD，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| details.account | details | 1 | 1 | STRING | NULLABLE | The amount of sold asset that was moved from the seller account to the buyer account, reported in terms of the sold amount | 账户 <br>PUBLISHER_METADATA |
| details.account_id | details | 1 | 4 | STRING | NULLABLE | The address of the account which is no longer sponsored | 账户 · 标识 <br>PUBLISHER_METADATA |
| details.account_muxed | details | 1 | 2 | STRING | NULLABLE | The virtual address of the account if the account is multiplexed | 账户 · 复用 <br>PUBLISHER_METADATA |
| details.account_muxed_id | details | 1 | 3 | STRING | NULLABLE | Integer representation of the virtual address of the account if the account is multiplexed. | 账户 · 复用 · 标识 <br>PUBLISHER_METADATA |
| details.address | details | 1 | 114 | STRING | NULLABLE | Soroban field - address used to create the Soroban contract | 地址 <br>PUBLISHER_METADATA |
| details.amount | details | 1 | 5 | FLOAT | NULLABLE | Float representation of the amount of an asset sent/offered/etc | 金额 <br>PUBLISHER_METADATA |
| details.asset | details | 1 | 6 | STRING | NULLABLE | The asset available to be claimed in the form of "asset_code:issuing_address". If the claimable balance is in XLM, it is reported as "native" | 资产 <br>PUBLISHER_METADATA |
| details.asset_balance_changes | details | 1 | 110 | RECORD | REPEATED | Soroban field - asset balance changes from invoke host function | 资产 · 余额 · 变动 <br>PUBLISHER_METADATA |
| details.asset_balance_changes.amount | details.asset_balance_changes | 2 | 1 | FLOAT | NULLABLE | 未提供 | 金额 <br>INFERRED |
| details.asset_balance_changes.asset_code | details.asset_balance_changes | 2 | 2 | STRING | NULLABLE | 未提供 | 资产 · 代码 <br>INFERRED |
| details.asset_balance_changes.asset_issuer | details.asset_balance_changes | 2 | 3 | STRING | NULLABLE | 未提供 | 资产 · 发行者 <br>INFERRED |
| details.asset_balance_changes.asset_type | details.asset_balance_changes | 2 | 4 | STRING | NULLABLE | 未提供 | 资产 · 类型 <br>INFERRED |
| details.asset_balance_changes.from | details.asset_balance_changes | 2 | 5 | STRING | NULLABLE | 未提供 | 发出方 <br>INFERRED |
| details.asset_balance_changes.to | details.asset_balance_changes | 2 | 6 | STRING | NULLABLE | 未提供 | 接收方 <br>INFERRED |
| details.asset_balance_changes.type | details.asset_balance_changes | 2 | 7 | STRING | NULLABLE | 未提供 | 类型 <br>INFERRED |
| details.asset_code | details | 1 | 7 | STRING | NULLABLE | The 4 or 12 character code representation of the asset on the network | 资产 · 代码 <br>PUBLISHER_METADATA |
| details.asset_id | details | 1 | 9 | INTEGER | NULLABLE | The identifier of the asset involved in the operation. This field provides details about the specific asset being operated on, such as in payment or transfer operations. | 资产 · 标识 <br>PUBLISHER_METADATA |
| details.asset_issuer | details | 1 | 8 | STRING | NULLABLE | The account address of the original asset issuer that created the asset | 资产 · 发行者 <br>PUBLISHER_METADATA |
| details.asset_type | details | 1 | 10 | STRING | NULLABLE | The identifier for type of asset code, can be a alphanumeric with 4 characters, 12 characters or the native asset to the network, XLM. | 资产 · 类型 <br>PUBLISHER_METADATA |
| details.authorize | details | 1 | 11 | BOOLEAN | NULLABLE | Indicates whether the trustline is authorized. 0 is if the account is not authorized to transact with the asset in any way. 1 if the account is authorized to transact with the asset. 2 if the account is authorized to maintain orders, but not to perform other transactions. | `authorize` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| details.authorize_to_maintain_liabilities | details | 1 | 79 | BOOLEAN | NULLABLE | Indicates whether the trustline is authorized. 0 is if the account is not authorized to transact with the asset in any way. 1 if the account is authorized to transact with the asset. 2 if the account is authorized to maintain orders, but not to perform other transactions. | authorize · 接收方 · maintain · liabilities（BOOLEAN）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.balance_id | details | 1 | 12 | STRING | NULLABLE | The balance id of the claimable balance which is claimed or no longer sponsored | 余额 · 标识 <br>PUBLISHER_METADATA |
| details.balance_id_strkey | details | 1 | 13 | STRING | NULLABLE | The claimable balance identifier encoded as a strkey, a base32 string starting with `B`. This is the form Horizon and the SDKs use; `balance_id` holds the same identifier as hex. | 余额 · 标识 · strkey（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.begin_sponsor | details | 1 | 83 | STRING | NULLABLE | The account address of the account which initiated the sponsorship | begin · 赞助账户（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.begin_sponsor_muxed | details | 1 | 84 | STRING | NULLABLE | If the initiating sponsorship account is multiplexed, the virtual address | begin · 赞助账户 · 复用（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.begin_sponsor_muxed_id | details | 1 | 85 | STRING | NULLABLE | If the initiating sponsorship account is multiplexed, the integer representation of the virtual address | begin · 赞助账户 · 复用 · 标识（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.bump_to | details | 1 | 78 | STRING | NULLABLE | The new desired value of the source account's sequence number | 提高 · 接收方 <br>PUBLISHER_METADATA |
| details.buying_asset_code | details | 1 | 14 | STRING | NULLABLE | The 4 or 12 character code representation of the asset that is either bought or offered to buy in a trade | 买入 · 资产 · 代码 <br>PUBLISHER_METADATA |
| details.buying_asset_id | details | 1 | 16 | INTEGER | NULLABLE | The identifier of the asset being bought in the operation. This is relevant for trade and offer operations, where one asset is exchanged for another. | 买入 · 资产 · 标识 <br>PUBLISHER_METADATA |
| details.buying_asset_issuer | details | 1 | 15 | STRING | NULLABLE | The account address of the original asset issuer that created the asset bought or offered to buy | 买入 · 资产 · 发行者 <br>PUBLISHER_METADATA |
| details.buying_asset_type | details | 1 | 17 | STRING | NULLABLE | The identifier for type of asset code, can be a alphanumeric with 4 characters, 12 characters or the native asset to the network, XLM. | 买入 · 资产 · 类型 <br>PUBLISHER_METADATA |
| details.claimable_balance_id | details | 1 | 18 | STRING | NULLABLE | The balance id of the claimable balance which is no longer sponsored | 可申领 · 余额 · 标识 <br>PUBLISHER_METADATA |
| details.claimable_balance_id_strkey | details | 1 | 19 | STRING | NULLABLE | The claimable balance identifier encoded as a strkey, a base32 string starting with `B`. This is the form Horizon and the SDKs use; `balance_id` holds the same identifier as hex. | 可申领 · 余额 · 标识 · strkey（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.claimant | details | 1 | 20 | STRING | NULLABLE | The account address of the account which claimed the claimable balance | 申领者 <br>PUBLISHER_METADATA |
| details.claimant_muxed | details | 1 | 21 | STRING | NULLABLE | If the account is multiplexed, the virtual address of the account which claimed the claimable balance | 申领者 · 复用 <br>PUBLISHER_METADATA |
| details.claimant_muxed_id | details | 1 | 22 | STRING | NULLABLE | If the account is multiplexed, an integer representation of the muxed account which claimed the balance | 申领者 · 复用 · 标识 <br>PUBLISHER_METADATA |
| details.claimants | details | 1 | 23 | RECORD | REPEATED | An unstructured field that lists account addresses eligible to claim a balance and the conditions which must be satisfied to claim the balance (typically time bound conditions) | 申领者 <br>PUBLISHER_METADATA |
| details.claimants.destination | details.claimants | 2 | 1 | STRING | NULLABLE | 未提供 | 目标 <br>INFERRED |
| details.claimants.predicate | details.claimants | 2 | 2 | RECORD | REPEATED | 未提供 | 条件 <br>INFERRED |
| details.claimants.predicate.abs_before | details.claimants.predicate | 3 | 2 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.claimants.predicate.abs_before_epoch | details.claimants.predicate | 3 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.claimants.predicate.and | details.claimants.predicate | 3 | 5 | RECORD | REPEATED | 未提供 | 逻辑与 <br>INFERRED |
| details.claimants.predicate.and.abs_before | details.claimants.predicate.and | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.claimants.predicate.and.abs_before_epoch | details.claimants.predicate.and | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.claimants.predicate.and.and | details.claimants.predicate.and | 4 | 7 | RECORD | REPEATED | 未提供 | 逻辑与 <br>INFERRED |
| details.claimants.predicate.and.and.abs_before | details.claimants.predicate.and.and | 5 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.claimants.predicate.and.and.abs_before_epoch | details.claimants.predicate.and.and | 5 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.claimants.predicate.and.and.rel_before | details.claimants.predicate.and.and | 5 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.claimants.predicate.and.and.unconditional | details.claimants.predicate.and.and | 5 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.claimants.predicate.and.not | details.claimants.predicate.and | 4 | 5 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| details.claimants.predicate.and.not.abs_before | details.claimants.predicate.and.not | 5 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.claimants.predicate.and.not.abs_before_epoch | details.claimants.predicate.and.not | 5 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.claimants.predicate.and.not.rel_before | details.claimants.predicate.and.not | 5 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.claimants.predicate.and.not.unconditional | details.claimants.predicate.and.not | 5 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.claimants.predicate.and.or | details.claimants.predicate.and | 4 | 6 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| details.claimants.predicate.and.or.abs_before | details.claimants.predicate.and.or | 5 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.claimants.predicate.and.or.abs_before_epoch | details.claimants.predicate.and.or | 5 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.claimants.predicate.and.or.or | details.claimants.predicate.and.or | 5 | 5 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| details.claimants.predicate.and.or.or.abs_before | details.claimants.predicate.and.or.or | 6 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.claimants.predicate.and.or.or.abs_before_epoch | details.claimants.predicate.and.or.or | 6 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.claimants.predicate.and.or.or.rel_before | details.claimants.predicate.and.or.or | 6 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.claimants.predicate.and.or.or.unconditional | details.claimants.predicate.and.or.or | 6 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.claimants.predicate.and.or.rel_before | details.claimants.predicate.and.or | 5 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.claimants.predicate.and.or.unconditional | details.claimants.predicate.and.or | 5 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.claimants.predicate.and.rel_before | details.claimants.predicate.and | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.claimants.predicate.and.unconditional | details.claimants.predicate.and | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.claimants.predicate.not | details.claimants.predicate | 3 | 6 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| details.claimants.predicate.not.abs_before | details.claimants.predicate.not | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.claimants.predicate.not.abs_before_epoch | details.claimants.predicate.not | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.claimants.predicate.not.and | details.claimants.predicate.not | 4 | 5 | RECORD | REPEATED | 未提供 | 逻辑与 <br>INFERRED |
| details.claimants.predicate.not.and.abs_before | details.claimants.predicate.not.and | 5 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.claimants.predicate.not.and.abs_before_epoch | details.claimants.predicate.not.and | 5 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.claimants.predicate.not.and.rel_before | details.claimants.predicate.not.and | 5 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.claimants.predicate.not.and.unconditional | details.claimants.predicate.not.and | 5 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.claimants.predicate.not.not | details.claimants.predicate.not | 4 | 7 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| details.claimants.predicate.not.not.abs_before | details.claimants.predicate.not.not | 5 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.claimants.predicate.not.not.abs_before_epoch | details.claimants.predicate.not.not | 5 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.claimants.predicate.not.not.rel_before | details.claimants.predicate.not.not | 5 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.claimants.predicate.not.not.unconditional | details.claimants.predicate.not.not | 5 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.claimants.predicate.not.or | details.claimants.predicate.not | 4 | 6 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| details.claimants.predicate.not.or.abs_before | details.claimants.predicate.not.or | 5 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.claimants.predicate.not.or.abs_before_epoch | details.claimants.predicate.not.or | 5 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.claimants.predicate.not.or.rel_before | details.claimants.predicate.not.or | 5 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.claimants.predicate.not.or.unconditional | details.claimants.predicate.not.or | 5 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.claimants.predicate.not.rel_before | details.claimants.predicate.not | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.claimants.predicate.not.unconditional | details.claimants.predicate.not | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.claimants.predicate.or | details.claimants.predicate | 3 | 7 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| details.claimants.predicate.or.abs_before | details.claimants.predicate.or | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.claimants.predicate.or.abs_before_epoch | details.claimants.predicate.or | 4 | 3 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.claimants.predicate.or.and | details.claimants.predicate.or | 4 | 7 | RECORD | REPEATED | 未提供 | 逻辑与 <br>INFERRED |
| details.claimants.predicate.or.and.abs_before | details.claimants.predicate.or.and | 5 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.claimants.predicate.or.and.abs_before_epoch | details.claimants.predicate.or.and | 5 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.claimants.predicate.or.and.not | details.claimants.predicate.or.and | 5 | 5 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| details.claimants.predicate.or.and.not.abs_before | details.claimants.predicate.or.and.not | 6 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.claimants.predicate.or.and.not.abs_before_epoch | details.claimants.predicate.or.and.not | 6 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.claimants.predicate.or.and.not.rel_before | details.claimants.predicate.or.and.not | 6 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.claimants.predicate.or.and.not.unconditional | details.claimants.predicate.or.and.not | 6 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.claimants.predicate.or.and.rel_before | details.claimants.predicate.or.and | 5 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.claimants.predicate.or.and.unconditional | details.claimants.predicate.or.and | 5 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.claimants.predicate.or.not | details.claimants.predicate.or | 4 | 4 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| details.claimants.predicate.or.not.abs_before | details.claimants.predicate.or.not | 5 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.claimants.predicate.or.not.abs_before_epoch | details.claimants.predicate.or.not | 5 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.claimants.predicate.or.not.rel_before | details.claimants.predicate.or.not | 5 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.claimants.predicate.or.not.unconditional | details.claimants.predicate.or.not | 5 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.claimants.predicate.or.or | details.claimants.predicate.or | 4 | 6 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| details.claimants.predicate.or.or.abs_before | details.claimants.predicate.or.or | 5 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.claimants.predicate.or.or.abs_before_epoch | details.claimants.predicate.or.or | 5 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.claimants.predicate.or.or.rel_before | details.claimants.predicate.or.or | 5 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.claimants.predicate.or.or.unconditional | details.claimants.predicate.or.or | 5 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.claimants.predicate.or.rel_before | details.claimants.predicate.or | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.claimants.predicate.or.unconditional | details.claimants.predicate.or | 4 | 5 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.claimants.predicate.rel_before | details.claimants.predicate | 3 | 3 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.claimants.predicate.unconditional | details.claimants.predicate | 3 | 1 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.clawback_enabled | details | 1 | 80 | BOOLEAN | NULLABLE | Indicates whether the asset can be clawed back by the asset issuer | `clawback_enabled` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| details.clear_flags | details | 1 | 75 | INTEGER | REPEATED | Array of numeric values of the flags cleared for a given trustline in the operation. If the flag was originally set, this will delete the flag | clear · 标志位（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.clear_flags_s | details | 1 | 76 | STRING | REPEATED | Array of string values of the flags cleared for a given trustline in the operation. If the flag was originally set, this will delete the flag | clear · 标志位 · 签名的 s 分量或协议专用字段，见原文（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.contract_code_hash | details | 1 | 118 | STRING | NULLABLE | Soroban contract code hash | 合约 · 代码 · 哈希值 <br>PUBLISHER_METADATA |
| details.contract_id | details | 1 | 117 | STRING | NULLABLE | Soroban contract id | 合约标识 <br>PUBLISHER_METADATA |
| details.data_account_id | details | 1 | 24 | STRING | NULLABLE | The account address of the account whose data entry is no longer sponsored | 数据 · 账户 · 标识 <br>PUBLISHER_METADATA |
| details.data_name | details | 1 | 25 | STRING | NULLABLE | The name of the data entry which is no longer sponsored | 数据 · 名称 <br>PUBLISHER_METADATA |
| details.destination_min | details | 1 | 77 | STRING | NULLABLE | The minimum amount to be received, designated in the expected destination asset | 目标 · 最小 <br>PUBLISHER_METADATA |
| details.extend_to | details | 1 | 116 | INTEGER | NULLABLE | Soroban field - ledger extended to | extend · 接收方（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.from | details | 1 | 26 | STRING | NULLABLE | The account address from which the payment/contract originates (the sender account) | 发出方 <br>PUBLISHER_METADATA |
| details.from_muxed | details | 1 | 27 | STRING | NULLABLE | If the account is multiplexed, the virtual address of the sender account | 发出方 · 复用 <br>PUBLISHER_METADATA |
| details.from_muxed_id | details | 1 | 28 | STRING | NULLABLE | If the account is multiplexed, the integer representation of the virtual address of the sender account | 发出方 · 复用 · 标识 <br>PUBLISHER_METADATA |
| details.function | details | 1 | 113 | STRING | NULLABLE | Soroban field - invoke_host_function function type | 函数 <br>PUBLISHER_METADATA |
| details.funder | details | 1 | 29 | STRING | NULLABLE | When a new account is created, an account address "funds" the new account | `funder` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| details.funder_muxed | details | 1 | 30 | STRING | NULLABLE | If the account is multiplexed, the virtual address of the account funding the new account | funder · 复用（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.funder_muxed_id | details | 1 | 31 | STRING | NULLABLE | If the account is multiplexed, the integer representation of the account funding the new account | funder · 复用 · 标识（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.high_threshold | details | 1 | 32 | INTEGER | NULLABLE | The sum of the weight of all signatures that sign a transaction for the high threshold operation. The weight must exceed the set threshold for the operation to succeed. | 高 · 阈值 <br>PUBLISHER_METADATA |
| details.home_domain | details | 1 | 33 | STRING | NULLABLE | The home domain used for the stellar.toml file discovery | `home_domain` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| details.inflation_dest | details | 1 | 34 | STRING | NULLABLE | The account address specifying where to send inflation funds. The concept of inflation on the network has been discontinued | `inflation_dest` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| details.into | details | 1 | 35 | STRING | NULLABLE | The account address receiving the deleted account's lumens. This is the account in which the intended deleted account will be merged | `into` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| details.into_muxed | details | 1 | 36 | STRING | NULLABLE | If the account is multiplexed, the virtual address of the account receive the deleted account's lumens | into · 复用（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.into_muxed_id | details | 1 | 37 | STRING | NULLABLE | If the account is multiplexed, the integer representation of the account receiving the deleted account's lumens | into · 复用 · 标识（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.ledger_key_hash | details | 1 | 119 | STRING | REPEATED | Hash of the ledgerKey which is a subset of the ledgerEntry. The subset of ledgerEntry fields depends on ledgerEntryType. | 账本 · 键 · 哈希值 <br>PUBLISHER_METADATA |
| details.ledgers_to_expire | details | 1 | 122 | INTEGER | NULLABLE | 未提供 | 账本 · 接收方 · 到期 <br>INFERRED |
| details.limit | details | 1 | 38 | FLOAT | NULLABLE | The upper bound amount of an asset that an account can hold | 上限 <br>PUBLISHER_METADATA |
| details.liquidity_pool_id | details | 1 | 86 | STRING | NULLABLE | Unique identifier for a liquidity pool | 流动性 · 资金池 · 标识 <br>PUBLISHER_METADATA |
| details.liquidity_pool_id_strkey | details | 1 | 87 | STRING | NULLABLE | The liquidity pool identifier encoded as a strkey, a base32 string starting with `L`. This is the form Horizon and the SDKs use; `liquidity_pool_id` holds the same identifier as hex. | 流动性 · 资金池 · 标识 · strkey（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.low_threshold | details | 1 | 39 | INTEGER | NULLABLE | The sum of the weight of all signatures that sign a transaction for the low threshold operation. The weight must exceed the set threshold for the operation to succeed. | 低 · 阈值 <br>PUBLISHER_METADATA |
| details.master_key_weight | details | 1 | 40 | INTEGER | NULLABLE | An accounts private key is called the master key. For signing transactions, the account holder can specify a weight for the master key, which contributes to thresholds validation when processing a transaction. | master · 键 · 权重（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.max_price | details | 1 | 102 | FLOAT | NULLABLE | The floating point value indicating the maximum exchange rate for this deposit operation. Reported as Reserve A / Reserve B. | 最大 · 价格 <br>PUBLISHER_METADATA |
| details.max_price_r | details | 1 | 103 | RECORD | REPEATED | A fractional representation of the prices of the two assets in a pool. The n is the numerator (value of asset a) and the d is the denominator (value of asset b). | 最大 · 价格 · 签名的 r 分量或协议专用字段，见原文 <br>PUBLISHER_METADATA |
| details.max_price_r.d | details.max_price_r | 2 | 1 | INTEGER | NULLABLE | 未提供 | `d` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| details.max_price_r.n | details.max_price_r | 2 | 2 | INTEGER | NULLABLE | 未提供 | `n` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| details.med_threshold | details | 1 | 41 | INTEGER | NULLABLE | The sum of the weight of all signatures that sign a transaction for the medium threshold operation. The weight must exceed the set threshold for the operation to succeed. | med · 阈值（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.min_price | details | 1 | 100 | FLOAT | NULLABLE | The floating point value indicating the minimum exchange rate for this deposit operation. Reported as Reserve A / Reserve B. | 最小 · 价格 <br>PUBLISHER_METADATA |
| details.min_price_r | details | 1 | 101 | RECORD | REPEATED | A fractional representation of the prices of the two assets in a pool. The n is the numerator (value of asset a) and the d is the denominator (value of asset b). | 最小 · 价格 · 签名的 r 分量或协议专用字段，见原文 <br>PUBLISHER_METADATA |
| details.min_price_r.d | details.min_price_r | 2 | 1 | INTEGER | NULLABLE | 未提供 | `d` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| details.min_price_r.n | details.min_price_r | 2 | 2 | INTEGER | NULLABLE | 未提供 | `n` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| details.name | details | 1 | 42 | STRING | NULLABLE | The manage data operation allows an account to write and store data directly on the ledger in a key value pair format. The name is the key for a data entry. | 名称 <br>PUBLISHER_METADATA |
| details.offer_id | details | 1 | 43 | INTEGER | NULLABLE | The unique id for the offer. This id can be joined with the 'offers' table | 委托单 · 标识 <br>PUBLISHER_METADATA |
| details.parameters | details | 1 | 111 | RECORD | REPEATED | Soroban field - parameters from contract function call | `parameters` 字段（RECORD，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| details.parameters.type | details.parameters | 2 | 1 | STRING | NULLABLE | 未提供 | 类型 <br>INFERRED |
| details.parameters.value | details.parameters | 2 | 2 | STRING | NULLABLE | 未提供 | 值 <br>INFERRED |
| details.parameters_decoded | details | 1 | 112 | RECORD | REPEATED | Soroban field - the parameters from the contract function call, in the same order as `parameters`, with each ScVal decoded to a human-readable value | parameters · 已解码（RECORD）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.parameters_decoded.type | details.parameters_decoded | 2 | 1 | STRING | NULLABLE | 未提供 | 类型 <br>INFERRED |
| details.parameters_decoded.value | details.parameters_decoded | 2 | 2 | STRING | NULLABLE | 未提供 | 值 <br>INFERRED |
| details.parameters_json | details | 1 | 120 | JSON | NULLABLE | Soroban field - the contract function call parameters as one JSON document of raw ScVal XDR values, in call order | parameters · JSON（JSON）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.parameters_json_decoded | details | 1 | 121 | JSON | NULLABLE | Soroban field - the contract function call parameters as one JSON document with each ScVal decoded to a human-readable value | parameters · JSON · 已解码（JSON）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.path | details | 1 | 44 | RECORD | REPEATED | Path payments maximize the best exchange rate path when sending money from one asset to another asset.The intermediary assets that this path hops through will be reported in the record. This feature is especially useful when the market between the original asset pair is illiquid. | `path` 字段（RECORD，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| details.path.asset_code | details.path | 2 | 1 | STRING | NULLABLE | 未提供 | 资产 · 代码 <br>INFERRED |
| details.path.asset_issuer | details.path | 2 | 2 | STRING | NULLABLE | 未提供 | 资产 · 发行者 <br>INFERRED |
| details.path.asset_type | details.path | 2 | 3 | STRING | NULLABLE | 未提供 | 资产 · 类型 <br>INFERRED |
| details.price | details | 1 | 45 | FLOAT | NULLABLE | The ratio of selling asset to buying asset. This is a number representing how many units of a selling asset it takes to get 1 unit of a buying asset. | 价格 <br>PUBLISHER_METADATA |
| details.price_r | details | 1 | 46 | RECORD | NULLABLE | Precise representation of the buy and sell price of the assets on an offer. The n is the numerator, the d is the denominator. By calculating the ratio of n/d you can calculate the price of the bid or ask | 价格 · 签名的 r 分量或协议专用字段，见原文 <br>PUBLISHER_METADATA |
| details.price_r.d | details.price_r | 2 | 1 | INTEGER | NULLABLE | 未提供 | `d` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| details.price_r.n | details.price_r | 2 | 2 | INTEGER | NULLABLE | 未提供 | `n` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| details.reserve_a_asset_code | details | 1 | 89 | STRING | NULLABLE | The 4 or 12 character code representation of the asset of one of the two asset pairs in a liquidity pool | reserve · a · 资产 · 代码（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.reserve_a_asset_id | details | 1 | 91 | INTEGER | NULLABLE | The identifier of the first reserve asset in a liquidity pool or similar construct. This field is relevant for operations involving liquidity pools, where multiple assets are pooled together. | reserve · a · 资产 · 标识（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.reserve_a_asset_issuer | details | 1 | 90 | STRING | NULLABLE | The account address of the original asset issuer that created one of the two asset pairs in the liquidity pool | reserve · a · 资产 · 发行者（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.reserve_a_asset_type | details | 1 | 88 | STRING | NULLABLE | The identifier for type of asset code, can be a alphanumeric with 4 characters, 12 characters or the native asset to the network, XLM. | reserve · a · 资产 · 类型（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.reserve_a_deposit_amount | details | 1 | 93 | FLOAT | NULLABLE | The amount of reserve a that ended up actually deposited into the pool | reserve · a · 存入 · 金额（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.reserve_a_max_amount | details | 1 | 92 | FLOAT | NULLABLE | The maximum amount of reserve a that can be deposited into the pool. | reserve · a · 最大 · 金额（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.reserve_a_min_amount | details | 1 | 105 | FLOAT | NULLABLE | The minimum amount of reserve a that can be withdrawn from the pool. | reserve · a · 最小 · 金额（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.reserve_a_withdraw_amount | details | 1 | 106 | FLOAT | NULLABLE | The amount of reserve a that ended up actually withdrawn from the pool. | reserve · a · withdraw · 金额（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.reserve_b_asset_code | details | 1 | 95 | STRING | NULLABLE | The 4 or 12 character code representation of the asset of one of the two asset pairs in a liquidity pool. | reserve · b · 资产 · 代码（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.reserve_b_asset_id | details | 1 | 97 | INTEGER | NULLABLE | The identifier of the second reserve asset in a liquidity pool or similar construct. This field complements `details.reserve_a_asset_id` in describing the assets involved in a liquidity pool. | reserve · b · 资产 · 标识（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.reserve_b_asset_issuer | details | 1 | 96 | STRING | NULLABLE | The account address of the original asset issuer that created one of the two asset pairs in the liquidity pool. | reserve · b · 资产 · 发行者（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.reserve_b_asset_type | details | 1 | 94 | STRING | NULLABLE | The identifier for type of asset code, can be a alphanumeric with 4 characters, 12 characters or the native asset to the network, XLM. | reserve · b · 资产 · 类型（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.reserve_b_deposit_amount | details | 1 | 99 | FLOAT | NULLABLE | The amount of reserve b that ended up actually deposited into the pool. | reserve · b · 存入 · 金额（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.reserve_b_max_amount | details | 1 | 98 | FLOAT | NULLABLE | The maximum amount of reserve b that can be deposited into the pool. | reserve · b · 最大 · 金额（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.reserve_b_min_amount | details | 1 | 107 | FLOAT | NULLABLE | The minimum amount of reserve b that can be withdrawn from the pool. | reserve · b · 最小 · 金额（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.reserve_b_withdraw_amount | details | 1 | 108 | FLOAT | NULLABLE | The amount of reserve b that ended up actually withdrawn from the pool. | reserve · b · withdraw · 金额（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.selling_asset_code | details | 1 | 47 | STRING | NULLABLE | The 4 or 12 character code representation of the asset that is either sold or offered to sell in a trade | 卖出 · 资产 · 代码 <br>PUBLISHER_METADATA |
| details.selling_asset_id | details | 1 | 49 | INTEGER | NULLABLE | The identifier of the asset being sold in the operation. This field is used in trade and offer operations, where one asset is exchanged for another. | 卖出 · 资产 · 标识 <br>PUBLISHER_METADATA |
| details.selling_asset_issuer | details | 1 | 48 | STRING | NULLABLE | The account address of the original asset issuer that created the asset sold or offered to sell | 卖出 · 资产 · 发行者 <br>PUBLISHER_METADATA |
| details.selling_asset_type | details | 1 | 50 | STRING | NULLABLE | The identifier for type of asset code, can be a alphanumeric with 4 characters, 12 characters or the native asset to the network, XLM. | 卖出 · 资产 · 类型 <br>PUBLISHER_METADATA |
| details.set_flags | details | 1 | 51 | INTEGER | REPEATED | Array of numeric values of the flags set for a given trustline in the operation | set · 标志位（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.set_flags_s | details | 1 | 52 | STRING | REPEATED | Array of string values of the flags set for a given trustline in the operation | set · 标志位 · 签名的 s 分量或协议专用字段，见原文（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.shares | details | 1 | 109 | FLOAT | NULLABLE | The number of shares withdrawn from the pool. It is not possible to withdraw only asset a or asset b, equal value must be withdrawn from the pool. | `shares` 字段（FLOAT，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| details.shares_received | details | 1 | 104 | FLOAT | NULLABLE | A floating point number representing the number of pool shares received for this deposit. A pool share is a compilation of both asset a and asset b reserves. It is not possible to own only asset a or asset b in a pool. | `shares_received` 字段（FLOAT，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| details.signer_account_id | details | 1 | 53 | STRING | NULLABLE | The address of the account of the signer no longer sponsored | 签名方 · 账户 · 标识 <br>PUBLISHER_METADATA |
| details.signer_key | details | 1 | 54 | STRING | NULLABLE | The address of the signer which is no longer sponsored | 签名方 · 键 <br>PUBLISHER_METADATA |
| details.signer_weight | details | 1 | 55 | INTEGER | NULLABLE | The weight of the new signer. For transactions, multiple accounts can sign a transaction from a source account. This weight contributes towards calculating whether the transaction exceeds the specified threshold weight to complete the transaction | 签名方 · 权重 <br>PUBLISHER_METADATA |
| details.source_amount | details | 1 | 56 | FLOAT | NULLABLE | The originating amount sent designated in the source asset | 来源 · 金额 <br>PUBLISHER_METADATA |
| details.source_asset_code | details | 1 | 57 | STRING | NULLABLE | The 4 or 12 character code representation of the asset that is originally sent | 来源 · 资产 · 代码 <br>PUBLISHER_METADATA |
| details.source_asset_id | details | 1 | 59 | INTEGER | NULLABLE | The identifier of the source asset in the operation. This is used in payment operations where an asset is transferred or converted from one form to another. | 来源 · 资产 · 标识 <br>PUBLISHER_METADATA |
| details.source_asset_issuer | details | 1 | 58 | STRING | NULLABLE | The account address of the original asset issuer that created the asset sent | 来源 · 资产 · 发行者 <br>PUBLISHER_METADATA |
| details.source_asset_type | details | 1 | 60 | STRING | NULLABLE | The identifier for type of asset code, can be a alphanumeric with 4 characters, 12 characters or the native asset to the network, XLM. | 来源 · 资产 · 类型 <br>PUBLISHER_METADATA |
| details.source_max | details | 1 | 61 | FLOAT | NULLABLE | The maxium amount to be sent, designated in the source asset | 来源 · 最大 <br>PUBLISHER_METADATA |
| details.sponsor | details | 1 | 81 | STRING | NULLABLE | The account address of another account that maintains the minimum balance in XLM for the source account to complete operations | 赞助账户 <br>PUBLISHER_METADATA |
| details.sponsored_id | details | 1 | 82 | STRING | NULLABLE | The account address of the account which will be sponsored | 受赞助 · 标识 <br>PUBLISHER_METADATA |
| details.starting_balance | details | 1 | 62 | FLOAT | NULLABLE | The amount of XLM to send to the newly created account. | starting · 余额（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.to | details | 1 | 63 | STRING | NULLABLE | The address of the account receiving the payment funds | 接收方 <br>PUBLISHER_METADATA |
| details.to_muxed | details | 1 | 64 | STRING | NULLABLE | If the account is multiplexed, the virtual address of the account receiving the payment | 接收方 · 复用 <br>PUBLISHER_METADATA |
| details.to_muxed_id | details | 1 | 65 | STRING | NULLABLE | If the account is multiplexed, the integer representation of the virtual address of the recipient account | 接收方 · 复用 · 标识 <br>PUBLISHER_METADATA |
| details.trustee | details | 1 | 66 | STRING | NULLABLE | The issuing account address (only present for 'credit' asset types) | `trustee` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| details.trustee_muxed | details | 1 | 67 | STRING | NULLABLE | If the issuing account address is multiplexed, the virtual address | trustee · 复用（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.trustee_muxed_id | details | 1 | 68 | STRING | NULLABLE | If the issuing account address is multiplexed, the integer representation of the virtual address | trustee · 复用 · 标识（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.trustline_account_id | details | 1 | 69 | STRING | NULLABLE | The address of the account whose trustline is no longer sponsored | 信任线 · 账户 · 标识 <br>PUBLISHER_METADATA |
| details.trustline_asset | details | 1 | 70 | STRING | NULLABLE | The asset of the trustline which is no longer sponsored | 信任线 · 资产 <br>PUBLISHER_METADATA |
| details.trustor | details | 1 | 71 | STRING | NULLABLE | The trusting account address, or the account being authorized or unauthorized | `trustor` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| details.trustor_muxed | details | 1 | 72 | STRING | NULLABLE | If the trusting account is multiplexed, the virtual address of the account | trustor · 复用（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.trustor_muxed_id | details | 1 | 73 | STRING | NULLABLE | If the trusting account is multiplexed, the integer representation of the virtual address | trustor · 复用 · 标识（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| details.type | details | 1 | 115 | STRING | NULLABLE | Soroban field - type of soroban operation | 类型 <br>PUBLISHER_METADATA |
| details.value | details | 1 | 74 | STRING | NULLABLE | The manage data operation allows an account to write and store data directly on the ledger in a key value pair format. The value is the value of a key for a data entry. | 值 <br>PUBLISHER_METADATA |
| details_json | — | 0 | 16 | JSON | NULLABLE | Record that contains details based on the type of operation executed. Each operation will return its own relevant details, with the rest of the details as null | details · JSON（JSON）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| id | — | 0 | 2 | INTEGER | NULLABLE | Unique identifier for an operation. | 标识 <br>PUBLISHER_METADATA |
| ledger_sequence | — | 0 | 15 | INTEGER | NULLABLE | The sequence number of this ledger. It represents the order of the ledger within the Stellar blockchain. Each ledger has a unique sequence number that increments with every new ledger, ensuring that ledgers are processed in the correct order. | 账本序列号 <br>PUBLISHER_METADATA |
| operation_result_code | — | 0 | 13 | STRING | NULLABLE | The result code returned when the Stellar Network applies an operation. This code is helpful for understanding failed transactions. | 操作 · 结果 · 代码 <br>PUBLISHER_METADATA |
| operation_trace_code | — | 0 | 14 | STRING | NULLABLE | The trace code returned when an operation is applied to the Stellar Network. This code is helpful for understanding failure types. | 操作 · 执行轨迹 · 代码 <br>PUBLISHER_METADATA |
| source_account | — | 0 | 3 | STRING | NULLABLE | The account address that originates the operation | 来源 · 账户 <br>PUBLISHER_METADATA |
| source_account_muxed | — | 0 | 4 | STRING | NULLABLE | If an account is multiplexed (muxed), the virtual account address that originates the operation | 来源 · 账户 · 复用 <br>PUBLISHER_METADATA |
| transaction_id | — | 0 | 5 | INTEGER | NULLABLE | The transaction identifier in which the operation executed. There can be up to 100 operations in a given transaction | 交易 · 标识 <br>PUBLISHER_METADATA |
| type | — | 0 | 6 | INTEGER | NULLABLE | The number indicating which type of operation this operation executes | 类型 <br>PUBLISHER_METADATA |
| type_string | — | 0 | 7 | STRING | NULLABLE | The type of operation this operation executes | 类型 · 字符串 <br>PUBLISHER_METADATA |

#### history_operations_v2

<!-- atlas-table "crypto-stellar.crypto_stellar.history_operations_v2" -->

`TABLE` · 粒度 包含 ledger_sequence 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / closed_at / DAY。 分区过滤 —。 聚簇 transaction_id, source_account, type。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| batch_id | — | 0 | 8 | STRING | NULLABLE | 未提供 | 批次 · 标识 <br>INFERRED |
| batch_insert_ts | — | 0 | 10 | TIMESTAMP | NULLABLE | 未提供 | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>INFERRED |
| batch_run_date | — | 0 | 9 | DATETIME | NULLABLE | 未提供 | 批任务运行日期 <br>INFERRED |
| closed_at | — | 0 | 11 | TIMESTAMP | NULLABLE | 未提供 | 关闭时间 <br>INFERRED |
| closed_at_ms | — | 0 | 12 | TIMESTAMP | NULLABLE | 未提供 | 已关闭 · 发生时间 · 毫秒 <br>INFERRED |
| details | — | 0 | 1 | RECORD | NULLABLE | 未提供 | `details` 字段（RECORD，单值）；中文业务含义待核验。 <br>UNKNOWN |
| details.account | details | 1 | 1 | STRING | NULLABLE | 未提供 | 账户 <br>INFERRED |
| details.account_id | details | 1 | 4 | STRING | NULLABLE | 未提供 | 账户 · 标识 <br>INFERRED |
| details.account_muxed | details | 1 | 2 | STRING | NULLABLE | 未提供 | 账户 · 复用 <br>INFERRED |
| details.account_muxed_id | details | 1 | 3 | STRING | NULLABLE | 未提供 | 账户 · 复用 · 标识 <br>INFERRED |
| details.address | details | 1 | 114 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| details.amount | details | 1 | 5 | FLOAT | NULLABLE | 未提供 | 金额 <br>INFERRED |
| details.asset | details | 1 | 6 | STRING | NULLABLE | 未提供 | 资产 <br>INFERRED |
| details.asset_balance_changes | details | 1 | 110 | RECORD | REPEATED | 未提供 | 资产 · 余额 · 变动 <br>INFERRED |
| details.asset_balance_changes.amount | details.asset_balance_changes | 2 | 1 | FLOAT | NULLABLE | 未提供 | 金额 <br>INFERRED |
| details.asset_balance_changes.asset_code | details.asset_balance_changes | 2 | 2 | STRING | NULLABLE | 未提供 | 资产 · 代码 <br>INFERRED |
| details.asset_balance_changes.asset_issuer | details.asset_balance_changes | 2 | 3 | STRING | NULLABLE | 未提供 | 资产 · 发行者 <br>INFERRED |
| details.asset_balance_changes.asset_type | details.asset_balance_changes | 2 | 4 | STRING | NULLABLE | 未提供 | 资产 · 类型 <br>INFERRED |
| details.asset_balance_changes.from | details.asset_balance_changes | 2 | 5 | STRING | NULLABLE | 未提供 | 发出方 <br>INFERRED |
| details.asset_balance_changes.to | details.asset_balance_changes | 2 | 6 | STRING | NULLABLE | 未提供 | 接收方 <br>INFERRED |
| details.asset_balance_changes.type | details.asset_balance_changes | 2 | 7 | STRING | NULLABLE | 未提供 | 类型 <br>INFERRED |
| details.asset_code | details | 1 | 7 | STRING | NULLABLE | 未提供 | 资产 · 代码 <br>INFERRED |
| details.asset_id | details | 1 | 9 | INTEGER | NULLABLE | 未提供 | 资产 · 标识 <br>INFERRED |
| details.asset_issuer | details | 1 | 8 | STRING | NULLABLE | 未提供 | 资产 · 发行者 <br>INFERRED |
| details.asset_type | details | 1 | 10 | STRING | NULLABLE | 未提供 | 资产 · 类型 <br>INFERRED |
| details.authorize | details | 1 | 11 | BOOLEAN | NULLABLE | 未提供 | `authorize` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>UNKNOWN |
| details.authorize_to_maintain_liabilities | details | 1 | 79 | BOOLEAN | NULLABLE | 未提供 | authorize · 接收方 · maintain · liabilities（BOOLEAN）；部分术语和业务口径待核验。 <br>INFERRED |
| details.balance_id | details | 1 | 12 | STRING | NULLABLE | 未提供 | 余额 · 标识 <br>INFERRED |
| details.balance_id_strkey | details | 1 | 13 | STRING | NULLABLE | 未提供 | 余额 · 标识 · strkey（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.begin_sponsor | details | 1 | 83 | STRING | NULLABLE | 未提供 | begin · 赞助账户（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.begin_sponsor_muxed | details | 1 | 84 | STRING | NULLABLE | 未提供 | begin · 赞助账户 · 复用（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.begin_sponsor_muxed_id | details | 1 | 85 | STRING | NULLABLE | 未提供 | begin · 赞助账户 · 复用 · 标识（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.bump_to | details | 1 | 78 | STRING | NULLABLE | 未提供 | 提高 · 接收方 <br>INFERRED |
| details.buying_asset_code | details | 1 | 14 | STRING | NULLABLE | 未提供 | 买入 · 资产 · 代码 <br>INFERRED |
| details.buying_asset_id | details | 1 | 16 | INTEGER | NULLABLE | 未提供 | 买入 · 资产 · 标识 <br>INFERRED |
| details.buying_asset_issuer | details | 1 | 15 | STRING | NULLABLE | 未提供 | 买入 · 资产 · 发行者 <br>INFERRED |
| details.buying_asset_type | details | 1 | 17 | STRING | NULLABLE | 未提供 | 买入 · 资产 · 类型 <br>INFERRED |
| details.claimable_balance_id | details | 1 | 18 | STRING | NULLABLE | 未提供 | 可申领 · 余额 · 标识 <br>INFERRED |
| details.claimable_balance_id_strkey | details | 1 | 19 | STRING | NULLABLE | 未提供 | 可申领 · 余额 · 标识 · strkey（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.claimant | details | 1 | 20 | STRING | NULLABLE | 未提供 | 申领者 <br>INFERRED |
| details.claimant_muxed | details | 1 | 21 | STRING | NULLABLE | 未提供 | 申领者 · 复用 <br>INFERRED |
| details.claimant_muxed_id | details | 1 | 22 | STRING | NULLABLE | 未提供 | 申领者 · 复用 · 标识 <br>INFERRED |
| details.claimants | details | 1 | 23 | RECORD | REPEATED | 未提供 | 申领者 <br>INFERRED |
| details.claimants.destination | details.claimants | 2 | 1 | STRING | NULLABLE | 未提供 | 目标 <br>INFERRED |
| details.claimants.predicate | details.claimants | 2 | 2 | RECORD | REPEATED | 未提供 | 条件 <br>INFERRED |
| details.claimants.predicate.abs_before | details.claimants.predicate | 3 | 2 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.claimants.predicate.abs_before_epoch | details.claimants.predicate | 3 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.claimants.predicate.and | details.claimants.predicate | 3 | 5 | RECORD | REPEATED | 未提供 | 逻辑与 <br>INFERRED |
| details.claimants.predicate.and.abs_before | details.claimants.predicate.and | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.claimants.predicate.and.abs_before_epoch | details.claimants.predicate.and | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.claimants.predicate.and.and | details.claimants.predicate.and | 4 | 7 | RECORD | REPEATED | 未提供 | 逻辑与 <br>INFERRED |
| details.claimants.predicate.and.and.abs_before | details.claimants.predicate.and.and | 5 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.claimants.predicate.and.and.abs_before_epoch | details.claimants.predicate.and.and | 5 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.claimants.predicate.and.and.rel_before | details.claimants.predicate.and.and | 5 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.claimants.predicate.and.and.unconditional | details.claimants.predicate.and.and | 5 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.claimants.predicate.and.not | details.claimants.predicate.and | 4 | 5 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| details.claimants.predicate.and.not.abs_before | details.claimants.predicate.and.not | 5 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.claimants.predicate.and.not.abs_before_epoch | details.claimants.predicate.and.not | 5 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.claimants.predicate.and.not.rel_before | details.claimants.predicate.and.not | 5 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.claimants.predicate.and.not.unconditional | details.claimants.predicate.and.not | 5 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.claimants.predicate.and.or | details.claimants.predicate.and | 4 | 6 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| details.claimants.predicate.and.or.abs_before | details.claimants.predicate.and.or | 5 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.claimants.predicate.and.or.abs_before_epoch | details.claimants.predicate.and.or | 5 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.claimants.predicate.and.or.or | details.claimants.predicate.and.or | 5 | 5 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| details.claimants.predicate.and.or.or.abs_before | details.claimants.predicate.and.or.or | 6 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.claimants.predicate.and.or.or.abs_before_epoch | details.claimants.predicate.and.or.or | 6 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.claimants.predicate.and.or.or.rel_before | details.claimants.predicate.and.or.or | 6 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.claimants.predicate.and.or.or.unconditional | details.claimants.predicate.and.or.or | 6 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.claimants.predicate.and.or.rel_before | details.claimants.predicate.and.or | 5 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.claimants.predicate.and.or.unconditional | details.claimants.predicate.and.or | 5 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.claimants.predicate.and.rel_before | details.claimants.predicate.and | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.claimants.predicate.and.unconditional | details.claimants.predicate.and | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.claimants.predicate.not | details.claimants.predicate | 3 | 6 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| details.claimants.predicate.not.abs_before | details.claimants.predicate.not | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.claimants.predicate.not.abs_before_epoch | details.claimants.predicate.not | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.claimants.predicate.not.and | details.claimants.predicate.not | 4 | 5 | RECORD | REPEATED | 未提供 | 逻辑与 <br>INFERRED |
| details.claimants.predicate.not.and.abs_before | details.claimants.predicate.not.and | 5 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.claimants.predicate.not.and.abs_before_epoch | details.claimants.predicate.not.and | 5 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.claimants.predicate.not.and.rel_before | details.claimants.predicate.not.and | 5 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.claimants.predicate.not.and.unconditional | details.claimants.predicate.not.and | 5 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.claimants.predicate.not.not | details.claimants.predicate.not | 4 | 7 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| details.claimants.predicate.not.not.abs_before | details.claimants.predicate.not.not | 5 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.claimants.predicate.not.not.abs_before_epoch | details.claimants.predicate.not.not | 5 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.claimants.predicate.not.not.rel_before | details.claimants.predicate.not.not | 5 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.claimants.predicate.not.not.unconditional | details.claimants.predicate.not.not | 5 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.claimants.predicate.not.or | details.claimants.predicate.not | 4 | 6 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| details.claimants.predicate.not.or.abs_before | details.claimants.predicate.not.or | 5 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.claimants.predicate.not.or.abs_before_epoch | details.claimants.predicate.not.or | 5 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.claimants.predicate.not.or.rel_before | details.claimants.predicate.not.or | 5 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.claimants.predicate.not.or.unconditional | details.claimants.predicate.not.or | 5 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.claimants.predicate.not.rel_before | details.claimants.predicate.not | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.claimants.predicate.not.unconditional | details.claimants.predicate.not | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.claimants.predicate.or | details.claimants.predicate | 3 | 7 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| details.claimants.predicate.or.abs_before | details.claimants.predicate.or | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.claimants.predicate.or.abs_before_epoch | details.claimants.predicate.or | 4 | 3 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.claimants.predicate.or.and | details.claimants.predicate.or | 4 | 7 | RECORD | REPEATED | 未提供 | 逻辑与 <br>INFERRED |
| details.claimants.predicate.or.and.abs_before | details.claimants.predicate.or.and | 5 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.claimants.predicate.or.and.abs_before_epoch | details.claimants.predicate.or.and | 5 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.claimants.predicate.or.and.not | details.claimants.predicate.or.and | 5 | 5 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| details.claimants.predicate.or.and.not.abs_before | details.claimants.predicate.or.and.not | 6 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.claimants.predicate.or.and.not.abs_before_epoch | details.claimants.predicate.or.and.not | 6 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.claimants.predicate.or.and.not.rel_before | details.claimants.predicate.or.and.not | 6 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.claimants.predicate.or.and.not.unconditional | details.claimants.predicate.or.and.not | 6 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.claimants.predicate.or.and.rel_before | details.claimants.predicate.or.and | 5 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.claimants.predicate.or.and.unconditional | details.claimants.predicate.or.and | 5 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.claimants.predicate.or.not | details.claimants.predicate.or | 4 | 4 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| details.claimants.predicate.or.not.abs_before | details.claimants.predicate.or.not | 5 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.claimants.predicate.or.not.abs_before_epoch | details.claimants.predicate.or.not | 5 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.claimants.predicate.or.not.rel_before | details.claimants.predicate.or.not | 5 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.claimants.predicate.or.not.unconditional | details.claimants.predicate.or.not | 5 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.claimants.predicate.or.or | details.claimants.predicate.or | 4 | 6 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| details.claimants.predicate.or.or.abs_before | details.claimants.predicate.or.or | 5 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.claimants.predicate.or.or.abs_before_epoch | details.claimants.predicate.or.or | 5 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.claimants.predicate.or.or.rel_before | details.claimants.predicate.or.or | 5 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.claimants.predicate.or.or.unconditional | details.claimants.predicate.or.or | 5 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.claimants.predicate.or.rel_before | details.claimants.predicate.or | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.claimants.predicate.or.unconditional | details.claimants.predicate.or | 4 | 5 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.claimants.predicate.rel_before | details.claimants.predicate | 3 | 3 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.claimants.predicate.unconditional | details.claimants.predicate | 3 | 1 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.clawback_enabled | details | 1 | 80 | BOOLEAN | NULLABLE | 未提供 | `clawback_enabled` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>UNKNOWN |
| details.clear_flags | details | 1 | 75 | INTEGER | REPEATED | 未提供 | clear · 标志位（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| details.clear_flags_s | details | 1 | 76 | STRING | REPEATED | 未提供 | clear · 标志位 · 签名的 s 分量或协议专用字段，见原文（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.contract_code_hash | details | 1 | 118 | STRING | NULLABLE | 未提供 | 合约 · 代码 · 哈希值 <br>INFERRED |
| details.contract_id | details | 1 | 117 | STRING | NULLABLE | 未提供 | 合约标识 <br>INFERRED |
| details.data_account_id | details | 1 | 24 | STRING | NULLABLE | 未提供 | 数据 · 账户 · 标识 <br>INFERRED |
| details.data_name | details | 1 | 25 | STRING | NULLABLE | 未提供 | 数据 · 名称 <br>INFERRED |
| details.destination_min | details | 1 | 77 | STRING | NULLABLE | 未提供 | 目标 · 最小 <br>INFERRED |
| details.extend_to | details | 1 | 116 | INTEGER | NULLABLE | 未提供 | extend · 接收方（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| details.from | details | 1 | 26 | STRING | NULLABLE | 未提供 | 发出方 <br>INFERRED |
| details.from_muxed | details | 1 | 27 | STRING | NULLABLE | 未提供 | 发出方 · 复用 <br>INFERRED |
| details.from_muxed_id | details | 1 | 28 | STRING | NULLABLE | 未提供 | 发出方 · 复用 · 标识 <br>INFERRED |
| details.function | details | 1 | 113 | STRING | NULLABLE | 未提供 | 函数 <br>INFERRED |
| details.funder | details | 1 | 29 | STRING | NULLABLE | 未提供 | `funder` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| details.funder_muxed | details | 1 | 30 | STRING | NULLABLE | 未提供 | funder · 复用（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.funder_muxed_id | details | 1 | 31 | STRING | NULLABLE | 未提供 | funder · 复用 · 标识（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.high_threshold | details | 1 | 32 | INTEGER | NULLABLE | 未提供 | 高 · 阈值 <br>INFERRED |
| details.home_domain | details | 1 | 33 | STRING | NULLABLE | 未提供 | `home_domain` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| details.inflation_dest | details | 1 | 34 | STRING | NULLABLE | 未提供 | `inflation_dest` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| details.into | details | 1 | 35 | STRING | NULLABLE | 未提供 | `into` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| details.into_muxed | details | 1 | 36 | STRING | NULLABLE | 未提供 | into · 复用（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.into_muxed_id | details | 1 | 37 | STRING | NULLABLE | 未提供 | into · 复用 · 标识（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.ledger_key_hash | details | 1 | 119 | STRING | REPEATED | 未提供 | 账本 · 键 · 哈希值 <br>INFERRED |
| details.limit | details | 1 | 38 | FLOAT | NULLABLE | 未提供 | 上限 <br>INFERRED |
| details.liquidity_pool_id | details | 1 | 86 | STRING | NULLABLE | 未提供 | 流动性 · 资金池 · 标识 <br>INFERRED |
| details.liquidity_pool_id_strkey | details | 1 | 87 | STRING | NULLABLE | 未提供 | 流动性 · 资金池 · 标识 · strkey（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.low_threshold | details | 1 | 39 | INTEGER | NULLABLE | 未提供 | 低 · 阈值 <br>INFERRED |
| details.master_key_weight | details | 1 | 40 | INTEGER | NULLABLE | 未提供 | master · 键 · 权重（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| details.max_price | details | 1 | 102 | FLOAT | NULLABLE | 未提供 | 最大 · 价格 <br>INFERRED |
| details.max_price_r | details | 1 | 103 | RECORD | REPEATED | 未提供 | 最大 · 价格 · 签名的 r 分量或协议专用字段，见原文 <br>INFERRED |
| details.max_price_r.d | details.max_price_r | 2 | 1 | INTEGER | NULLABLE | 未提供 | `d` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| details.max_price_r.n | details.max_price_r | 2 | 2 | INTEGER | NULLABLE | 未提供 | `n` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| details.med_threshold | details | 1 | 41 | INTEGER | NULLABLE | 未提供 | med · 阈值（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| details.min_price | details | 1 | 100 | FLOAT | NULLABLE | 未提供 | 最小 · 价格 <br>INFERRED |
| details.min_price_r | details | 1 | 101 | RECORD | REPEATED | 未提供 | 最小 · 价格 · 签名的 r 分量或协议专用字段，见原文 <br>INFERRED |
| details.min_price_r.d | details.min_price_r | 2 | 1 | INTEGER | NULLABLE | 未提供 | `d` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| details.min_price_r.n | details.min_price_r | 2 | 2 | INTEGER | NULLABLE | 未提供 | `n` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| details.name | details | 1 | 42 | STRING | NULLABLE | 未提供 | 名称 <br>INFERRED |
| details.offer_id | details | 1 | 43 | INTEGER | NULLABLE | 未提供 | 委托单 · 标识 <br>INFERRED |
| details.parameters | details | 1 | 111 | RECORD | REPEATED | 未提供 | `parameters` 字段（RECORD，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| details.parameters.type | details.parameters | 2 | 1 | STRING | NULLABLE | 未提供 | 类型 <br>INFERRED |
| details.parameters.value | details.parameters | 2 | 2 | STRING | NULLABLE | 未提供 | 值 <br>INFERRED |
| details.parameters_decoded | details | 1 | 112 | RECORD | REPEATED | 未提供 | parameters · 已解码（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| details.parameters_decoded.type | details.parameters_decoded | 2 | 1 | STRING | NULLABLE | 未提供 | 类型 <br>INFERRED |
| details.parameters_decoded.value | details.parameters_decoded | 2 | 2 | STRING | NULLABLE | 未提供 | 值 <br>INFERRED |
| details.parameters_json | details | 1 | 120 | JSON | NULLABLE | 未提供 | parameters · JSON（JSON）；部分术语和业务口径待核验。 <br>INFERRED |
| details.parameters_json_decoded | details | 1 | 121 | JSON | NULLABLE | 未提供 | parameters · JSON · 已解码（JSON）；部分术语和业务口径待核验。 <br>INFERRED |
| details.path | details | 1 | 44 | RECORD | REPEATED | 未提供 | `path` 字段（RECORD，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| details.path.asset_code | details.path | 2 | 1 | STRING | NULLABLE | 未提供 | 资产 · 代码 <br>INFERRED |
| details.path.asset_issuer | details.path | 2 | 2 | STRING | NULLABLE | 未提供 | 资产 · 发行者 <br>INFERRED |
| details.path.asset_type | details.path | 2 | 3 | STRING | NULLABLE | 未提供 | 资产 · 类型 <br>INFERRED |
| details.price | details | 1 | 45 | FLOAT | NULLABLE | 未提供 | 价格 <br>INFERRED |
| details.price_r | details | 1 | 46 | RECORD | NULLABLE | 未提供 | 价格 · 签名的 r 分量或协议专用字段，见原文 <br>INFERRED |
| details.price_r.d | details.price_r | 2 | 1 | INTEGER | NULLABLE | 未提供 | `d` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| details.price_r.n | details.price_r | 2 | 2 | INTEGER | NULLABLE | 未提供 | `n` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| details.reserve_a_asset_code | details | 1 | 89 | STRING | NULLABLE | 未提供 | reserve · a · 资产 · 代码（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.reserve_a_asset_id | details | 1 | 91 | INTEGER | NULLABLE | 未提供 | reserve · a · 资产 · 标识（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| details.reserve_a_asset_issuer | details | 1 | 90 | STRING | NULLABLE | 未提供 | reserve · a · 资产 · 发行者（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.reserve_a_asset_type | details | 1 | 88 | STRING | NULLABLE | 未提供 | reserve · a · 资产 · 类型（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.reserve_a_deposit_amount | details | 1 | 93 | FLOAT | NULLABLE | 未提供 | reserve · a · 存入 · 金额（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| details.reserve_a_max_amount | details | 1 | 92 | FLOAT | NULLABLE | 未提供 | reserve · a · 最大 · 金额（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| details.reserve_a_min_amount | details | 1 | 105 | FLOAT | NULLABLE | 未提供 | reserve · a · 最小 · 金额（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| details.reserve_a_withdraw_amount | details | 1 | 106 | FLOAT | NULLABLE | 未提供 | reserve · a · withdraw · 金额（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| details.reserve_b_asset_code | details | 1 | 95 | STRING | NULLABLE | 未提供 | reserve · b · 资产 · 代码（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.reserve_b_asset_id | details | 1 | 97 | INTEGER | NULLABLE | 未提供 | reserve · b · 资产 · 标识（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| details.reserve_b_asset_issuer | details | 1 | 96 | STRING | NULLABLE | 未提供 | reserve · b · 资产 · 发行者（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.reserve_b_asset_type | details | 1 | 94 | STRING | NULLABLE | 未提供 | reserve · b · 资产 · 类型（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.reserve_b_deposit_amount | details | 1 | 99 | FLOAT | NULLABLE | 未提供 | reserve · b · 存入 · 金额（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| details.reserve_b_max_amount | details | 1 | 98 | FLOAT | NULLABLE | 未提供 | reserve · b · 最大 · 金额（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| details.reserve_b_min_amount | details | 1 | 107 | FLOAT | NULLABLE | 未提供 | reserve · b · 最小 · 金额（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| details.reserve_b_withdraw_amount | details | 1 | 108 | FLOAT | NULLABLE | 未提供 | reserve · b · withdraw · 金额（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| details.selling_asset_code | details | 1 | 47 | STRING | NULLABLE | 未提供 | 卖出 · 资产 · 代码 <br>INFERRED |
| details.selling_asset_id | details | 1 | 49 | INTEGER | NULLABLE | 未提供 | 卖出 · 资产 · 标识 <br>INFERRED |
| details.selling_asset_issuer | details | 1 | 48 | STRING | NULLABLE | 未提供 | 卖出 · 资产 · 发行者 <br>INFERRED |
| details.selling_asset_type | details | 1 | 50 | STRING | NULLABLE | 未提供 | 卖出 · 资产 · 类型 <br>INFERRED |
| details.set_flags | details | 1 | 51 | INTEGER | REPEATED | 未提供 | set · 标志位（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| details.set_flags_s | details | 1 | 52 | STRING | REPEATED | 未提供 | set · 标志位 · 签名的 s 分量或协议专用字段，见原文（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.shares | details | 1 | 109 | FLOAT | NULLABLE | 未提供 | `shares` 字段（FLOAT，单值）；中文业务含义待核验。 <br>UNKNOWN |
| details.shares_received | details | 1 | 104 | FLOAT | NULLABLE | 未提供 | `shares_received` 字段（FLOAT，单值）；中文业务含义待核验。 <br>UNKNOWN |
| details.signer_account_id | details | 1 | 53 | STRING | NULLABLE | 未提供 | 签名方 · 账户 · 标识 <br>INFERRED |
| details.signer_key | details | 1 | 54 | STRING | NULLABLE | 未提供 | 签名方 · 键 <br>INFERRED |
| details.signer_weight | details | 1 | 55 | INTEGER | NULLABLE | 未提供 | 签名方 · 权重 <br>INFERRED |
| details.source_amount | details | 1 | 56 | FLOAT | NULLABLE | 未提供 | 来源 · 金额 <br>INFERRED |
| details.source_asset_code | details | 1 | 57 | STRING | NULLABLE | 未提供 | 来源 · 资产 · 代码 <br>INFERRED |
| details.source_asset_id | details | 1 | 59 | INTEGER | NULLABLE | 未提供 | 来源 · 资产 · 标识 <br>INFERRED |
| details.source_asset_issuer | details | 1 | 58 | STRING | NULLABLE | 未提供 | 来源 · 资产 · 发行者 <br>INFERRED |
| details.source_asset_type | details | 1 | 60 | STRING | NULLABLE | 未提供 | 来源 · 资产 · 类型 <br>INFERRED |
| details.source_max | details | 1 | 61 | FLOAT | NULLABLE | 未提供 | 来源 · 最大 <br>INFERRED |
| details.sponsor | details | 1 | 81 | STRING | NULLABLE | 未提供 | 赞助账户 <br>INFERRED |
| details.sponsored_id | details | 1 | 82 | STRING | NULLABLE | 未提供 | 受赞助 · 标识 <br>INFERRED |
| details.starting_balance | details | 1 | 62 | FLOAT | NULLABLE | 未提供 | starting · 余额（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| details.to | details | 1 | 63 | STRING | NULLABLE | 未提供 | 接收方 <br>INFERRED |
| details.to_muxed | details | 1 | 64 | STRING | NULLABLE | 未提供 | 接收方 · 复用 <br>INFERRED |
| details.to_muxed_id | details | 1 | 65 | STRING | NULLABLE | 未提供 | 接收方 · 复用 · 标识 <br>INFERRED |
| details.trustee | details | 1 | 66 | STRING | NULLABLE | 未提供 | `trustee` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| details.trustee_muxed | details | 1 | 67 | STRING | NULLABLE | 未提供 | trustee · 复用（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.trustee_muxed_id | details | 1 | 68 | STRING | NULLABLE | 未提供 | trustee · 复用 · 标识（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.trustline_account_id | details | 1 | 69 | STRING | NULLABLE | 未提供 | 信任线 · 账户 · 标识 <br>INFERRED |
| details.trustline_asset | details | 1 | 70 | STRING | NULLABLE | 未提供 | 信任线 · 资产 <br>INFERRED |
| details.trustor | details | 1 | 71 | STRING | NULLABLE | 未提供 | `trustor` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| details.trustor_muxed | details | 1 | 72 | STRING | NULLABLE | 未提供 | trustor · 复用（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.trustor_muxed_id | details | 1 | 73 | STRING | NULLABLE | 未提供 | trustor · 复用 · 标识（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.type | details | 1 | 115 | STRING | NULLABLE | 未提供 | 类型 <br>INFERRED |
| details.value | details | 1 | 74 | STRING | NULLABLE | 未提供 | 值 <br>INFERRED |
| details_json | — | 0 | 16 | JSON | NULLABLE | 未提供 | details · JSON（JSON）；部分术语和业务口径待核验。 <br>INFERRED |
| id | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 标识 <br>INFERRED |
| ledger_sequence | — | 0 | 15 | INTEGER | NULLABLE | 未提供 | 账本序列号 <br>INFERRED |
| operation_result_code | — | 0 | 13 | STRING | NULLABLE | 未提供 | 操作 · 结果 · 代码 <br>INFERRED |
| operation_trace_code | — | 0 | 14 | STRING | NULLABLE | 未提供 | 操作 · 执行轨迹 · 代码 <br>INFERRED |
| source_account | — | 0 | 3 | STRING | NULLABLE | 未提供 | 来源 · 账户 <br>INFERRED |
| source_account_muxed | — | 0 | 4 | STRING | NULLABLE | 未提供 | 来源 · 账户 · 复用 <br>INFERRED |
| transaction_id | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 交易 · 标识 <br>INFERRED |
| type | — | 0 | 6 | INTEGER | NULLABLE | 未提供 | 类型 <br>INFERRED |
| type_string | — | 0 | 7 | STRING | NULLABLE | 未提供 | 类型 · 字符串 <br>INFERRED |

#### history_trades

<!-- atlas-table "crypto-stellar.crypto_stellar.history_trades" -->

`TABLE` · 粒度 Stellar 账本关闭历史中的成交记录；业务唯一键仍待核验。（文档支持 https://developers.stellar.org/docs/data/analytics/hubble/developer-guide/scheduling-and-orchestration/getting-started）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / ledger_closed_at / MONTH。 分区过滤 —。 聚簇 selling_asset_id, buying_asset_id, trade_type。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| batch_id | — | 0 | 20 | STRING | NULLABLE | String representation of the run id for a given DAG in Airflow. Takes the form of "scheduled__&lt;batch_end_date&gt;-&lt;dag_alias&gt;". Batch ids are unique to the batch and help with monitoring and rerun capabilities | 批次 · 标识 <br>PUBLISHER_METADATA |
| batch_insert_ts | — | 0 | 22 | TIMESTAMP | NULLABLE | The timestamp in UTC when a batch of records was inserted into the database. This field can help identify if a batch executed in real time or as part of a backfill. The timestamp should not be used during ad hoc analysis and is useful for data engineering purposes. | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| batch_run_date | — | 0 | 21 | DATETIME | NULLABLE | The start date for the batch interval. When taken with the date in the batch_id, the date represents the interval of ledgers processed. The batch run date can be seen as a proxy of closed_at for a ledger. | 批任务运行日期 <br>PUBLISHER_METADATA |
| buying_account_address | — | 0 | 10 | STRING | NULLABLE | The account address of the buying party | 买入 · 账户 · 地址 <br>PUBLISHER_METADATA |
| buying_amount | — | 0 | 15 | FLOAT | NULLABLE | The amount of purchased asset that was moved from the seller account into the buying account, reported in terms of the bought asset. | 买入 · 金额 <br>PUBLISHER_METADATA |
| buying_asset_code | — | 0 | 11 | STRING | NULLABLE | The 4 or 12 character code of the bought asset within a trade | 买入 · 资产 · 代码 <br>PUBLISHER_METADATA |
| buying_asset_id | — | 0 | 14 | INTEGER | NULLABLE | Unique identifier for the asset code, type and issuer combination. This is not a primary key on the table | 买入 · 资产 · 标识 <br>PUBLISHER_METADATA |
| buying_asset_issuer | — | 0 | 12 | STRING | NULLABLE | The account address of the original asset issuer for the bought asset within a trade | 买入 · 资产 · 发行者 <br>PUBLISHER_METADATA |
| buying_asset_type | — | 0 | 13 | STRING | NULLABLE | The identifier for type of asset code used for the bought asset within the trade | 买入 · 资产 · 类型 <br>PUBLISHER_METADATA |
| buying_offer_id | — | 0 | 19 | INTEGER | NULLABLE | The offer ID in the orderbook of the buying offer. If this offer was immediately and fully consumed, this will be a synthetic ID. | 买入 · 委托单 · 标识 <br>PUBLISHER_METADATA |
| closed_at | — | 0 | 29 | TIMESTAMP | NULLABLE | Timestamp in UTC when this ledger closed and committed to the network. Ledgers are expected to close ~every 5 seconds | 关闭时间 <br>PUBLISHER_METADATA |
| closed_at_ms | — | 0 | 30 | TIMESTAMP | NULLABLE | Ledger close time in milliseconds since the Unix epoch | 已关闭 · 发生时间 · 毫秒 <br>PUBLISHER_METADATA |
| history_operation_id | — | 0 | 1 | INTEGER | NULLABLE | The operation id associated with the executed trade. The total amount traded in an operation can be broken up into multiple smaller trades spread across multiple orders by multiple parties | history · 操作 · 标识（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| ledger_closed_at | — | 0 | 3 | TIMESTAMP | NULLABLE | The timestamp in UTC when the ledger with this trade was closed. | 账本 · 已关闭 · 发生时间 <br>PUBLISHER_METADATA |
| liquidity_pool_fee | — | 0 | 24 | INTEGER | NULLABLE | The percentage fee (in basis points) of the total fee collected by the liquidity pool for executing the trade. | 流动性 · 资金池 · 手续费 <br>PUBLISHER_METADATA |
| order | — | 0 | 2 | INTEGER | NULLABLE | The sequential number assigned the portion of a trade that is executed within a operation. The history_operation_id and order number together represent a unique trade segment. | `order` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| price_d | — | 0 | 17 | INTEGER | NULLABLE | The price ratio of the sold asset: bought asset. When taken with price_n, the price can be calculated by price_n/price_d | 价格分母 <br>PUBLISHER_METADATA |
| price_n | — | 0 | 16 | INTEGER | NULLABLE | The price ratio of the sold asset: bought asset. When taken with price_d, the price can be calculated by price_n/price_d | 价格分子 <br>PUBLISHER_METADATA |
| rounding_slippage | — | 0 | 26 | INTEGER | NULLABLE | Applies to liquidity pool trades only. With fractional amounts of an asset traded, the network must round a fraction to the nearest whole number. This can cause the trade to "slip" price by a percentage compared with the original offer. Rounding slippage reports the percentage that dust trades slip before executing. | `rounding_slippage` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| seller_is_exact | — | 0 | 27 | BOOLEAN | NULLABLE | Indicates whether the buying or selling party trade was impacted by rounding slippage. If true, the buyer was impacted. If false, the seller was impacted | 卖方 · 是否 · exact（BOOLEAN）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| selling_account_address | — | 0 | 4 | STRING | NULLABLE | The account address of the selling party | 卖出 · 账户 · 地址 <br>PUBLISHER_METADATA |
| selling_amount | — | 0 | 9 | FLOAT | NULLABLE | The amount of sold asset that was moved from the seller account to the buyer account, reported in terms of the sold amount | 卖出 · 金额 <br>PUBLISHER_METADATA |
| selling_asset_code | — | 0 | 5 | STRING | NULLABLE | The 4 or 12 character code of the sold asset within a trade | 卖出 · 资产 · 代码 <br>PUBLISHER_METADATA |
| selling_asset_id | — | 0 | 8 | INTEGER | NULLABLE | Unique identifier for the asset code, type and issuer combination. This is not a primary key on the table | 卖出 · 资产 · 标识 <br>PUBLISHER_METADATA |
| selling_asset_issuer | — | 0 | 6 | STRING | NULLABLE | The account address of the original asset issuer for the sold asset within a trade | 卖出 · 资产 · 发行者 <br>PUBLISHER_METADATA |
| selling_asset_type | — | 0 | 7 | STRING | NULLABLE | The identifier for type of asset code used for the sold asset within the trade | 卖出 · 资产 · 类型 <br>PUBLISHER_METADATA |
| selling_liquidity_pool_id | — | 0 | 23 | STRING | NULLABLE | The unique identifier for a liquidity pool if the trade was executed against a liquidity pool instead of the orderbook | 卖出 · 流动性 · 资金池 · 标识 <br>PUBLISHER_METADATA |
| selling_liquidity_pool_id_strkey | — | 0 | 28 | STRING | NULLABLE | The unique strkey identifier for a liquidity pool if the trade was executed against a liquidity pool instead of the orderbook | 卖出 · 流动性 · 资金池 · 标识 · strkey（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| selling_offer_id | — | 0 | 18 | INTEGER | NULLABLE | The offer ID in the orderbook of the selling offer. If this offer was immediately and fully consumed, this will be a synthetic ID. | 卖出 · 委托单 · 标识 <br>PUBLISHER_METADATA |
| trade_type | — | 0 | 25 | INTEGER | NULLABLE | Indicates whether the trade was executed against the orderbook (decentralized exchange) or liquidity pool. | 成交 · 类型 <br>PUBLISHER_METADATA |

#### history_trades_v2

<!-- atlas-table "crypto-stellar.crypto_stellar.history_trades_v2" -->

`TABLE` · 粒度 Stellar 账本关闭历史中的成交记录；业务唯一键仍待核验。（文档支持 https://developers.stellar.org/docs/data/analytics/hubble/developer-guide/scheduling-and-orchestration/getting-started）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / closed_at / DAY。 分区过滤 —。 聚簇 selling_asset_id, buying_asset_id, trade_type。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| batch_id | — | 0 | 20 | STRING | NULLABLE | 未提供 | 批次 · 标识 <br>INFERRED |
| batch_insert_ts | — | 0 | 22 | TIMESTAMP | NULLABLE | 未提供 | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>INFERRED |
| batch_run_date | — | 0 | 21 | DATETIME | NULLABLE | 未提供 | 批任务运行日期 <br>INFERRED |
| buying_account_address | — | 0 | 10 | STRING | NULLABLE | 未提供 | 买入 · 账户 · 地址 <br>INFERRED |
| buying_amount | — | 0 | 15 | FLOAT | NULLABLE | 未提供 | 买入 · 金额 <br>INFERRED |
| buying_asset_code | — | 0 | 11 | STRING | NULLABLE | 未提供 | 买入 · 资产 · 代码 <br>INFERRED |
| buying_asset_id | — | 0 | 14 | INTEGER | NULLABLE | 未提供 | 买入 · 资产 · 标识 <br>INFERRED |
| buying_asset_issuer | — | 0 | 12 | STRING | NULLABLE | 未提供 | 买入 · 资产 · 发行者 <br>INFERRED |
| buying_asset_type | — | 0 | 13 | STRING | NULLABLE | 未提供 | 买入 · 资产 · 类型 <br>INFERRED |
| buying_offer_id | — | 0 | 19 | INTEGER | NULLABLE | 未提供 | 买入 · 委托单 · 标识 <br>INFERRED |
| closed_at | — | 0 | 29 | TIMESTAMP | NULLABLE | 未提供 | 关闭时间 <br>INFERRED |
| closed_at_ms | — | 0 | 30 | TIMESTAMP | NULLABLE | 未提供 | 已关闭 · 发生时间 · 毫秒 <br>INFERRED |
| history_operation_id | — | 0 | 1 | INTEGER | NULLABLE | 未提供 | history · 操作 · 标识（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| ledger_closed_at | — | 0 | 3 | TIMESTAMP | NULLABLE | 未提供 | 账本 · 已关闭 · 发生时间 <br>INFERRED |
| liquidity_pool_fee | — | 0 | 24 | INTEGER | NULLABLE | 未提供 | 流动性 · 资金池 · 手续费 <br>INFERRED |
| order | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | `order` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| price_d | — | 0 | 17 | INTEGER | NULLABLE | 未提供 | 价格分母 <br>INFERRED |
| price_n | — | 0 | 16 | INTEGER | NULLABLE | 未提供 | 价格分子 <br>INFERRED |
| rounding_slippage | — | 0 | 26 | INTEGER | NULLABLE | 未提供 | `rounding_slippage` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| seller_is_exact | — | 0 | 27 | BOOLEAN | NULLABLE | 未提供 | 卖方 · 是否 · exact（BOOLEAN）；部分术语和业务口径待核验。 <br>INFERRED |
| selling_account_address | — | 0 | 4 | STRING | NULLABLE | 未提供 | 卖出 · 账户 · 地址 <br>INFERRED |
| selling_amount | — | 0 | 9 | FLOAT | NULLABLE | 未提供 | 卖出 · 金额 <br>INFERRED |
| selling_asset_code | — | 0 | 5 | STRING | NULLABLE | 未提供 | 卖出 · 资产 · 代码 <br>INFERRED |
| selling_asset_id | — | 0 | 8 | INTEGER | NULLABLE | 未提供 | 卖出 · 资产 · 标识 <br>INFERRED |
| selling_asset_issuer | — | 0 | 6 | STRING | NULLABLE | 未提供 | 卖出 · 资产 · 发行者 <br>INFERRED |
| selling_asset_type | — | 0 | 7 | STRING | NULLABLE | 未提供 | 卖出 · 资产 · 类型 <br>INFERRED |
| selling_liquidity_pool_id | — | 0 | 23 | STRING | NULLABLE | 未提供 | 卖出 · 流动性 · 资金池 · 标识 <br>INFERRED |
| selling_liquidity_pool_id_strkey | — | 0 | 28 | STRING | NULLABLE | 未提供 | 卖出 · 流动性 · 资金池 · 标识 · strkey（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| selling_offer_id | — | 0 | 18 | INTEGER | NULLABLE | 未提供 | 卖出 · 委托单 · 标识 <br>INFERRED |
| trade_type | — | 0 | 25 | INTEGER | NULLABLE | 未提供 | 成交 · 类型 <br>INFERRED |

#### history_transactions

<!-- atlas-table "crypto-stellar.crypto_stellar.history_transactions" -->

`TABLE` · 粒度 交易（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / batch_run_date / MONTH。 分区过滤 —。 聚簇 account, ledger_sequence, successful。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| account | — | 0 | 4 | STRING | NULLABLE | The account address that originates the transaction. | 账户 <br>PUBLISHER_METADATA |
| account_muxed | — | 0 | 17 | STRING | NULLABLE | If the user has defined multiplexed (muxed) accounts, the account exists "virtually" under a traditional Stellar account address. | 账户 · 复用 <br>PUBLISHER_METADATA |
| account_sequence | — | 0 | 5 | INTEGER | NULLABLE | The source account's sequence number that this transaction consumed. Sequence numbers can only be used once and help maintain atomicity and idempotency on the network. | 账户 · 序号 <br>PUBLISHER_METADATA |
| batch_id | — | 0 | 19 | STRING | NULLABLE | String representation of the run id for a given DAG in Airflow. Takes the form of "scheduled__&lt;batch_end_date&gt;-&lt;dag_alias&gt;". Batch ids are unique to the batch and help with monitoring and rerun capabilities | 批次 · 标识 <br>PUBLISHER_METADATA |
| batch_insert_ts | — | 0 | 21 | TIMESTAMP | NULLABLE | The timestamp in UTC when a batch of records was inserted into the database. This field can help identify if a batch executed in real time or as part of a backfill. The timestamp should not be used during ad hoc analysis and is useful for data engineering purposes. | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| batch_run_date | — | 0 | 20 | DATETIME | NULLABLE | The start date for the batch interval. When taken with the date in the batch_id, the date represents the interval of ledgers processed. The batch run date can be seen as a proxy of closed_at for a ledger. | 批任务运行日期 <br>PUBLISHER_METADATA |
| closed_at | — | 0 | 35 | TIMESTAMP | NULLABLE | Timestamp in UTC when this ledger closed and committed to the network. Ledgers are expected to close ~every 5 seconds | 关闭时间 <br>PUBLISHER_METADATA |
| closed_at_ms | — | 0 | 36 | TIMESTAMP | NULLABLE | Ledger close time in milliseconds since the Unix epoch | 已关闭 · 发生时间 · 毫秒 <br>PUBLISHER_METADATA |
| created_at | — | 0 | 8 | TIMESTAMP | NULLABLE | The date the transaction was created. | 创建时间 <br>PUBLISHER_METADATA |
| extra_signers | — | 0 | 30 | STRING | REPEATED | An array of up to two additional signers that must have corresponding signatures for this transaction to be valid | 额外 · signers（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| fee_account | — | 0 | 15 | STRING | NULLABLE | An account that is not the originating source account for a transaction is allowed to pay transaction fees on behalf of the source account. | 手续费 · 账户 <br>PUBLISHER_METADATA |
| fee_account_muxed | — | 0 | 18 | STRING | NULLABLE | If the fee account that sponsors fee is a multiplexed account, the virtual address will be listed here | 手续费 · 账户 · 复用 <br>PUBLISHER_METADATA |
| fee_charged | — | 0 | 13 | INTEGER | NULLABLE | The net total fee (in stroops) actually deducted from the account after all refunds. This is what the submitter ultimately pays. For Classic transactions, fee_charged is the inclusion fee. For Soroban transactions, `fee_charged = inclusion_fee_charged + non_refundable_resource_fee_charged + refundable_resource_fee_charged -  resource_fee_refund`. | 实际收取的手续费 <br>PUBLISHER_METADATA |
| id | — | 0 | 1 | INTEGER | NULLABLE | A unique identifier for this transaction. | 标识 <br>PUBLISHER_METADATA |
| inclusion_fee_bid | — | 0 | 38 | INTEGER | NULLABLE | The maximum the submitter is willing to pay to be included in the ledger (i.e., to compete for ledger space). This is the "tip" to get prioritized during surge pricing. Soroban transactions only. | inclusion · 手续费 · bid（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| inclusion_fee_charged | — | 0 | 39 | INTEGER | NULLABLE | The inclusion fee actually charged. During normal conditions this is 100 stroops for a transaction and 200 for a fee-bump transaction. In surge pricing, this is the lowest amount needed for the transaction to make it into the ledger (as long as it is within the ceiling of the inclusion fee bid). Soroban transactions only. | inclusion · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| inner_transaction_hash | — | 0 | 14 | STRING | NULLABLE | A transaction hash of a transaction wrapped with its signatures for fee-bump transactions | 内部 · 交易 · 哈希值 <br>PUBLISHER_METADATA |
| ledger_bounds | — | 0 | 22 | STRING | NULLABLE | A transaction precondition that can be set to determine valid conditions for a transaction to be submitted to the network. | 账本 · bounds（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| ledger_sequence | — | 0 | 3 | INTEGER | NULLABLE | The sequence number of this ledger. It represents the order of the ledger within the Stellar blockchain. Each ledger has a unique sequence number that increments with every new ledger, ensuring that ledgers are processed in the correct order. | 账本序列号 <br>PUBLISHER_METADATA |
| max_fee | — | 0 | 6 | INTEGER | NULLABLE | The maximum total fee (in stroops) the inner transaction is willing to pay. For non-fee-bump Soroban transactions, this is the ceiling. For fee-bump transactions, this is superseded by new_max_fee. For Classic transactions, this is the maximum the submitter will pay for inclusion. | 最大 · 手续费 <br>PUBLISHER_METADATA |
| memo | — | 0 | 10 | STRING | NULLABLE | An optional freeform field that attaches a memo to a transaction | 附言 <br>PUBLISHER_METADATA |
| memo_type | — | 0 | 9 | STRING | NULLABLE | The type of memo. | 附言 · 类型 <br>PUBLISHER_METADATA |
| min_account_sequence | — | 0 | 23 | INTEGER | NULLABLE | A transaction precondition that can be set to determine valid conditions for a transaction to be submitted to the network. | 最小 · 账户 · 序号 <br>PUBLISHER_METADATA |
| min_account_sequence_age | — | 0 | 24 | INTEGER | NULLABLE | A transaction precondition that can be set to determine valid conditions for a transaction to be submitted to the network. | 最小 · 账户 · 序号 · age（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| min_account_sequence_ledger_gap | — | 0 | 25 | INTEGER | NULLABLE | A transaction precondition that can be set to determine valid conditions for a transaction to be submitted to the network. | 最小 · 账户 · 序号 · 账本 · gap（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| new_max_fee | — | 0 | 16 | INTEGER | NULLABLE | The maximum total fee (in stroops) the fee-bump transaction is willing to pay. Only populated on fee-bump transactions. This is the actual ceiling used by the network, superseding max_fee. NULL if not a fee bump. | new · 最大 · 手续费（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| non_refundable_resource_fee_charged | — | 0 | 41 | INTEGER | NULLABLE | The resource fee for non-refundable resources: CPU instructions, read bytes, write bytes, and bandwidth (tx size). Charged based on what was declared in the envelope, regardless of whether the transaction succeeds or fails. From SorobanTransactionMetaExtV1 in tx metadata. | non · refundable · 资源 · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| operation_count | — | 0 | 7 | INTEGER | NULLABLE | The number of operations contained within this transaction. | 操作 · 数量 <br>PUBLISHER_METADATA |
| refundable_fee | — | 0 | 47 | INTEGER | NULLABLE | 未提供 | refundable · 手续费（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| refundable_resource_fee_charged | — | 0 | 42 | INTEGER | NULLABLE | The resource fee for refundable resources: rent, events, and return value. Charged based on actual usage after execution. Will be 0 for failed transactions since refundable resources are only consumed on success. From SorobanTransactionMetaExtV1 in tx metadata. | refundable · 资源 · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| rent_fee_charged | — | 0 | 43 | INTEGER | NULLABLE | The portion of refundable_resource_fee_charged that went to ledger entry TTL extensions (rent). The remainder (refundable_resource_fee_charged - rent_fee_charged) covers events and return value fees. From SorobanTransactionMetaExtV1 in tx metadata. | rent · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| resource_fee | — | 0 | 31 | INTEGER | NULLABLE | The portion of the total fee budget allocated to pay for Soroban resource consumption (CPU, reads, writes, rent, events, etc.). This is a pre-execution budget, not what is actually charged -- the actual cost will be &lt;= this amount. Only populated for Soroban transactions (resource_fee &gt; 0). | 资源 · 手续费 <br>PUBLISHER_METADATA |
| resource_fee_refund | — | 0 | 40 | INTEGER | NULLABLE | Represents the unused portion of resource_fee returned to the account after execution. resource_fee is charged from the source account before the transaction is executed, and then refunded resource_fee_refund based on the actual usage. | 资源 · 手续费 · refund（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_resources_archived_entries | — | 0 | 45 | INTEGER | REPEATED | Positions in the transaction's Soroban footprint of the ledger entries that had been archived and were automatically restored by this transaction (Protocol 23 automatic restoration). Empty when nothing was restored. | Soroban · resources · archived · entries（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_resources_disk_read_bytes | — | 0 | 44 | INTEGER | NULLABLE | Number of bytes the transaction read from disk. Since Protocol 23 only disk reads are metered for fees, while reads of live in-memory Soroban state are free, so this is the fee-bearing subset of `soroban_resources_read_bytes`. | Soroban · resources · disk · 读取 · 字节（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_resources_instructions | — | 0 | 32 | INTEGER | NULLABLE | Number of CPU instructions the transaction uses | Soroban · resources · 指令（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_resources_read_bytes | — | 0 | 33 | INTEGER | NULLABLE | Number of bytes read by the transaction | Soroban · resources · 读取 · 字节（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_resources_write_bytes | — | 0 | 34 | INTEGER | NULLABLE | Number of bytes read by the transaction | Soroban · resources · 写入 · 字节（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| successful | — | 0 | 12 | BOOLEAN | NULLABLE | Indicates if this transaction was successful or not | `successful` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| time_bounds | — | 0 | 11 | STRING | NULLABLE | A transaction precondition that can be set to determine when a transaction is valid. The user can set a lower and upper timebound, defined as a UNIX timestamp when the transaction can be executed. | 时间 · bounds（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| transaction_hash | — | 0 | 2 | STRING | NULLABLE | A hex-encoded SHA-256 hash of this transaction's XDR-encoded form. | 交易哈希 <br>PUBLISHER_METADATA |
| transaction_result_code | — | 0 | 37 | STRING | NULLABLE | The detailed result code that outlines why a transaction failed. This code is only useful for failed transactions. The full list of domain values can be found &#91;here&#93;(https://pkg.go.dev/github.com/stellar/go/xdr#TransactionResultCode). | 交易 · 结果 · 代码 <br>PUBLISHER_METADATA |
| tx_envelope | — | 0 | 26 | STRING | NULLABLE | A base-64 encoded XDR blob of the tx envelope (transaction and its signatures) | 交易 · 信封 <br>PUBLISHER_METADATA |
| tx_fee_meta | — | 0 | 29 | STRING | NULLABLE | A base-64 encoded XDR blob of the tx fee meta | 交易 · 手续费 · meta（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| tx_meta | — | 0 | 28 | STRING | NULLABLE | A base-64 encoded XDR blob of the tx meta | 交易 · meta（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| tx_result | — | 0 | 27 | STRING | NULLABLE | A base-64 encoded XDR blob of the tx result | 交易 · 结果 <br>PUBLISHER_METADATA |
| tx_signers | — | 0 | 46 | STRING | REPEATED | 未提供 | 交易 · signers（STRING）；部分术语和业务口径待核验。 <br>INFERRED |

#### history_transactions_v2

<!-- atlas-table "crypto-stellar.crypto_stellar.history_transactions_v2" -->

`TABLE` · 粒度 包含 ledger_sequence、transaction_hash 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / closed_at / DAY。 分区过滤 —。 聚簇 account, ledger_sequence, successful。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| account | — | 0 | 4 | STRING | NULLABLE | 未提供 | 账户 <br>INFERRED |
| account_muxed | — | 0 | 17 | STRING | NULLABLE | 未提供 | 账户 · 复用 <br>INFERRED |
| account_sequence | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 账户 · 序号 <br>INFERRED |
| batch_id | — | 0 | 19 | STRING | NULLABLE | 未提供 | 批次 · 标识 <br>INFERRED |
| batch_insert_ts | — | 0 | 21 | TIMESTAMP | NULLABLE | 未提供 | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>INFERRED |
| batch_run_date | — | 0 | 20 | DATETIME | NULLABLE | 未提供 | 批任务运行日期 <br>INFERRED |
| closed_at | — | 0 | 35 | TIMESTAMP | NULLABLE | 未提供 | 关闭时间 <br>INFERRED |
| closed_at_ms | — | 0 | 36 | TIMESTAMP | NULLABLE | 未提供 | 已关闭 · 发生时间 · 毫秒 <br>INFERRED |
| created_at | — | 0 | 8 | TIMESTAMP | NULLABLE | 未提供 | 创建时间 <br>INFERRED |
| extra_signers | — | 0 | 30 | STRING | REPEATED | 未提供 | 额外 · signers（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| fee_account | — | 0 | 15 | STRING | NULLABLE | 未提供 | 手续费 · 账户 <br>INFERRED |
| fee_account_muxed | — | 0 | 18 | STRING | NULLABLE | 未提供 | 手续费 · 账户 · 复用 <br>INFERRED |
| fee_charged | — | 0 | 13 | INTEGER | NULLABLE | 未提供 | 实际收取的手续费 <br>INFERRED |
| id | — | 0 | 1 | INTEGER | NULLABLE | 未提供 | 标识 <br>INFERRED |
| inclusion_fee_bid | — | 0 | 38 | INTEGER | NULLABLE | 未提供 | inclusion · 手续费 · bid（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| inclusion_fee_charged | — | 0 | 39 | INTEGER | NULLABLE | 未提供 | inclusion · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| inner_transaction_hash | — | 0 | 14 | STRING | NULLABLE | 未提供 | 内部 · 交易 · 哈希值 <br>INFERRED |
| ledger_bounds | — | 0 | 22 | STRING | NULLABLE | 未提供 | 账本 · bounds（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| ledger_sequence | — | 0 | 3 | INTEGER | NULLABLE | 未提供 | 账本序列号 <br>INFERRED |
| max_fee | — | 0 | 6 | INTEGER | NULLABLE | 未提供 | 最大 · 手续费 <br>INFERRED |
| memo | — | 0 | 10 | STRING | NULLABLE | 未提供 | 附言 <br>INFERRED |
| memo_type | — | 0 | 9 | STRING | NULLABLE | 未提供 | 附言 · 类型 <br>INFERRED |
| min_account_sequence | — | 0 | 23 | INTEGER | NULLABLE | 未提供 | 最小 · 账户 · 序号 <br>INFERRED |
| min_account_sequence_age | — | 0 | 24 | INTEGER | NULLABLE | 未提供 | 最小 · 账户 · 序号 · age（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| min_account_sequence_ledger_gap | — | 0 | 25 | INTEGER | NULLABLE | 未提供 | 最小 · 账户 · 序号 · 账本 · gap（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| new_max_fee | — | 0 | 16 | INTEGER | NULLABLE | 未提供 | new · 最大 · 手续费（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| non_refundable_resource_fee_charged | — | 0 | 41 | INTEGER | NULLABLE | 未提供 | non · refundable · 资源 · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| operation_count | — | 0 | 7 | INTEGER | NULLABLE | 未提供 | 操作 · 数量 <br>INFERRED |
| refundable_resource_fee_charged | — | 0 | 42 | INTEGER | NULLABLE | 未提供 | refundable · 资源 · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| rent_fee_charged | — | 0 | 43 | INTEGER | NULLABLE | 未提供 | rent · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| resource_fee | — | 0 | 31 | INTEGER | NULLABLE | 未提供 | 资源 · 手续费 <br>INFERRED |
| resource_fee_refund | — | 0 | 40 | INTEGER | NULLABLE | 未提供 | 资源 · 手续费 · refund（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| soroban_resources_archived_entries | — | 0 | 45 | INTEGER | REPEATED | 未提供 | Soroban · resources · archived · entries（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| soroban_resources_disk_read_bytes | — | 0 | 44 | INTEGER | NULLABLE | 未提供 | Soroban · resources · disk · 读取 · 字节（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| soroban_resources_instructions | — | 0 | 32 | INTEGER | NULLABLE | 未提供 | Soroban · resources · 指令（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| soroban_resources_read_bytes | — | 0 | 33 | INTEGER | NULLABLE | 未提供 | Soroban · resources · 读取 · 字节（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| soroban_resources_write_bytes | — | 0 | 34 | INTEGER | NULLABLE | 未提供 | Soroban · resources · 写入 · 字节（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| successful | — | 0 | 12 | BOOLEAN | NULLABLE | 未提供 | `successful` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>UNKNOWN |
| time_bounds | — | 0 | 11 | STRING | NULLABLE | 未提供 | 时间 · bounds（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| transaction_hash | — | 0 | 2 | STRING | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |
| transaction_result_code | — | 0 | 37 | STRING | NULLABLE | 未提供 | 交易 · 结果 · 代码 <br>INFERRED |
| tx_envelope | — | 0 | 26 | STRING | NULLABLE | 未提供 | 交易 · 信封 <br>INFERRED |
| tx_fee_meta | — | 0 | 29 | STRING | NULLABLE | 未提供 | 交易 · 手续费 · meta（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| tx_meta | — | 0 | 28 | STRING | NULLABLE | 未提供 | 交易 · meta（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| tx_result | — | 0 | 27 | STRING | NULLABLE | 未提供 | 交易 · 结果 <br>INFERRED |
| tx_signers | — | 0 | 46 | STRING | REPEATED | 未提供 | 交易 · signers（STRING）；部分术语和业务口径待核验。 <br>INFERRED |

#### liquidity_pools

<!-- atlas-table "crypto-stellar.crypto_stellar.liquidity_pools" -->

`TABLE` · 粒度 包含 ledger_sequence 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / batch_run_date / MONTH。 分区过滤 —。 聚簇 liquidity_pool_id, asset_a_id, asset_b_id, last_modified_ledger。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| asset_a_amount | — | 0 | 10 | FLOAT | NULLABLE | The raw number of tokens locked in the pool for one of the two asset pairs in the liquidity pool. | 资产 · a · 金额（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| asset_a_code | — | 0 | 7 | STRING | NULLABLE | The 4 or 12 character code of the sold asset within a trade | 资产 · a · 代码（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| asset_a_id | — | 0 | 9 | INTEGER | NULLABLE | The Farm Hash encoding of the Asset Code + Asset Issuer and Asset Type for one of the asset pairs in a liquidity pool. | 资产 · a · 标识（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| asset_a_issuer | — | 0 | 8 | STRING | NULLABLE | The account address of the original asset issuer for the sold asset within a trade | 资产 · a · 发行者（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| asset_a_type | — | 0 | 6 | STRING | NULLABLE | The identifier for type of asset code used for the sold asset within the trade | 资产 · a · 类型（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| asset_b_amount | — | 0 | 15 | FLOAT | NULLABLE | The raw number of tokens locked in the pool for one of the two asset pairs in the liquidity pool. | 资产 · b · 金额（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| asset_b_code | — | 0 | 12 | STRING | NULLABLE | The 4 or 12 character code of the sold asset within a trade | 资产 · b · 代码（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| asset_b_id | — | 0 | 14 | INTEGER | NULLABLE | The Farm Hash encoding of the Asset Code + Asset Issuer and Asset Type for the corresponding asset in the liquidity pool. | 资产 · b · 标识（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| asset_b_issuer | — | 0 | 13 | STRING | NULLABLE | The account address of the original asset issuer for the sold asset within a trade | 资产 · b · 发行者（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| asset_b_type | — | 0 | 11 | STRING | NULLABLE | The identifier for type of asset code used for the sold asset within the trade | 资产 · b · 类型（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| batch_id | — | 0 | 19 | STRING | NULLABLE | String representation of the run id for a given DAG in Airflow. Takes the form of "scheduled__&lt;batch_end_date&gt;-&lt;dag_alias&gt;". Batch ids are unique to the batch and help with monitoring and rerun capabilities | 批次 · 标识 <br>PUBLISHER_METADATA |
| batch_insert_ts | — | 0 | 21 | TIMESTAMP | NULLABLE | The timestamp in UTC when a batch of records was inserted into the database. This field can help identify if a batch executed in real time or as part of a backfill. The timestamp should not be used during ad hoc analysis and is useful for data engineering purposes. | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| batch_run_date | — | 0 | 20 | DATETIME | NULLABLE | The start date for the batch interval. When taken with the date in the batch_id, the date represents the interval of ledgers processed. The batch run date can be seen as a proxy of closed_at for a ledger. | 批任务运行日期 <br>PUBLISHER_METADATA |
| closed_at | — | 0 | 22 | TIMESTAMP | NULLABLE | Timestamp in UTC when this ledger closed and committed to the network. Ledgers are expected to close ~every 5 seconds | 关闭时间 <br>PUBLISHER_METADATA |
| closed_at_ms | — | 0 | 23 | TIMESTAMP | NULLABLE | Ledger close time in milliseconds since the Unix epoch | 已关闭 · 发生时间 · 毫秒 <br>PUBLISHER_METADATA |
| deleted | — | 0 | 18 | BOOLEAN | NULLABLE | Indicates whether the ledger entry (account, claimable balance, trust line, offer, liquidity pool) has been deleted or not. Once an entry is deleted, it cannot be recovered. | `deleted` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| fee | — | 0 | 3 | INTEGER | NULLABLE | The number of basis points charged as a percentage of the trade in order to complete the transaction. The fees earned on all trades are divided amongst pool shareholders and distributed as an incentive to keep money in the pools | 手续费 <br>PUBLISHER_METADATA |
| last_modified_ledger | — | 0 | 16 | INTEGER | NULLABLE | The ledger sequence number when the ledger entry was last modified. Deletions do not count as a modification and will report the prior modification sequence number | 最近一次 · modified · 账本（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| ledger_entry_change | — | 0 | 17 | INTEGER | NULLABLE | Code that describes the ledger entry change type that was applied to the ledger entry. | 账本 · 条目 · 变动 <br>PUBLISHER_METADATA |
| ledger_sequence | — | 0 | 24 | INTEGER | NULLABLE | The sequence number of this ledger. It represents the order of the ledger within the Stellar blockchain. Each ledger has a unique sequence number that increments with every new ledger, ensuring that ledgers are processed in the correct order. | 账本序列号 <br>PUBLISHER_METADATA |
| liquidity_pool_id | — | 0 | 1 | STRING | NULLABLE | Unique identifier for a liquidity pool. There cannot be duplicate pools for the same asset pair. Once a pool has been created for the asset pair, another cannot be created. | 流动性 · 资金池 · 标识 <br>PUBLISHER_METADATA |
| liquidity_pool_id_strkey | — | 0 | 25 | STRING | NULLABLE | The liquidity pool identifier encoded as a strkey, a base32 string starting with `L`. This is the form Horizon and the SDKs use; `liquidity_pool_id` holds the same identifier as hex. | 流动性 · 资金池 · 标识 · strkey（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| pool_share_count | — | 0 | 5 | FLOAT | NULLABLE | Participation in a liquidity pool is represented by a pool share. | 资金池 · share · 数量（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| trustline_count | — | 0 | 4 | INTEGER | NULLABLE | Total number of accounts with trustlines authorized to the pool. To create a trustline, an account must trust both base assets before trusting a pool with the asset pair. | 信任线 · 数量 <br>PUBLISHER_METADATA |
| type | — | 0 | 2 | STRING | NULLABLE | The mechanism that calculates pricing and division of shares for the pool. With the initial AMM rollout, the only type of liquidity pool allowed to be created is a constant product pool. | 类型 <br>PUBLISHER_METADATA |

#### liquidity_pools_v2

<!-- atlas-table "crypto-stellar.crypto_stellar.liquidity_pools_v2" -->

`TABLE` · 粒度 包含 ledger_sequence 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / closed_at / DAY。 分区过滤 —。 聚簇 liquidity_pool_id, asset_a_id, asset_b_id。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| asset_a_amount | — | 0 | 10 | FLOAT | NULLABLE | 未提供 | 资产 · a · 金额（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| asset_a_code | — | 0 | 7 | STRING | NULLABLE | 未提供 | 资产 · a · 代码（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| asset_a_id | — | 0 | 9 | INTEGER | NULLABLE | 未提供 | 资产 · a · 标识（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| asset_a_issuer | — | 0 | 8 | STRING | NULLABLE | 未提供 | 资产 · a · 发行者（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| asset_a_type | — | 0 | 6 | STRING | NULLABLE | 未提供 | 资产 · a · 类型（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| asset_b_amount | — | 0 | 15 | FLOAT | NULLABLE | 未提供 | 资产 · b · 金额（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| asset_b_code | — | 0 | 12 | STRING | NULLABLE | 未提供 | 资产 · b · 代码（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| asset_b_id | — | 0 | 14 | INTEGER | NULLABLE | 未提供 | 资产 · b · 标识（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| asset_b_issuer | — | 0 | 13 | STRING | NULLABLE | 未提供 | 资产 · b · 发行者（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| asset_b_type | — | 0 | 11 | STRING | NULLABLE | 未提供 | 资产 · b · 类型（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| batch_id | — | 0 | 19 | STRING | NULLABLE | 未提供 | 批次 · 标识 <br>INFERRED |
| batch_insert_ts | — | 0 | 21 | TIMESTAMP | NULLABLE | 未提供 | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>INFERRED |
| batch_run_date | — | 0 | 20 | DATETIME | NULLABLE | 未提供 | 批任务运行日期 <br>INFERRED |
| closed_at | — | 0 | 22 | TIMESTAMP | NULLABLE | 未提供 | 关闭时间 <br>INFERRED |
| closed_at_ms | — | 0 | 23 | TIMESTAMP | NULLABLE | 未提供 | 已关闭 · 发生时间 · 毫秒 <br>INFERRED |
| deleted | — | 0 | 18 | BOOLEAN | NULLABLE | 未提供 | `deleted` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>UNKNOWN |
| fee | — | 0 | 3 | INTEGER | NULLABLE | 未提供 | 手续费 <br>INFERRED |
| last_modified_ledger | — | 0 | 16 | INTEGER | NULLABLE | 未提供 | 最近一次 · modified · 账本（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| ledger_entry_change | — | 0 | 17 | INTEGER | NULLABLE | 未提供 | 账本 · 条目 · 变动 <br>INFERRED |
| ledger_sequence | — | 0 | 24 | INTEGER | NULLABLE | 未提供 | 账本序列号 <br>INFERRED |
| liquidity_pool_id | — | 0 | 1 | STRING | NULLABLE | 未提供 | 流动性 · 资金池 · 标识 <br>INFERRED |
| liquidity_pool_id_strkey | — | 0 | 25 | STRING | NULLABLE | 未提供 | 流动性 · 资金池 · 标识 · strkey（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| pool_share_count | — | 0 | 5 | FLOAT | NULLABLE | 未提供 | 资金池 · share · 数量（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| trustline_count | — | 0 | 4 | INTEGER | NULLABLE | 未提供 | 信任线 · 数量 <br>INFERRED |
| type | — | 0 | 2 | STRING | NULLABLE | 未提供 | 类型 <br>INFERRED |

#### offers

<!-- atlas-table "crypto-stellar.crypto_stellar.offers" -->

`TABLE` · 粒度 包含 ledger_sequence 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / batch_run_date / MONTH。 分区过滤 —。 聚簇 selling_asset_id, buying_asset_id, last_modified_ledger。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| amount | — | 0 | 11 | FLOAT | NULLABLE | The raw number of units of an asset. Precision for an amount is 10^-7 of the asset token. For example, XLM is scaled down to a denomination of a **stroop,** where 10,000,000 stroops = 1 XLM. More information about amount precision can be found &#91;here&#93;(https://developers.stellar.org/docs/fundamentals-and-concepts/stellar-data-structures/assets#amount-precision). | 金额 <br>PUBLISHER_METADATA |
| batch_id | — | 0 | 20 | STRING | NULLABLE | String representation of the run id for a given DAG in Airflow. Takes the form of "scheduled__&lt;batch_end_date&gt;-&lt;dag_alias&gt;". Batch ids are unique to the batch and help with monitoring and rerun capabilities | 批次 · 标识 <br>PUBLISHER_METADATA |
| batch_insert_ts | — | 0 | 22 | TIMESTAMP | NULLABLE | The timestamp in UTC when a batch of records was inserted into the database. This field can help identify if a batch executed in real time or as part of a backfill. The timestamp should not be used during ad hoc analysis and is useful for data engineering purposes. | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| batch_run_date | — | 0 | 21 | DATETIME | NULLABLE | The start date for the batch interval. When taken with the date in the batch_id, the date represents the interval of ledgers processed. The batch run date can be seen as a proxy of closed_at for a ledger. | 批任务运行日期 <br>PUBLISHER_METADATA |
| buying_asset_code | — | 0 | 8 | STRING | NULLABLE | The 4 or 12 character code representation of the asset on the network. | 买入 · 资产 · 代码 <br>PUBLISHER_METADATA |
| buying_asset_id | — | 0 | 10 | INTEGER | NULLABLE | Unique identifier for the asset code, type and issuer combination. This is not a primary key on the table | 买入 · 资产 · 标识 <br>PUBLISHER_METADATA |
| buying_asset_issuer | — | 0 | 9 | STRING | NULLABLE | The account address of the original asset issuer that created the asset. | 买入 · 资产 · 发行者 <br>PUBLISHER_METADATA |
| buying_asset_type | — | 0 | 7 | STRING | NULLABLE | The identifier for type of asset code, can be an alphanumeric with 4 characters, 12 characters or the native asset to the network, XLM. | 买入 · 资产 · 类型 <br>PUBLISHER_METADATA |
| closed_at | — | 0 | 23 | TIMESTAMP | NULLABLE | Timestamp in UTC when this ledger closed and committed to the network. Ledgers are expected to close ~every 5 seconds | 关闭时间 <br>PUBLISHER_METADATA |
| closed_at_ms | — | 0 | 24 | TIMESTAMP | NULLABLE | Ledger close time in milliseconds since the Unix epoch | 已关闭 · 发生时间 · 毫秒 <br>PUBLISHER_METADATA |
| deleted | — | 0 | 18 | BOOLEAN | NULLABLE | Indicates whether the ledger entry (account, claimable balance, trust line, offer, liquidity pool) has been deleted or not. Once an entry is deleted, it cannot be recovered. | `deleted` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| flags | — | 0 | 15 | INTEGER | NULLABLE | Denotes the enabling and disabling of certain asset issuer privileges. | 标志位 <br>PUBLISHER_METADATA |
| last_modified_ledger | — | 0 | 16 | INTEGER | NULLABLE | The ledger sequence number when the ledger entry was last modified. Deletions do not count as a modification and will report the prior modification sequence number | 最近一次 · modified · 账本（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| ledger_entry_change | — | 0 | 17 | INTEGER | NULLABLE | Code that describes the ledger entry change type that was applied to the ledger entry. | 账本 · 条目 · 变动 <br>PUBLISHER_METADATA |
| ledger_sequence | — | 0 | 25 | INTEGER | NULLABLE | The sequence number of this ledger. It represents the order of the ledger within the Stellar blockchain. Each ledger has a unique sequence number that increments with every new ledger, ensuring that ledgers are processed in the correct order. | 账本序列号 <br>PUBLISHER_METADATA |
| offer_id | — | 0 | 2 | INTEGER | NULLABLE | The unique identifier for this offer. | 委托单 · 标识 <br>PUBLISHER_METADATA |
| price | — | 0 | 14 | FLOAT | NULLABLE | How many units of buying it takes to get 1 unit of selling. This number is the decimal form of pricen / priced. | 价格 <br>PUBLISHER_METADATA |
| priced | — | 0 | 13 | INTEGER | NULLABLE | The denominator of the precise represenation of the buy and sell price of assets on offer (The sell amount offered). | `priced` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| pricen | — | 0 | 12 | INTEGER | NULLABLE | The numerator of the precise representation of the buy and sell price of assets on offer (The buy amount desired). | `pricen` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| seller_id | — | 0 | 1 | STRING | NULLABLE | The account address that is making this offer. | 卖方 · 标识 <br>PUBLISHER_METADATA |
| selling_asset_code | — | 0 | 4 | STRING | NULLABLE | The 4 or 12 character code representation of the asset on the network. | 卖出 · 资产 · 代码 <br>PUBLISHER_METADATA |
| selling_asset_id | — | 0 | 6 | INTEGER | NULLABLE | Unique identifier for the asset code, type and issuer combination. This is not a primary key on the table | 卖出 · 资产 · 标识 <br>PUBLISHER_METADATA |
| selling_asset_issuer | — | 0 | 5 | STRING | NULLABLE | The account address of the original asset issuer that created the asset. | 卖出 · 资产 · 发行者 <br>PUBLISHER_METADATA |
| selling_asset_type | — | 0 | 3 | STRING | NULLABLE | The identifier for type of asset code, can be an alphanumeric with 4 characters, 12 characters or the native asset to the network, XLM. | 卖出 · 资产 · 类型 <br>PUBLISHER_METADATA |
| sponsor | — | 0 | 19 | STRING | NULLABLE | The account address of the sponsor who is paying the reserves for this ledger entry. | 赞助账户 <br>PUBLISHER_METADATA |

#### offers_v2

<!-- atlas-table "crypto-stellar.crypto_stellar.offers_v2" -->

`TABLE` · 粒度 包含 ledger_sequence 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / closed_at / DAY。 分区过滤 —。 聚簇 selling_asset_id, buying_asset_id。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| amount | — | 0 | 11 | FLOAT | NULLABLE | 未提供 | 金额 <br>INFERRED |
| batch_id | — | 0 | 20 | STRING | NULLABLE | 未提供 | 批次 · 标识 <br>INFERRED |
| batch_insert_ts | — | 0 | 22 | TIMESTAMP | NULLABLE | 未提供 | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>INFERRED |
| batch_run_date | — | 0 | 21 | DATETIME | NULLABLE | 未提供 | 批任务运行日期 <br>INFERRED |
| buying_asset_code | — | 0 | 8 | STRING | NULLABLE | 未提供 | 买入 · 资产 · 代码 <br>INFERRED |
| buying_asset_id | — | 0 | 10 | INTEGER | NULLABLE | 未提供 | 买入 · 资产 · 标识 <br>INFERRED |
| buying_asset_issuer | — | 0 | 9 | STRING | NULLABLE | 未提供 | 买入 · 资产 · 发行者 <br>INFERRED |
| buying_asset_type | — | 0 | 7 | STRING | NULLABLE | 未提供 | 买入 · 资产 · 类型 <br>INFERRED |
| closed_at | — | 0 | 23 | TIMESTAMP | NULLABLE | 未提供 | 关闭时间 <br>INFERRED |
| closed_at_ms | — | 0 | 24 | TIMESTAMP | NULLABLE | 未提供 | 已关闭 · 发生时间 · 毫秒 <br>INFERRED |
| deleted | — | 0 | 18 | BOOLEAN | NULLABLE | 未提供 | `deleted` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>UNKNOWN |
| flags | — | 0 | 15 | INTEGER | NULLABLE | 未提供 | 标志位 <br>INFERRED |
| last_modified_ledger | — | 0 | 16 | INTEGER | NULLABLE | 未提供 | 最近一次 · modified · 账本（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| ledger_entry_change | — | 0 | 17 | INTEGER | NULLABLE | 未提供 | 账本 · 条目 · 变动 <br>INFERRED |
| ledger_sequence | — | 0 | 25 | INTEGER | NULLABLE | 未提供 | 账本序列号 <br>INFERRED |
| offer_id | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 委托单 · 标识 <br>INFERRED |
| price | — | 0 | 14 | FLOAT | NULLABLE | 未提供 | 价格 <br>INFERRED |
| priced | — | 0 | 13 | INTEGER | NULLABLE | 未提供 | `priced` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| pricen | — | 0 | 12 | INTEGER | NULLABLE | 未提供 | `pricen` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| seller_id | — | 0 | 1 | STRING | NULLABLE | 未提供 | 卖方 · 标识 <br>INFERRED |
| selling_asset_code | — | 0 | 4 | STRING | NULLABLE | 未提供 | 卖出 · 资产 · 代码 <br>INFERRED |
| selling_asset_id | — | 0 | 6 | INTEGER | NULLABLE | 未提供 | 卖出 · 资产 · 标识 <br>INFERRED |
| selling_asset_issuer | — | 0 | 5 | STRING | NULLABLE | 未提供 | 卖出 · 资产 · 发行者 <br>INFERRED |
| selling_asset_type | — | 0 | 3 | STRING | NULLABLE | 未提供 | 卖出 · 资产 · 类型 <br>INFERRED |
| sponsor | — | 0 | 19 | STRING | NULLABLE | 未提供 | 赞助账户 <br>INFERRED |

#### restored_key

<!-- atlas-table "crypto-stellar.crypto_stellar.restored_key" -->

`TABLE` · 粒度 包含 ledger_sequence 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / closed_at / MONTH。 分区过滤 —。 聚簇 last_modified_ledger, ledger_key_hash。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| batch_id | — | 0 | 1 | STRING | NULLABLE | String representation of the run id for a given DAG in Airflow. Takes the form of "scheduled__&lt;batch_end_date&gt;-&lt;dag_alias&gt;". Batch ids are unique to the batch and help with monitoring and rerun capabilities | 批次 · 标识 <br>PUBLISHER_METADATA |
| batch_insert_ts | — | 0 | 2 | TIMESTAMP | NULLABLE | The timestamp in UTC when a batch of records was inserted into the database. This field can help identify if a batch executed in real time or as part of a backfill. The timestamp should not be used during ad hoc analysis and is useful for data engineering purposes. | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| batch_run_date | — | 0 | 3 | DATETIME | NULLABLE | The start date for the batch interval. When taken with the date in the batch_id, the date represents the interval of ledgers processed. The batch run date can be seen as a proxy of closed_at for a ledger. | 批任务运行日期 <br>PUBLISHER_METADATA |
| closed_at | — | 0 | 4 | TIMESTAMP | NULLABLE | Timestamp in UTC when this ledger closed and committed to the network. Ledgers are expected to close ~every 5 seconds | 关闭时间 <br>PUBLISHER_METADATA |
| closed_at_ms | — | 0 | 5 | TIMESTAMP | NULLABLE | Ledger close time in milliseconds since the Unix epoch | 已关闭 · 发生时间 · 毫秒 <br>PUBLISHER_METADATA |
| last_modified_ledger | — | 0 | 6 | INTEGER | NULLABLE | The ledger sequence number when the ledger entry was last modified. Deletions do not count as a modification and will report the prior modification sequence number | 最近一次 · modified · 账本（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| ledger_entry_type | — | 0 | 7 | STRING | NULLABLE | The type ledger entry for data stored such as contract data or liquidity pools | 账本 · 条目 · 类型 <br>PUBLISHER_METADATA |
| ledger_key_hash | — | 0 | 8 | STRING | NULLABLE | Either contract_id or contract_code_hash | 账本 · 键 · 哈希值 <br>PUBLISHER_METADATA |
| ledger_sequence | — | 0 | 9 | INTEGER | NULLABLE | The sequence number that corresponds to the individual ledgers. As ledgers are written to the network, the sequence is incremented by 1 | 账本序列号 <br>PUBLISHER_METADATA |

#### restored_key_v2

<!-- atlas-table "crypto-stellar.crypto_stellar.restored_key_v2" -->

`TABLE` · 粒度 包含 ledger_sequence 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / closed_at / DAY。 分区过滤 —。 聚簇 ledger_key_hash。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| batch_id | — | 0 | 1 | STRING | NULLABLE | 未提供 | 批次 · 标识 <br>INFERRED |
| batch_insert_ts | — | 0 | 2 | TIMESTAMP | NULLABLE | 未提供 | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>INFERRED |
| batch_run_date | — | 0 | 3 | DATETIME | NULLABLE | 未提供 | 批任务运行日期 <br>INFERRED |
| closed_at | — | 0 | 4 | TIMESTAMP | NULLABLE | 未提供 | 关闭时间 <br>INFERRED |
| closed_at_ms | — | 0 | 5 | TIMESTAMP | NULLABLE | 未提供 | 已关闭 · 发生时间 · 毫秒 <br>INFERRED |
| last_modified_ledger | — | 0 | 6 | INTEGER | NULLABLE | 未提供 | 最近一次 · modified · 账本（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| ledger_entry_type | — | 0 | 7 | STRING | NULLABLE | 未提供 | 账本 · 条目 · 类型 <br>INFERRED |
| ledger_key_hash | — | 0 | 8 | STRING | NULLABLE | 未提供 | 账本 · 键 · 哈希值 <br>INFERRED |
| ledger_sequence | — | 0 | 9 | INTEGER | NULLABLE | 未提供 | 账本序列号 <br>INFERRED |

#### token_transfers_raw

<!-- atlas-table "crypto-stellar.crypto_stellar.token_transfers_raw" -->

`TABLE` · 粒度 包含 ledger_sequence、operation_id、transaction_hash 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / closed_at / DAY。 分区过滤 —。 聚簇 contract_id, asset。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| amount | — | 0 | 11 | FLOAT | REQUIRED | DEPRECATED, prefer amount_raw. Applies a fixed 7-decimal scale (amount_raw * 0.0000001) to every event regardless of the token's declared decimal precision, so it is incorrect for any non-7-decimal token (off by 10^(7 - real_decimals)). Use amount_raw and scale by the token's declared decimals. | 金额 <br>PUBLISHER_METADATA |
| amount_raw | — | 0 | 12 | STRING | REQUIRED | The raw stroop amount of the asset | 金额 · 原始 <br>PUBLISHER_METADATA |
| asset | — | 0 | 7 | STRING | REQUIRED | The concatentation of asset information into `asset_type:asset_code:asset_issuer` | 资产 <br>PUBLISHER_METADATA |
| asset_code | — | 0 | 9 | STRING | NULLABLE | The 4 or 12 character code representation of the asset on the network. | 资产 · 代码 <br>PUBLISHER_METADATA |
| asset_issuer | — | 0 | 10 | STRING | NULLABLE | The account address of the original asset issuer that created the asset. | 资产 · 发行者 <br>PUBLISHER_METADATA |
| asset_type | — | 0 | 8 | STRING | REQUIRED | The identifier for type of asset code, can be an alphanumeric with 4 characters, 12 characters or the native asset to the network, XLM. | 资产 · 类型 <br>PUBLISHER_METADATA |
| batch_id | — | 0 | 19 | STRING | REQUIRED | String representation of the run id for a given DAG in Airflow. Takes the form of "scheduled__&lt;batch_end_date&gt;-&lt;dag_alias&gt;". Batch ids are unique to the batch and help with monitoring and rerun capabilities | 批次 · 标识 <br>PUBLISHER_METADATA |
| batch_insert_ts | — | 0 | 21 | TIMESTAMP | REQUIRED | The timestamp in UTC when a batch of records was inserted into the database. This field can help identify if a batch executed in real time or as part of a backfill. The timestamp should not be used during ad hoc analysis and is useful for data engineering purposes. | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| batch_run_date | — | 0 | 20 | DATETIME | REQUIRED | The start date for the batch interval. When taken with the date in the batch_id, the date represents the interval of ledgers processed. The batch run date can be seen as a proxy of closed_at for a ledger. | 批任务运行日期 <br>PUBLISHER_METADATA |
| closed_at | — | 0 | 15 | TIMESTAMP | REQUIRED | Timestamp in UTC when this ledger closed and committed to the network. Ledgers are expected to close ~every 5 seconds | 关闭时间 <br>PUBLISHER_METADATA |
| closed_at_ms | — | 0 | 16 | TIMESTAMP | NULLABLE | Ledger close time in milliseconds since the Unix epoch | 已关闭 · 发生时间 · 毫秒 <br>PUBLISHER_METADATA |
| contract_id | — | 0 | 13 | STRING | REQUIRED | Soroban contract id | 合约标识 <br>PUBLISHER_METADATA |
| event_topic | — | 0 | 4 | STRING | REQUIRED | The action type applied to the token. | 事件 · 主题 <br>PUBLISHER_METADATA |
| from | — | 0 | 5 | STRING | NULLABLE | The source address for the token transfer event amount | 发出方 <br>PUBLISHER_METADATA |
| ledger_sequence | — | 0 | 14 | INTEGER | REQUIRED | The sequence number of this ledger. It represents the order of the ledger within the Stellar blockchain. Each ledger has a unique sequence number that increments with every new ledger, ensuring that ledgers are processed in the correct order. | 账本序列号 <br>PUBLISHER_METADATA |
| operation_id | — | 0 | 3 | INTEGER | NULLABLE | A unique identifier for this transaction. | 操作 · 标识 <br>PUBLISHER_METADATA |
| to | — | 0 | 6 | STRING | NULLABLE | The destination address for the token transfer event amount | 接收方 <br>PUBLISHER_METADATA |
| to_muxed | — | 0 | 17 | STRING | NULLABLE | The multiplexed strkey representation of the `to` address. | 接收方 · 复用 <br>PUBLISHER_METADATA |
| to_muxed_id | — | 0 | 18 | STRING | NULLABLE | The multiplexed ID used to generate the multiplexed strkey representation of the `to` address. | 接收方 · 复用 · 标识 <br>PUBLISHER_METADATA |
| transaction_hash | — | 0 | 1 | STRING | REQUIRED | A hex-encoded SHA-256 hash of this transaction's XDR-encoded form. | 交易哈希 <br>PUBLISHER_METADATA |
| transaction_id | — | 0 | 2 | INTEGER | REQUIRED | A unique identifier for this transaction. | 交易 · 标识 <br>PUBLISHER_METADATA |

#### token_transfers_raw_v2

<!-- atlas-table "crypto-stellar.crypto_stellar.token_transfers_raw_v2" -->

`TABLE` · 粒度 包含 ledger_sequence、operation_id、transaction_hash 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / closed_at / DAY。 分区过滤 —。 聚簇 contract_id, asset。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| amount | — | 0 | 11 | FLOAT | REQUIRED | DEPRECATED, prefer amount_raw. Applies a fixed 7-decimal scale (amount_raw * 0.0000001) to every event regardless of the token's declared decimal precision, so it is incorrect for any non-7-decimal token (off by 10^(7 - real_decimals)). Use amount_raw and scale by the token's declared decimals. | 金额 <br>PUBLISHER_METADATA |
| amount_raw | — | 0 | 12 | STRING | REQUIRED | 未提供 | 金额 · 原始 <br>INFERRED |
| asset | — | 0 | 7 | STRING | REQUIRED | 未提供 | 资产 <br>INFERRED |
| asset_code | — | 0 | 9 | STRING | NULLABLE | 未提供 | 资产 · 代码 <br>INFERRED |
| asset_issuer | — | 0 | 10 | STRING | NULLABLE | 未提供 | 资产 · 发行者 <br>INFERRED |
| asset_type | — | 0 | 8 | STRING | REQUIRED | 未提供 | 资产 · 类型 <br>INFERRED |
| batch_id | — | 0 | 19 | STRING | REQUIRED | 未提供 | 批次 · 标识 <br>INFERRED |
| batch_insert_ts | — | 0 | 21 | TIMESTAMP | REQUIRED | 未提供 | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>INFERRED |
| batch_run_date | — | 0 | 20 | DATETIME | REQUIRED | 未提供 | 批任务运行日期 <br>INFERRED |
| closed_at | — | 0 | 15 | TIMESTAMP | REQUIRED | 未提供 | 关闭时间 <br>INFERRED |
| closed_at_ms | — | 0 | 16 | TIMESTAMP | NULLABLE | 未提供 | 已关闭 · 发生时间 · 毫秒 <br>INFERRED |
| contract_id | — | 0 | 13 | STRING | REQUIRED | 未提供 | 合约标识 <br>INFERRED |
| event_topic | — | 0 | 4 | STRING | REQUIRED | 未提供 | 事件 · 主题 <br>INFERRED |
| from | — | 0 | 5 | STRING | NULLABLE | 未提供 | 发出方 <br>INFERRED |
| ledger_sequence | — | 0 | 14 | INTEGER | REQUIRED | 未提供 | 账本序列号 <br>INFERRED |
| operation_id | — | 0 | 3 | INTEGER | NULLABLE | 未提供 | 操作 · 标识 <br>INFERRED |
| to | — | 0 | 6 | STRING | NULLABLE | 未提供 | 接收方 <br>INFERRED |
| to_muxed | — | 0 | 17 | STRING | NULLABLE | 未提供 | 接收方 · 复用 <br>INFERRED |
| to_muxed_id | — | 0 | 18 | STRING | NULLABLE | 未提供 | 接收方 · 复用 · 标识 <br>INFERRED |
| transaction_hash | — | 0 | 1 | STRING | REQUIRED | 未提供 | 交易哈希 <br>INFERRED |
| transaction_id | — | 0 | 2 | INTEGER | REQUIRED | 未提供 | 交易 · 标识 <br>INFERRED |

#### trust_lines

<!-- atlas-table "crypto-stellar.crypto_stellar.trust_lines" -->

`TABLE` · 粒度 包含 ledger_sequence、account_id 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / batch_run_date / MONTH。 分区过滤 —。 聚簇 account_id, asset_id, liquidity_pool_id, last_modified_ledger。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| account_id | — | 0 | 2 | STRING | NULLABLE | The unique identifier of the account. | 账户 · 标识 <br>PUBLISHER_METADATA |
| asset_code | — | 0 | 5 | STRING | NULLABLE | The 4 or 12 character code representation of the asset on the network. | 资产 · 代码 <br>PUBLISHER_METADATA |
| asset_id | — | 0 | 6 | INTEGER | NULLABLE | asset id | 资产 · 标识 <br>PUBLISHER_METADATA |
| asset_issuer | — | 0 | 4 | STRING | NULLABLE | The account address of the original asset issuer that created the asset. | 资产 · 发行者 <br>PUBLISHER_METADATA |
| asset_type | — | 0 | 3 | STRING | NULLABLE | The identifier for type of asset code, can be an alphanumeric with 4 characters, 12 characters or the native asset to the network, XLM. | 资产 · 类型 <br>PUBLISHER_METADATA |
| balance | — | 0 | 8 | FLOAT | NULLABLE | The number of units of an asset held by this account. | 余额 <br>PUBLISHER_METADATA |
| batch_id | — | 0 | 16 | STRING | NULLABLE | String representation of the run id for a given DAG in Airflow. Takes the form of "scheduled__&lt;batch_end_date&gt;-&lt;dag_alias&gt;". Batch ids are unique to the batch and help with monitoring and rerun capabilities | 批次 · 标识 <br>PUBLISHER_METADATA |
| batch_insert_ts | — | 0 | 18 | TIMESTAMP | NULLABLE | The timestamp in UTC when a batch of records was inserted into the database. This field can help identify if a batch executed in real time or as part of a backfill. The timestamp should not be used during ad hoc analysis and is useful for data engineering purposes. | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA · 批次写入数据库的 UTC 时点，与账本关闭时间独立。 [依据](https://bigquery.googleapis.com/bigquery/v2/projects/crypto-stellar/datasets/crypto_stellar/tables/trust_lines) |
| batch_run_date | — | 0 | 17 | DATETIME | NULLABLE | The start date for the batch interval. When taken with the date in the batch_id, the date represents the interval of ledgers processed. The batch run date can be seen as a proxy of closed_at for a ledger. | 批任务运行日期 <br>PUBLISHER_METADATA |
| buying_liabilities | — | 0 | 10 | FLOAT | NULLABLE | The sum of all buy offers owned by this account for XLM only | 买入 · liabilities（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA · 账户持有的 XLM 买单所产生的汇总买入负债。 [依据](https://bigquery.googleapis.com/bigquery/v2/projects/crypto-stellar/datasets/crypto_stellar/tables/trust_lines) |
| closed_at | — | 0 | 20 | TIMESTAMP | NULLABLE | Timestamp in UTC when this ledger closed and committed to the network. Ledgers are expected to close ~every 5 seconds | 关闭时间 <br>PUBLISHER_METADATA |
| closed_at_ms | — | 0 | 21 | TIMESTAMP | NULLABLE | Ledger close time in milliseconds since the Unix epoch | 已关闭 · 发生时间 · 毫秒 <br>PUBLISHER_METADATA |
| deleted | — | 0 | 15 | BOOLEAN | NULLABLE | Indicates whether the ledger entry (account, claimable balance, trust line, offer, liquidity pool) has been deleted or not. Once an entry is deleted, it cannot be recovered. | `deleted` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA · 标志账本条目是否已删除。 [依据](https://bigquery.googleapis.com/bigquery/v2/projects/crypto-stellar/datasets/crypto_stellar/tables/trust_lines) |
| flags | — | 0 | 12 | INTEGER | NULLABLE | Denotes the enabling and disabling of certain asset issuer privileges. | 标志位 <br>PUBLISHER_METADATA |
| last_modified_ledger | — | 0 | 13 | INTEGER | NULLABLE | The ledger sequence number when the ledger entry was last modified. Deletions do not count as a modification and will report the prior modification sequence number | 最近一次 · modified · 账本（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA · 账本条目最后修改时的账本序号。原定义不把删除作为修改。 [依据](https://bigquery.googleapis.com/bigquery/v2/projects/crypto-stellar/datasets/crypto_stellar/tables/trust_lines) |
| ledger_entry_change | — | 0 | 14 | INTEGER | NULLABLE | Code that describes the ledger entry change type that was applied to the ledger entry. | 账本 · 条目 · 变动 <br>PUBLISHER_METADATA |
| ledger_key | — | 0 | 1 | STRING | NULLABLE | The unique ledger key when the trust line state last changed. | 账本键 <br>PUBLISHER_METADATA |
| ledger_sequence | — | 0 | 22 | INTEGER | NULLABLE | The sequence number of this ledger. It represents the order of the ledger within the Stellar blockchain. Each ledger has a unique sequence number that increments with every new ledger, ensuring that ledgers are processed in the correct order. | 账本序列号 <br>PUBLISHER_METADATA |
| liquidity_pool_id | — | 0 | 7 | STRING | NULLABLE | Unique identifier for a liquidity pool. There cannot be duplicate pools for the same asset pair. Once a pool has been created for the asset pair, another cannot be created. | 流动性 · 资金池 · 标识 <br>PUBLISHER_METADATA |
| liquidity_pool_id_strkey | — | 0 | 23 | STRING | NULLABLE | The liquidity pool identifier encoded as a strkey, a base32 string starting with `L`. This is the form Horizon and the SDKs use; `liquidity_pool_id` holds the same identifier as hex. | 流动性 · 资金池 · 标识 · strkey（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| selling_liabilities | — | 0 | 11 | FLOAT | NULLABLE | The sum of all sell offers owned by this account for XLM only | 卖出 · liabilities（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA · 账户持有的 XLM 卖单所产生的汇总卖出负债。 [依据](https://bigquery.googleapis.com/bigquery/v2/projects/crypto-stellar/datasets/crypto_stellar/tables/trust_lines) |
| sponsor | — | 0 | 19 | STRING | NULLABLE | The account address of the sponsor who is paying the reserves for this ledger entry. | 赞助账户 <br>PUBLISHER_METADATA |
| trust_line_limit | — | 0 | 9 | INTEGER | NULLABLE | The maximum amount of this asset that this account is willing to accept. The limit is specified when opening a trust line. | trust · line · 上限（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |

#### trust_lines_v2

<!-- atlas-table "crypto-stellar.crypto_stellar.trust_lines_v2" -->

`TABLE` · 粒度 包含 ledger_sequence、account_id 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / closed_at / DAY。 分区过滤 —。 聚簇 account_id, asset_id, liquidity_pool_id。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| account_id | — | 0 | 2 | STRING | NULLABLE | 未提供 | 账户 · 标识 <br>INFERRED |
| asset_code | — | 0 | 5 | STRING | NULLABLE | 未提供 | 资产 · 代码 <br>INFERRED |
| asset_id | — | 0 | 6 | INTEGER | NULLABLE | 未提供 | 资产 · 标识 <br>INFERRED |
| asset_issuer | — | 0 | 4 | STRING | NULLABLE | 未提供 | 资产 · 发行者 <br>INFERRED |
| asset_type | — | 0 | 3 | STRING | NULLABLE | 未提供 | 资产 · 类型 <br>INFERRED |
| balance | — | 0 | 8 | FLOAT | NULLABLE | 未提供 | 余额 <br>INFERRED |
| batch_id | — | 0 | 16 | STRING | NULLABLE | 未提供 | 批次 · 标识 <br>INFERRED |
| batch_insert_ts | — | 0 | 18 | TIMESTAMP | NULLABLE | 未提供 | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>INFERRED |
| batch_run_date | — | 0 | 17 | DATETIME | NULLABLE | 未提供 | 批任务运行日期 <br>INFERRED |
| buying_liabilities | — | 0 | 10 | FLOAT | NULLABLE | 未提供 | 买入 · liabilities（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| closed_at | — | 0 | 20 | TIMESTAMP | NULLABLE | 未提供 | 关闭时间 <br>INFERRED |
| closed_at_ms | — | 0 | 21 | TIMESTAMP | NULLABLE | 未提供 | 已关闭 · 发生时间 · 毫秒 <br>INFERRED |
| deleted | — | 0 | 15 | BOOLEAN | NULLABLE | 未提供 | `deleted` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>UNKNOWN |
| flags | — | 0 | 12 | INTEGER | NULLABLE | 未提供 | 标志位 <br>INFERRED |
| last_modified_ledger | — | 0 | 13 | INTEGER | NULLABLE | 未提供 | 最近一次 · modified · 账本（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| ledger_entry_change | — | 0 | 14 | INTEGER | NULLABLE | 未提供 | 账本 · 条目 · 变动 <br>INFERRED |
| ledger_key | — | 0 | 1 | STRING | NULLABLE | 未提供 | 账本键 <br>INFERRED |
| ledger_sequence | — | 0 | 22 | INTEGER | NULLABLE | 未提供 | 账本序列号 <br>INFERRED |
| liquidity_pool_id | — | 0 | 7 | STRING | NULLABLE | 未提供 | 流动性 · 资金池 · 标识 <br>INFERRED |
| liquidity_pool_id_strkey | — | 0 | 23 | STRING | NULLABLE | 未提供 | 流动性 · 资金池 · 标识 · strkey（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| selling_liabilities | — | 0 | 11 | FLOAT | NULLABLE | 未提供 | 卖出 · liabilities（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| sponsor | — | 0 | 19 | STRING | NULLABLE | 未提供 | 赞助账户 <br>INFERRED |
| trust_line_limit | — | 0 | 9 | INTEGER | NULLABLE | 未提供 | trust · line · 上限（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |

#### ttl

<!-- atlas-table "crypto-stellar.crypto_stellar.ttl" -->

`TABLE` · 粒度 包含 ledger_sequence 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / closed_at / MONTH。 分区过滤 —。 聚簇 last_modified_ledger, key_hash。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| batch_id | — | 0 | 6 | STRING | NULLABLE | String representation of the run id for a given DAG in Airflow. Takes the form of "scheduled__&lt;batch_end_date&gt;-&lt;dag_alias&gt;". Batch ids are unique to the batch and help with monitoring and rerun capabilities | 批次 · 标识 <br>PUBLISHER_METADATA |
| batch_insert_ts | — | 0 | 8 | TIMESTAMP | NULLABLE | The timestamp in UTC when a batch of records was inserted into the database. This field can help identify if a batch executed in real time or as part of a backfill. The timestamp should not be used during ad hoc analysis and is useful for data engineering purposes. | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| batch_run_date | — | 0 | 7 | DATETIME | NULLABLE | The start date for the batch interval. When taken with the date in the batch_id, the date represents the interval of ledgers processed. The batch run date can be seen as a proxy of closed_at for a ledger. | 批任务运行日期 <br>PUBLISHER_METADATA |
| closed_at | — | 0 | 9 | TIMESTAMP | NULLABLE | Timestamp in UTC when this ledger closed and committed to the network. Ledgers are expected to close ~every 5 seconds | 关闭时间 <br>PUBLISHER_METADATA |
| closed_at_ms | — | 0 | 10 | TIMESTAMP | NULLABLE | Ledger close time in milliseconds since the Unix epoch | 已关闭 · 发生时间 · 毫秒 <br>PUBLISHER_METADATA |
| deleted | — | 0 | 5 | BOOLEAN | NULLABLE | Indicates whether the ledger entry (account, claimable balance, trust line, offer, liquidity pool) has been deleted or not. Once an entry is deleted, it cannot be recovered. | `deleted` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| key_hash | — | 0 | 1 | STRING | NULLABLE | Either contract_id or contract_code_hash | 键 · 哈希值 <br>PUBLISHER_METADATA |
| last_modified_ledger | — | 0 | 3 | INTEGER | NULLABLE | The ledger sequence number when the ledger entry was last modified. Deletions do not count as a modification and will report the prior modification sequence number | 最近一次 · modified · 账本（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| ledger_entry_change | — | 0 | 4 | INTEGER | NULLABLE | Code that describes the ledger entry change type that was applied to the ledger entry. | 账本 · 条目 · 变动 <br>PUBLISHER_METADATA |
| ledger_sequence | — | 0 | 11 | INTEGER | NULLABLE | The sequence number of this ledger. It represents the order of the ledger within the Stellar blockchain. Each ledger has a unique sequence number that increments with every new ledger, ensuring that ledgers are processed in the correct order. | 账本序列号 <br>PUBLISHER_METADATA |
| live_until_ledger_seq | — | 0 | 2 | INTEGER | NULLABLE | Ledger sequence the contract or wasm will live unitl | live · until · 账本 · seq（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |

#### ttl_v2

<!-- atlas-table "crypto-stellar.crypto_stellar.ttl_v2" -->

`TABLE` · 粒度 包含 ledger_sequence 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / closed_at / DAY。 分区过滤 —。 聚簇 key_hash。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| batch_id | — | 0 | 6 | STRING | NULLABLE | 未提供 | 批次 · 标识 <br>INFERRED |
| batch_insert_ts | — | 0 | 8 | TIMESTAMP | NULLABLE | 未提供 | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>INFERRED |
| batch_run_date | — | 0 | 7 | DATETIME | NULLABLE | 未提供 | 批任务运行日期 <br>INFERRED |
| closed_at | — | 0 | 9 | TIMESTAMP | NULLABLE | 未提供 | 关闭时间 <br>INFERRED |
| closed_at_ms | — | 0 | 10 | TIMESTAMP | NULLABLE | 未提供 | 已关闭 · 发生时间 · 毫秒 <br>INFERRED |
| deleted | — | 0 | 5 | BOOLEAN | NULLABLE | 未提供 | `deleted` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>UNKNOWN |
| key_hash | — | 0 | 1 | STRING | NULLABLE | 未提供 | 键 · 哈希值 <br>INFERRED |
| last_modified_ledger | — | 0 | 3 | INTEGER | NULLABLE | 未提供 | 最近一次 · modified · 账本（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| ledger_entry_change | — | 0 | 4 | INTEGER | NULLABLE | 未提供 | 账本 · 条目 · 变动 <br>INFERRED |
| ledger_sequence | — | 0 | 11 | INTEGER | NULLABLE | 未提供 | 账本序列号 <br>INFERRED |
| live_until_ledger_seq | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | live · until · 账本 · seq（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |

### crypto-stellar.crypto_stellar_dbt

<!-- atlas-dataset crypto-stellar.crypto_stellar_dbt 25 782 969 -->

**Mainnet / mainnet** · THIRD_PARTY · UNKNOWN · ACCESSIBLE

采集于 2026-11-26T11:46:55+00:00。位置 US。覆盖范围 —。

用途与来源说明 —。 [发现来源](https://bigquery.googleapis.com/bigquery/v2/projects/crypto-stellar/datasets/crypto_stellar_dbt)

分类依据 Stellar Development Foundation Hubble 项目；Atlas 架构分类；侧链或执行子网按已采集范围标注；仅据 API 可访问性、结构与修订时间，生命周期待确认；公开目录上下文与数据集命名；未单列网络的链历史数据默认主网；项目所有者与发现来源。

[逻辑 ER 图源](../../diagrams/er/crypto-stellar.crypto_stellar_dbt.mmd) · 已采集 25 表、969 字段路径。

#### account_balances__daily_agg

<!-- atlas-table "crypto-stellar.crypto_stellar_dbt.account_balances__daily_agg" -->

`TABLE` · 粒度 包含 account_id 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 Table containing the daily aggregate of account balances.<br><br>For contract tokens, `asset_code` is resolved via `int_asset_metadata`: it coalesces the asset_code from SAC token transfer events with the SEP-41 `symbol` from contract storage metadata. The value is null when a contract publishes neither.。

分区 TIME_UNIT_COLUMN / day / DAY。 分区过滤 —。 聚簇 account_id, contract_id。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| account_id | — | 0 | 2 | STRING | NULLABLE | The unique identifier of the account. | 账户 · 标识 <br>PUBLISHER_METADATA |
| asset_code | — | 0 | 4 | STRING | NULLABLE | The 4 or 12 character code representation of the asset on the network.<br><br>#### Notes:<br><br>Asset codes have no guarantees of uniqueness. The combination of asset code, issuer and type represents a distinct asset.<br><br>For contract tokens, `asset_code` is resolved via `int_asset_metadata` (defined in `stellar-dbt-public`), which coalesces the asset_code from SAC transfer events with the SEP-41 `symbol` from contract storage metadata. The value is null when a contract publishes neither a SAC asset_code nor a SEP-41 `symbol`; recognized assets are enriched upstream in the `recognized_assets` seed, so a null `asset_code` on a contract-token row means the contract publishes no on-chain identifying metadata. | 资产 · 代码 <br>PUBLISHER_METADATA |
| asset_issuer | — | 0 | 5 | STRING | NULLABLE | The account address of the original asset issuer that created the asset. | 资产 · 发行者 <br>PUBLISHER_METADATA |
| asset_type | — | 0 | 3 | STRING | NULLABLE | The identifier for type of asset code, can be an alphanumeric with 4 characters, 12 characters or the native asset to the network, XLM.<br><br>- Required Field<br><br>#### Notes:<br><br>XLM is the native asset to the network. XLM has no asset code or issuer representation and will instead be displayed with an asset type of 'native' | 资产 · 类型 <br>PUBLISHER_METADATA |
| contract_balance | — | 0 | 10 | FLOAT | NULLABLE | The sum of contract balance for a given asset. | 合约 · 余额 <br>PUBLISHER_METADATA |
| contract_id | — | 0 | 6 | STRING | NULLABLE | Soroban contract id | 合约标识 <br>PUBLISHER_METADATA |
| day | — | 0 | 1 | DATE | NULLABLE | Date by which all metrics are aggregated. In the agg_network_stats table, all aggregations are daily. | `day` 字段（DATE，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| liquidity_pool_balance | — | 0 | 7 | FLOAT | NULLABLE | The sum of balances across all liquidity pools for a given asset. | 流动性 · 资金池 · 余额 <br>PUBLISHER_METADATA |
| offer_balance | — | 0 | 8 | FLOAT | NULLABLE | The sum of balances across all selling liabilities(SDEX only) for a given asset. | 委托单 · 余额 <br>PUBLISHER_METADATA |
| trustline_balance | — | 0 | 9 | FLOAT | NULLABLE | The sum of trustline balance for a given asset. | 信任线 · 余额 <br>PUBLISHER_METADATA |

#### account_signers_current

<!-- atlas-table "crypto-stellar.crypto_stellar_dbt.account_signers_current" -->

`TABLE` · 粒度 包含 account_id 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 The `account_signers_current` table is a nightly snapshotted table that represents the current status of all account signers associated with an account. The table returns the latest account entry, which is defined as the highest `last_modified_ledger` per account signer on the Stellar Network. Deleted signers are included in the table. For full state history, please use the `account_signers` table.<br><br>**The `account_signers_current` table is only updated nightly. Intraday ledger state changes are not captured in the table.**<br><br>The `account_signers_current` table may be joined to the `accounts` table in order to find out more information about the originating account. The signers table has a many-to-one relationship with the accounts table, so you should expect multiple records to be returned for each `account_id`.。

分区 — / — / —。 分区过滤 —。 聚簇 account_id。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| account_id | — | 0 | 1 | STRING | NULLABLE | The unique identifier of the account. | 账户 · 标识 <br>PUBLISHER_METADATA |
| airflow_start_ts | — | 0 | 11 | STRING | NULLABLE | The timestamp when the airflow job starts. The airflow job writes data to the<br>bigquery tables. This can be used to know if data was added as backfill. Example; When close_date is old, however airflow_start_ts is recent. | `airflow_start_ts` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| batch_run_date | — | 0 | 10 | DATETIME | NULLABLE | The start date for the batch interval. When taken with the date in the batch_id, the date represents the interval of ledgers processed. The batch run date can be seen as a proxy of closed_at for a ledger. | 批任务运行日期 <br>PUBLISHER_METADATA |
| closed_at | — | 0 | 7 | TIMESTAMP | NULLABLE | Timestamp in UTC when this ledger closed and committed to the network. Ledgers are expected to close ~every 5 seconds | 关闭时间 <br>PUBLISHER_METADATA |
| deleted | — | 0 | 8 | BOOLEAN | NULLABLE | Indicates whether the ledger entry (account, claimable balance, trust line, offer, liquidity pool) has been deleted or not. Once an entry is deleted, it cannot be recovered.<br><br>All state tables maintain history for deleted ledger entries.<br><br>- Required Field | `deleted` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| last_modified_ledger | — | 0 | 5 | INTEGER | NULLABLE | The ledger sequence number when the ledger entry was last modified. Deletions do not count as a modification and will report the prior modification sequence number<br><br>- Natural Key<br>- Cluster Field<br>- Required Field<br><br>#### Notes:<br><br>As an example, if an account updates a signer's weight at sequence 1234 and then decides to delete the signer at 2345, the deleted record will still have a modified sequence of 1234. The `last_modified_ledger` **is not** a proxy for entry deletion time and should not be used in such a manner. Deletion times can be approximated with `batch_run_date`. | 最近一次 · modified · 账本（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| ledger_entry_change | — | 0 | 6 | INTEGER | NULLABLE | Code that describes the ledger entry change type that was applied to the ledger entry.<br><br>- Required Field<br><br>#### Notes:<br><br>Not every ledger entry can be updated, some are only created or deleted. Pay attention to types that are not valid for certain ledger entries.<br><br>&#124; Value &#124; Description          &#124; **Not** Valid For  &#124;<br>&#124; ----- &#124; -------------------- &#124; ------------------ &#124;<br>&#124; 0     &#124; Ledger Entry Created &#124;                    &#124;<br>&#124; 1     &#124; Ledger Entry Updated &#124; claimable balances &#124;<br>&#124; 2     &#124; Ledger Entry Deleted &#124;                    &#124; | 账本 · 条目 · 变动 <br>PUBLISHER_METADATA |
| signer | — | 0 | 2 | STRING | NULLABLE | The address of the account that is allowed to authorize (sign) transactions for another account. This process is called multi-sig.<br><br>- Natural Key<br>- Required Field<br><br>#### Notes:<br><br>For more information on multi-sig, read these &#91;documments&#93;(https://developers.stellar.org/docs/encyclopedia/signatures-and-multisig?q=encyclopedia+signatures+and+multisig) | 签名方 <br>PUBLISHER_METADATA |
| sponsor | — | 0 | 4 | STRING | NULLABLE | The account address of the sponsor who is paying the reserves for this ledger entry.<br><br>The following ledger entry types can be sponsored:<br><br>- accounts<br>- account signers<br>- claimable balances<br>- trust lines<br><br>#### Notes:<br><br>Sponsors of claimable balances are the accounts that created the balance. | 赞助账户 <br>PUBLISHER_METADATA |
| unique_id | — | 0 | 9 | STRING | NULLABLE | Current snapshot tables (tables that end in `*_current`) require a singular, unique identifier so that only records that change are updated. This column is a concatenation of the natural keys to create a unique key. | unique · 标识（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| weight | — | 0 | 3 | FLOAT | NULLABLE | The numeric weight of the signer. All weights on a transaction are added up and used to determine if a transaction meets the threshold requirements to complete the transaction.<br><br>- Natural Key<br><br>#### Notes:<br><br>For example, Account A has a master key weight of 1. If Account A is attempting to submit a payment, but their threshold to complete the transaction is 2, an extra signer with a weight of "1" is required in order to complete the transaction. | 权重 <br>PUBLISHER_METADATA |

#### accounts_current

<!-- atlas-table "crypto-stellar.crypto_stellar_dbt.accounts_current" -->

`TABLE` · 粒度 包含 account_id 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 The `accounts_current` table is a nightly snapshotted table that represents the current state of account ledger entries. The table returns the latest account entry, which is defined as the highest `last_modified_ledger` per account on the Stellar Network. Deleted accounts are included in the table. For full state history, please use the `accounts` table.<br><br>**The `accounts_current` table is only updated nightly. Intraday ledger state changes are not captured in the table.**<br><br>As a reminder, account ledger entries store detailed information for a given account, including current account status, preconditions for transaction authorization, security settings and account balance. The balance reported in the accounts table reflects the account’s XLM balance only. All other asset balances are reported in the `trust_lines` table.。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| account_creation_date | — | 0 | 2 | DATETIME | NULLABLE | The earliest `batch_run_date` on which the account appears in the accounts state history, used as the account's creation date. An account older than the captured history gets the date of the first captured batch. | 账户 · creation · 日期（DATETIME）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| account_id | — | 0 | 1 | STRING | NULLABLE | The unique identifier of the account. | 账户 · 标识 <br>PUBLISHER_METADATA |
| airflow_start_ts | — | 0 | 26 | STRING | NULLABLE | The timestamp when the airflow job starts. The airflow job writes data to the<br>bigquery tables. This can be used to know if data was added as backfill. Example; When close_date is old, however airflow_start_ts is recent. | `airflow_start_ts` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| balance | — | 0 | 4 | FLOAT | NULLABLE | The number of units of XLM held by the account<br><br>- Required Field<br><br>#### Notes:<br><br>The `accounts` table only reports monetary balances for XLM. Any other asset class is reported in the `trust_lines` table. | 余额 <br>PUBLISHER_METADATA |
| batch_run_date | — | 0 | 25 | DATETIME | NULLABLE | The start date for the batch interval. When taken with the date in the batch_id, the date represents the interval of ledgers processed. The batch run date can be seen as a proxy of closed_at for a ledger. | 批任务运行日期 <br>PUBLISHER_METADATA |
| buying_liabilities | — | 0 | 5 | FLOAT | NULLABLE | The sum of all buy offers owned by this account for XLM only<br><br>- Required Field<br><br>#### Notes:<br><br>The `accounts` table only reports monetary balances for XLM. Any other asset class is reported in the `trust_lines` table. For buy offers, the account must hold the amount of asset to complete the transaction | 买入 · liabilities（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| closed_at | — | 0 | 20 | TIMESTAMP | NULLABLE | Timestamp in UTC when this ledger closed and committed to the network. Ledgers are expected to close ~every 5 seconds | 关闭时间 <br>PUBLISHER_METADATA |
| deleted | — | 0 | 21 | BOOLEAN | NULLABLE | Indicates whether the ledger entry (account, claimable balance, trust line, offer, liquidity pool) has been deleted or not. Once an entry is deleted, it cannot be recovered.<br><br>All state tables maintain history for deleted ledger entries.<br><br>- Required Field | `deleted` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| flags | — | 0 | 12 | INTEGER | NULLABLE | Denotes the enabling and disabling of certain asset issuer privileges.<br><br>- Required Field<br><br>#### Notes:<br><br>Flags are set on the issuer accounts for an asset. When user accounts trust an asset, the flags applied to the asset originate from this account. Depending on the state table, flags can have various meanings.<br><br>#### `accounts` and `claimable_balances`:<br><br>&#124; Flag    &#124; Meaning                &#124;<br>&#124;----------&#124;----------------------------&#124;<br>&#124; 0        &#124; None - Default             &#124;<br>&#124; 1        &#124; Auth Required (all trustlines by default are untrusted and require manual trust established)            &#124;<br>&#124; 2        &#124; Auth Revocable (allows trustlines to be revoked if account no longer trusts asset) &#124;<br>&#124; 4        &#124; Auth Immutable (all auth flags are read only when set)         &#124;<br>&#124; 8        &#124; Auth Clawback Enabled (asset can be clawed back from the user) &#124; | 标志位 <br>PUBLISHER_METADATA |
| home_domain | — | 0 | 13 | STRING | NULLABLE | URL of home domain linked to wallet | `home_domain` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| inflation_destination | — | 0 | 11 | STRING | NULLABLE | Deprecated: The account address to receive an inflation payment when they are disbursed on the network.<br><br>#### Notes:<br><br>Inflation was discontinued in 2019 by validator vote. | inflation · 目标（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| last_modified_ledger | — | 0 | 18 | INTEGER | NULLABLE | The ledger sequence number when the ledger entry was last modified. Deletions do not count as a modification and will report the prior modification sequence number<br><br>- Natural Key<br>- Cluster Field<br>- Required Field<br><br>#### Notes:<br><br>As an example, if an account updates a signer's weight at sequence 1234 and then decides to delete the signer at 2345, the deleted record will still have a modified sequence of 1234. The `last_modified_ledger` **is not** a proxy for entry deletion time and should not be used in such a manner. Deletion times can be approximated with `batch_run_date`. | 最近一次 · modified · 账本（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| ledger_entry_change | — | 0 | 19 | INTEGER | NULLABLE | Code that describes the ledger entry change type that was applied to the ledger entry.<br><br>- Required Field<br><br>#### Notes:<br><br>Not every ledger entry can be updated, some are only created or deleted. Pay attention to types that are not valid for certain ledger entries.<br><br>&#124; Value &#124; Description          &#124; **Not** Valid For  &#124;<br>&#124; ----- &#124; -------------------- &#124; ------------------ &#124;<br>&#124; 0     &#124; Ledger Entry Created &#124;                    &#124;<br>&#124; 1     &#124; Ledger Entry Updated &#124; claimable balances &#124;<br>&#124; 2     &#124; Ledger Entry Deleted &#124;                    &#124; | 账本 · 条目 · 变动 <br>PUBLISHER_METADATA |
| master_weight | — | 0 | 14 | INTEGER | NULLABLE | The weight of the master key, which is the private key for this account. If a master key is '0', the account is locked and cannot be used.<br><br>- Required Field<br><br>&#124; Accepted Values        &#124;<br>&#124; ---------------------- &#124;<br>&#124; Integers from 1 to 255 &#124; | master · 权重（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| min_sequence_number | — | 0 | 3 | INTEGER | NULLABLE | The lowest `sequence_number` observed for the account across its state history. A new account's sequence number encodes the ledger it was created in, so this approximates the creation ledger. | 最小 · 序号 · 编号 <br>PUBLISHER_METADATA |
| num_sponsored | — | 0 | 10 | INTEGER | NULLABLE | The number of reserves sponsored for this account (meaning another account is paying for the minimum balance). Sponsored entries do not incur any reserve requirement on the account that owns the entry.<br><br>#### Notes:<br><br>Defaults to 0<br>Accounts, offers, trustlines, data and signers can be optionally sponsored. Claimable Balances must be sponsored. See more information on sponsorship &#91;here&#93;(https://developers.stellar.org/docs/encyclopedia/sponsored-reserves). | 数量或编号 · 受赞助 <br>PUBLISHER_METADATA |
| num_sponsoring | — | 0 | 9 | INTEGER | NULLABLE | The number of reserves sponsored by this account. Entries sponsored by this account incur a reserve requirement.<br><br>#### Notes:<br><br>Defaults to 0<br>Accounts, offers, trustlines, data and signers can be optionally sponsored. Claimable Balances must be sponsored. See more information on sponsorship &#91;here&#93;(https://developers.stellar.org/docs/encyclopedia/sponsored-reserves). | 数量或编号 · 赞助中的 <br>PUBLISHER_METADATA |
| num_subentries | — | 0 | 8 | INTEGER | NULLABLE | The total number of ledger entries connected to this account. Ledger entries include: trustlines, offers, signers, and data entries. (Claimable balances are counted under sponsoring entries, not subentries). Any newly created trustline, offer, signer or data entry will increase the number of subentries by 1. Accounts may have up to 1,000 subentries<br><br>- Required Field<br><br>#### Notes:<br><br>Each entry on a ledger takes up space, which is expensive to store on the blockchain. For each entry, an account is required to hold a &#91;minimum XLM balance&#93;(https://developers.stellar.org/docs/fundamentals-and-concepts/lumens#minimum-balance). The reserve is calculated by (2 + num_subentries - num_sponsoring + num_sponsored) * 0.5XLM | 数量或编号 · subentries（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| selling_liabilities | — | 0 | 6 | FLOAT | NULLABLE | The sum of all sell offers owned by this account for XLM only<br><br>- Required Field<br><br>#### Notes:<br><br>The `accounts` table only reports monetary balances for XLM. Any other asset class is reported in the `trust_lines` table. | 卖出 · liabilities（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| sequence_ledger | — | 0 | 23 | INTEGER | NULLABLE | The unsigned 32-bit ledger number of the sequence number's age.<br><br>#### Notes:<br><br>Reflects the last time an account touched its sequence number. Note that even if the Bump Sequence operation has no effect, eg it does not increase the sequence number, it still counts as a "touch" | 序列号相关账本 <br>PUBLISHER_METADATA |
| sequence_number | — | 0 | 7 | INTEGER | NULLABLE | The account's current sequence number. The sequence number controls operations applied to an account. Operations must submit a unique sequence number that is incremented by 1 in order to apply the operation to the account so that account changes will not collide within a ledger.<br><br>- Natural Key<br>- Required Field | 序列编号 <br>PUBLISHER_METADATA |
| sequence_time | — | 0 | 24 | TIMESTAMP | NULLABLE | The UNIX timestamp of the sequence number's age.<br><br>#### Notes:<br><br>Reflects the last time an account touched its sequence number. Note that even if the Bump Sequence operation has no effect, eg it does not increase the sequence number, it still counts as a "touch" | 序号 · 时间 <br>PUBLISHER_METADATA |
| sponsor | — | 0 | 22 | STRING | NULLABLE | The account address of the sponsor who is paying the reserves for this ledger entry.<br><br>The following ledger entry types can be sponsored:<br><br>- accounts<br>- account signers<br>- claimable balances<br>- trust lines<br><br>#### Notes:<br><br>Sponsors of claimable balances are the accounts that created the balance. | 赞助账户 <br>PUBLISHER_METADATA |
| threshold_high | — | 0 | 17 | INTEGER | NULLABLE | The sum of the weight of all signatures that sign a transaction for the high threshold operation. The weight must exceed the set threshold for the operation to succeed.<br><br>- Required Field<br><br>#### Notes:<br><br>Each operation falls under a specific threshold category: low, medium or high. Thresholds define the level of privilege an operation needs in order to succeed (this is a security measure)<br><br>&#124; Security &#124; Operations                                                                   &#124;<br>&#124; -------- &#124; ---------------------------------------------------------------------------- &#124;<br>&#124; Low      &#124; Allow Trust, Set Trust Line Flags, Bump Sequence and Claim Claimable Balance &#124;<br>&#124; Medium   &#124; Everything Else                                                              &#124;<br>&#124; High     &#124; Account Merge, Set Options                                                   &#124; | 阈值 · 高 <br>PUBLISHER_METADATA |
| threshold_low | — | 0 | 15 | INTEGER | NULLABLE | The sum of the weight of all signatures that sign a transaction for the low threshold operation. The weight must exceed the set threshold for the operation to succeed.<br><br>- Required Field<br><br>#### Notes:<br><br>Each operation falls under a specific threshold category: low, medium or high. Thresholds define the level of privilege an operation needs in order to succeed (this is a security measure)<br><br>&#124; Security &#124; Operations                                                                   &#124;<br>&#124; -------- &#124; ---------------------------------------------------------------------------- &#124;<br>&#124; Low      &#124; Allow Trust, Set Trust Line Flags, Bump Sequence and Claim Claimable Balance &#124;<br>&#124; Medium   &#124; Everything Else                                                              &#124;<br>&#124; High     &#124; Account Merge, Set Options                                                   &#124; | 阈值 · 低 <br>PUBLISHER_METADATA |
| threshold_medium | — | 0 | 16 | INTEGER | NULLABLE | The sum of the weight of all signatures that sign a transaction for the medium threshold operation. The weight must exceed the set threshold for the operation to succeed.<br><br>- Required Field<br><br>#### Notes:<br><br>Each operation falls under a specific threshold category: low, medium or high. Thresholds define the level of privilege an operation needs in order to succeed (this is a security measure)<br><br>&#124; Security &#124; Operations                                                                   &#124;<br>&#124; -------- &#124; ---------------------------------------------------------------------------- &#124;<br>&#124; Low      &#124; Allow Trust, Set Trust Line Flags, Bump Sequence and Claim Claimable Balance &#124;<br>&#124; Medium   &#124; Everything Else                                                              &#124;<br>&#124; High     &#124; Account Merge, Set Options                                                   &#124; | 阈值 · 中 <br>PUBLISHER_METADATA |

#### asset_balances__daily_agg

<!-- atlas-table "crypto-stellar.crypto_stellar_dbt.asset_balances__daily_agg" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 Table containing the daily aggregate of asset balances.<br><br>For contract tokens, `asset_code` is resolved via `int_asset_metadata`: it coalesces the asset_code from SAC token transfer events with the SEP-41 `symbol` from contract storage metadata. The value is null when a contract publishes neither.。

分区 TIME_UNIT_COLUMN / day / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| asset_code | — | 0 | 3 | STRING | NULLABLE | The 4 or 12 character code representation of the asset on the network.<br><br>#### Notes:<br><br>Asset codes have no guarantees of uniqueness. The combination of asset code, issuer and type represents a distinct asset.<br><br>For contract tokens, `asset_code` is resolved via `int_asset_metadata` (defined in `stellar-dbt-public`), which coalesces the asset_code from SAC transfer events with the SEP-41 `symbol` from contract storage metadata. The value is null when a contract publishes neither a SAC asset_code nor a SEP-41 `symbol`; recognized assets are enriched upstream in the `recognized_assets` seed, so a null `asset_code` on a contract-token row means the contract publishes no on-chain identifying metadata. | 资产 · 代码 <br>PUBLISHER_METADATA |
| asset_issuer | — | 0 | 4 | STRING | NULLABLE | The account address of the original asset issuer that created the asset. | 资产 · 发行者 <br>PUBLISHER_METADATA |
| asset_type | — | 0 | 2 | STRING | NULLABLE | The identifier for type of asset code, can be an alphanumeric with 4 characters, 12 characters or the native asset to the network, XLM.<br><br>- Required Field<br><br>#### Notes:<br><br>XLM is the native asset to the network. XLM has no asset code or issuer representation and will instead be displayed with an asset type of 'native' | 资产 · 类型 <br>PUBLISHER_METADATA |
| contract_balance | — | 0 | 9 | FLOAT | NULLABLE | The sum of contract balance for a given asset. | 合约 · 余额 <br>PUBLISHER_METADATA |
| contract_id | — | 0 | 5 | STRING | NULLABLE | Soroban contract id | 合约标识 <br>PUBLISHER_METADATA |
| day | — | 0 | 1 | DATE | NULLABLE | Date by which all metrics are aggregated. In the agg_network_stats table, all aggregations are daily. | `day` 字段（DATE，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| liquidity_pool_balance | — | 0 | 6 | FLOAT | NULLABLE | The sum of balances across all liquidity pools for a given asset. | 流动性 · 资金池 · 余额 <br>PUBLISHER_METADATA |
| offer_balance | — | 0 | 7 | FLOAT | NULLABLE | The sum of balances across all selling liabilities(SDEX only) for a given asset. | 委托单 · 余额 <br>PUBLISHER_METADATA |
| total_accounts_with_contract_balance | — | 0 | 13 | INTEGER | NULLABLE | The count of positive contract balance holders for a given asset. | 总计 · 账户 · with · 合约 · 余额（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| total_accounts_with_liquidity_pool_balance | — | 0 | 10 | INTEGER | NULLABLE | The count of positive liquidity pool balance holders for a given asset. | 总计 · 账户 · with · 流动性 · 资金池 · 余额（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| total_accounts_with_offer_balance | — | 0 | 11 | INTEGER | NULLABLE | The count of positive offer balance holders for a given asset. | 总计 · 账户 · with · 委托单 · 余额（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| total_accounts_with_trustline | — | 0 | 14 | INTEGER | NULLABLE | Number of accounts holding a trustline for the asset on the day, regardless of balance. `total_accounts_with_trustline_balance` counts only the trustlines with a positive balance. | 总计 · 账户 · with · 信任线（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| total_accounts_with_trustline_balance | — | 0 | 12 | INTEGER | NULLABLE | The count of positive trustline balance holders for a given asset. | 总计 · 账户 · with · 信任线 · 余额（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| trustline_balance | — | 0 | 8 | FLOAT | NULLABLE | The sum of trustline balance for a given asset. | 信任线 · 余额 <br>PUBLISHER_METADATA |

#### claimable_balances_current

<!-- atlas-table "crypto-stellar.crypto_stellar_dbt.claimable_balances_current" -->

`TABLE` · 粒度 包含 ledger_sequence 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 The `claimable_balances_current` table is a nightly snapshotted table that represents the current state of claimable balances ledger entries.。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| airflow_start_ts | — | 0 | 16 | STRING | NULLABLE | 未提供 | `airflow_start_ts` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| asset_amount | — | 0 | 6 | FLOAT | NULLABLE | The amount of the asset that can be claimed.<br><br>- Required Field | 资产 · 金额 <br>PUBLISHER_METADATA |
| asset_code | — | 0 | 4 | STRING | NULLABLE | The 4 or 12 character code representation of the asset on the network.<br><br>#### Notes:<br><br>Asset codes have no guarantees of uniqueness. The combination of asset code, issuer and type represents a distinct asset.<br><br>For contract tokens, `asset_code` is resolved via `int_asset_metadata` (defined in `stellar-dbt-public`), which coalesces the asset_code from SAC transfer events with the SEP-41 `symbol` from contract storage metadata. The value is null when a contract publishes neither a SAC asset_code nor a SEP-41 `symbol`; recognized assets are enriched upstream in the `recognized_assets` seed, so a null `asset_code` on a contract-token row means the contract publishes no on-chain identifying metadata. | 资产 · 代码 <br>PUBLISHER_METADATA |
| asset_issuer | — | 0 | 5 | STRING | NULLABLE | The account address of the original asset issuer that created the asset. | 资产 · 发行者 <br>PUBLISHER_METADATA |
| asset_type | — | 0 | 3 | STRING | NULLABLE | The identifier for type of asset code, can be an alphanumeric with 4 characters, 12 characters or the native asset to the network, XLM.<br><br>- Required Field<br><br>#### Notes:<br><br>XLM is the native asset to the network. XLM has no asset code or issuer representation and will instead be displayed with an asset type of 'native' | 资产 · 类型 <br>PUBLISHER_METADATA |
| balance_id | — | 0 | 1 | STRING | NULLABLE | A unique identifier for this claimable balance. The Balance id is a compilation of `Balance Type` + `SHA-256 hash history_operation_id`<br><br>- Natural Key<br>- Cluster Field<br>- Required Field<br><br>#### Notes:<br><br>The Balance Type is fixed at V0, `00000000`. If there is a protocol change that materially impacts the mechanics of claimable balances, the balance type would update to V1. | 余额 · 标识 <br>PUBLISHER_METADATA |
| batch_id | — | 0 | 12 | STRING | NULLABLE | String representation of the run id for a given DAG in Airflow. Takes the form of "scheduled__&lt;batch_end_date&gt;-&lt;dag_alias&gt;". Batch ids are unique to the batch and help with monitoring and rerun capabilities | 批次 · 标识 <br>PUBLISHER_METADATA |
| batch_run_date | — | 0 | 13 | DATETIME | NULLABLE | The start date for the batch interval. When taken with the date in the batch_id, the date represents the interval of ledgers processed. The batch run date can be seen as a proxy of closed_at for a ledger. | 批任务运行日期 <br>PUBLISHER_METADATA |
| claimants | — | 0 | 2 | RECORD | REPEATED | The list of entries which are eligible to claim the balance and preconditions that must be fulfilled to claim.<br><br>- Required Field<br><br>#### Notes:<br><br>Multiple accounts can be specified in the claimants record, including the account of the balance creator. | 申领者 <br>PUBLISHER_METADATA |
| claimants.destination | claimants | 1 | 1 | STRING | NULLABLE | 未提供 | 目标 <br>INFERRED |
| claimants.predicate | claimants | 1 | 2 | RECORD | REPEATED | 未提供 | 条件 <br>INFERRED |
| claimants.predicate.abs_before | claimants.predicate | 2 | 2 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.abs_before_epoch | claimants.predicate | 2 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.and | claimants.predicate | 2 | 5 | RECORD | REPEATED | 未提供 | 逻辑与 <br>INFERRED |
| claimants.predicate.and.abs_before | claimants.predicate.and | 3 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.and.abs_before_epoch | claimants.predicate.and | 3 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.and.and | claimants.predicate.and | 3 | 7 | RECORD | REPEATED | 未提供 | 逻辑与 <br>INFERRED |
| claimants.predicate.and.and.abs_before | claimants.predicate.and.and | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.and.and.abs_before_epoch | claimants.predicate.and.and | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.and.and.rel_before | claimants.predicate.and.and | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.and.and.unconditional | claimants.predicate.and.and | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.and.not | claimants.predicate.and | 3 | 5 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| claimants.predicate.and.not.abs_before | claimants.predicate.and.not | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.and.not.abs_before_epoch | claimants.predicate.and.not | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.and.not.rel_before | claimants.predicate.and.not | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.and.not.unconditional | claimants.predicate.and.not | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.and.or | claimants.predicate.and | 3 | 6 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| claimants.predicate.and.or.abs_before | claimants.predicate.and.or | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.and.or.abs_before_epoch | claimants.predicate.and.or | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.and.or.or | claimants.predicate.and.or | 4 | 5 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| claimants.predicate.and.or.or.abs_before | claimants.predicate.and.or.or | 5 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.and.or.or.abs_before_epoch | claimants.predicate.and.or.or | 5 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.and.or.or.rel_before | claimants.predicate.and.or.or | 5 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.and.or.or.unconditional | claimants.predicate.and.or.or | 5 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.and.or.rel_before | claimants.predicate.and.or | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.and.or.unconditional | claimants.predicate.and.or | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.and.rel_before | claimants.predicate.and | 3 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.and.unconditional | claimants.predicate.and | 3 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.not | claimants.predicate | 2 | 6 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| claimants.predicate.not.abs_before | claimants.predicate.not | 3 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.not.abs_before_epoch | claimants.predicate.not | 3 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.not.and | claimants.predicate.not | 3 | 5 | RECORD | REPEATED | 未提供 | 逻辑与 <br>INFERRED |
| claimants.predicate.not.and.abs_before | claimants.predicate.not.and | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.not.and.abs_before_epoch | claimants.predicate.not.and | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.not.and.rel_before | claimants.predicate.not.and | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.not.and.unconditional | claimants.predicate.not.and | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.not.not | claimants.predicate.not | 3 | 7 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| claimants.predicate.not.not.abs_before | claimants.predicate.not.not | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.not.not.abs_before_epoch | claimants.predicate.not.not | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.not.not.rel_before | claimants.predicate.not.not | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.not.not.unconditional | claimants.predicate.not.not | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.not.or | claimants.predicate.not | 3 | 6 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| claimants.predicate.not.or.abs_before | claimants.predicate.not.or | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.not.or.abs_before_epoch | claimants.predicate.not.or | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.not.or.rel_before | claimants.predicate.not.or | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.not.or.unconditional | claimants.predicate.not.or | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.not.rel_before | claimants.predicate.not | 3 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.not.unconditional | claimants.predicate.not | 3 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.or | claimants.predicate | 2 | 7 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| claimants.predicate.or.abs_before | claimants.predicate.or | 3 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.or.abs_before_epoch | claimants.predicate.or | 3 | 3 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.or.and | claimants.predicate.or | 3 | 7 | RECORD | REPEATED | 未提供 | 逻辑与 <br>INFERRED |
| claimants.predicate.or.and.abs_before | claimants.predicate.or.and | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.or.and.abs_before_epoch | claimants.predicate.or.and | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.or.and.not | claimants.predicate.or.and | 4 | 5 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| claimants.predicate.or.and.not.abs_before | claimants.predicate.or.and.not | 5 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.or.and.not.abs_before_epoch | claimants.predicate.or.and.not | 5 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.or.and.not.rel_before | claimants.predicate.or.and.not | 5 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.or.and.not.unconditional | claimants.predicate.or.and.not | 5 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.or.and.rel_before | claimants.predicate.or.and | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.or.and.unconditional | claimants.predicate.or.and | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.or.not | claimants.predicate.or | 3 | 4 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| claimants.predicate.or.not.abs_before | claimants.predicate.or.not | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.or.not.abs_before_epoch | claimants.predicate.or.not | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.or.not.rel_before | claimants.predicate.or.not | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.or.not.unconditional | claimants.predicate.or.not | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.or.or | claimants.predicate.or | 3 | 6 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| claimants.predicate.or.or.abs_before | claimants.predicate.or.or | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.or.or.abs_before_epoch | claimants.predicate.or.or | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.or.or.rel_before | claimants.predicate.or.or | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.or.or.unconditional | claimants.predicate.or.or | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.or.rel_before | claimants.predicate.or | 3 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.or.unconditional | claimants.predicate.or | 3 | 5 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.rel_before | claimants.predicate | 2 | 3 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.unconditional | claimants.predicate | 2 | 1 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| closed_at | — | 0 | 14 | TIMESTAMP | NULLABLE | Timestamp in UTC when this ledger closed and committed to the network. Ledgers are expected to close ~every 5 seconds | 关闭时间 <br>PUBLISHER_METADATA |
| deleted | — | 0 | 11 | BOOLEAN | NULLABLE | Indicates whether the ledger entry (account, claimable balance, trust line, offer, liquidity pool) has been deleted or not. Once an entry is deleted, it cannot be recovered.<br><br>All state tables maintain history for deleted ledger entries.<br><br>- Required Field | `deleted` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| flags | — | 0 | 8 | INTEGER | NULLABLE | Denotes the enabling and disabling of certain asset issuer privileges.<br><br>- Required Field<br><br>#### Notes:<br><br>Flags are set on the issuer accounts for an asset. When user accounts trust an asset, the flags applied to the asset originate from this account. Depending on the state table, flags can have various meanings.<br><br>#### `accounts` and `claimable_balances`:<br><br>&#124; Flag    &#124; Meaning                &#124;<br>&#124;----------&#124;----------------------------&#124;<br>&#124; 0        &#124; None - Default             &#124;<br>&#124; 1        &#124; Auth Required (all trustlines by default are untrusted and require manual trust established)            &#124;<br>&#124; 2        &#124; Auth Revocable (allows trustlines to be revoked if account no longer trusts asset) &#124;<br>&#124; 4        &#124; Auth Immutable (all auth flags are read only when set)         &#124;<br>&#124; 8        &#124; Auth Clawback Enabled (asset can be clawed back from the user) &#124; | 标志位 <br>PUBLISHER_METADATA |
| last_modified_ledger | — | 0 | 9 | INTEGER | NULLABLE | The ledger sequence number when the ledger entry was last modified. Deletions do not count as a modification and will report the prior modification sequence number<br><br>- Natural Key<br>- Cluster Field<br>- Required Field<br><br>#### Notes:<br><br>As an example, if an account updates a signer's weight at sequence 1234 and then decides to delete the signer at 2345, the deleted record will still have a modified sequence of 1234. The `last_modified_ledger` **is not** a proxy for entry deletion time and should not be used in such a manner. Deletion times can be approximated with `batch_run_date`. | 最近一次 · modified · 账本（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| ledger_entry_change | — | 0 | 10 | INTEGER | NULLABLE | Code that describes the ledger entry change type that was applied to the ledger entry.<br><br>- Required Field<br><br>#### Notes:<br><br>Not every ledger entry can be updated, some are only created or deleted. Pay attention to types that are not valid for certain ledger entries.<br><br>&#124; Value &#124; Description          &#124; **Not** Valid For  &#124;<br>&#124; ----- &#124; -------------------- &#124; ------------------ &#124;<br>&#124; 0     &#124; Ledger Entry Created &#124;                    &#124;<br>&#124; 1     &#124; Ledger Entry Updated &#124; claimable balances &#124;<br>&#124; 2     &#124; Ledger Entry Deleted &#124;                    &#124; | 账本 · 条目 · 变动 <br>PUBLISHER_METADATA |
| ledger_sequence | — | 0 | 15 | INTEGER | NULLABLE | The sequence number of this ledger. It represents the order of the ledger within the Stellar blockchain. Each ledger has a unique sequence number that increments with every new ledger, ensuring that ledgers are processed in the correct order.<br><br>- Cluster Field<br>- Required Field | 账本序列号 <br>PUBLISHER_METADATA |
| sponsor | — | 0 | 7 | STRING | NULLABLE | The account address of the sponsor who is paying the reserves for this ledger entry.<br><br>The following ledger entry types can be sponsored:<br><br>- accounts<br>- account signers<br>- claimable balances<br>- trust lines<br><br>#### Notes:<br><br>Sponsors of claimable balances are the accounts that created the balance. | 赞助账户 <br>PUBLISHER_METADATA |

#### config_settings_current

<!-- atlas-table "crypto-stellar.crypto_stellar_dbt.config_settings_current" -->

`TABLE` · 粒度 包含 ledger_sequence 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 This table maps a given config_setting_id with its current network setting value.。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| airflow_start_ts | — | 0 | 51 | STRING | NULLABLE | The timestamp when the airflow job starts. The airflow job writes data to the<br>bigquery tables. This can be used to know if data was added as backfill. Example; When close_date is old, however airflow_start_ts is recent. | `airflow_start_ts` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| auto_bump_ledgers | — | 0 | 35 | INTEGER | NULLABLE | Automatic bump ledgers amount | 自动 · 提高 · 账本 <br>PUBLISHER_METADATA |
| ballot_timeout_increment_milliseconds | — | 0 | 58 | INTEGER | NULLABLE | SCP ballot timeout increment in milliseconds (P23 SCP timing setting) | `ballot_timeout_increment_milliseconds` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| ballot_timeout_initial_milliseconds | — | 0 | 57 | INTEGER | NULLABLE | Initial SCP ballot timeout in milliseconds (P23 SCP timing setting) | ballot · timeout · 初始 · milliseconds（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| batch_id | — | 0 | 49 | STRING | NULLABLE | String representation of the run id for a given DAG in Airflow. Takes the form of "scheduled__&lt;batch_end_date&gt;-&lt;dag_alias&gt;". Batch ids are unique to the batch and help with monitoring and rerun capabilities | 批次 · 标识 <br>PUBLISHER_METADATA |
| batch_run_date | — | 0 | 50 | DATETIME | NULLABLE | The start date for the batch interval. When taken with the date in the batch_id, the date represents the interval of ledgers processed. The batch run date can be seen as a proxy of closed_at for a ledger. | 批任务运行日期 <br>PUBLISHER_METADATA |
| bucket_list_size_window | — | 0 | 43 | INTEGER | REPEATED | Bucket list size window | 桶 · 列表 · 大小 · window（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| bucket_list_size_window_sample_size | — | 0 | 39 | INTEGER | NULLABLE | Bucket list size window sample size | 桶 · 列表 · 大小 · window · sample · 大小（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| bucket_list_target_size_bytes | — | 0 | 18 | INTEGER | NULLABLE | bucket list target size | 桶 · 列表 · 目标 · 大小 · 字节 <br>PUBLISHER_METADATA |
| bucket_list_write_fee_growth_factor | — | 0 | 21 | INTEGER | NULLABLE | Write growth fee for bucket list | 桶 · 列表 · 写入 · 手续费 · growth · factor（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| closed_at | — | 0 | 47 | TIMESTAMP | NULLABLE | Timestamp in UTC when this ledger closed and committed to the network. Ledgers are expected to close ~every 5 seconds | 关闭时间 <br>PUBLISHER_METADATA |
| config_setting_id | — | 0 | 1 | INTEGER | NULLABLE | Config setting id types | config · setting · 标识（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| contract_cost_params_cpu_insns | — | 0 | 28 | RECORD | REPEATED | Constant and linear model parameters for cost parameters for cpu | 合约 · cost · 参数 · cpu · insns（RECORD）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| contract_cost_params_cpu_insns.ConstTerm | contract_cost_params_cpu_insns | 1 | 2 | STRING | NULLABLE | 未提供 | `ConstTerm` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| contract_cost_params_cpu_insns.ExtV | contract_cost_params_cpu_insns | 1 | 1 | STRING | NULLABLE | 未提供 | ext · 签名恢复相关分量或协议专用字段，见原文（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| contract_cost_params_cpu_insns.LinearTerm | contract_cost_params_cpu_insns | 1 | 3 | STRING | NULLABLE | 未提供 | `LinearTerm` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| contract_cost_params_mem_bytes | — | 0 | 29 | RECORD | REPEATED | Constant and linear model parameters for cost parameters for memory | 合约 · cost · 参数 · mem · 字节（RECORD）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| contract_cost_params_mem_bytes.ConstTerm | contract_cost_params_mem_bytes | 1 | 2 | STRING | NULLABLE | 未提供 | `ConstTerm` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| contract_cost_params_mem_bytes.ExtV | contract_cost_params_mem_bytes | 1 | 1 | STRING | NULLABLE | 未提供 | ext · 签名恢复相关分量或协议专用字段，见原文（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| contract_cost_params_mem_bytes.LinearTerm | contract_cost_params_mem_bytes | 1 | 3 | STRING | NULLABLE | 未提供 | `LinearTerm` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| contract_data_entry_size_bytes | — | 0 | 31 | INTEGER | NULLABLE | Max size of contract data entries | 合约 · 数据 · 条目 · 大小 · 字节 <br>PUBLISHER_METADATA |
| contract_data_key_size_bytes | — | 0 | 30 | INTEGER | NULLABLE | Max size of contract data keys | 合约 · 数据 · 键 · 大小 · 字节 <br>PUBLISHER_METADATA |
| contract_max_size_bytes | — | 0 | 2 | INTEGER | NULLABLE | Max size of contract | 合约 · 最大 · 大小 · 字节 <br>PUBLISHER_METADATA |
| deleted | — | 0 | 48 | BOOLEAN | NULLABLE | Indicates whether the ledger entry (account, claimable balance, trust line, offer, liquidity pool) has been deleted or not. Once an entry is deleted, it cannot be recovered.<br><br>All state tables maintain history for deleted ledger entries.<br><br>- Required Field | `deleted` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| eviction_scan_size | — | 0 | 40 | INTEGER | NULLABLE | Eviction scan size | eviction · scan · 大小（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| fee_contract_events_1kb | — | 0 | 24 | INTEGER | NULLABLE | Fee for contract event size per 1kb | 手续费 · 合约 · 事件 · 1kb（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| fee_historical_1kb | — | 0 | 22 | INTEGER | NULLABLE | Fee for historical storage per 1kb | 手续费 · historical · 1kb（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| fee_rate_per_instructions_increment | — | 0 | 5 | INTEGER | NULLABLE | Fee for instructions increment | 手续费 · rate · 每 · 指令 · increment（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| fee_read_1kb | — | 0 | 17 | INTEGER | NULLABLE | Fee per 1kb read | 手续费 · 读取 · 1kb（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| fee_read_ledger_entry | — | 0 | 15 | INTEGER | NULLABLE | Fee for read ledger entry | 手续费 · 读取 · 账本 · 条目 <br>PUBLISHER_METADATA |
| fee_tx_size_1kb | — | 0 | 27 | INTEGER | NULLABLE | Fee for transaction size per 1kb | 手续费 · 交易 · 大小 · 1kb（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| fee_write_ledger_entry | — | 0 | 16 | INTEGER | NULLABLE | Fee for write ledger entry | 手续费 · 写入 · 账本 · 条目 <br>PUBLISHER_METADATA |
| freeze_bypass_txs | — | 0 | 62 | STRING | REPEATED | Array of hex-encoded transaction hashes that bypass frozen key restrictions (P26 CAP-77) | `freeze_bypass_txs` 字段（STRING，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| freeze_bypass_txs_to_add | — | 0 | 63 | STRING | REPEATED | Array of hex-encoded transaction hashes to add to the freeze bypass list (P26 CAP-77) | freeze · bypass · txs · 接收方 · add（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| freeze_bypass_txs_to_remove | — | 0 | 64 | STRING | REPEATED | Array of hex-encoded transaction hashes to remove from the freeze bypass list (P26 CAP-77) | freeze · bypass · txs · 接收方 · remove（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| frozen_ledger_keys | — | 0 | 59 | STRING | REPEATED | Array of base64-encoded ledger keys frozen by validator governance (P26 CAP-77) | frozen · 账本 · 键（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| frozen_ledger_keys_to_freeze | — | 0 | 60 | STRING | REPEATED | Array of base64-encoded ledger keys to freeze in this delta update (P26 CAP-77) | frozen · 账本 · 键 · 接收方 · freeze（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| frozen_ledger_keys_to_unfreeze | — | 0 | 61 | STRING | REPEATED | Array of base64-encoded ledger keys to unfreeze in this delta update (P26 CAP-77) | frozen · 账本 · 键 · 接收方 · unfreeze（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| last_modified_ledger | — | 0 | 44 | INTEGER | NULLABLE | The ledger sequence number when the ledger entry was last modified. Deletions do not count as a modification and will report the prior modification sequence number<br><br>- Natural Key<br>- Cluster Field<br>- Required Field<br><br>#### Notes:<br><br>As an example, if an account updates a signer's weight at sequence 1234 and then decides to delete the signer at 2345, the deleted record will still have a modified sequence of 1234. The `last_modified_ledger` **is not** a proxy for entry deletion time and should not be used in such a manner. Deletion times can be approximated with `batch_run_date`. | 最近一次 · modified · 账本（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| ledger_entry_change | — | 0 | 45 | INTEGER | NULLABLE | Code that describes the ledger entry change type that was applied to the ledger entry.<br><br>- Required Field<br><br>#### Notes:<br><br>Not every ledger entry can be updated, some are only created or deleted. Pay attention to types that are not valid for certain ledger entries.<br><br>&#124; Value &#124; Description          &#124; **Not** Valid For  &#124;<br>&#124; ----- &#124; -------------------- &#124; ------------------ &#124;<br>&#124; 0     &#124; Ledger Entry Created &#124;                    &#124;<br>&#124; 1     &#124; Ledger Entry Updated &#124; claimable balances &#124;<br>&#124; 2     &#124; Ledger Entry Deleted &#124;                    &#124; | 账本 · 条目 · 变动 <br>PUBLISHER_METADATA |
| ledger_max_dependent_tx_clusters | — | 0 | 52 | INTEGER | NULLABLE | Maximum number of dependent transaction clusters per ledger (P23 parallel compute setting) | 账本 · 最大 · dependent · 交易 · clusters（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| ledger_max_instructions | — | 0 | 3 | INTEGER | NULLABLE | Max instructions per ledger | 账本 · 最大 · 指令 <br>PUBLISHER_METADATA |
| ledger_max_read_bytes | — | 0 | 8 | INTEGER | NULLABLE | Max read bytes per ledger | 账本 · 最大 · 读取 · 字节 <br>PUBLISHER_METADATA |
| ledger_max_read_ledger_entries | — | 0 | 7 | INTEGER | NULLABLE | Max read ledger entries per ledger | 账本 · 最大 · 读取 · 账本 · entries（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| ledger_max_tx_count | — | 0 | 42 | INTEGER | NULLABLE | Max transactions in a ledger | 账本 · 最大 · 交易 · 数量 <br>PUBLISHER_METADATA |
| ledger_max_txs_size_bytes | — | 0 | 25 | INTEGER | NULLABLE | Max ledger transaction size | 账本 · 最大 · txs · 大小 · 字节（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| ledger_max_write_bytes | — | 0 | 10 | INTEGER | NULLABLE | Max write bytes per ledger | 账本 · 最大 · 写入 · 字节 <br>PUBLISHER_METADATA |
| ledger_max_write_ledger_entries | — | 0 | 9 | INTEGER | NULLABLE | Max write ledger entries per ledger | 账本 · 最大 · 写入 · 账本 · entries（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| ledger_sequence | — | 0 | 46 | INTEGER | NULLABLE | The sequence number of this ledger. It represents the order of the ledger within the Stellar blockchain. Each ledger has a unique sequence number that increments with every new ledger, ensuring that ledgers are processed in the correct order.<br><br>- Cluster Field<br>- Required Field | 账本序列号 <br>PUBLISHER_METADATA |
| ledger_target_close_time_milliseconds | — | 0 | 54 | INTEGER | NULLABLE | Target ledger close time in milliseconds (P23 SCP timing setting) | 账本 · 目标 · 关闭 · 时间 · milliseconds（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| max_entries_to_archive | — | 0 | 38 | INTEGER | NULLABLE | Maximum number of entries that emit archival meta in a single ledger | 最大 · entries · 接收方 · archive（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| max_entry_ttl | — | 0 | 32 | INTEGER | NULLABLE | Max ttl that can be set for an entry (sequence created at + this) | 最大 · 条目 · 生存时间 <br>PUBLISHER_METADATA |
| min_persistent_ttl | — | 0 | 34 | INTEGER | NULLABLE | The minimum number of entries for which a persisted entry can live on the ledger. | 最小 · persistent · 生存时间（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| min_temporary_ttl | — | 0 | 33 | INTEGER | NULLABLE | The minimum number of entries for which a temporary entry can live on the ledger. | 最小 · temporary · 生存时间（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| nomination_timeout_increment_milliseconds | — | 0 | 56 | INTEGER | NULLABLE | SCP nomination timeout increment in milliseconds (P23 SCP timing setting) | `nomination_timeout_increment_milliseconds` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| nomination_timeout_initial_milliseconds | — | 0 | 55 | INTEGER | NULLABLE | Initial SCP nomination timeout in milliseconds (P23 SCP timing setting) | nomination · timeout · 初始 · milliseconds（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| persistent_rent_rate_denominator | — | 0 | 36 | INTEGER | NULLABLE | Persistent entry rent rate denominator | persistent · rent · rate · 分母（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| starting_eviction_scan_level | — | 0 | 41 | INTEGER | NULLABLE | Starting eviction scan level | starting · eviction · scan · 层级（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| temp_rent_rate_denominator | — | 0 | 37 | INTEGER | NULLABLE | Temporary entry rent rate denominator | temp · rent · rate · 分母（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| tx_max_contract_events_size_bytes | — | 0 | 23 | INTEGER | NULLABLE | Max transaction contract event size | 交易 · 最大 · 合约 · 事件 · 大小 · 字节 <br>PUBLISHER_METADATA |
| tx_max_footprint_entries | — | 0 | 53 | INTEGER | NULLABLE | Maximum number of footprint entries per transaction (P23 ledger cost extension) | 交易 · 最大 · footprint · entries（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| tx_max_instructions | — | 0 | 4 | INTEGER | NULLABLE | Max instructions per transaction | 交易 · 最大 · 指令 <br>PUBLISHER_METADATA |
| tx_max_read_bytes | — | 0 | 12 | INTEGER | NULLABLE | Max read bytes per transaction | 交易 · 最大 · 读取 · 字节 <br>PUBLISHER_METADATA |
| tx_max_read_ledger_entries | — | 0 | 11 | INTEGER | NULLABLE | Max read ledger entries per transaction | 交易 · 最大 · 读取 · 账本 · entries（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| tx_max_size_bytes | — | 0 | 26 | INTEGER | NULLABLE | Max transaction size | 交易 · 最大 · 大小 · 字节 <br>PUBLISHER_METADATA |
| tx_max_write_bytes | — | 0 | 14 | INTEGER | NULLABLE | Max write bytes per transaction | 交易 · 最大 · 写入 · 字节 <br>PUBLISHER_METADATA |
| tx_max_write_ledger_entries | — | 0 | 13 | INTEGER | NULLABLE | Max write ledger entries per transaction | 交易 · 最大 · 写入 · 账本 · entries（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| tx_memory_limit | — | 0 | 6 | INTEGER | NULLABLE | Transaction memory limit | 交易 · memory · 上限（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| write_fee_1kb_bucket_list_high | — | 0 | 20 | INTEGER | NULLABLE | Write fee for bucket list per 1kb | 写入 · 手续费 · 1kb · 桶 · 列表 · 高（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| write_fee_1kb_bucket_list_low | — | 0 | 19 | INTEGER | NULLABLE | Write fee for bucket list per 1kb | 写入 · 手续费 · 1kb · 桶 · 列表 · 低（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |

#### config_settings_snapshot

<!-- atlas-table "crypto-stellar.crypto_stellar_dbt.config_settings_snapshot" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 This table captures historical snapshots of various configuration settings from the Stellar network. It unpivots different metric values from the `config_settings` table and tracks their validity over time.<br><br>Each metric represents a specific setting related to transaction limits, ledger constraints, fees, and other network parameters. The `valid_from` and `valid_to` timestamps help in identifying when each setting was active.。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| config_setting_name | — | 0 | 1 | STRING | NULLABLE | The name of the configuration setting (metric) extracted from the source table. Each row represents a different setting tracked over time. | config · setting · 名称（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| is_current_setting | — | 0 | 5 | BOOLEAN | NULLABLE | Boolean flag indicating if the setting is currently in effect (`true` if `valid_to` is null). | 是否 · current · setting（BOOLEAN）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| setting_value | — | 0 | 2 | INTEGER | NULLABLE | The numeric value associated with the configuration setting. This value represents the active limit, fee, or constraint set by the network. | setting · 值（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| valid_from | — | 0 | 3 | TIMESTAMP | NULLABLE | The timestamp when this snapshot row was first inserted and became effective. This helps in tracking changes over time. | valid · 发出方（TIMESTAMP）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| valid_to | — | 0 | 4 | TIMESTAMP | NULLABLE | The timestamp when this row is no longer valid. If `null`, the setting is currently active. | valid · 接收方（TIMESTAMP）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |

#### contract_code_current

<!-- atlas-table "crypto-stellar.crypto_stellar_dbt.contract_code_current" -->

`TABLE` · 粒度 包含 ledger_sequence 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 This table maps a given contract code hash to its current status. This table does not contain the physical uploaded WASM. Block explorers and other data indexers should be used to view the current code.。

分区 — / — / —。 分区过滤 —。 聚簇 contract_code_hash。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| airflow_start_ts | — | 0 | 21 | STRING | NULLABLE | The timestamp when the airflow job starts. The airflow job writes data to the<br>bigquery tables. This can be used to know if data was added as backfill. Example; When close_date is old, however airflow_start_ts is recent. | `airflow_start_ts` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| batch_id | — | 0 | 19 | STRING | NULLABLE | String representation of the run id for a given DAG in Airflow. Takes the form of "scheduled__&lt;batch_end_date&gt;-&lt;dag_alias&gt;". Batch ids are unique to the batch and help with monitoring and rerun capabilities | 批次 · 标识 <br>PUBLISHER_METADATA |
| batch_run_date | — | 0 | 20 | DATETIME | NULLABLE | The start date for the batch interval. When taken with the date in the batch_id, the date represents the interval of ledgers processed. The batch run date can be seen as a proxy of closed_at for a ledger. | 批任务运行日期 <br>PUBLISHER_METADATA |
| closed_at | — | 0 | 7 | TIMESTAMP | NULLABLE | Timestamp in UTC when this ledger closed and committed to the network. Ledgers are expected to close ~every 5 seconds | 关闭时间 <br>PUBLISHER_METADATA |
| contract_code_ext_v | — | 0 | 2 | INTEGER | NULLABLE | Contract code extention version | 合约 · 代码 · ext · 签名恢复相关分量或协议专用字段，见原文（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| contract_code_hash | — | 0 | 1 | STRING | NULLABLE | Either contract_id or contract_code_hash | 合约 · 代码 · 哈希值 <br>PUBLISHER_METADATA |
| deleted | — | 0 | 8 | BOOLEAN | NULLABLE | Indicates whether the ledger entry (account, claimable balance, trust line, offer, liquidity pool) has been deleted or not. Once an entry is deleted, it cannot be recovered.<br><br>All state tables maintain history for deleted ledger entries.<br><br>- Required Field | `deleted` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| last_modified_ledger | — | 0 | 3 | INTEGER | NULLABLE | The ledger sequence number when the ledger entry was last modified. Deletions do not count as a modification and will report the prior modification sequence number<br><br>- Natural Key<br>- Cluster Field<br>- Required Field<br><br>#### Notes:<br><br>As an example, if an account updates a signer's weight at sequence 1234 and then decides to delete the signer at 2345, the deleted record will still have a modified sequence of 1234. The `last_modified_ledger` **is not** a proxy for entry deletion time and should not be used in such a manner. Deletion times can be approximated with `batch_run_date`. | 最近一次 · modified · 账本（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| ledger_entry_change | — | 0 | 4 | INTEGER | NULLABLE | Code that describes the ledger entry change type that was applied to the ledger entry.<br><br>- Required Field<br><br>#### Notes:<br><br>Not every ledger entry can be updated, some are only created or deleted. Pay attention to types that are not valid for certain ledger entries.<br><br>&#124; Value &#124; Description          &#124; **Not** Valid For  &#124;<br>&#124; ----- &#124; -------------------- &#124; ------------------ &#124;<br>&#124; 0     &#124; Ledger Entry Created &#124;                    &#124;<br>&#124; 1     &#124; Ledger Entry Updated &#124; claimable balances &#124;<br>&#124; 2     &#124; Ledger Entry Deleted &#124;                    &#124; | 账本 · 条目 · 变动 <br>PUBLISHER_METADATA |
| ledger_key_hash | — | 0 | 6 | STRING | NULLABLE | Hash of the ledgerKey which is a subset of the ledgerEntry. The subset of ledgerEntry fields depends on ledgerEntryType. | 账本 · 键 · 哈希值 <br>PUBLISHER_METADATA |
| ledger_sequence | — | 0 | 5 | INTEGER | NULLABLE | The sequence number of this ledger. It represents the order of the ledger within the Stellar blockchain. Each ledger has a unique sequence number that increments with every new ledger, ensuring that ledgers are processed in the correct order.<br><br>- Cluster Field<br>- Required Field | 账本序列号 <br>PUBLISHER_METADATA |
| n_data_segment_bytes | — | 0 | 18 | INTEGER | NULLABLE | The total number of bytes used by the data segments in the contract code. Data segments are used to initialize the linear memory of a WebAssembly (WASM) module. | n · 数据 · segment · 字节（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| n_data_segments | — | 0 | 14 | INTEGER | NULLABLE | The number of data segments in the contract code. Data segments define the sections of memory that are initialized with specific values when the WebAssembly module is instantiated. | n · 数据 · segments（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| n_elem_segments | — | 0 | 15 | INTEGER | NULLABLE | The number of element segments in the contract code. Element segments are used to initialize the tables in a WebAssembly (WASM) module, typically used for functions. | `n_elem_segments` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| n_exports | — | 0 | 17 | INTEGER | NULLABLE | The number of exports in the contract code. Exports are functions, memories, tables, or globals that are made available to the host environment by the WebAssembly module. | `n_exports` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| n_functions | — | 0 | 10 | INTEGER | NULLABLE | The number of functions defined in the contract code. This includes all the functions that can be executed within the WebAssembly (WASM) module. | `n_functions` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| n_globals | — | 0 | 11 | INTEGER | NULLABLE | The number of global variables in the contract code. Globals are variables that hold a single value and can be accessed and modified by the WebAssembly module. | `n_globals` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| n_imports | — | 0 | 16 | INTEGER | NULLABLE | The number of imports in the contract code. Imports are functions, memories, tables, or globals that the WebAssembly module requires from the host environment. | `n_imports` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| n_instructions | — | 0 | 9 | INTEGER | NULLABLE | The total number of instructions in the contract code. Instructions are the individual operations that the WebAssembly module can execute. | n · 指令（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| n_table_entries | — | 0 | 12 | INTEGER | NULLABLE | The number of entries in the tables defined by the contract code. Tables are used to store function references in WebAssembly (WASM) modules. | `n_table_entries` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| n_types | — | 0 | 13 | INTEGER | NULLABLE | The number of types defined in the contract code. Types define the signatures of functions, including the number and type of arguments and return values. | `n_types` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |

#### contract_data_current

<!-- atlas-table "crypto-stellar.crypto_stellar_dbt.contract_data_current" -->

`TABLE` · 粒度 包含 ledger_sequence 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 This table maps a given contract data entry (contract_id and ledgerKey hash) to its current status. In the case of SAC contracts, it will also return the current balance when a contract is the balance holder. Wallet balances are reported in the trustlines table. The Contract data table does not contain custom data saved in a Soroban contract.。

分区 — / — / —。 分区过滤 —。 聚簇 contract_id。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| airflow_start_ts | — | 0 | 23 | STRING | NULLABLE | The timestamp when the airflow job starts. The airflow job writes data to the<br>bigquery tables. This can be used to know if data was added as backfill. Example; When close_date is old, however airflow_start_ts is recent. | `airflow_start_ts` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| asset_code | — | 0 | 4 | STRING | NULLABLE | The 4 or 12 character code representation of the asset on the network.<br><br>#### Notes:<br><br>Asset codes have no guarantees of uniqueness. The combination of asset code, issuer and type represents a distinct asset.<br><br>For contract tokens, `asset_code` is resolved via `int_asset_metadata` (defined in `stellar-dbt-public`), which coalesces the asset_code from SAC transfer events with the SEP-41 `symbol` from contract storage metadata. The value is null when a contract publishes neither a SAC asset_code nor a SEP-41 `symbol`; recognized assets are enriched upstream in the `recognized_assets` seed, so a null `asset_code` on a contract-token row means the contract publishes no on-chain identifying metadata. | 资产 · 代码 <br>PUBLISHER_METADATA |
| asset_issuer | — | 0 | 5 | STRING | NULLABLE | The account address of the original asset issuer that created the asset. | 资产 · 发行者 <br>PUBLISHER_METADATA |
| asset_type | — | 0 | 6 | STRING | NULLABLE | The identifier for type of asset code, can be an alphanumeric with 4 characters, 12 characters or the native asset to the network, XLM.<br><br>- Required Field<br><br>#### Notes:<br><br>XLM is the native asset to the network. XLM has no asset code or issuer representation and will instead be displayed with an asset type of 'native' | 资产 · 类型 <br>PUBLISHER_METADATA |
| balance | — | 0 | 8 | STRING | NULLABLE | The number of units of XLM held by the account<br><br>- Required Field<br><br>#### Notes:<br><br>The `accounts` table only reports monetary balances for XLM. Any other asset class is reported in the `trust_lines` table. | 余额 <br>PUBLISHER_METADATA |
| balance_holder | — | 0 | 7 | STRING | NULLABLE | The address/account that holds the balance of the asset in contract data | 余额 · holder（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| batch_id | — | 0 | 20 | STRING | NULLABLE | The start date for the batch interval. When taken with the date in the batch_id, the date represents the interval of ledgers processed. The batch run date can be seen as a proxy of closed_at for a ledger. | 批次 · 标识 <br>PUBLISHER_METADATA |
| batch_run_date | — | 0 | 21 | DATETIME | NULLABLE | The start date for the batch interval. When taken with the date in the batch_id, the date represents the interval of ledgers processed. The batch run date can be seen as a proxy of closed_at for a ledger. | 批任务运行日期 <br>PUBLISHER_METADATA |
| closed_at | — | 0 | 18 | TIMESTAMP | NULLABLE | Timestamp in UTC when this ledger closed and committed to the network. Ledgers are expected to close ~every 5 seconds | 关闭时间 <br>PUBLISHER_METADATA |
| contract_data_xdr | — | 0 | 17 | STRING | NULLABLE | The XDR (External Data Representation) encoding of the contract data. XDR is a standard format used to serialize and deserialize data, ensuring interoperability across different systems. This field contains the raw, serialized contract data in XDR format. | 合约 · 数据 · XDR 编码 <br>PUBLISHER_METADATA |
| contract_durability | — | 0 | 3 | STRING | NULLABLE | Contract can either be temporary or persistent | 合约 · 持久性类别 <br>PUBLISHER_METADATA |
| contract_id | — | 0 | 1 | STRING | NULLABLE | Either contract_id or contract_code_hash | 合约标识 <br>PUBLISHER_METADATA |
| contract_key_type | — | 0 | 2 | STRING | NULLABLE | Contract key type which is an ScVal that can have the following values<br><br>&#124; Type                                  &#124;<br>&#124; ------------------------------------- &#124;<br>&#124; ScValTypeScvContractInstance          &#124;<br>&#124; ScValTypeScvLedgerKeyContractInstance &#124;<br>&#124; ScValTypeScvLedgerKeyNonce            &#124; | 合约 · 键 · 类型 <br>PUBLISHER_METADATA |
| deleted | — | 0 | 19 | BOOLEAN | NULLABLE | Indicates whether the ledger entry (account, claimable balance, trust line, offer, liquidity pool) has been deleted or not. Once an entry is deleted, it cannot be recovered.<br><br>All state tables maintain history for deleted ledger entries.<br><br>- Required Field | `deleted` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| key | — | 0 | 13 | JSON | NULLABLE | The encoded key used to identify a specific piece of contract data. The encoded key has two components (type and value) where type describes the data type and the value describes the encoded value of the data type for the contract data. | 键 <br>PUBLISHER_METADATA |
| key_decoded | — | 0 | 14 | JSON | NULLABLE | The human-readable or decoded version of the key. This provides an understandable format of the key, making it easier to interpret and use in analysis. | 键 · 已解码 <br>PUBLISHER_METADATA |
| last_modified_ledger | — | 0 | 9 | INTEGER | NULLABLE | The ledger sequence number when the ledger entry was last modified. Deletions do not count as a modification and will report the prior modification sequence number<br><br>- Natural Key<br>- Cluster Field<br>- Required Field<br><br>#### Notes:<br><br>As an example, if an account updates a signer's weight at sequence 1234 and then decides to delete the signer at 2345, the deleted record will still have a modified sequence of 1234. The `last_modified_ledger` **is not** a proxy for entry deletion time and should not be used in such a manner. Deletion times can be approximated with `batch_run_date`. | 最近一次 · modified · 账本（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| ledger_entry_change | — | 0 | 10 | INTEGER | NULLABLE | Code that describes the ledger entry change type that was applied to the ledger entry.<br><br>- Required Field<br><br>#### Notes:<br><br>Not every ledger entry can be updated, some are only created or deleted. Pay attention to types that are not valid for certain ledger entries.<br><br>&#124; Value &#124; Description          &#124; **Not** Valid For  &#124;<br>&#124; ----- &#124; -------------------- &#124; ------------------ &#124;<br>&#124; 0     &#124; Ledger Entry Created &#124;                    &#124;<br>&#124; 1     &#124; Ledger Entry Updated &#124; claimable balances &#124;<br>&#124; 2     &#124; Ledger Entry Deleted &#124;                    &#124; | 账本 · 条目 · 变动 <br>PUBLISHER_METADATA |
| ledger_key_hash | — | 0 | 12 | STRING | NULLABLE | Hash of the ledgerKey which is a subset of the ledgerEntry. The subset of ledgerEntry fields depends on ledgerEntryType. | 账本 · 键 · 哈希值 <br>PUBLISHER_METADATA |
| ledger_sequence | — | 0 | 11 | INTEGER | NULLABLE | The sequence number of this ledger. It represents the order of the ledger within the Stellar blockchain. Each ledger has a unique sequence number that increments with every new ledger, ensuring that ledgers are processed in the correct order.<br><br>- Cluster Field<br>- Required Field | 账本序列号 <br>PUBLISHER_METADATA |
| unique_id | — | 0 | 22 | STRING | NULLABLE | Current snapshot tables (tables that end in `*_current`) require a singular, unique identifier so that only records that change are updated. This column is a concatenation of the natural keys to create a unique key. | unique · 标识（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| val | — | 0 | 15 | JSON | NULLABLE | The encoded value associated with the key in the contract data. The encoded val has two components (type and value) where type describes the data type and the value describes the encoded value of the data type for the contract data. | `val` 字段（JSON，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| val_decoded | — | 0 | 16 | JSON | NULLABLE | The human-readable or decoded version of the value. This provides a clear and understandable representation of the value, making it easier to interpret and use in analysis. | val · 已解码（JSON）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |

#### daily_fee_stats_agg

<!-- atlas-table "crypto-stellar.crypto_stellar_dbt.daily_fee_stats_agg" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 Daily aggregation of ledger-grain fee statistics from `ledger_fee_stats_agg`. Rolls up ledger-level fee metrics to day grain, splitting transactions into Classic and Soroban categories. Includes surge pricing percentages and weighted-average inclusion fees per operation.。

分区 — / — / —。 分区过滤 —。 聚簇 day_agg。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| airflow_start_ts | — | 0 | 60 | STRING | NULLABLE | Timestamp when the Airflow DAG run started. Used for pipeline metadata and debugging. | `airflow_start_ts` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| classic_failed_txn_count | — | 0 | 12 | INTEGER | NULLABLE | Number of failed Classic transactions in the ledger. | classic · failed · txn · 数量（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| classic_max_fee_charged | — | 0 | 16 | INTEGER | NULLABLE | Maximum fee_charged across Classic transactions in the ledger. | classic · 最大 · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| classic_max_inclusion_fee_per_op | — | 0 | 19 | FLOAT | NULLABLE | Maximum inclusion fee per operation (fee_charged / effective_txn_operation_count) across Classic transactions. Fee-bump txns add 1 to the operation count. | classic · 最大 · inclusion · 手续费 · 每 · 操作（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| classic_max_max_fee | — | 0 | 18 | INTEGER | NULLABLE | Maximum of COALESCE(new_max_fee, max_fee) across Classic transactions in the ledger. | classic · 最大 · 最大 · 手续费（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| classic_min_inclusion_fee_per_op | — | 0 | 20 | FLOAT | NULLABLE | Minimum inclusion fee per operation across Classic transactions in the ledger. | classic · 最小 · inclusion · 手续费 · 每 · 操作（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| classic_pct_ledgers_in_surge | — | 0 | 25 | FLOAT | NULLABLE | Percentage of Classic-containing ledgers that experienced surge pricing for the day. Calculated as 100 * classic_surge_ledger_count / classic_total_ledgers. | classic · pct · 账本 · in · surge（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| classic_sum_fee_charged | — | 0 | 15 | INTEGER | NULLABLE | Sum of fee_charged across Classic transactions. For Classic txns, fee_charged is the inclusion fee (no resource_fee component). | classic · sum · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| classic_sum_max_fee | — | 0 | 17 | INTEGER | NULLABLE | Sum of COALESCE(new_max_fee, max_fee) across Classic transactions. Represents total willingness-to-pay. | classic · sum · 最大 · 手续费（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| classic_surge_ledger_count | — | 0 | 22 | INTEGER | NULLABLE | Number of ledgers where at least one Classic transaction experienced surge pricing for the day. | classic · surge · 账本 · 数量（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| classic_total_effective_operation_count | — | 0 | 13 | INTEGER | NULLABLE | Total number of effective operations across Classic transactions in the ledger. Uses effective_txn_operation_count, which adds 1 for fee-bump transactions. This is the same denominator used in classic_max_inclusion_fee_per_op and classic_min_inclusion_fee_per_op. | classic · 总计 · 实际生效 · 操作 · 数量（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| classic_total_ledgers | — | 0 | 21 | INTEGER | NULLABLE | Total number of ledgers containing at least one Classic transaction for the day. | classic · 总计 · 账本（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| classic_total_raw_operation_count | — | 0 | 14 | INTEGER | NULLABLE | Total number of raw operations (txn_operation_count) across Classic transactions in the ledger. Unlike effective operation count, this does NOT include fee-bump transactions. Useful for reconciling with network-level operation counts. | classic · 总计 · 原始 · 操作 · 数量（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| classic_total_surge_operation_count | — | 0 | 24 | INTEGER | NULLABLE | Total operations in Classic transactions that experienced surge pricing across all ledgers for the day. | classic · 总计 · surge · 操作 · 数量（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| classic_total_surge_txn_count | — | 0 | 23 | INTEGER | NULLABLE | Total number of Classic transactions that experienced surge pricing across all ledgers for the day. | classic · 总计 · surge · txn · 数量（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| classic_txn_count | — | 0 | 11 | INTEGER | NULLABLE | Number of Classic transactions in the ledger. Classic transactions have resource_fee = 0. | classic · txn · 数量（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| day_agg | — | 0 | 1 | DATE | NULLABLE | Day when the ledger fee stats were aggregated. | `day_agg` 字段（DATE，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| failed_txn_count | — | 0 | 5 | INTEGER | NULLABLE | Number of failed transactions (Classic + Soroban) in the ledger. Failed transactions are still included in all fee aggregates because inclusion_fee_charged and non_refundable_resource_fee_charged are charged regardless of transaction success. | failed · txn · 数量（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| fee_pool | — | 0 | 59 | INTEGER | NULLABLE | The cumulative fee pool balance (in stroops) at the end of the day, taken from the last ledger that closed on that day. This is a running total of all transaction fees ever collected by the network, not the fees for a single day. To see daily fees collected, use total_fee_charged instead. | 手续费 · 资金池 <br>PUBLISHER_METADATA |
| max_fee_charged | — | 0 | 3 | INTEGER | NULLABLE | Maximum fee_charged across all transactions (Classic + Soroban) in the ledger. | 最大 · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| max_ledger_sequence | — | 0 | 9 | INTEGER | NULLABLE | Last (maximum) ledger sequence number for the day. | 最大 · 账本 · 序号 <br>PUBLISHER_METADATA |
| min_ledger_sequence | — | 0 | 8 | INTEGER | NULLABLE | First (minimum) ledger sequence number for the day. | 最小 · 账本 · 序号 <br>PUBLISHER_METADATA |
| soroban_failed_txn_count | — | 0 | 27 | INTEGER | NULLABLE | Number of failed Soroban transactions in the ledger. Even failed Soroban transactions are charged inclusion_fee_charged and non_refundable_resource_fee_charged, so they are included in all fee aggregates. | Soroban · failed · txn · 数量（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_max_fee_charged | — | 0 | 31 | INTEGER | NULLABLE | Maximum fee_charged across Soroban transactions in the ledger. | Soroban · 最大 · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_max_inclusion_fee_bid | — | 0 | 35 | INTEGER | NULLABLE | Maximum inclusion_fee_bid across Soroban transactions in the ledger. | Soroban · 最大 · inclusion · 手续费 · bid（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_max_inclusion_fee_charged | — | 0 | 33 | INTEGER | NULLABLE | Maximum inclusion_fee_charged across Soroban transactions in the ledger. | Soroban · 最大 · inclusion · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_max_inclusion_fee_per_op | — | 0 | 36 | FLOAT | NULLABLE | Maximum inclusion fee per operation (inclusion_fee_charged / effective_txn_operation_count) across Soroban transactions in the ledger. | Soroban · 最大 · inclusion · 手续费 · 每 · 操作（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_max_non_refundable_resource_fee_charged | — | 0 | 42 | INTEGER | NULLABLE | Maximum non_refundable_resource_fee_charged across Soroban transactions in the ledger. | Soroban · 最大 · non · refundable · 资源 · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_max_refundable_resource_fee_charged | — | 0 | 45 | INTEGER | NULLABLE | Maximum refundable_resource_fee_charged across Soroban transactions in the ledger. | Soroban · 最大 · refundable · 资源 · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_max_rent_fee_charged | — | 0 | 51 | INTEGER | NULLABLE | Maximum rent_fee_charged across Soroban transactions in the ledger. | Soroban · 最大 · rent · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_max_resource_fee | — | 0 | 39 | INTEGER | NULLABLE | Maximum resource_fee across Soroban transactions in the ledger. | Soroban · 最大 · 资源 · 手续费 <br>PUBLISHER_METADATA |
| soroban_max_resource_fee_refund | — | 0 | 48 | INTEGER | NULLABLE | Maximum resource_fee_refund across Soroban transactions. NOTE: Currently broken -- always 0. | Soroban · 最大 · 资源 · 手续费 · refund（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_min_inclusion_fee_per_op | — | 0 | 37 | FLOAT | NULLABLE | Minimum inclusion fee per operation across Soroban transactions in the ledger. | Soroban · 最小 · inclusion · 手续费 · 每 · 操作（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_min_non_refundable_resource_fee_charged | — | 0 | 43 | INTEGER | NULLABLE | Minimum non_refundable_resource_fee_charged across Soroban transactions in the ledger. | Soroban · 最小 · non · refundable · 资源 · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_min_refundable_resource_fee_charged | — | 0 | 46 | INTEGER | NULLABLE | Minimum refundable_resource_fee_charged across Soroban transactions in the ledger. | Soroban · 最小 · refundable · 资源 · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_min_rent_fee_charged | — | 0 | 52 | INTEGER | NULLABLE | Minimum rent_fee_charged across Soroban transactions in the ledger. Will be 0 for ledgers where all Soroban transactions failed, as rent is not charged on failed transactions. | Soroban · 最小 · rent · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_min_resource_fee | — | 0 | 40 | INTEGER | NULLABLE | Minimum resource_fee across Soroban transactions in the ledger. | Soroban · 最小 · 资源 · 手续费 <br>PUBLISHER_METADATA |
| soroban_min_resource_fee_refund | — | 0 | 49 | INTEGER | NULLABLE | Minimum resource_fee_refund across Soroban transactions. NOTE: Currently broken -- always 0. | Soroban · 最小 · 资源 · 手续费 · refund（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_pct_ledgers_in_surge | — | 0 | 57 | FLOAT | NULLABLE | Percentage of Soroban-containing ledgers that experienced surge pricing for the day. Calculated as 100 * soroban_surge_ledger_count / soroban_total_ledgers. | Soroban · pct · 账本 · in · surge（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_sum_fee_charged | — | 0 | 30 | INTEGER | NULLABLE | Sum of fee_charged across Soroban transactions. fee_charged = inclusion_fee_charged + non_refundable_resource_fee_charged + refundable_resource_fee_charged. | Soroban · sum · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_sum_inclusion_fee_bid | — | 0 | 34 | INTEGER | NULLABLE | Sum of inclusion_fee_bid across Soroban transactions. inclusion_fee_bid = COALESCE(new_max_fee, max_fee) - resource_fee. | Soroban · sum · inclusion · 手续费 · bid（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_sum_inclusion_fee_charged | — | 0 | 32 | INTEGER | NULLABLE | Sum of inclusion_fee_charged across Soroban transactions. Soroban transactions contain exactly 1 operation (invokeHostFunction). The base inclusion fee is 100 stroops per operation. For fee-bump transactions, the effective operation count increases by 1, so the base inclusion fee becomes (1 + 1) * 100 = 200 stroops per transaction. If inclusion_fee_charged exceeds this base, the ledger experienced inclusion fee surge pricing. | Soroban · sum · inclusion · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_sum_non_refundable_resource_fee_charged | — | 0 | 41 | INTEGER | NULLABLE | Sum of non_refundable_resource_fee_charged across Soroban transactions. Covers CPU instructions, read bytes, write bytes, and bandwidth. Charged based on declared resources regardless of tx success/failure. | Soroban · sum · non · refundable · 资源 · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_sum_refundable_resource_fee_charged | — | 0 | 44 | INTEGER | NULLABLE | Sum of refundable_resource_fee_charged across Soroban transactions. Covers rent, events, and return value. Based on actual usage; 0 for failed transactions. | Soroban · sum · refundable · 资源 · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_sum_rent_fee_charged | — | 0 | 50 | INTEGER | NULLABLE | Sum of rent_fee_charged across Soroban transactions. This is the portion of refundable_resource_fee_charged that went to ledger entry TTL extensions. | Soroban · sum · rent · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_sum_resource_fee | — | 0 | 38 | INTEGER | NULLABLE | Sum of resource_fee (the pre-execution budget for Soroban resource consumption) across Soroban transactions in the ledger. | Soroban · sum · 资源 · 手续费（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_sum_resource_fee_refund | — | 0 | 47 | INTEGER | NULLABLE | Sum of resource_fee_refund across Soroban transactions. NOTE: Currently broken -- always 0. Should be: resource_fee - non_refundable_resource_fee_charged - refundable_resource_fee_charged. | Soroban · sum · 资源 · 手续费 · refund（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_surge_ledger_count | — | 0 | 54 | INTEGER | NULLABLE | Number of ledgers where at least one Soroban transaction experienced surge pricing for the day. | Soroban · surge · 账本 · 数量（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_total_effective_operation_count | — | 0 | 28 | INTEGER | NULLABLE | Total number of effective operations across Soroban transactions in the ledger. Uses effective_txn_operation_count, which adds 1 for fee-bump transactions. This is the same denominator used in soroban_max_inclusion_fee_per_op and soroban_min_inclusion_fee_per_op. | Soroban · 总计 · 实际生效 · 操作 · 数量 <br>PUBLISHER_METADATA |
| soroban_total_ledgers | — | 0 | 53 | INTEGER | NULLABLE | Total number of ledgers containing at least one Soroban transaction for the day. | Soroban · 总计 · 账本 <br>PUBLISHER_METADATA |
| soroban_total_raw_operation_count | — | 0 | 29 | INTEGER | NULLABLE | Total number of raw operations (txn_operation_count) across Soroban transactions in the ledger. Unlike effective operation count, this does NOT include fee-bump transactions. Useful for reconciling with network-level operation counts. | Soroban · 总计 · 原始 · 操作 · 数量 <br>PUBLISHER_METADATA |
| soroban_total_surge_operation_count | — | 0 | 56 | INTEGER | NULLABLE | Total operations in Soroban transactions that experienced surge pricing across all ledgers for the day. | Soroban · 总计 · surge · 操作 · 数量（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_total_surge_txn_count | — | 0 | 55 | INTEGER | NULLABLE | Total number of Soroban transactions that experienced surge pricing across all ledgers for the day. | Soroban · 总计 · surge · txn · 数量（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_txn_count | — | 0 | 26 | INTEGER | NULLABLE | Number of Soroban transactions in the ledger. Soroban transactions have resource_fee &gt; 0. | Soroban · txn · 数量（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| total_effective_txn_operation_count | — | 0 | 6 | INTEGER | NULLABLE | Total number of effective operations across all transactions (Classic + Soroban) in the ledger. Uses effective_txn_operation_count, which adds 1 to the operation count for fee-bump transactions (where new_max_fee is not null) to account for the extra inner transaction. This is the same denominator used when calculating per-operation fee metrics. | 总计 · 实际生效 · txn · 操作 · 数量（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| total_fee_charged | — | 0 | 2 | INTEGER | NULLABLE | Sum of fee_charged across all transactions (Classic + Soroban) in the ledger. This is the total fees actually paid. | 总计 · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| total_ledgers | — | 0 | 10 | INTEGER | NULLABLE | Total number of ledgers processed for the day, regardless of whether they contain Classic or Soroban transactions. Used as the denominator for `total_pct_ledgers_in_surge`. | 总计 · 账本 <br>PUBLISHER_METADATA |
| total_pct_ledgers_in_surge | — | 0 | 58 | FLOAT | NULLABLE | Percentage of all ledgers for the day where at least one transaction (Classic or Soroban) experienced surge pricing. Calculated as 100 * count(ledgers where classic_is_surge_ledger or soroban_is_surge_ledger) / total ledgers. | 总计 · pct · 账本 · in · surge（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| total_raw_txn_operation_count | — | 0 | 7 | INTEGER | NULLABLE | Total number of raw operations (txn_operation_count) across all transactions (Classic + Soroban) in the ledger. Unlike effective operation count, this does NOT include fee-bump transactions. Useful for reconciling with network-level operation counts reported elsewhere. | 总计 · 原始 · txn · 操作 · 数量（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| txn_count | — | 0 | 4 | INTEGER | NULLABLE | Total number of transactions (Classic + Soroban) in the ledger. | txn · 数量（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |

#### enriched_history_operations

<!-- atlas-table "crypto-stellar.crypto_stellar_dbt.enriched_history_operations" -->

`TABLE` · 粒度 包含 ledger_sequence、transaction_hash、address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 Aggregate table for the history operations。

分区 TIME_UNIT_COLUMN / closed_at / DAY。 分区过滤 —。 聚簇 ledger_sequence, transaction_id, op_account_id, type。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| account | — | 0 | 7 | STRING | NULLABLE | The amount of sold asset that was moved from the seller account to the buyer account, reported in terms of the sold amount<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation      &#124;<br>&#124; ---- &#124; -------------- &#124;<br>&#124; 0    &#124; Create Account &#124;<br>&#124; 8    &#124; Account Merge  &#124; | 账户 <br>PUBLISHER_METADATA |
| account_muxed | — | 0 | 132 | STRING | NULLABLE | If the user has defined multiplexed (muxed) accounts, the account exists "virtually" under a traditional Stellar account address.<br>This address distinguishes between the virtual accounts | 账户 · 复用 <br>PUBLISHER_METADATA |
| account_sequence | — | 0 | 121 | INTEGER | NULLABLE | The source account's sequence number that this transaction consumed. Sequence numbers can only be used once and help maintain atomicity and idempotency on the network.<br><br>- Required Field | 账户 · 序号 <br>PUBLISHER_METADATA |
| address | — | 0 | 111 | STRING | NULLABLE | The address of the account. The address is the account's public key encoded in base32. All account addresses start with a `G` | 地址 <br>PUBLISHER_METADATA |
| airflow_start_ts | — | 0 | 173 | STRING | NULLABLE | The timestamp when the airflow job starts. The airflow job writes data to the<br>bigquery tables. This can be used to know if data was added as backfill. Example; When close_date is old, however airflow_start_ts is recent. | `airflow_start_ts` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| amount | — | 0 | 11 | FLOAT | NULLABLE | Float representation of the amount of an asset sent/offered/etc<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation                   &#124;<br>&#124; ---- &#124; --------------------------- &#124;<br>&#124; 1    &#124; Payment                     &#124;<br>&#124; 2    &#124; Path Payment Strict Receive &#124;<br>&#124; 3    &#124; Manage Sell Offer           &#124;<br>&#124; 4    &#124; Create Passive Sell Offer   &#124;<br>&#124; 12   &#124; Manage Buy Offer            &#124;<br>&#124; 13   &#124; Path Payment Strict Send    &#124;<br>&#124; 14   &#124; Create Claimable Balance    &#124;<br>&#124; 19   &#124; Clawback                    &#124; | 金额 <br>PUBLISHER_METADATA |
| asset | — | 0 | 12 | STRING | NULLABLE | The asset available to be claimed in the form of "asset_code:issuing_address". If the claimable balance is in XLM, it is reported as "native"<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation                &#124;<br>&#124; ---- &#124; ------------------------ &#124;<br>&#124; 14   &#124; Create Claimable Balance &#124; | 资产 <br>PUBLISHER_METADATA |
| asset_balance_changes | — | 0 | 107 | RECORD | REPEATED | Soroban field - asset balance changes from invoke host function<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation            &#124;<br>&#124; ---- &#124; -------------------- &#124;<br>&#124; 24   &#124; Invoke Host Function &#124; | 资产 · 余额 · 变动 <br>PUBLISHER_METADATA |
| asset_balance_changes.amount | asset_balance_changes | 1 | 1 | FLOAT | NULLABLE | 未提供 | 金额 <br>INFERRED |
| asset_balance_changes.asset_code | asset_balance_changes | 1 | 2 | STRING | NULLABLE | 未提供 | 资产 · 代码 <br>INFERRED |
| asset_balance_changes.asset_issuer | asset_balance_changes | 1 | 3 | STRING | NULLABLE | 未提供 | 资产 · 发行者 <br>INFERRED |
| asset_balance_changes.asset_type | asset_balance_changes | 1 | 4 | STRING | NULLABLE | 未提供 | 资产 · 类型 <br>INFERRED |
| asset_balance_changes.from | asset_balance_changes | 1 | 5 | STRING | NULLABLE | 未提供 | 发出方 <br>INFERRED |
| asset_balance_changes.to | asset_balance_changes | 1 | 6 | STRING | NULLABLE | 未提供 | 接收方 <br>INFERRED |
| asset_balance_changes.type | asset_balance_changes | 1 | 7 | STRING | NULLABLE | 未提供 | 类型 <br>INFERRED |
| asset_code | — | 0 | 13 | STRING | NULLABLE | The 4 or 12 character code representation of the asset on the network<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation                   &#124;<br>&#124; ---- &#124; --------------------------- &#124;<br>&#124; 1    &#124; Payment                     &#124;<br>&#124; 2    &#124; Path Payment Strict Receive &#124;<br>&#124; 6    &#124; Change Trust                &#124;<br>&#124; 7    &#124; Allow Trust                 &#124;<br>&#124; 13   &#124; Path Payment Strict Send    &#124;<br>&#124; 19   &#124; Clawback                    &#124;<br>&#124; 21   &#124; Set Trustline Flags         &#124;<br><br>#### Notes:<br><br>Asset codes have no guarantees of uniqueness. The combination of asset code, issuer and type represents a distinct asset | 资产 · 代码 <br>PUBLISHER_METADATA |
| asset_issuer | — | 0 | 14 | STRING | NULLABLE | The account address of the original asset issuer that created the asset<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation                   &#124;<br>&#124; ---- &#124; --------------------------- &#124;<br>&#124; 1    &#124; Payment                     &#124;<br>&#124; 2    &#124; Path Payment Strict Receive &#124;<br>&#124; 6    &#124; Change Trust                &#124;<br>&#124; 7    &#124; Allow Trust                 &#124;<br>&#124; 13   &#124; Path Payment Strict Send    &#124;<br>&#124; 19   &#124; Clawback                    &#124;<br>&#124; 21   &#124; Set Trustline Flags         &#124; | 资产 · 发行者 <br>PUBLISHER_METADATA |
| asset_type | — | 0 | 15 | STRING | NULLABLE | The identifier for type of asset code, can be a alphanumeric with 4 characters, 12 characters or the native asset to the network, XLM.<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation                   &#124;<br>&#124; ---- &#124; --------------------------- &#124;<br>&#124; 1    &#124; Payment                     &#124;<br>&#124; 2    &#124; Path Payment Strict Receive &#124;<br>&#124; 6    &#124; Change Trust                &#124;<br>&#124; 7    &#124; Allow Trust                 &#124;<br>&#124; 13   &#124; Path Payment Strict Send    &#124;<br>&#124; 19   &#124; Clawback                    &#124;<br>&#124; 21   &#124; Set Trustline Flags         &#124;<br><br>#### Notes:<br><br>XLM is the native asset to the network. XLM has no asset code or issuer representation and will instead be displayed with an asset type of 'native' | 资产 · 类型 <br>PUBLISHER_METADATA |
| authorize | — | 0 | 16 | BOOLEAN | NULLABLE | Indicates whether the trustline is authorized. 0 is if the account is not authorized to transact with the asset in any way. 1 if the account is authorized to transact with the asset. 2 if the account is authorized to maintain orders, but not to perform other transactions.<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation   &#124;<br>&#124; ---- &#124; ----------- &#124;<br>&#124; 7    &#124; Allow Trust &#124; | `authorize` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| authorize_to_maintain_liabilities | — | 0 | 84 | BOOLEAN | NULLABLE | Indicates whether the trustline is authorized. 0 is if the account is not authorized to transact with the asset in any way. 1 if the account is authorized to transact with the asset. 2 if the account is authorized to maintain orders, but not to perform other transactions.<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation   &#124;<br>&#124; ---- &#124; ----------- &#124;<br>&#124; 7    &#124; Allow Trust &#124; | authorize · 接收方 · maintain · liabilities（BOOLEAN）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| balance_id | — | 0 | 17 | STRING | NULLABLE | The balance id of the claimable balance which is claimed or no longer sponsored<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation                  &#124;<br>&#124; ---- &#124; -------------------------- &#124;<br>&#124; 15   &#124; Claim Claimable Balance    &#124;<br>&#124; 20   &#124; Clawback Claimable Balance &#124; | 余额 · 标识 <br>PUBLISHER_METADATA |
| balance_id_strkey | — | 0 | 174 | STRING | NULLABLE | The claimable balance identifier encoded as a strkey, a base32 string starting with `B`. This is the form Horizon and the SDKs use; `balance_id` holds the same identifier as hex. | 余额 · 标识 · strkey（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| base_fee | — | 0 | 155 | INTEGER | NULLABLE | The fee (in stroops) the network charges per operation in a transaction for the given ledger. The minimum base fee is 100, with the ability to increase if transaction demand exceeds ledger capacity. When this occurs, the ledger enters surge pricing.<br><br>- Required Field<br><br>#### Notes:<br><br>The stroop is the fractional representation of a lumen (XLM). 1 stroop is 0.0000001 XLM. | 基础 · 手续费 <br>PUBLISHER_METADATA |
| base_reserve | — | 0 | 156 | INTEGER | NULLABLE | The reserve (in stroops) the network requires an account to retain as a minimum balance in order to be a valid account on the network. The current minimum reserve is 10 XLM.<br><br>- Required Field<br><br>#### Notes:<br><br>The stroop is the fractional representation of a lumen (XLM). 1 stroop is 0.0000001 XLM. | 基础储备额 <br>PUBLISHER_METADATA |
| batch_id | — | 0 | 162 | STRING | NULLABLE | String representation of the run id for a given DAG in Airflow. Takes the form of "scheduled__&lt;batch_end_date&gt;-&lt;dag_alias&gt;". Batch ids are unique to the batch and help with monitoring and rerun capabilities | 批次 · 标识 <br>PUBLISHER_METADATA |
| batch_run_date | — | 0 | 163 | DATETIME | NULLABLE | The start date for the batch interval. When taken with the date in the batch_id, the date represents the interval of ledgers processed. The batch run date can be seen as a proxy of closed_at for a ledger. | 批任务运行日期 <br>PUBLISHER_METADATA |
| begin_sponsor | — | 0 | 81 | STRING | NULLABLE | The account address of the account which initiated the sponsorship<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation                      &#124;<br>&#124; ---- &#124; ------------------------------ &#124;<br>&#124; 17   &#124; End Sponsoring Future Reserves &#124; | begin · 赞助账户（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| begin_sponsor_muxed | — | 0 | 82 | STRING | NULLABLE | If the initiating sponsorship account is multiplexed, the virtual address<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation                      &#124;<br>&#124; ---- &#124; ------------------------------ &#124;<br>&#124; 17   &#124; End Sponsoring Future Reserves &#124; | begin · 赞助账户 · 复用（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| begin_sponsor_muxed_id | — | 0 | 83 | STRING | NULLABLE | If the initiating sponsorship account is multiplexed, the integer representation of the virtual address<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation                      &#124;<br>&#124; ---- &#124; ------------------------------ &#124;<br>&#124; 17   &#124; End Sponsoring Future Reserves &#124; | begin · 赞助账户 · 复用 · 标识（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| bump_to | — | 0 | 78 | STRING | NULLABLE | The new desired value of the source account's sequence number<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation     &#124;<br>&#124; ---- &#124; ------------- &#124;<br>&#124; 11   &#124; Bump Sequence &#124; | 提高 · 接收方 <br>PUBLISHER_METADATA |
| buying_asset_code | — | 0 | 24 | STRING | NULLABLE | The 4 or 12 character code representation of the asset that is either bought or offered to buy in a trade<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation                 &#124;<br>&#124; ---- &#124; ------------------------- &#124;<br>&#124; 3    &#124; Manage Sell Offer         &#124;<br>&#124; 4    &#124; Create Passive Sell Offer &#124;<br>&#124; 12   &#124; Manage Buy Offer          &#124; | 买入 · 资产 · 代码 <br>PUBLISHER_METADATA |
| buying_asset_issuer | — | 0 | 25 | STRING | NULLABLE | The account address of the original asset issuer that created the asset bought or offered to buy<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation                 &#124;<br>&#124; ---- &#124; ------------------------- &#124;<br>&#124; 3    &#124; Manage Sell Offer         &#124;<br>&#124; 4    &#124; Create Passive Sell Offer &#124;<br>&#124; 12   &#124; Manage Buy Offer          &#124; | 买入 · 资产 · 发行者 <br>PUBLISHER_METADATA |
| buying_asset_type | — | 0 | 26 | STRING | NULLABLE | The identifier for type of asset code, can be a alphanumeric with 4 characters, 12 characters or the native asset to the network, XLM.<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation                 &#124;<br>&#124; ---- &#124; ------------------------- &#124;<br>&#124; 3    &#124; Manage Sell Offer         &#124;<br>&#124; 4    &#124; Create Passive Sell Offer &#124;<br>&#124; 12   &#124; Manage Buy Offer          &#124;<br><br>#### Notes:<br><br>XLM is the native asset to the network. XLM has no asset code or issuer representation and will instead be displayed with an asset type of 'native' | 买入 · 资产 · 类型 <br>PUBLISHER_METADATA |
| claimant | — | 0 | 18 | STRING | NULLABLE | The account address of the account which claimed the claimable balance<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation               &#124;<br>&#124; ---- &#124; ----------------------- &#124;<br>&#124; 15   &#124; Claim Claimable Balance &#124; | 申领者 <br>PUBLISHER_METADATA |
| claimant_muxed | — | 0 | 19 | STRING | NULLABLE | If the account is multiplexed, the virtual address of the account which claimed the claimable balance<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation               &#124;<br>&#124; ---- &#124; ----------------------- &#124;<br>&#124; 15   &#124; Claim Claimable Balance &#124; | 申领者 · 复用 <br>PUBLISHER_METADATA |
| claimant_muxed_id | — | 0 | 20 | STRING | NULLABLE | If the account is multiplexed, an integer representation of the muxed account which claimed the balance<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation               &#124;<br>&#124; ---- &#124; ----------------------- &#124;<br>&#124; 15   &#124; Claim Claimable Balance &#124; | 申领者 · 复用 · 标识 <br>PUBLISHER_METADATA |
| claimants | — | 0 | 21 | RECORD | REPEATED | An unstructured field that lists account addresses eligible to claim a balance and the conditions which must be satisfied to claim the balance (typically time bound conditions)<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation                &#124;<br>&#124; ---- &#124; ------------------------ &#124;<br>&#124; 14   &#124; Create Claimable Balance &#124; | 申领者 <br>PUBLISHER_METADATA |
| claimants.destination | claimants | 1 | 1 | STRING | NULLABLE | 未提供 | 目标 <br>INFERRED |
| claimants.predicate | claimants | 1 | 2 | RECORD | REPEATED | 未提供 | 条件 <br>INFERRED |
| claimants.predicate.abs_before | claimants.predicate | 2 | 2 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.abs_before_epoch | claimants.predicate | 2 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.and | claimants.predicate | 2 | 5 | RECORD | REPEATED | 未提供 | 逻辑与 <br>INFERRED |
| claimants.predicate.and.abs_before | claimants.predicate.and | 3 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.and.abs_before_epoch | claimants.predicate.and | 3 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.and.and | claimants.predicate.and | 3 | 7 | RECORD | REPEATED | 未提供 | 逻辑与 <br>INFERRED |
| claimants.predicate.and.and.abs_before | claimants.predicate.and.and | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.and.and.abs_before_epoch | claimants.predicate.and.and | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.and.and.rel_before | claimants.predicate.and.and | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.and.and.unconditional | claimants.predicate.and.and | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.and.not | claimants.predicate.and | 3 | 5 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| claimants.predicate.and.not.abs_before | claimants.predicate.and.not | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.and.not.abs_before_epoch | claimants.predicate.and.not | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.and.not.rel_before | claimants.predicate.and.not | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.and.not.unconditional | claimants.predicate.and.not | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.and.or | claimants.predicate.and | 3 | 6 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| claimants.predicate.and.or.abs_before | claimants.predicate.and.or | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.and.or.abs_before_epoch | claimants.predicate.and.or | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.and.or.or | claimants.predicate.and.or | 4 | 5 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| claimants.predicate.and.or.or.abs_before | claimants.predicate.and.or.or | 5 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.and.or.or.abs_before_epoch | claimants.predicate.and.or.or | 5 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.and.or.or.rel_before | claimants.predicate.and.or.or | 5 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.and.or.or.unconditional | claimants.predicate.and.or.or | 5 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.and.or.rel_before | claimants.predicate.and.or | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.and.or.unconditional | claimants.predicate.and.or | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.and.rel_before | claimants.predicate.and | 3 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.and.unconditional | claimants.predicate.and | 3 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.not | claimants.predicate | 2 | 6 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| claimants.predicate.not.abs_before | claimants.predicate.not | 3 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.not.abs_before_epoch | claimants.predicate.not | 3 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.not.and | claimants.predicate.not | 3 | 5 | RECORD | REPEATED | 未提供 | 逻辑与 <br>INFERRED |
| claimants.predicate.not.and.abs_before | claimants.predicate.not.and | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.not.and.abs_before_epoch | claimants.predicate.not.and | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.not.and.rel_before | claimants.predicate.not.and | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.not.and.unconditional | claimants.predicate.not.and | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.not.not | claimants.predicate.not | 3 | 7 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| claimants.predicate.not.not.abs_before | claimants.predicate.not.not | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.not.not.abs_before_epoch | claimants.predicate.not.not | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.not.not.rel_before | claimants.predicate.not.not | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.not.not.unconditional | claimants.predicate.not.not | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.not.or | claimants.predicate.not | 3 | 6 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| claimants.predicate.not.or.abs_before | claimants.predicate.not.or | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.not.or.abs_before_epoch | claimants.predicate.not.or | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.not.or.rel_before | claimants.predicate.not.or | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.not.or.unconditional | claimants.predicate.not.or | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.not.rel_before | claimants.predicate.not | 3 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.not.unconditional | claimants.predicate.not | 3 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.or | claimants.predicate | 2 | 7 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| claimants.predicate.or.abs_before | claimants.predicate.or | 3 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.or.abs_before_epoch | claimants.predicate.or | 3 | 3 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.or.and | claimants.predicate.or | 3 | 7 | RECORD | REPEATED | 未提供 | 逻辑与 <br>INFERRED |
| claimants.predicate.or.and.abs_before | claimants.predicate.or.and | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.or.and.abs_before_epoch | claimants.predicate.or.and | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.or.and.not | claimants.predicate.or.and | 4 | 5 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| claimants.predicate.or.and.not.abs_before | claimants.predicate.or.and.not | 5 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.or.and.not.abs_before_epoch | claimants.predicate.or.and.not | 5 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.or.and.not.rel_before | claimants.predicate.or.and.not | 5 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.or.and.not.unconditional | claimants.predicate.or.and.not | 5 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.or.and.rel_before | claimants.predicate.or.and | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.or.and.unconditional | claimants.predicate.or.and | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.or.not | claimants.predicate.or | 3 | 4 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| claimants.predicate.or.not.abs_before | claimants.predicate.or.not | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.or.not.abs_before_epoch | claimants.predicate.or.not | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.or.not.rel_before | claimants.predicate.or.not | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.or.not.unconditional | claimants.predicate.or.not | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.or.or | claimants.predicate.or | 3 | 6 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| claimants.predicate.or.or.abs_before | claimants.predicate.or.or | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.or.or.abs_before_epoch | claimants.predicate.or.or | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.or.or.rel_before | claimants.predicate.or.or | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.or.or.unconditional | claimants.predicate.or.or | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.or.rel_before | claimants.predicate.or | 3 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.or.unconditional | claimants.predicate.or | 3 | 5 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.rel_before | claimants.predicate | 2 | 3 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.unconditional | claimants.predicate | 2 | 1 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| clawback_enabled | — | 0 | 85 | BOOLEAN | NULLABLE | Indicates whether the asset can be clawed back by the asset issuer<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation   &#124;<br>&#124; ---- &#124; ----------- &#124;<br>&#124; 5    &#124; Set Options &#124;<br>&#124; 7    &#124; Allow Trust &#124; | `clawback_enabled` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| clear_flags | — | 0 | 75 | INTEGER | REPEATED | Array of numeric values of the flags cleared for a given trustline in the operation. If the flag was originally set, this will delete the flag<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation           &#124;<br>&#124; ---- &#124; ------------------- &#124;<br>&#124; 21   &#124; Set Trustline Flags &#124;<br><br>#### Notes:<br><br>&#124; Values &#124; Flags          &#124;<br>&#124; ------ &#124; -------------- &#124;<br>&#124; 1      &#124; Auth Required  &#124;<br>&#124; 2      &#124; Auth Revocable &#124;<br>&#124; 4      &#124; Auth Immutable &#124; | clear · 标志位（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| clear_flags_s | — | 0 | 76 | STRING | REPEATED | Array of string values of the flags cleared for a given trustline in the operation. If the flag was originally set, this will delete the flag<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation           &#124;<br>&#124; ---- &#124; ------------------- &#124;<br>&#124; 21   &#124; Set Trustline Flags &#124;<br><br>#### Notes:<br><br>&#124; Flags          &#124;<br>&#124; -------------- &#124;<br>&#124; Auth Required  &#124;<br>&#124; Auth Revocable &#124;<br>&#124; Auth Immutable &#124; | clear · 标志位 · 签名的 s 分量或协议专用字段，见原文（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| closed_at | — | 0 | 151 | TIMESTAMP | NULLABLE | Timestamp in UTC when this ledger closed and committed to the network. Ledgers are expected to close ~every 5 seconds | 关闭时间 <br>PUBLISHER_METADATA |
| contract_code_hash | — | 0 | 115 | STRING | NULLABLE | Soroban contract code hash | 合约 · 代码 · 哈希值 <br>PUBLISHER_METADATA |
| contract_id | — | 0 | 114 | STRING | NULLABLE | Soroban contract id | 合约标识 <br>PUBLISHER_METADATA |
| d | — | 0 | 47 | INTEGER | NULLABLE | The price ratio of the sold asset: bought asset. When taken with price_n, the price can be calculated by price_n/price_d | `d` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| data_account_id | — | 0 | 22 | STRING | NULLABLE | The account address of the account whose data entry is no longer sponsored<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation          &#124;<br>&#124; ---- &#124; ------------------ &#124;<br>&#124; 18   &#124; Revoke Sponsorship &#124; | 数据 · 账户 · 标识 <br>PUBLISHER_METADATA |
| data_name | — | 0 | 23 | STRING | NULLABLE | The name of the data entry which is no longer sponsored<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation          &#124;<br>&#124; ---- &#124; ------------------ &#124;<br>&#124; 18   &#124; Revoke Sponsorship &#124; | 数据 · 名称 <br>PUBLISHER_METADATA |
| destination_min | — | 0 | 77 | STRING | NULLABLE | The minimum amount to be received, designated in the expected destination asset<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation                &#124;<br>&#124; ---- &#124; ------------------------ &#124;<br>&#124; 13   &#124; Path Payment Strict Send &#124;<br><br>#### Notes:<br><br>Exchanging an asset causes a small amount of the asset value to be spent in fees and exchange rates. The sender can specify a guaranteed minimum amount they want sent to the recipient to ensure they receive a specified value. | 目标 · 最小 <br>PUBLISHER_METADATA |
| details_json | — | 0 | 161 | JSON | NULLABLE | Record that contains details based on the type of operation executed. Each operation will return its own relevant details, with the rest of the details as null | details · JSON（JSON）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| extend_to | — | 0 | 113 | INTEGER | NULLABLE | Soroban field - ledger extended to<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation            &#124;<br>&#124; ---- &#124; -------------------- &#124;<br>&#124; 25   &#124; Extend Footprint Ttl &#124; | extend · 接收方（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| extra_signers | — | 0 | 138 | STRING | REPEATED | An array of up to two additional signers that must have corresponding signatures for this transaction to be valid | 额外 · signers（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| failed_transaction_count | — | 0 | 160 | INTEGER | NULLABLE | The number of failed transactions submitted to the network in this ledger. The transaction was still paid for but contained an error that prevented it from executing | failed · 交易 · 数量（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| fee_account | — | 0 | 130 | STRING | NULLABLE | An account that is not the originating source account for a transaction is allowed to pay transaction fees on behalf of the source account.<br>These accounts are called fee accounts and incur all transaction costs for the source account. | 手续费 · 账户 <br>PUBLISHER_METADATA |
| fee_account_muxed | — | 0 | 133 | STRING | NULLABLE | If the fee account that sponsors fee is a multiplexed account, the virtual address will be listed here | 手续费 · 账户 · 复用 <br>PUBLISHER_METADATA |
| fee_charged | — | 0 | 129 | INTEGER | NULLABLE | The net total fee (in stroops) actually deducted from the account after all refunds. This is what the submitter ultimately pays. For Classic transactions, fee_charged is the inclusion fee. For Soroban transactions, `fee_charged = inclusion_fee_charged + non_refundable_resource_fee_charged + refundable_resource_fee_charged -  resource_fee_refund`.<br><br>#### Notes:<br><br>The stroop is the fractional representation of a lumen (XLM). 1 stroop is 0.0000001 XLM. | 实际收取的手续费 <br>PUBLISHER_METADATA |
| fee_pool | — | 0 | 154 | INTEGER | NULLABLE | The cumulative sum of all transaction fees (in stroops) ever collected by the network as of this ledger's close. This is a running balance stored in the ledger header, not the fees for a single ledger.<br><br>- Required Field | 手续费 · 资金池 <br>PUBLISHER_METADATA |
| from | — | 0 | 27 | STRING | NULLABLE | The account address from which the payment/contract originates (the sender account)<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation                   &#124;<br>&#124; ---- &#124; --------------------------- &#124;<br>&#124; 1    &#124; Payment                     &#124;<br>&#124; 2    &#124; Path Payment Strict Receive &#124;<br>&#124; 13   &#124; Path Payment Strict Send    &#124;<br>&#124; 19   &#124; Clawback                    &#124;<br>&#124; 24   &#124; Invoke Host Function        &#124; | 发出方 <br>PUBLISHER_METADATA |
| from_muxed | — | 0 | 28 | STRING | NULLABLE | If the account is multiplexed, the virtual address of the sender account<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation                   &#124;<br>&#124; ---- &#124; --------------------------- &#124;<br>&#124; 1    &#124; Payment                     &#124;<br>&#124; 2    &#124; Path Payment Strict Receive &#124;<br>&#124; 13   &#124; Path Payment Strict Send    &#124;<br>&#124; 19   &#124; Clawback                    &#124; | 发出方 · 复用 <br>PUBLISHER_METADATA |
| from_muxed_id | — | 0 | 29 | STRING | NULLABLE | If the account is multiplexed, the integer representation of the virtual address of the sender account<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation                   &#124;<br>&#124; ---- &#124; --------------------------- &#124;<br>&#124; 1    &#124; Payment                     &#124;<br>&#124; 2    &#124; Path Payment Strict Receive &#124;<br>&#124; 13   &#124; Path Payment Strict Send    &#124;<br>&#124; 19   &#124; Clawback                    &#124; | 发出方 · 复用 · 标识 <br>PUBLISHER_METADATA |
| function | — | 0 | 110 | STRING | NULLABLE | Soroban field - invoke_host_function function type<br><br>&#124; Type                                               &#124;<br>&#124; -------------------------------------------------- &#124;<br>&#124; HostFunctionTypeHostFunctionTypeInvokeContract     &#124;<br>&#124; HostFunctionTypeHostFunctionTypeCreateContract     &#124;<br>&#124; HostFunctionTypeHostFunctionTypeUploadContractWasm &#124;<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation            &#124;<br>&#124; ---- &#124; -------------------- &#124;<br>&#124; 24   &#124; Invoke Host Function &#124; | 函数 <br>PUBLISHER_METADATA |
| funder | — | 0 | 30 | STRING | NULLABLE | When a new account is created, an account address "funds" the new account<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation      &#124;<br>&#124; ---- &#124; -------------- &#124;<br>&#124; 0    &#124; Create Account &#124; | `funder` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| funder_muxed | — | 0 | 31 | STRING | NULLABLE | If the account is multiplexed, the virtual address of the account funding the new account<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation      &#124;<br>&#124; ---- &#124; -------------- &#124;<br>&#124; 0    &#124; Create Account &#124; | funder · 复用（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| funder_muxed_id | — | 0 | 32 | STRING | NULLABLE | If the account is multiplexed, the integer representation of the account funding the new account<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation      &#124;<br>&#124; ---- &#124; -------------- &#124;<br>&#124; 0    &#124; Create Account &#124; | funder · 复用 · 标识（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| high_threshold | — | 0 | 33 | INTEGER | NULLABLE | The sum of the weight of all signatures that sign a transaction for the high threshold operation. The weight must exceed the set threshold for the operation to succeed.<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation   &#124;<br>&#124; ---- &#124; ----------- &#124;<br>&#124; 5    &#124; Set Options &#124;<br><br>#### Notes:<br><br>Each operation falls under a specific threshold category: low, medium or high. Thresholds define the level of privilege an operation needs in order to succeed (this is a security measure)<br><br>&#124; Security &#124; Operations                                                                   &#124;<br>&#124; -------- &#124; ---------------------------------------------------------------------------- &#124;<br>&#124; Low      &#124; Allow Trust, Set Trust Line Flags, Bump Sequence and Claim Claimable Balance &#124;<br>&#124; Medium   &#124; Everything Else                                                              &#124;<br>&#124; High     &#124; Account Merge, Set Options                                                   &#124; | 高 · 阈值 <br>PUBLISHER_METADATA |
| home_domain | — | 0 | 34 | STRING | NULLABLE | The home domain used for the stellar.toml file discovery<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation   &#124;<br>&#124; ---- &#124; ----------- &#124;<br>&#124; 5    &#124; Set Options &#124; | `home_domain` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| inclusion_fee_bid | — | 0 | 144 | INTEGER | NULLABLE | The maximum the submitter is willing to pay to be included in the ledger (i.e., to compete for ledger space). This is the "tip" to get prioritized during surge pricing. Soroban transactions only. | inclusion · 手续费 · bid（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| inclusion_fee_charged | — | 0 | 145 | INTEGER | NULLABLE | The inclusion fee actually charged. During normal conditions this is 100 stroops for a transaction and 200 for a fee-bump transaction. In surge pricing, this is the lowest amount needed for the transaction to make it into the ledger (as long as it is within the ceiling of the inclusion fee bid). Soroban transactions only. | inclusion · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| inflation_dest | — | 0 | 35 | STRING | NULLABLE | The account address specifying where to send inflation funds. The concept of inflation on the network has been discontinued<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation   &#124;<br>&#124; ---- &#124; ----------- &#124;<br>&#124; 5    &#124; Set Options &#124;<br><br>## _Removed Field_<br><br>- Inflation was retired from the network in 2019. | `inflation_dest` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| into | — | 0 | 36 | STRING | NULLABLE | The account address receiving the deleted account's lumens. This is the account in which the intended deleted account will be merged<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation     &#124;<br>&#124; ---- &#124; ------------- &#124;<br>&#124; 8    &#124; Account Merge &#124; | `into` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| into_muxed | — | 0 | 37 | STRING | NULLABLE | If the account is multiplexed, the virtual address of the account receive the deleted account's lumens<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation     &#124;<br>&#124; ---- &#124; ------------- &#124;<br>&#124; 8    &#124; Account Merge &#124; | into · 复用（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| into_muxed_id | — | 0 | 38 | STRING | NULLABLE | If the account is multiplexed, the integer representation of the account receiving the deleted account's lumens<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation     &#124;<br>&#124; ---- &#124; ------------- &#124;<br>&#124; 8    &#124; Account Merge &#124; | into · 复用 · 标识（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| ledger_bounds | — | 0 | 134 | STRING | NULLABLE | A transaction precondition that can be set to determine valid conditions for a transaction to be submitted to the network.<br>Ledger bounds allow the user to specify a minimum and maxiumum ledger sequence number in which the transaction can successfully execute | 账本 · bounds（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| ledger_hash | — | 0 | 147 | STRING | NULLABLE | The hex-encoded SHA-256 hash that represents the ledger's XDR-encoded form<br><br>- Required Field | 账本 · 哈希值 <br>PUBLISHER_METADATA |
| ledger_id | — | 0 | 152 | INTEGER | NULLABLE | Unique identifier for the ledger<br><br>- Primary Key | 账本 · 标识 <br>PUBLISHER_METADATA |
| ledger_operation_count | — | 0 | 150 | INTEGER | NULLABLE | The total number of successful operations applied to this ledger<br><br>- Required Field<br><br>#### Notes:<br><br>Defaults to 0 | 账本 · 操作 · 数量 <br>PUBLISHER_METADATA |
| ledger_sequence | — | 0 | 119 | INTEGER | NULLABLE | The sequence number of this ledger. It represents the order of the ledger within the Stellar blockchain. Each ledger has a unique sequence number that increments with every new ledger, ensuring that ledgers are processed in the correct order.<br><br>- Cluster Field<br>- Required Field | 账本序列号 <br>PUBLISHER_METADATA |
| limit | — | 0 | 39 | FLOAT | NULLABLE | The upper bound amount of an asset that an account can hold<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation    &#124;<br>&#124; ---- &#124; ------------ &#124;<br>&#124; 6    &#124; Change Trust &#124; | 上限 <br>PUBLISHER_METADATA |
| liquidity_pool_id | — | 0 | 86 | STRING | NULLABLE | Unique identifier for a liquidity pool<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation               &#124;<br>&#124; ---- &#124; ----------------------- &#124;<br>&#124; 6    &#124; Change Trust            &#124;<br>&#124; 18   &#124; Revoke Sponsorship      &#124;<br>&#124; 22   &#124; Liquidity Pool Deposit  &#124;<br>&#124; 23   &#124; Liquidity Pool Withdraw &#124;<br><br>#### Notes:<br><br>Liquidity pools are automated money markets between an asset pair. A given pool will only ever have two assets unless there is a protocol change | 流动性 · 资金池 · 标识 <br>PUBLISHER_METADATA |
| liquidity_pool_id_strkey | — | 0 | 175 | STRING | NULLABLE | The liquidity pool identifier encoded as a strkey, a base32 string starting with `L`. This is the form Horizon and the SDKs use; `liquidity_pool_id` holds the same identifier as hex. | 流动性 · 资金池 · 标识 · strkey（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| low_threshold | — | 0 | 40 | INTEGER | NULLABLE | The sum of the weight of all signatures that sign a transaction for the low threshold operation. The weight must exceed the set threshold for the operation to succeed.<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation   &#124;<br>&#124; ---- &#124; ----------- &#124;<br>&#124; 5    &#124; Set Options &#124;<br><br>#### Notes:<br><br>Each operation falls under a specific threshold category: low, medium or high. Thresholds define the level of privilege an operation needs in order to succeed (this is a security measure)<br><br>&#124; Security &#124; Operations                                                                   &#124;<br>&#124; -------- &#124; ---------------------------------------------------------------------------- &#124;<br>&#124; Low      &#124; Allow Trust, Set Trust Line Flags, Bump Sequence and Claim Claimable Balance &#124;<br>&#124; Medium   &#124; Everything Else                                                              &#124;<br>&#124; High     &#124; Account Merge, Set Options                                                   &#124; | 低 · 阈值 <br>PUBLISHER_METADATA |
| master_key_weight | — | 0 | 41 | INTEGER | NULLABLE | An accounts private key is called the master key. For signing transactions, the account holder can specify a weight for the master key, which contributes to thresholds validation when processing a transaction.<br><br>- Domain Values: Integers from 1 to 255<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation   &#124;<br>&#124; ---- &#124; ----------- &#124;<br>&#124; 5    &#124; Set Options &#124;<br><br>#### Notes:<br><br>Defaults to 1 | master · 键 · 权重（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| max_fee | — | 0 | 122 | INTEGER | NULLABLE | The maximum total fee (in stroops) the inner transaction is willing to pay. For non-fee-bump Soroban transactions, this is the ceiling. For fee-bump transactions, this is superseded by new_max_fee. For Classic transactions, this is the maximum the submitter will pay for inclusion.<br><br>- Required Field<br><br>#### Notes:<br><br>The stroop is the fractional representation of a lumen (XLM). 1 stroop is 0.0000001 XLM. | 最大 · 手续费 <br>PUBLISHER_METADATA |
| max_price | — | 0 | 99 | FLOAT | NULLABLE | The floating point value indicating the maximum exchange rate for this deposit operation. Reported as Reserve A / Reserve B.<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation              &#124;<br>&#124; ---- &#124; ---------------------- &#124;<br>&#124; 22   &#124; Liquidity Pool Deposit &#124;<br><br>#### Notes:<br><br>Market rates fluctuate for pricing and the source account can specify a maximum price they expect to receive as a ratio of the two assets in the pool | 最大 · 价格 <br>PUBLISHER_METADATA |
| max_price_r | — | 0 | 100 | RECORD | REPEATED | A fractional representation of the prices of the two assets in a pool. The n is the numerator (value of asset a) and the d is the denominator (value of asset b).<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation              &#124;<br>&#124; ---- &#124; ---------------------- &#124;<br>&#124; 22   &#124; Liquidity Pool Deposit &#124; | 最大 · 价格 · 签名的 r 分量或协议专用字段，见原文 <br>PUBLISHER_METADATA |
| max_price_r.d | max_price_r | 1 | 1 | INTEGER | NULLABLE | 未提供 | `d` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| max_price_r.n | max_price_r | 1 | 2 | INTEGER | NULLABLE | 未提供 | `n` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| max_tx_set_size | — | 0 | 157 | INTEGER | NULLABLE | The maximum number of operations that Stellar validator nodes have agreed to process in a given ledger. Since Protocol 11, ledger capacity has been measured in operations rather than transactions.<br><br>- Required Field | 最大 · 交易 · set · 大小（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| med_threshold | — | 0 | 42 | INTEGER | NULLABLE | The sum of the weight of all signatures that sign a transaction for the medium threshold operation. The weight must exceed the set threshold for the operation to succeed.<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation   &#124;<br>&#124; ---- &#124; ----------- &#124;<br>&#124; 5    &#124; Set Options &#124;<br><br>#### Notes:<br><br>Each operation falls under a specific threshold category: low, medium or high. Thresholds define the level of privilege an operation needs in order to succeed (this is a security measure)<br><br>&#124; Security &#124; Operations                                                                   &#124;<br>&#124; -------- &#124; ---------------------------------------------------------------------------- &#124;<br>&#124; Low      &#124; Allow Trust, Set Trust Line Flags, Bump Sequence and Claim Claimable Balance &#124;<br>&#124; Medium   &#124; Everything Else                                                              &#124;<br>&#124; High     &#124; Account Merge, Set Options                                                   &#124; | med · 阈值（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| memo | — | 0 | 126 | STRING | NULLABLE | An optional freeform field that attaches a memo to a transaction<br><br>#### Notes:<br><br>Memos are heavily used by centralized exchanges to help with account management. | 附言 <br>PUBLISHER_METADATA |
| memo_type | — | 0 | 125 | STRING | NULLABLE | The type of memo.<br><br>- Required Field<br><br>&#124; Acceptable Values  &#124;<br>&#124; ------------------ &#124;<br>&#124; MemoTypeMemoHash   &#124;<br>&#124; MemoTypeMemoId     &#124;<br>&#124; MemoTypeMemoNone   &#124;<br>&#124; MemoTypeMemoReturn &#124;<br>&#124; MemoTypeMemoText   &#124;<br><br>#### Notes:<br><br>Defaults to `MemoTypeMemoNone` | 附言 · 类型 <br>PUBLISHER_METADATA |
| min_account_sequence | — | 0 | 135 | INTEGER | NULLABLE | A transaction precondition that can be set to determine valid conditions for a transaction to be submitted to the network.<br>This condition contains an integer representation of the lowest source account sequence number for which the transaction is valid | 最小 · 账户 · 序号 <br>PUBLISHER_METADATA |
| min_account_sequence_age | — | 0 | 136 | INTEGER | NULLABLE | A transaction precondition that can be set to determine valid conditions for a transaction to be submitted to the network.<br>This condition contains a minimum duration of time that must have passed since the source account's sequence number changed for the transaction to be valid | 最小 · 账户 · 序号 · age（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| min_account_sequence_ledger_gap | — | 0 | 137 | INTEGER | NULLABLE | A transaction precondition that can be set to determine valid conditions for a transaction to be submitted to the network.<br>This condition contains an integer representation of the minimum number of ledgers that must have closed since the source account's sequence number change for the transaction to be valid | 最小 · 账户 · 序号 · 账本 · gap（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| min_price | — | 0 | 97 | FLOAT | NULLABLE | The floating point value indicating the minimum exchange rate for this deposit operation. Reported as Reserve A / Reserve B.<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation              &#124;<br>&#124; ---- &#124; ---------------------- &#124;<br>&#124; 22   &#124; Liquidity Pool Deposit &#124;<br><br>#### Notes:<br><br>Market rates fluctuate for pricing and the source account can specify a maximum price they expect to receive as a ratio of the two assets in the pool | 最小 · 价格 <br>PUBLISHER_METADATA |
| min_price_r | — | 0 | 98 | RECORD | REPEATED | A fractional representation of the prices of the two assets in a pool. The n is the numerator (value of asset a) and the d is the denominator (value of asset b).<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation              &#124;<br>&#124; ---- &#124; ---------------------- &#124;<br>&#124; 22   &#124; Liquidity Pool Deposit &#124; | 最小 · 价格 · 签名的 r 分量或协议专用字段，见原文 <br>PUBLISHER_METADATA |
| min_price_r.d | min_price_r | 1 | 1 | INTEGER | NULLABLE | 未提供 | `d` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| min_price_r.n | min_price_r | 1 | 2 | INTEGER | NULLABLE | 未提供 | `n` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| n | — | 0 | 48 | INTEGER | NULLABLE | The price ratio of the sold asset: bought asset. When taken with price_d, the price can be calculated by price_n/price_d | `n` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| name | — | 0 | 43 | STRING | NULLABLE | The manage data operation allows an account to write and store data directly on the ledger in a key value pair format. The name is the key for a data entry.<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation   &#124;<br>&#124; ---- &#124; ----------- &#124;<br>&#124; 10   &#124; Manage Data &#124;<br><br>#### Notes:<br><br>If the name is new, the manage data operation will add the given name/value pair to the account. If the name is already present, the associated value will be modified. | 名称 <br>PUBLISHER_METADATA |
| new_max_fee | — | 0 | 131 | INTEGER | NULLABLE | The maximum total fee (in stroops) the fee-bump transaction is willing to pay. Only populated on fee-bump transactions. This is the actual ceiling used by the network, superseding max_fee. NULL if not a fee bump. | new · 最大 · 手续费（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| node_id | — | 0 | 165 | STRING | NULLABLE | The id of winning validator node which is allowed to write transaction set to the network. The winning validator is decided by the network. | node · 标识（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| non_refundable_resource_fee_charged | — | 0 | 168 | INTEGER | NULLABLE | The resource fee for non-refundable resources: CPU instructions, read bytes, write bytes, and bandwidth (tx size). Charged based on what was declared in the envelope, regardless of whether the transaction succeeds or fails. From SorobanTransactionMetaExtV1 in tx metadata. | non · refundable · 资源 · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| offer_id | — | 0 | 44 | INTEGER | NULLABLE | The unique id for the offer. This id can be joined with the 'offers' table<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation          &#124;<br>&#124; ---- &#124; ------------------ &#124;<br>&#124; 3    &#124; Manage Sell Offer  &#124;<br>&#124; 12   &#124; Manage Buy Offer   &#124;<br>&#124; 18   &#124; Revoke Sponsorship &#124; | 委托单 · 标识 <br>PUBLISHER_METADATA |
| op_account_id | — | 0 | 9 | STRING | NULLABLE | The address of the account which is no longer sponsored<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation          &#124;<br>&#124; ---- &#124; ------------------ &#124;<br>&#124; 18   &#124; Revoke Sponsorship &#124; | 操作 · 账户 · 标识 <br>PUBLISHER_METADATA |
| op_account_muxed | — | 0 | 8 | STRING | NULLABLE | The virtual address of the account if the account is multiplexed<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation     &#124;<br>&#124; ---- &#124; ------------- &#124;<br>&#124; 8    &#124; Account Merge &#124; | 操作 · 账户 · 复用 <br>PUBLISHER_METADATA |
| op_account_muxed_id | — | 0 | 10 | STRING | NULLABLE | Integer representation of the virtual address of the account if the account is multiplexed.<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation     &#124;<br>&#124; ---- &#124; ------------- &#124;<br>&#124; 8    &#124; Account Merge &#124; | 操作 · 账户 · 复用 · 标识 <br>PUBLISHER_METADATA |
| op_id | — | 0 | 1 | INTEGER | NULLABLE | Unique identifier for an operation.<br><br>- Primary Key<br>- Natural Key<br>- Cluster Field<br>- Required Field<br><br>#### Notes:<br><br>The operation id is the transaction id + order number | 操作 · 标识 <br>PUBLISHER_METADATA |
| op_source_account | — | 0 | 2 | STRING | NULLABLE | The account address that originates the operation<br><br>- Cluster Field<br>- Required Field<br><br>#### Notes:<br><br>Defaults to '' | 操作 · 来源 · 账户 <br>PUBLISHER_METADATA |
| op_source_account_muxed | — | 0 | 3 | STRING | NULLABLE | If an account is multiplexed (muxed), the virtual account address that originates the operation | 操作 · 来源 · 账户 · 复用 <br>PUBLISHER_METADATA |
| operation_result_code | — | 0 | 116 | STRING | NULLABLE | The result code returned when the Stellar Network applies an operation. This code is helpful for understanding failed transactions. | 操作 · 结果 · 代码 <br>PUBLISHER_METADATA |
| operation_trace_code | — | 0 | 117 | STRING | NULLABLE | The trace code returned when an operation is applied to the Stellar Network. This code is helpful for understanding failure types. | 操作 · 执行轨迹 · 代码 <br>PUBLISHER_METADATA |
| parameters | — | 0 | 108 | RECORD | REPEATED | Soroban field - parameters from contract function call<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation            &#124;<br>&#124; ---- &#124; -------------------- &#124;<br>&#124; 24   &#124; Invoke Host Function &#124; | `parameters` 字段（RECORD，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| parameters.type | parameters | 1 | 1 | STRING | NULLABLE | 未提供 | 类型 <br>INFERRED |
| parameters.value | parameters | 1 | 2 | STRING | NULLABLE | 未提供 | 值 <br>INFERRED |
| parameters_decoded | — | 0 | 109 | RECORD | REPEATED | Soroban field - the parameters from the contract function call, in the same order as `parameters`, with each ScVal decoded to a human-readable value<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation            &#124;<br>&#124; ---- &#124; -------------------- &#124;<br>&#124; 24   &#124; Invoke Host Function &#124; | parameters · 已解码（RECORD）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| parameters_decoded.type | parameters_decoded | 1 | 1 | STRING | NULLABLE | 未提供 | 类型 <br>INFERRED |
| parameters_decoded.value | parameters_decoded | 1 | 2 | STRING | NULLABLE | 未提供 | 值 <br>INFERRED |
| path | — | 0 | 45 | RECORD | REPEATED | Path payments maximize the best exchange rate path when sending money from one asset to another asset.The intermediary assets that this path hops through will be reported in the record. This feature is especially useful when the market between the original asset pair is illiquid.<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation                   &#124;<br>&#124; ---- &#124; --------------------------- &#124;<br>&#124; 2    &#124; Path Payment Strict Receive &#124;<br>&#124; 13   &#124; Path Payment Strict Send    &#124;<br><br>#### Notes:<br><br>Up to 6 paths are permitted for a single payment.<br>Example: sending EUR -- MXN could look like EUR -- BTC -- CNY -- XLM -- MXN to maximize the best exchange rate. Payments are atomic, so if an exchange in the middle of a path payment fails, the entire payment will fail which means the user will keep their original funds. They will not be stuck with an intermediary asset in the event of payment failure. | `path` 字段（RECORD，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| path.asset_code | path | 1 | 1 | STRING | NULLABLE | 未提供 | 资产 · 代码 <br>INFERRED |
| path.asset_issuer | path | 1 | 2 | STRING | NULLABLE | 未提供 | 资产 · 发行者 <br>INFERRED |
| path.asset_type | path | 1 | 3 | STRING | NULLABLE | 未提供 | 资产 · 类型 <br>INFERRED |
| previous_ledger_hash | — | 0 | 148 | STRING | NULLABLE | The hex-encoded SHA-256 hash of the ledger that immediately precedes this ledger | 前一账本的哈希 <br>PUBLISHER_METADATA |
| price | — | 0 | 46 | FLOAT | NULLABLE | The ratio of selling asset to buying asset. This is a number representing how many units of a selling asset it takes to get 1 unit of a buying asset.<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation                 &#124;<br>&#124; ---- &#124; ------------------------- &#124;<br>&#124; 3    &#124; Manage Sell Offer         &#124;<br>&#124; 4    &#124; Create Passive Sell Offer &#124;<br>&#124; 12   &#124; Manage Buy Offer          &#124; | 价格 <br>PUBLISHER_METADATA |
| protocol_version | — | 0 | 158 | INTEGER | NULLABLE | The protocol verstion that the Stellar network was running when this ledger was committed. Protocol versions are released ~every 6 months.<br><br>- Required Field | 协议 · 版本 <br>PUBLISHER_METADATA |
| refundable_fee | — | 0 | 172 | INTEGER | NULLABLE | The portion of the transaction fee that is refundable under certain conditions. This field indicates the amount that can be returned to the transaction initiator if the transaction does not fully execute or meets specific refund criteria. | refundable · 手续费（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| refundable_resource_fee_charged | — | 0 | 169 | INTEGER | NULLABLE | The resource fee for refundable resources: rent, events, and return value. Charged based on actual usage after execution. Will be 0 for failed transactions since refundable resources are only consumed on success. From SorobanTransactionMetaExtV1 in tx metadata. | refundable · 资源 · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| rent_fee_charged | — | 0 | 170 | INTEGER | NULLABLE | The portion of refundable_resource_fee_charged that went to ledger entry TTL extensions (rent). The remainder (refundable_resource_fee_charged - rent_fee_charged) covers events and return value fees. From SorobanTransactionMetaExtV1 in tx metadata. | rent · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| reserve_a_asset_code | — | 0 | 88 | STRING | NULLABLE | The 4 or 12 character code representation of the asset of one of the two asset pairs in a liquidity pool<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation               &#124;<br>&#124; ---- &#124; ----------------------- &#124;<br>&#124; 22   &#124; Liquidity Pool Deposit  &#124;<br>&#124; 23   &#124; Liquidity Pool Withdraw &#124; | reserve · a · 资产 · 代码（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| reserve_a_asset_issuer | — | 0 | 89 | STRING | NULLABLE | The account address of the original asset issuer that created one of the two asset pairs in the liquidity pool<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation               &#124;<br>&#124; ---- &#124; ----------------------- &#124;<br>&#124; 22   &#124; Liquidity Pool Deposit  &#124;<br>&#124; 23   &#124; Liquidity Pool Withdraw &#124; | reserve · a · 资产 · 发行者（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| reserve_a_asset_type | — | 0 | 87 | STRING | NULLABLE | The identifier for type of asset code, can be a alphanumeric with 4 characters, 12 characters or the native asset to the network, XLM.<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation               &#124;<br>&#124; ---- &#124; ----------------------- &#124;<br>&#124; 22   &#124; Liquidity Pool Deposit  &#124;<br>&#124; 23   &#124; Liquidity Pool Withdraw &#124; | reserve · a · 资产 · 类型（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| reserve_a_deposit_amount | — | 0 | 91 | FLOAT | NULLABLE | The amount of reserve a that ended up actually deposited into the pool<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation              &#124;<br>&#124; ---- &#124; ---------------------- &#124;<br>&#124; 22   &#124; Liquidity Pool Deposit &#124; | reserve · a · 存入 · 金额（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| reserve_a_max_amount | — | 0 | 90 | FLOAT | NULLABLE | The maximum amount of reserve a that can be deposited into the pool.<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation              &#124;<br>&#124; ---- &#124; ---------------------- &#124;<br>&#124; 22   &#124; Liquidity Pool Deposit &#124;<br><br>#### Notes:<br><br>Deposit operations calculate via formula how much of both asset a and asset b should be deposited out of a source account and into a pool. The source account must deposit an equivalent value of both asset a and b. Since markets fluctuate, a maximum amount will specify the upper limit of an asset the account is willing to deposit. | reserve · a · 最大 · 金额（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| reserve_a_min_amount | — | 0 | 102 | FLOAT | NULLABLE | The minimum amount of reserve a that can be withdrawn from the pool.<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation               &#124;<br>&#124; ---- &#124; ----------------------- &#124;<br>&#124; 23   &#124; Liquidity Pool Withdraw &#124; | reserve · a · 最小 · 金额（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| reserve_a_withdraw_amount | — | 0 | 105 | FLOAT | NULLABLE | The amount of reserve a that ended up actually withdrawn from the pool.<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation               &#124;<br>&#124; ---- &#124; ----------------------- &#124;<br>&#124; 23   &#124; Liquidity Pool Withdraw &#124; | reserve · a · withdraw · 金额（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| reserve_b_asset_code | — | 0 | 93 | STRING | NULLABLE | The 4 or 12 character code representation of the asset of one of the two asset pairs in a liquidity pool.<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation               &#124;<br>&#124; ---- &#124; ----------------------- &#124;<br>&#124; 22   &#124; Liquidity Pool Deposit  &#124;<br>&#124; 23   &#124; Liquidity Pool Withdraw &#124; | reserve · b · 资产 · 代码（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| reserve_b_asset_issuer | — | 0 | 94 | STRING | NULLABLE | The account address of the original asset issuer that created one of the two asset pairs in the liquidity pool.<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation               &#124;<br>&#124; ---- &#124; ----------------------- &#124;<br>&#124; 22   &#124; Liquidity Pool Deposit  &#124;<br>&#124; 23   &#124; Liquidity Pool Withdraw &#124; | reserve · b · 资产 · 发行者（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| reserve_b_asset_type | — | 0 | 92 | STRING | NULLABLE | The identifier for type of asset code, can be a alphanumeric with 4 characters, 12 characters or the native asset to the network, XLM.<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation               &#124;<br>&#124; ---- &#124; ----------------------- &#124;<br>&#124; 22   &#124; Liquidity Pool Deposit  &#124;<br>&#124; 23   &#124; Liquidity Pool Withdraw &#124; | reserve · b · 资产 · 类型（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| reserve_b_deposit_amount | — | 0 | 96 | FLOAT | NULLABLE | The amount of reserve b that ended up actually deposited into the pool.<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation              &#124;<br>&#124; ---- &#124; ---------------------- &#124;<br>&#124; 22   &#124; Liquidity Pool Deposit &#124; | reserve · b · 存入 · 金额（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| reserve_b_max_amount | — | 0 | 95 | FLOAT | NULLABLE | The maximum amount of reserve b that can be deposited into the pool.<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation              &#124;<br>&#124; ---- &#124; ---------------------- &#124;<br>&#124; 22   &#124; Liquidity Pool Deposit &#124;<br><br>#### Notes:<br><br>Deposit operations calculate via formula how much of both asset a and asset b should be deposited out of a source account and into a pool. The source account must deposit an equivalent value of both asset a and b. Since markets fluctuate, a maximum amount will specify the upper limit of an asset the account is willing to deposit. | reserve · b · 最大 · 金额（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| reserve_b_min_amount | — | 0 | 103 | FLOAT | NULLABLE | The minimum amount of reserve b that can be withdrawn from the pool.<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation               &#124;<br>&#124; ---- &#124; ----------------------- &#124;<br>&#124; 23   &#124; Liquidity Pool Withdraw &#124; | reserve · b · 最小 · 金额（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| reserve_b_withdraw_amount | — | 0 | 106 | FLOAT | NULLABLE | The amount of reserve b that ended up actually withdrawn from the pool.<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation               &#124;<br>&#124; ---- &#124; ----------------------- &#124;<br>&#124; 23   &#124; Liquidity Pool Withdraw &#124; | reserve · b · withdraw · 金额（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| resource_fee | — | 0 | 139 | INTEGER | NULLABLE | The portion of the total fee budget allocated to pay for Soroban resource consumption (CPU, reads, writes, rent, events, etc.). This is a pre-execution budget, not what is actually charged -- the actual cost will be &lt;= this amount. Only populated for Soroban transactions (resource_fee &gt; 0). | 资源 · 手续费 <br>PUBLISHER_METADATA |
| resource_fee_refund | — | 0 | 146 | INTEGER | NULLABLE | Represents the unused portion of resource_fee returned to the account after execution. resource_fee is charged from the source account before the transaction is executed, and then refunded resource_fee_refund based on the actual usage. | 资源 · 手续费 · refund（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| selling_asset_code | — | 0 | 49 | STRING | NULLABLE | The 4 or 12 character code representation of the asset that is either sold or offered to sell in a trade<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation                 &#124;<br>&#124; ---- &#124; ------------------------- &#124;<br>&#124; 3    &#124; Manage Sell Offer         &#124;<br>&#124; 4    &#124; Create Passive Sell Offer &#124;<br>&#124; 12   &#124; Manage Buy Offer          &#124; | 卖出 · 资产 · 代码 <br>PUBLISHER_METADATA |
| selling_asset_issuer | — | 0 | 50 | STRING | NULLABLE | The account address of the original asset issuer that created the asset sold or offered to sell<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation                 &#124;<br>&#124; ---- &#124; ------------------------- &#124;<br>&#124; 3    &#124; Manage Sell Offer         &#124;<br>&#124; 4    &#124; Create Passive Sell Offer &#124;<br>&#124; 12   &#124; Manage Buy Offer          &#124; | 卖出 · 资产 · 发行者 <br>PUBLISHER_METADATA |
| selling_asset_type | — | 0 | 51 | STRING | NULLABLE | The identifier for type of asset code, can be a alphanumeric with 4 characters, 12 characters or the native asset to the network, XLM.<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation                 &#124;<br>&#124; ---- &#124; ------------------------- &#124;<br>&#124; 3    &#124; Manage Sell Offer         &#124;<br>&#124; 4    &#124; Create Passive Sell Offer &#124;<br>&#124; 12   &#124; Manage Buy Offer          &#124;<br><br>#### Notes:<br><br>XLM is the native asset to the network. XLM has no asset code or issuer representation and will instead be displayed with an asset type of 'native' | 卖出 · 资产 · 类型 <br>PUBLISHER_METADATA |
| set_flags | — | 0 | 52 | INTEGER | REPEATED | Array of numeric values of the flags set for a given trustline in the operation<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation            &#124;<br>&#124; ---- &#124; -------------------- &#124;<br>&#124; 21   &#124; Set Trust Line Flags &#124;<br><br>#### Notes:<br><br>&#124; Values &#124; Flags          &#124;<br>&#124; ------ &#124; -------------- &#124;<br>&#124; 1      &#124; Auth Required  &#124;<br>&#124; 2      &#124; Auth Revocable &#124;<br>&#124; 4      &#124; Auth Immutable &#124; | set · 标志位（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| set_flags_s | — | 0 | 53 | STRING | REPEATED | Array of string values of the flags set for a given trustline in the operation<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation            &#124;<br>&#124; ---- &#124; -------------------- &#124;<br>&#124; 21   &#124; Set Trust Line Flags &#124;<br><br>#### Notes:<br><br>&#124; Flags          &#124;<br>&#124; -------------- &#124;<br>&#124; Auth Required  &#124;<br>&#124; Auth Revocable &#124;<br>&#124; Auth Immutable &#124; | set · 标志位 · 签名的 s 分量或协议专用字段，见原文（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| shares | — | 0 | 104 | FLOAT | NULLABLE | The number of shares withdrawn from the pool. It is not possible to withdraw only asset a or asset b, equal value must be withdrawn from the pool.<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation               &#124;<br>&#124; ---- &#124; ----------------------- &#124;<br>&#124; 23   &#124; Liquidity Pool Withdraw &#124; | `shares` 字段（FLOAT，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| shares_received | — | 0 | 101 | FLOAT | NULLABLE | A floating point number representing the number of pool shares received for this deposit. A pool share is a compilation of both asset a and asset b reserves. It is not possible to own only asset a or asset b in a pool.<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation              &#124;<br>&#124; ---- &#124; ---------------------- &#124;<br>&#124; 22   &#124; Liquidity Pool Deposit &#124; | `shares_received` 字段（FLOAT，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| signature | — | 0 | 166 | STRING | NULLABLE | The signing hash of the validator node which writes the transaction set to the network.This signature ensures the integrity and authenticity of the ledger, confirming that it has not been tampered with. | 签名 <br>PUBLISHER_METADATA |
| signer_account_id | — | 0 | 54 | STRING | NULLABLE | The address of the account of the signer no longer sponsored<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation          &#124;<br>&#124; ---- &#124; ------------------ &#124;<br>&#124; 18   &#124; Revoke Sponsorship &#124; | 签名方 · 账户 · 标识 <br>PUBLISHER_METADATA |
| signer_key | — | 0 | 55 | STRING | NULLABLE | The address of the signer which is no longer sponsored<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation          &#124;<br>&#124; ---- &#124; ------------------ &#124;<br>&#124; 5    &#124; Set Options        &#124;<br>&#124; 18   &#124; Revoke Sponsorship &#124; | 签名方 · 键 <br>PUBLISHER_METADATA |
| signer_weight | — | 0 | 56 | INTEGER | NULLABLE | The weight of the new signer. For transactions, multiple accounts can sign a transaction from a source account. This weight contributes towards calculating whether the transaction exceeds the specified threshold weight to complete the transaction<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation   &#124;<br>&#124; ---- &#124; ----------- &#124;<br>&#124; 5    &#124; Set Options &#124; | 签名方 · 权重 <br>PUBLISHER_METADATA |
| soroban_fee_write_1kb | — | 0 | 164 | INTEGER | NULLABLE | The fee associated with writing 1KB of data to the Soroban ledger.The write fee is dynamic fee that grows linearly with the size of the ledger. The write fee for a given ledger is recorded in the ledger header and has a direct relationship to the bucketlist size of the ledger db. | Soroban · 手续费 · 写入 · 1kb（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_operation_type | — | 0 | 112 | STRING | NULLABLE | Soroban field - soroban invoke function (invoke contract, create contract, upload wasm)<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation            &#124;<br>&#124; ---- &#124; -------------------- &#124;<br>&#124; 24   &#124; Invoke Host Function &#124; | Soroban · 操作 · 类型 <br>PUBLISHER_METADATA |
| soroban_resources_instructions | — | 0 | 140 | INTEGER | NULLABLE | Number of CPU instructions the transaction uses | Soroban · resources · 指令（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_resources_read_bytes | — | 0 | 141 | INTEGER | NULLABLE | Number of bytes read by the transaction | Soroban · resources · 读取 · 字节（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_resources_write_bytes | — | 0 | 142 | INTEGER | NULLABLE | Number of bytes written by the transaction | Soroban · resources · 写入 · 字节（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| source_amount | — | 0 | 57 | FLOAT | NULLABLE | The originating amount sent designated in the source asset<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation                   &#124;<br>&#124; ---- &#124; --------------------------- &#124;<br>&#124; 2    &#124; Path Payment Strict Receive &#124;<br>&#124; 13   &#124; Path Payment Strict Send    &#124; | 来源 · 金额 <br>PUBLISHER_METADATA |
| source_asset_code | — | 0 | 58 | STRING | NULLABLE | The 4 or 12 character code representation of the asset that is originally sent<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation                   &#124;<br>&#124; ---- &#124; --------------------------- &#124;<br>&#124; 2    &#124; Path Payment Strict Receive &#124;<br>&#124; 13   &#124; Path Payment Strict Send    &#124; | 来源 · 资产 · 代码 <br>PUBLISHER_METADATA |
| source_asset_issuer | — | 0 | 59 | STRING | NULLABLE | The account address of the original asset issuer that created the asset sent<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation                   &#124;<br>&#124; ---- &#124; --------------------------- &#124;<br>&#124; 2    &#124; Path Payment Strict Receive &#124;<br>&#124; 13   &#124; Path Payment Strict Send    &#124; | 来源 · 资产 · 发行者 <br>PUBLISHER_METADATA |
| source_asset_type | — | 0 | 60 | STRING | NULLABLE | The identifier for type of asset code, can be a alphanumeric with 4 characters, 12 characters or the native asset to the network, XLM.<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation                   &#124;<br>&#124; ---- &#124; --------------------------- &#124;<br>&#124; 2    &#124; Path Payment Strict Receive &#124;<br>&#124; 13   &#124; Path Payment Strict Send    &#124;<br><br>#### Notes:<br><br>XLM is the native asset to the network. XLM has no asset code or issuer representation and will instead be displayed with an asset type of 'native' | 来源 · 资产 · 类型 <br>PUBLISHER_METADATA |
| source_max | — | 0 | 61 | FLOAT | NULLABLE | The maxium amount to be sent, designated in the source asset<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation                   &#124;<br>&#124; ---- &#124; --------------------------- &#124;<br>&#124; 2    &#124; Path Payment Strict Receive &#124;<br><br>#### Notes:<br><br>Exchanging an asset causes a small amount of the asset value to be spent in fees and exchange rates. The sender can specify a maximum amount they are willing to send if the rates between the asset pair are bad. | 来源 · 最大 <br>PUBLISHER_METADATA |
| sponsor | — | 0 | 79 | STRING | NULLABLE | The account address of another account that maintains the minimum balance in XLM for the source account to complete operations<br><br>- May exist for any operation type | 赞助账户 <br>PUBLISHER_METADATA |
| sponsored_id | — | 0 | 80 | STRING | NULLABLE | The account address of the account which will be sponsored<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation                        &#124;<br>&#124; ---- &#124; -------------------------------- &#124;<br>&#124; 16   &#124; Begin Sponsoring Future Reserves &#124; | 受赞助 · 标识 <br>PUBLISHER_METADATA |
| starting_balance | — | 0 | 62 | FLOAT | NULLABLE | The amount of XLM to send to the newly created account.<br>The account starting balance will need to exceed the minimum balance necessary to hold an account on the Stellar Network<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation      &#124;<br>&#124; ---- &#124; -------------- &#124;<br>&#124; 0    &#124; Create Account &#124; | starting · 余额（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| successful | — | 0 | 128 | BOOLEAN | NULLABLE | Indicates if this transaction was successful or not<br><br>#### Notes:<br><br>A transaction's success does not indicate whether it was included and written to a ledger. It only indicates whether the operations in the transaction were successfully applied to mutate the ledger state. | `successful` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| successful_transaction_count | — | 0 | 159 | INTEGER | NULLABLE | The number of successful transactions submitted and completed by the network in this ledger | successful · 交易 · 数量（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| time_bounds | — | 0 | 127 | STRING | NULLABLE | A transaction precondition that can be set to determine when a transaction is valid. The user can set a lower and upper timebound, defined as a UNIX timestamp when the transaction can be executed.<br>If the transaction attempts to execute outside of the time range, the transaction will fail | 时间 · bounds（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| to | — | 0 | 63 | STRING | NULLABLE | The address of the account receiving the payment funds<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation                   &#124;<br>&#124; ---- &#124; --------------------------- &#124;<br>&#124; 1    &#124; Payment                     &#124;<br>&#124; 2    &#124; Path Payment Strict Receive &#124;<br>&#124; 13   &#124; Path Payment Strict Send    &#124; | 接收方 <br>PUBLISHER_METADATA |
| to_muxed | — | 0 | 64 | STRING | NULLABLE | If the account is multiplexed, the virtual address of the account receiving the payment<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation                   &#124;<br>&#124; ---- &#124; --------------------------- &#124;<br>&#124; 1    &#124; Payment                     &#124;<br>&#124; 2    &#124; Path Payment Strict Receive &#124;<br>&#124; 13   &#124; Path Payment Strict Send    &#124; | 接收方 · 复用 <br>PUBLISHER_METADATA |
| to_muxed_id | — | 0 | 65 | STRING | NULLABLE | If the account is multiplexed, the integer representation of the virtual address of the recipient account<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation                   &#124;<br>&#124; ---- &#124; --------------------------- &#124;<br>&#124; 1    &#124; Payment                     &#124;<br>&#124; 2    &#124; Path Payment Strict Receive &#124;<br>&#124; 13   &#124; Path Payment Strict Send    &#124; | 接收方 · 复用 · 标识 <br>PUBLISHER_METADATA |
| total_byte_size_of_bucket_list | — | 0 | 167 | INTEGER | NULLABLE | Size of BucketListDB DB, which is used to store flat XDR files. | 总计 · 字节 · 大小 · 的 · 桶 · 列表 <br>PUBLISHER_METADATA |
| total_coins | — | 0 | 153 | INTEGER | NULLABLE | Total number of lumens in circulation<br><br>- Required Field | 币总量 <br>PUBLISHER_METADATA |
| transaction_count | — | 0 | 149 | INTEGER | NULLABLE | The number of successful transactions submitted and completed by the network in this ledger<br><br>- Required Field<br><br>#### Notes:<br><br>Defaults to 0 | 交易 · 数量 <br>PUBLISHER_METADATA |
| transaction_hash | — | 0 | 118 | STRING | NULLABLE | A hex-encoded SHA-256 hash of this transaction's XDR-encoded form.<br><br>- Required Field | 交易哈希 <br>PUBLISHER_METADATA |
| transaction_id | — | 0 | 4 | INTEGER | NULLABLE | A unique identifier for this transaction.<br><br>- Primary Key<br>- Natural Key<br>- Cluster Field<br>- Required Field | 交易 · 标识 <br>PUBLISHER_METADATA |
| transaction_result_code | — | 0 | 143 | STRING | NULLABLE | The detailed result code that outlines why a transaction failed. This code is only useful for failed transactions. The full list of domain values can be found &#91;here&#93;(https://pkg.go.dev/github.com/stellar/go/xdr#TransactionResultCode). | 交易 · 结果 · 代码 <br>PUBLISHER_METADATA |
| trustee | — | 0 | 66 | STRING | NULLABLE | The issuing account address (only present for 'credit' asset types)<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation    &#124;<br>&#124; ---- &#124; ------------ &#124;<br>&#124; 6    &#124; Change Trust &#124;<br>&#124; 7    &#124; Allow Trust  &#124; | `trustee` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| trustee_muxed | — | 0 | 67 | STRING | NULLABLE | If the issuing account address is multiplexed, the virtual address<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation   &#124;<br>&#124; ---- &#124; ----------- &#124;<br>&#124; 7    &#124; Allow Trust &#124; | trustee · 复用（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| trustee_muxed_id | — | 0 | 68 | STRING | NULLABLE | If the issuing account address is multiplexed, the integer representation of the virtual address<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation   &#124;<br>&#124; ---- &#124; ----------- &#124;<br>&#124; 7    &#124; Allow Trust &#124; | trustee · 复用 · 标识（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| trustline_account_id | — | 0 | 72 | STRING | NULLABLE | The address of the account whose trustline is no longer sponsored<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation          &#124;<br>&#124; ---- &#124; ------------------ &#124;<br>&#124; 18   &#124; Revoke Sponsorship &#124; | 信任线 · 账户 · 标识 <br>PUBLISHER_METADATA |
| trustline_asset | — | 0 | 73 | STRING | NULLABLE | The asset of the trustline which is no longer sponsored<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation          &#124;<br>&#124; ---- &#124; ------------------ &#124;<br>&#124; 18   &#124; Revoke Sponsorship &#124;<br><br>#### Notes:<br><br>A sponsor can determine they want to revoke sponsorship of certain assets but maintain the sponsorship of other assets | 信任线 · 资产 <br>PUBLISHER_METADATA |
| trustor | — | 0 | 69 | STRING | NULLABLE | The trusting account address, or the account being authorized or unauthorized<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation           &#124;<br>&#124; ---- &#124; ------------------- &#124;<br>&#124; 6    &#124; Change Trust        &#124;<br>&#124; 7    &#124; Allow Trust         &#124;<br>&#124; 21   &#124; Set Trustline Flags &#124; | `trustor` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| trustor_muxed | — | 0 | 70 | STRING | NULLABLE | If the trusting account is multiplexed, the virtual address of the account<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation    &#124;<br>&#124; ---- &#124; ------------ &#124;<br>&#124; 6    &#124; Change Trust &#124; | trustor · 复用（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| trustor_muxed_id | — | 0 | 71 | STRING | NULLABLE | If the trusting account is multiplexed, the integer representation of the virtual address<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation    &#124;<br>&#124; ---- &#124; ------------ &#124;<br>&#124; 6    &#124; Change Trust &#124; | trustor · 复用 · 标识（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| tx_signers | — | 0 | 171 | STRING | REPEATED | The public keys of the signers who authorized the transaction. This field lists all the signatories that validated and approved the transaction, ensuring it meets the required authorization thresholds. | 交易 · signers（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| txn_account | — | 0 | 120 | STRING | NULLABLE | The account address that originates the transaction.<br><br>- Cluster Field<br>- Required Field | txn · 账户（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| txn_created_at | — | 0 | 124 | TIMESTAMP | NULLABLE | The date the transaction was created. | txn · 创建 · 发生时间（TIMESTAMP）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| txn_operation_count | — | 0 | 123 | INTEGER | NULLABLE | The number of operations contained within this transaction.<br><br>- Required Field<br><br>#### Notes:<br><br>A transaction is permitted to have up to 100 operations. | txn · 操作 · 数量（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| type | — | 0 | 5 | INTEGER | NULLABLE | The number indicating which type of operation this operation executes<br><br>- Required Field | 类型 <br>PUBLISHER_METADATA |
| type_string | — | 0 | 6 | STRING | NULLABLE | The type of operation this operation executes<br><br>- Required Field | 类型 · 字符串 <br>PUBLISHER_METADATA |
| value | — | 0 | 74 | STRING | NULLABLE | The manage data operation allows an account to write and store data directly on the ledger in a key value pair format. The value is the value of a key for a data entry.<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation   &#124;<br>&#124; ---- &#124; ----------- &#124;<br>&#124; 10   &#124; Manage Data &#124; | 值 <br>PUBLISHER_METADATA |

#### enriched_history_operations_soroban

<!-- atlas-table "crypto-stellar.crypto_stellar_dbt.enriched_history_operations_soroban" -->

`TABLE` · 粒度 包含 ledger_sequence、transaction_hash、address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 Aggregate table for the history operations, taking only the soroban operations。

分区 TIME_UNIT_COLUMN / closed_at / DAY。 分区过滤 —。 聚簇 ledger_sequence, transaction_id, op_type。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| account_muxed | — | 0 | 33 | STRING | NULLABLE | If the user has defined multiplexed (muxed) accounts, the account exists "virtually" under a traditional Stellar account address.<br>This address distinguishes between the virtual accounts | 账户 · 复用 <br>PUBLISHER_METADATA |
| account_sequence | — | 0 | 22 | INTEGER | NULLABLE | The source account's sequence number that this transaction consumed. Sequence numbers can only be used once and help maintain atomicity and idempotency on the network.<br><br>- Required Field | 账户 · 序号 <br>PUBLISHER_METADATA |
| address | — | 0 | 12 | STRING | NULLABLE | The address of the account. The address is the account's public key encoded in base32. All account addresses start with a `G` | 地址 <br>PUBLISHER_METADATA |
| airflow_start_ts | — | 0 | 74 | STRING | NULLABLE | The timestamp when the airflow job starts. The airflow job writes data to the<br>bigquery tables. This can be used to know if data was added as backfill. Example; When close_date is old, however airflow_start_ts is recent. | `airflow_start_ts` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| asset_balance_changes | — | 0 | 8 | RECORD | REPEATED | Soroban field - asset balance changes from invoke host function<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation            &#124;<br>&#124; ---- &#124; -------------------- &#124;<br>&#124; 24   &#124; Invoke Host Function &#124; | 资产 · 余额 · 变动 <br>PUBLISHER_METADATA |
| asset_balance_changes.amount | asset_balance_changes | 1 | 1 | FLOAT | NULLABLE | 未提供 | 金额 <br>INFERRED |
| asset_balance_changes.asset_code | asset_balance_changes | 1 | 2 | STRING | NULLABLE | 未提供 | 资产 · 代码 <br>INFERRED |
| asset_balance_changes.asset_issuer | asset_balance_changes | 1 | 3 | STRING | NULLABLE | 未提供 | 资产 · 发行者 <br>INFERRED |
| asset_balance_changes.asset_type | asset_balance_changes | 1 | 4 | STRING | NULLABLE | 未提供 | 资产 · 类型 <br>INFERRED |
| asset_balance_changes.from | asset_balance_changes | 1 | 5 | STRING | NULLABLE | 未提供 | 发出方 <br>INFERRED |
| asset_balance_changes.to | asset_balance_changes | 1 | 6 | STRING | NULLABLE | 未提供 | 接收方 <br>INFERRED |
| asset_balance_changes.type | asset_balance_changes | 1 | 7 | STRING | NULLABLE | 未提供 | 类型 <br>INFERRED |
| base_fee | — | 0 | 56 | INTEGER | NULLABLE | The fee (in stroops) the network charges per operation in a transaction for the given ledger. The minimum base fee is 100, with the ability to increase if transaction demand exceeds ledger capacity. When this occurs, the ledger enters surge pricing.<br><br>- Required Field<br><br>#### Notes:<br><br>The stroop is the fractional representation of a lumen (XLM). 1 stroop is 0.0000001 XLM. | 基础 · 手续费 <br>PUBLISHER_METADATA |
| base_reserve | — | 0 | 57 | INTEGER | NULLABLE | The reserve (in stroops) the network requires an account to retain as a minimum balance in order to be a valid account on the network. The current minimum reserve is 10 XLM.<br><br>- Required Field<br><br>#### Notes:<br><br>The stroop is the fractional representation of a lumen (XLM). 1 stroop is 0.0000001 XLM. | 基础储备额 <br>PUBLISHER_METADATA |
| batch_id | — | 0 | 63 | STRING | NULLABLE | String representation of the run id for a given DAG in Airflow. Takes the form of "scheduled__&lt;batch_end_date&gt;-&lt;dag_alias&gt;". Batch ids are unique to the batch and help with monitoring and rerun capabilities | 批次 · 标识 <br>PUBLISHER_METADATA |
| batch_run_date | — | 0 | 64 | DATETIME | NULLABLE | The start date for the batch interval. When taken with the date in the batch_id, the date represents the interval of ledgers processed. The batch run date can be seen as a proxy of closed_at for a ledger. | 批任务运行日期 <br>PUBLISHER_METADATA |
| closed_at | — | 0 | 52 | TIMESTAMP | NULLABLE | Timestamp in UTC when this ledger closed and committed to the network. Ledgers are expected to close ~every 5 seconds | 关闭时间 <br>PUBLISHER_METADATA |
| contract_code_hash | — | 0 | 16 | STRING | NULLABLE | Soroban contract code hash | 合约 · 代码 · 哈希值 <br>PUBLISHER_METADATA |
| contract_id | — | 0 | 15 | STRING | NULLABLE | Soroban contract id | 合约标识 <br>PUBLISHER_METADATA |
| details_json | — | 0 | 62 | JSON | NULLABLE | Record that contains details based on the type of operation executed. Each operation will return its own relevant details, with the rest of the details as null | details · JSON（JSON）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| extend_to | — | 0 | 14 | INTEGER | NULLABLE | Soroban field - ledger extended to<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation            &#124;<br>&#124; ---- &#124; -------------------- &#124;<br>&#124; 25   &#124; Extend Footprint Ttl &#124; | extend · 接收方（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| extra_signers | — | 0 | 39 | STRING | REPEATED | An array of up to two additional signers that must have corresponding signatures for this transaction to be valid | 额外 · signers（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| failed_transaction_count | — | 0 | 61 | INTEGER | NULLABLE | The number of failed transactions submitted to the network in this ledger. The transaction was still paid for but contained an error that prevented it from executing | failed · 交易 · 数量（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| fee_account | — | 0 | 31 | STRING | NULLABLE | An account that is not the originating source account for a transaction is allowed to pay transaction fees on behalf of the source account.<br>These accounts are called fee accounts and incur all transaction costs for the source account. | 手续费 · 账户 <br>PUBLISHER_METADATA |
| fee_account_muxed | — | 0 | 34 | STRING | NULLABLE | If the fee account that sponsors fee is a multiplexed account, the virtual address will be listed here | 手续费 · 账户 · 复用 <br>PUBLISHER_METADATA |
| fee_charged | — | 0 | 30 | INTEGER | NULLABLE | The net total fee (in stroops) actually deducted from the account after all refunds. This is what the submitter ultimately pays. For Classic transactions, fee_charged is the inclusion fee. For Soroban transactions, `fee_charged = inclusion_fee_charged + non_refundable_resource_fee_charged + refundable_resource_fee_charged -  resource_fee_refund`.<br><br>#### Notes:<br><br>The stroop is the fractional representation of a lumen (XLM). 1 stroop is 0.0000001 XLM. | 实际收取的手续费 <br>PUBLISHER_METADATA |
| fee_pool | — | 0 | 55 | INTEGER | NULLABLE | The cumulative sum of all transaction fees (in stroops) ever collected by the network as of this ledger's close. This is a running balance stored in the ledger header, not the fees for a single ledger.<br><br>- Required Field | 手续费 · 资金池 <br>PUBLISHER_METADATA |
| from | — | 0 | 7 | STRING | NULLABLE | The account address from which the payment/contract originates (the sender account)<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation                   &#124;<br>&#124; ---- &#124; --------------------------- &#124;<br>&#124; 1    &#124; Payment                     &#124;<br>&#124; 2    &#124; Path Payment Strict Receive &#124;<br>&#124; 13   &#124; Path Payment Strict Send    &#124;<br>&#124; 19   &#124; Clawback                    &#124;<br>&#124; 24   &#124; Invoke Host Function        &#124; | 发出方 <br>PUBLISHER_METADATA |
| function | — | 0 | 11 | STRING | NULLABLE | Soroban field - invoke_host_function function type<br><br>&#124; Type                                               &#124;<br>&#124; -------------------------------------------------- &#124;<br>&#124; HostFunctionTypeHostFunctionTypeInvokeContract     &#124;<br>&#124; HostFunctionTypeHostFunctionTypeCreateContract     &#124;<br>&#124; HostFunctionTypeHostFunctionTypeUploadContractWasm &#124;<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation            &#124;<br>&#124; ---- &#124; -------------------- &#124;<br>&#124; 24   &#124; Invoke Host Function &#124; | 函数 <br>PUBLISHER_METADATA |
| inclusion_fee_bid | — | 0 | 45 | INTEGER | NULLABLE | The maximum the submitter is willing to pay to be included in the ledger (i.e., to compete for ledger space). This is the "tip" to get prioritized during surge pricing. Soroban transactions only. | inclusion · 手续费 · bid（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| inclusion_fee_charged | — | 0 | 46 | INTEGER | NULLABLE | The inclusion fee actually charged. During normal conditions this is 100 stroops for a transaction and 200 for a fee-bump transaction. In surge pricing, this is the lowest amount needed for the transaction to make it into the ledger (as long as it is within the ceiling of the inclusion fee bid). Soroban transactions only. | inclusion · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| ledger_bounds | — | 0 | 35 | STRING | NULLABLE | A transaction precondition that can be set to determine valid conditions for a transaction to be submitted to the network.<br>Ledger bounds allow the user to specify a minimum and maxiumum ledger sequence number in which the transaction can successfully execute | 账本 · bounds（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| ledger_hash | — | 0 | 48 | STRING | NULLABLE | The hex-encoded SHA-256 hash that represents the ledger's XDR-encoded form<br><br>- Required Field | 账本 · 哈希值 <br>PUBLISHER_METADATA |
| ledger_id | — | 0 | 53 | INTEGER | NULLABLE | Unique identifier for the ledger<br><br>- Primary Key | 账本 · 标识 <br>PUBLISHER_METADATA |
| ledger_operation_count | — | 0 | 51 | INTEGER | NULLABLE | The total number of successful operations applied to this ledger<br><br>- Required Field<br><br>#### Notes:<br><br>Defaults to 0 | 账本 · 操作 · 数量 <br>PUBLISHER_METADATA |
| ledger_sequence | — | 0 | 20 | INTEGER | NULLABLE | The sequence number of this ledger. It represents the order of the ledger within the Stellar blockchain. Each ledger has a unique sequence number that increments with every new ledger, ensuring that ledgers are processed in the correct order.<br><br>- Cluster Field<br>- Required Field | 账本序列号 <br>PUBLISHER_METADATA |
| max_fee | — | 0 | 23 | INTEGER | NULLABLE | The maximum total fee (in stroops) the inner transaction is willing to pay. For non-fee-bump Soroban transactions, this is the ceiling. For fee-bump transactions, this is superseded by new_max_fee. For Classic transactions, this is the maximum the submitter will pay for inclusion.<br><br>- Required Field<br><br>#### Notes:<br><br>The stroop is the fractional representation of a lumen (XLM). 1 stroop is 0.0000001 XLM. | 最大 · 手续费 <br>PUBLISHER_METADATA |
| max_tx_set_size | — | 0 | 58 | INTEGER | NULLABLE | The maximum number of operations that Stellar validator nodes have agreed to process in a given ledger. Since Protocol 11, ledger capacity has been measured in operations rather than transactions.<br><br>- Required Field | 最大 · 交易 · set · 大小（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| memo | — | 0 | 27 | STRING | NULLABLE | An optional freeform field that attaches a memo to a transaction<br><br>#### Notes:<br><br>Memos are heavily used by centralized exchanges to help with account management. | 附言 <br>PUBLISHER_METADATA |
| memo_type | — | 0 | 26 | STRING | NULLABLE | The type of memo.<br><br>- Required Field<br><br>&#124; Acceptable Values  &#124;<br>&#124; ------------------ &#124;<br>&#124; MemoTypeMemoHash   &#124;<br>&#124; MemoTypeMemoId     &#124;<br>&#124; MemoTypeMemoNone   &#124;<br>&#124; MemoTypeMemoReturn &#124;<br>&#124; MemoTypeMemoText   &#124;<br><br>#### Notes:<br><br>Defaults to `MemoTypeMemoNone` | 附言 · 类型 <br>PUBLISHER_METADATA |
| min_account_sequence | — | 0 | 36 | INTEGER | NULLABLE | A transaction precondition that can be set to determine valid conditions for a transaction to be submitted to the network.<br>This condition contains an integer representation of the lowest source account sequence number for which the transaction is valid | 最小 · 账户 · 序号 <br>PUBLISHER_METADATA |
| min_account_sequence_age | — | 0 | 37 | INTEGER | NULLABLE | A transaction precondition that can be set to determine valid conditions for a transaction to be submitted to the network.<br>This condition contains a minimum duration of time that must have passed since the source account's sequence number changed for the transaction to be valid | 最小 · 账户 · 序号 · age（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| min_account_sequence_ledger_gap | — | 0 | 38 | INTEGER | NULLABLE | A transaction precondition that can be set to determine valid conditions for a transaction to be submitted to the network.<br>This condition contains an integer representation of the minimum number of ledgers that must have closed since the source account's sequence number change for the transaction to be valid | 最小 · 账户 · 序号 · 账本 · gap（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| new_max_fee | — | 0 | 32 | INTEGER | NULLABLE | The maximum total fee (in stroops) the fee-bump transaction is willing to pay. Only populated on fee-bump transactions. This is the actual ceiling used by the network, superseding max_fee. NULL if not a fee bump. | new · 最大 · 手续费（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| node_id | — | 0 | 66 | STRING | NULLABLE | The id of winning validator node which is allowed to write transaction set to the network. The winning validator is decided by the network. | node · 标识（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| non_refundable_resource_fee_charged | — | 0 | 69 | INTEGER | NULLABLE | The resource fee for non-refundable resources: CPU instructions, read bytes, write bytes, and bandwidth (tx size). Charged based on what was declared in the envelope, regardless of whether the transaction succeeds or fails. From SorobanTransactionMetaExtV1 in tx metadata. | non · refundable · 资源 · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| op_id | — | 0 | 1 | INTEGER | NULLABLE | Unique identifier for an operation.<br><br>- Primary Key<br>- Natural Key<br>- Cluster Field<br>- Required Field<br><br>#### Notes:<br><br>The operation id is the transaction id + order number | 操作 · 标识 <br>PUBLISHER_METADATA |
| op_source_account | — | 0 | 2 | STRING | NULLABLE | The account address that originates the operation<br><br>- Cluster Field<br>- Required Field<br><br>#### Notes:<br><br>Defaults to '' | 操作 · 来源 · 账户 <br>PUBLISHER_METADATA |
| op_source_account_muxed | — | 0 | 3 | STRING | NULLABLE | If an account is multiplexed (muxed), the virtual account address that originates the operation | 操作 · 来源 · 账户 · 复用 <br>PUBLISHER_METADATA |
| op_type | — | 0 | 5 | INTEGER | NULLABLE | The number indicating which type of operation this operation executes<br><br>- Required Field | 操作 · 类型 <br>PUBLISHER_METADATA |
| operation_result_code | — | 0 | 17 | STRING | NULLABLE | The result code returned when the Stellar Network applies an operation. This code is helpful for understanding failed transactions. | 操作 · 结果 · 代码 <br>PUBLISHER_METADATA |
| operation_trace_code | — | 0 | 18 | STRING | NULLABLE | The trace code returned when an operation is applied to the Stellar Network. This code is helpful for understanding failure types. | 操作 · 执行轨迹 · 代码 <br>PUBLISHER_METADATA |
| parameters | — | 0 | 9 | RECORD | REPEATED | Soroban field - parameters from contract function call<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation            &#124;<br>&#124; ---- &#124; -------------------- &#124;<br>&#124; 24   &#124; Invoke Host Function &#124; | `parameters` 字段（RECORD，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| parameters.type | parameters | 1 | 1 | STRING | NULLABLE | 未提供 | 类型 <br>INFERRED |
| parameters.value | parameters | 1 | 2 | STRING | NULLABLE | 未提供 | 值 <br>INFERRED |
| parameters_decoded | — | 0 | 10 | RECORD | REPEATED | Soroban field - the parameters from the contract function call, in the same order as `parameters`, with each ScVal decoded to a human-readable value<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation            &#124;<br>&#124; ---- &#124; -------------------- &#124;<br>&#124; 24   &#124; Invoke Host Function &#124; | parameters · 已解码（RECORD）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| parameters_decoded.type | parameters_decoded | 1 | 1 | STRING | NULLABLE | 未提供 | 类型 <br>INFERRED |
| parameters_decoded.value | parameters_decoded | 1 | 2 | STRING | NULLABLE | 未提供 | 值 <br>INFERRED |
| previous_ledger_hash | — | 0 | 49 | STRING | NULLABLE | The hex-encoded SHA-256 hash of the ledger that immediately precedes this ledger | 前一账本的哈希 <br>PUBLISHER_METADATA |
| protocol_version | — | 0 | 59 | INTEGER | NULLABLE | The protocol verstion that the Stellar network was running when this ledger was committed. Protocol versions are released ~every 6 months.<br><br>- Required Field | 协议 · 版本 <br>PUBLISHER_METADATA |
| refundable_fee | — | 0 | 73 | INTEGER | NULLABLE | The portion of the transaction fee that is refundable under certain conditions. This field indicates the amount that can be returned to the transaction initiator if the transaction does not fully execute or meets specific refund criteria. | refundable · 手续费（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| refundable_resource_fee_charged | — | 0 | 70 | INTEGER | NULLABLE | The resource fee for refundable resources: rent, events, and return value. Charged based on actual usage after execution. Will be 0 for failed transactions since refundable resources are only consumed on success. From SorobanTransactionMetaExtV1 in tx metadata. | refundable · 资源 · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| rent_fee_charged | — | 0 | 71 | INTEGER | NULLABLE | The portion of refundable_resource_fee_charged that went to ledger entry TTL extensions (rent). The remainder (refundable_resource_fee_charged - rent_fee_charged) covers events and return value fees. From SorobanTransactionMetaExtV1 in tx metadata. | rent · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| resource_fee | — | 0 | 40 | INTEGER | NULLABLE | The portion of the total fee budget allocated to pay for Soroban resource consumption (CPU, reads, writes, rent, events, etc.). This is a pre-execution budget, not what is actually charged -- the actual cost will be &lt;= this amount. Only populated for Soroban transactions (resource_fee &gt; 0). | 资源 · 手续费 <br>PUBLISHER_METADATA |
| resource_fee_refund | — | 0 | 47 | INTEGER | NULLABLE | Represents the unused portion of resource_fee returned to the account after execution. resource_fee is charged from the source account before the transaction is executed, and then refunded resource_fee_refund based on the actual usage. | 资源 · 手续费 · refund（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| signature | — | 0 | 67 | STRING | NULLABLE | The signing hash of the validator node which writes the transaction set to the network.This signature ensures the integrity and authenticity of the ledger, confirming that it has not been tampered with. | 签名 <br>PUBLISHER_METADATA |
| soroban_fee_write_1kb | — | 0 | 65 | INTEGER | NULLABLE | The fee associated with writing 1KB of data to the Soroban ledger.The write fee is dynamic fee that grows linearly with the size of the ledger. The write fee for a given ledger is recorded in the ledger header and has a direct relationship to the bucketlist size of the ledger db. | Soroban · 手续费 · 写入 · 1kb（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_operation_type | — | 0 | 13 | STRING | NULLABLE | Soroban field - soroban invoke function (invoke contract, create contract, upload wasm)<br><br>### Only exists for the following operations:<br><br>&#124; Type &#124; Operation            &#124;<br>&#124; ---- &#124; -------------------- &#124;<br>&#124; 24   &#124; Invoke Host Function &#124; | Soroban · 操作 · 类型 <br>PUBLISHER_METADATA |
| soroban_resources_instructions | — | 0 | 41 | INTEGER | NULLABLE | Number of CPU instructions the transaction uses | Soroban · resources · 指令（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_resources_read_bytes | — | 0 | 42 | INTEGER | NULLABLE | Number of bytes read by the transaction | Soroban · resources · 读取 · 字节（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_resources_write_bytes | — | 0 | 43 | INTEGER | NULLABLE | Number of bytes written by the transaction | Soroban · resources · 写入 · 字节（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| successful | — | 0 | 29 | BOOLEAN | NULLABLE | Indicates if this transaction was successful or not<br><br>#### Notes:<br><br>A transaction's success does not indicate whether it was included and written to a ledger. It only indicates whether the operations in the transaction were successfully applied to mutate the ledger state. | `successful` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| successful_transaction_count | — | 0 | 60 | INTEGER | NULLABLE | The number of successful transactions submitted and completed by the network in this ledger | successful · 交易 · 数量（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| time_bounds | — | 0 | 28 | STRING | NULLABLE | A transaction precondition that can be set to determine when a transaction is valid. The user can set a lower and upper timebound, defined as a UNIX timestamp when the transaction can be executed.<br>If the transaction attempts to execute outside of the time range, the transaction will fail | 时间 · bounds（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| total_byte_size_of_bucket_list | — | 0 | 68 | INTEGER | NULLABLE | Size of BucketListDB DB, which is used to store flat XDR files. | 总计 · 字节 · 大小 · 的 · 桶 · 列表 <br>PUBLISHER_METADATA |
| total_coins | — | 0 | 54 | INTEGER | NULLABLE | Total number of lumens in circulation<br><br>- Required Field | 币总量 <br>PUBLISHER_METADATA |
| transaction_count | — | 0 | 50 | INTEGER | NULLABLE | The number of successful transactions submitted and completed by the network in this ledger<br><br>- Required Field<br><br>#### Notes:<br><br>Defaults to 0 | 交易 · 数量 <br>PUBLISHER_METADATA |
| transaction_hash | — | 0 | 19 | STRING | NULLABLE | A hex-encoded SHA-256 hash of this transaction's XDR-encoded form.<br><br>- Required Field | 交易哈希 <br>PUBLISHER_METADATA |
| transaction_id | — | 0 | 4 | INTEGER | NULLABLE | A unique identifier for this transaction.<br><br>- Primary Key<br>- Natural Key<br>- Cluster Field<br>- Required Field | 交易 · 标识 <br>PUBLISHER_METADATA |
| transaction_result_code | — | 0 | 44 | STRING | NULLABLE | The detailed result code that outlines why a transaction failed. This code is only useful for failed transactions. The full list of domain values can be found &#91;here&#93;(https://pkg.go.dev/github.com/stellar/go/xdr#TransactionResultCode). | 交易 · 结果 · 代码 <br>PUBLISHER_METADATA |
| tx_signers | — | 0 | 72 | STRING | REPEATED | The public keys of the signers who authorized the transaction. This field lists all the signatories that validated and approved the transaction, ensuring it meets the required authorization thresholds. | 交易 · signers（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| txn_account | — | 0 | 21 | STRING | NULLABLE | The account address that originates the transaction.<br><br>- Cluster Field<br>- Required Field | txn · 账户（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| txn_created_at | — | 0 | 25 | TIMESTAMP | NULLABLE | The date the transaction was created. | txn · 创建 · 发生时间（TIMESTAMP）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| txn_operation_count | — | 0 | 24 | INTEGER | NULLABLE | The number of operations contained within this transaction.<br><br>- Required Field<br><br>#### Notes:<br><br>A transaction is permitted to have up to 100 operations. | txn · 操作 · 数量（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| type_string | — | 0 | 6 | STRING | NULLABLE | The type of operation this operation executes<br><br>- Required Field | 类型 · 字符串 <br>PUBLISHER_METADATA |

#### evicted_keys

<!-- atlas-table "crypto-stellar.crypto_stellar_dbt.evicted_keys" -->

`TABLE` · 粒度 包含 ledger_sequence 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 The Evicted keys table tracks eviction and restoration of ledger entry keys.。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| closed_at | — | 0 | 2 | TIMESTAMP | NULLABLE | Timestamp in UTC when this ledger closed and committed to the network. Ledgers are expected to close ~every 5 seconds | 关闭时间 <br>PUBLISHER_METADATA |
| is_evicted | — | 0 | 3 | BOOLEAN | NULLABLE | Status flag indicates whether an entry is evicted or not. false signifies key has been restored. | 是否 · evicted（BOOLEAN）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| ledger_key_hash | — | 0 | 1 | STRING | NULLABLE | Hash of the ledgerKey which is a subset of the ledgerEntry. The subset of ledgerEntry fields depends on ledgerEntryType. | 账本 · 键 · 哈希值 <br>PUBLISHER_METADATA |
| ledger_sequence | — | 0 | 4 | INTEGER | NULLABLE | The sequence number of this ledger. It represents the order of the ledger within the Stellar blockchain. Each ledger has a unique sequence number that increments with every new ledger, ensuring that ledgers are processed in the correct order.<br><br>- Cluster Field<br>- Required Field | 账本序列号 <br>PUBLISHER_METADATA |

#### fee_stats_agg

<!-- atlas-table "crypto-stellar.crypto_stellar_dbt.fee_stats_agg" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 The fee stats table is used to predict what fee to set for a transaction before submitting it to the network. It contains an aggregation of all fees charged during the day, as well as the max fees, split into percentiles.。

分区 TIME_UNIT_COLUMN / day_agg / MONTH。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| airflow_start_ts | — | 0 | 34 | STRING | NULLABLE | 未提供 | `airflow_start_ts` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| day_agg | — | 0 | 1 | DATE | NULLABLE | Day when the fee stats were aggregated. | `day_agg` 字段（DATE，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| fee_charged_max | — | 0 | 13 | FLOAT | NULLABLE | Maximum value for the fee charged over the day. | 手续费 · charged · 最大（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| fee_charged_min | — | 0 | 14 | FLOAT | NULLABLE | Minimum value for the fee charged over the day. | 手续费 · charged · 最小（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| fee_charged_mode | — | 0 | 15 | FLOAT | NULLABLE | Mode of the fee charged over the day. | 手续费 · charged · mode（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| fee_charged_p10 | — | 0 | 2 | FLOAT | NULLABLE | 10th percentile fee charged over the day. | 手续费 · charged · p10（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| fee_charged_p20 | — | 0 | 3 | FLOAT | NULLABLE | 20th percentile fee charged over the day. | 手续费 · charged · p20（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| fee_charged_p30 | — | 0 | 4 | FLOAT | NULLABLE | 30th percentile fee charged over the day. | 手续费 · charged · p30（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| fee_charged_p40 | — | 0 | 5 | FLOAT | NULLABLE | 40th percentile fee charged over the day. | 手续费 · charged · p40（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| fee_charged_p50 | — | 0 | 6 | FLOAT | NULLABLE | 50th percentile fee charged over the day. | 手续费 · charged · p50（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| fee_charged_p60 | — | 0 | 7 | FLOAT | NULLABLE | 60th percentile fee charged over the day. | 手续费 · charged · p60（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| fee_charged_p70 | — | 0 | 8 | FLOAT | NULLABLE | 70th percentile fee charged over the day. | 手续费 · charged · p70（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| fee_charged_p80 | — | 0 | 9 | FLOAT | NULLABLE | 80th percentile fee charged over the day. | 手续费 · charged · p80（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| fee_charged_p90 | — | 0 | 10 | FLOAT | NULLABLE | 90th percentile fee charged over the day. | 手续费 · charged · p90（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| fee_charged_p95 | — | 0 | 11 | FLOAT | NULLABLE | 95th percentile fee charged over the day. | 手续费 · charged · p95（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| fee_charged_p99 | — | 0 | 12 | FLOAT | NULLABLE | 99th percentile fee charged over the day. | 手续费 · charged · p99（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| max_fee_max | — | 0 | 27 | FLOAT | NULLABLE | Maximum fee bid over the day. | 最大 · 手续费 · 最大 <br>PUBLISHER_METADATA |
| max_fee_min | — | 0 | 28 | FLOAT | NULLABLE | Minimun value of the maximum fee bid over the day. | 最大 · 手续费 · 最小 <br>PUBLISHER_METADATA |
| max_fee_mode | — | 0 | 29 | FLOAT | NULLABLE | Mode of the maximum fee bid over the day. | 最大 · 手续费 · mode（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| max_fee_p10 | — | 0 | 16 | FLOAT | NULLABLE | 10th percentile of the maximum fee bid over the day. | 最大 · 手续费 · p10（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| max_fee_p20 | — | 0 | 17 | FLOAT | NULLABLE | 20th percentile of the maximum fee bid over the day. | 最大 · 手续费 · p20（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| max_fee_p30 | — | 0 | 18 | FLOAT | NULLABLE | 30th percentile of the maximum fee bid over the day. | 最大 · 手续费 · p30（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| max_fee_p40 | — | 0 | 19 | FLOAT | NULLABLE | 40th percentile of the maximum fee bid over the day. | 最大 · 手续费 · p40（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| max_fee_p50 | — | 0 | 20 | FLOAT | NULLABLE | 50th percentile of the maximum fee bid over the day. | 最大 · 手续费 · p50（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| max_fee_p60 | — | 0 | 21 | FLOAT | NULLABLE | 60th percentile of the maximum fee bid over the day. | 最大 · 手续费 · p60（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| max_fee_p70 | — | 0 | 22 | FLOAT | NULLABLE | 70th percentile of the maximum fee bid over the day. | 最大 · 手续费 · p70（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| max_fee_p80 | — | 0 | 23 | FLOAT | NULLABLE | 80th percentile of the maximum fee bid over the day. | 最大 · 手续费 · p80（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| max_fee_p90 | — | 0 | 24 | FLOAT | NULLABLE | 90th percentile of the maximum fee bid over the day. | 最大 · 手续费 · p90（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| max_fee_p95 | — | 0 | 25 | FLOAT | NULLABLE | 95th percentile of the maximum fee bid over the day. | 最大 · 手续费 · p95（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| max_fee_p99 | — | 0 | 26 | FLOAT | NULLABLE | 99th percentile of the maximum fee bid over the day. | 最大 · 手续费 · p99（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| max_ledger_sequence | — | 0 | 31 | INTEGER | NULLABLE | Last processed ledger sequence for the day being aggregated. | 最大 · 账本 · 序号 <br>PUBLISHER_METADATA |
| min_ledger_sequence | — | 0 | 30 | INTEGER | NULLABLE | First processed ledger sequence for the day being aggregated. | 最小 · 账本 · 序号 <br>PUBLISHER_METADATA |
| surge_price_pct | — | 0 | 33 | FLOAT | NULLABLE | The number of ledgers which experienced a surge price, when compared to the total number of ledgers which closed on that day, in percentage. | surge · 价格 · pct（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| total_ledgers | — | 0 | 32 | INTEGER | NULLABLE | The count of the total number of ledgers closed on the Stellar Network. | 总计 · 账本 <br>PUBLISHER_METADATA |

#### history_assets

<!-- atlas-table "crypto-stellar.crypto_stellar_dbt.history_assets" -->

`TABLE` · 粒度 资产条目（按表名语义推定，未验证唯一键）。

原始表说明 Table contains every unique asset of the network, where the batch_run_date can be used as a proxy for when the asset was first created.。

分区 — / — / —。 分区过滤 —。 聚簇 asset_id。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| airflow_start_ts | — | 0 | 7 | STRING | NULLABLE | The timestamp when the airflow job starts. The airflow job writes data to the<br>bigquery tables. This can be used to know if data was added as backfill. Example; When close_date is old, however airflow_start_ts is recent. | `airflow_start_ts` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| asset_code | — | 0 | 3 | STRING | NULLABLE | The 4 or 12 character code representation of the asset on the network.<br><br>#### Notes:<br><br>Asset codes have no guarantees of uniqueness. The combination of asset code, issuer and type represents a distinct asset.<br><br>For contract tokens, `asset_code` is resolved via `int_asset_metadata` (defined in `stellar-dbt-public`), which coalesces the asset_code from SAC transfer events with the SEP-41 `symbol` from contract storage metadata. The value is null when a contract publishes neither a SAC asset_code nor a SEP-41 `symbol`; recognized assets are enriched upstream in the `recognized_assets` seed, so a null `asset_code` on a contract-token row means the contract publishes no on-chain identifying metadata. | 资产 · 代码 <br>PUBLISHER_METADATA |
| asset_id | — | 0 | 1 | INTEGER | NULLABLE | Unique identifier for the asset code, type and issuer combination. This is not a primary key on the table<br><br>- Natural Key<br>- Required | 资产 · 标识 <br>PUBLISHER_METADATA |
| asset_issuer | — | 0 | 4 | STRING | NULLABLE | The account address of the original asset issuer that created the asset. | 资产 · 发行者 <br>PUBLISHER_METADATA |
| asset_type | — | 0 | 2 | STRING | NULLABLE | The identifier for type of asset code, can be an alphanumeric with 4 characters, 12 characters or the native asset to the network, XLM.<br><br>- Required Field<br><br>#### Notes:<br><br>XLM is the native asset to the network. XLM has no asset code or issuer representation and will instead be displayed with an asset type of 'native' | 资产 · 类型 <br>PUBLISHER_METADATA |
| batch_id | — | 0 | 5 | STRING | NULLABLE | String representation of the run id for a given DAG in Airflow. Takes the form of "scheduled__&lt;batch_end_date&gt;-&lt;dag_alias&gt;". Batch ids are unique to the batch and help with monitoring and rerun capabilities | 批次 · 标识 <br>PUBLISHER_METADATA |
| batch_run_date | — | 0 | 6 | DATETIME | NULLABLE | The start date for the batch interval. When taken with the date in the batch_id, the date represents the interval of ledgers processed. The batch run date can be seen as a proxy of closed_at for a ledger. | 批任务运行日期 <br>PUBLISHER_METADATA |

#### hourly_fee_agg_account

<!-- atlas-table "crypto-stellar.crypto_stellar_dbt.hourly_fee_agg_account" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 Hourly fee aggregation by fee account, sourced from `stg_history_transactions`. Provides attribution of fee activity to individual accounts across both Classic and Soroban transaction lanes. Designed to support incident investigation (e.g. identifying which accounts are driving surge pricing) at sub-daily granularity.<br><br>One row per (hour, fee_source_account).。

分区 TIME_UNIT_COLUMN / hour_agg / DAY。 分区过滤 —。 聚簇 hour_agg, fee_source_account。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| airflow_start_ts | — | 0 | 28 | STRING | NULLABLE | Timestamp when the Airflow DAG run started. Used for pipeline metadata and debugging. | `airflow_start_ts` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| classic_failed_txn_count | — | 0 | 11 | INTEGER | NULLABLE | Number of failed Classic transactions for this fee_source_account in the hour. | classic · failed · txn · 数量（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| classic_surge_txn_count | — | 0 | 15 | INTEGER | NULLABLE | Number of Classic transactions for this fee_source_account where fee_charged exceeded the base fee (effective_operation_count * 100 stroops). During normal conditions the network charges exactly the base fee regardless of bid, so a higher charge indicates the transaction was included in a surge-priced ledger. | classic · surge · txn · 数量（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| classic_total_effective_operation_count | — | 0 | 14 | INTEGER | NULLABLE | Total effective operations across Classic transactions for this fee_source_account. Adds 1 for fee-bump transactions. NULL if the account had no Classic transactions in this hour. | classic · 总计 · 实际生效 · 操作 · 数量（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| classic_total_fee_charged | — | 0 | 12 | INTEGER | NULLABLE | Sum of fee_charged across Classic transactions for this fee_source_account. For Classic txns, fee_charged is the inclusion fee (no resource_fee component). NULL if the account had no Classic transactions in this hour; downstream consumers should handle NULLs when summing. | classic · 总计 · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| classic_total_max_fee | — | 0 | 13 | INTEGER | NULLABLE | Sum of the effective fee ceiling — `coalesce(new_max_fee, max_fee)` — across Classic transactions for this fee_source_account. For fee-bump transactions, `new_max_fee` is the actual ceiling. Represents Classic willingness-to-pay. NULL if the account had no Classic transactions in this hour. | classic · 总计 · 最大 · 手续费（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| classic_txn_count | — | 0 | 10 | INTEGER | NULLABLE | Number of Classic transactions for this fee_source_account in the hour. Classic transactions have resource_fee = 0. | classic · txn · 数量（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| failed_txn_count | — | 0 | 4 | INTEGER | NULLABLE | Number of failed transactions (Classic + Soroban) for this fee_source_account in the hour. Failed transactions are still charged fees and included in all fee aggregates. | failed · txn · 数量（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| fee_efficiency | — | 0 | 7 | FLOAT | NULLABLE | Ratio of total_fee_charged to total_max_fee (where total_max_fee uses the effective ceiling via `coalesce(new_max_fee, max_fee)`). Bounded (0, 1&#93;. Values closer to 1.0 indicate the account is bidding close to what it actually pays; lower values indicate overbidding. | 手续费 · efficiency（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| fee_source_account | — | 0 | 2 | STRING | NULLABLE | The account that paid the transaction fee. Derived as `coalesce(fee_account, txn_account)`. For fee-bump transactions, this is the fee sponsor (fee_account). For non-fee-bump transactions, this is the transaction originator (txn_account). | 手续费 · 来源 · 账户 <br>PUBLISHER_METADATA |
| hour_agg | — | 0 | 1 | TIMESTAMP | NULLABLE | Hour-truncated UTC timestamp of the aggregation window. Derived from `timestamp_trunc(closed_at, hour)`. | `hour_agg` 字段（TIMESTAMP，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| soroban_failed_txn_count | — | 0 | 17 | INTEGER | NULLABLE | Number of failed Soroban transactions for this fee_source_account in the hour. Even failed Soroban transactions are charged inclusion_fee_charged and non_refundable_resource_fee_charged. | Soroban · failed · txn · 数量（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_surge_txn_count | — | 0 | 27 | INTEGER | NULLABLE | Number of Soroban transactions for this fee_source_account where inclusion_fee_charged exceeded the base fee (effective_operation_count * 100 stroops). During normal conditions the network charges exactly the base fee regardless of bid, so a higher charge indicates the transaction was included in a surge-priced ledger. | Soroban · surge · txn · 数量（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_total_effective_operation_count | — | 0 | 26 | INTEGER | NULLABLE | Total effective operations across Soroban transactions for this fee_source_account. Adds 1 for fee-bump transactions. NULL if the account had no Soroban transactions in this hour. | Soroban · 总计 · 实际生效 · 操作 · 数量 <br>PUBLISHER_METADATA |
| soroban_total_fee_charged | — | 0 | 18 | INTEGER | NULLABLE | Sum of fee_charged across Soroban transactions for this fee_source_account. fee_charged = inclusion_fee_charged + non_refundable_resource_fee_charged + refundable_resource_fee_charged - resource_fee_refund. NULL if the account had no Soroban transactions in this hour; downstream consumers should handle NULLs when summing. | Soroban · 总计 · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_total_inclusion_fee_bid | — | 0 | 20 | INTEGER | NULLABLE | Sum of inclusion_fee_bid across Soroban transactions for this fee_source_account. Represents total willingness-to-pay for inclusion. NULL if the account had no Soroban transactions in this hour. | Soroban · 总计 · inclusion · 手续费 · bid（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_total_inclusion_fee_charged | — | 0 | 19 | INTEGER | NULLABLE | Sum of inclusion_fee_charged across Soroban transactions for this fee_source_account. NULL if the account had no Soroban transactions in this hour. | Soroban · 总计 · inclusion · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_total_non_refundable_resource_fee | — | 0 | 22 | INTEGER | NULLABLE | Sum of non_refundable_resource_fee_charged across Soroban transactions. Covers CPU instructions, read bytes, write bytes, and bandwidth. Charged regardless of tx success/failure. NULL if the account had no Soroban transactions in this hour. | Soroban · 总计 · non · refundable · 资源 · 手续费（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_total_refundable_resource_fee | — | 0 | 23 | INTEGER | NULLABLE | Sum of refundable_resource_fee_charged across Soroban transactions. Covers rent, events, and return value. Based on actual usage; 0 for failed transactions. NULL if the account had no Soroban transactions in this hour. | Soroban · 总计 · refundable · 资源 · 手续费（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_total_rent_fee | — | 0 | 24 | INTEGER | NULLABLE | Sum of rent_fee_charged across Soroban transactions. The portion of refundable_resource_fee_charged that went to ledger entry TTL extensions. NULL if the account had no Soroban transactions in this hour. | Soroban · 总计 · rent · 手续费（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_total_resource_fee | — | 0 | 21 | INTEGER | NULLABLE | Sum of resource_fee (pre-execution budget) across Soroban transactions for this fee_source_account. NULL if the account had no Soroban transactions in this hour. | Soroban · 总计 · 资源 · 手续费 <br>PUBLISHER_METADATA |
| soroban_total_resource_fee_refund | — | 0 | 25 | INTEGER | NULLABLE | Sum of resource_fee_refund across Soroban transactions. Represents the unused portion of resource_fee returned to the account after execution. NULL if the account had no Soroban transactions in this hour. | Soroban · 总计 · 资源 · 手续费 · refund（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_txn_count | — | 0 | 16 | INTEGER | NULLABLE | Number of Soroban transactions for this fee_source_account in the hour. Soroban transactions have resource_fee &gt; 0. | Soroban · txn · 数量（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| total_effective_operation_count | — | 0 | 8 | INTEGER | NULLABLE | Total effective operations across all transactions for this fee_source_account. Adds 1 to the operation count for fee-bump transactions (where new_max_fee is not null). | 总计 · 实际生效 · 操作 · 数量 <br>PUBLISHER_METADATA |
| total_fee_charged | — | 0 | 5 | INTEGER | NULLABLE | Sum of fee_charged across all transactions (Classic + Soroban) for this fee_source_account in the hour. This is the total fees actually paid. | 总计 · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| total_max_fee | — | 0 | 6 | INTEGER | NULLABLE | Sum of the effective fee ceiling — `coalesce(new_max_fee, max_fee)` — across all transactions for this fee_source_account in the hour. For fee-bump transactions, `new_max_fee` is the actual ceiling used by the network; `max_fee` is the inner transaction's original max and is not the binding constraint. Represents total willingness-to-pay. | 总计 · 最大 · 手续费 <br>PUBLISHER_METADATA |
| total_raw_operation_count | — | 0 | 9 | INTEGER | NULLABLE | Total raw operations (txn_operation_count) across all transactions for this fee_source_account. Does NOT include fee-bump adjustment. | 总计 · 原始 · 操作 · 数量 <br>PUBLISHER_METADATA |
| txn_count | — | 0 | 3 | INTEGER | NULLABLE | Total number of transactions (Classic + Soroban) submitted by this fee_source_account in the hour. | txn · 数量（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |

#### hourly_soroban_fee_agg_contract

<!-- atlas-table "crypto-stellar.crypto_stellar_dbt.hourly_soroban_fee_agg_contract" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 Hourly fee aggregation by contract, sourced from `enriched_history_operations_soroban`. Soroban-only by nature since contract_id only exists on Soroban operations. Provides attribution of fee activity to individual smart contracts, enabling identification of which contracts are driving fee volume or surge pricing.<br><br>Strictly per-contract: Soroban operations without a resolvable contract_id are excluded. This covers:<br>* `invoke_host_function` / `upload_wasm` — no contract exists yet; the uploaded artifact is a `ContractCode` entry identified by its Wasm hash, not a contract address. stellar-etl emits `contract_id = NULL` for these.<br>* `extend_footprint_ttl` and `restore_footprint` whose footprint touches only `ContractCode` / TTL entries (no `ContractData`) — stellar-etl emits `contract_id = ''` because there is no contract to resolve against. Instances of the same op types whose footprint *does* touch `ContractData` populate `contract_id` normally and are included.<br><br>Because these rows are excluded, totals here do not represent total network-wide Soroban fees; use the `daily_fee_stats_agg` or `ledger_fee_stats_agg` for full fee agg.<br><br>Deduplicated to transaction grain to prevent double-counting fees if Soroban transactions support multiple operations in the future.<br><br>One row per (hour, contract_id).。

分区 TIME_UNIT_COLUMN / hour_agg / DAY。 分区过滤 —。 聚簇 hour_agg, contract_id。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| airflow_start_ts | — | 0 | 21 | STRING | NULLABLE | Timestamp when the Airflow DAG run started. Used for pipeline metadata and debugging. | `airflow_start_ts` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| avg_fee_charged | — | 0 | 7 | FLOAT | NULLABLE | Average fee_charged per transaction invoking this contract in the hour. | avg · 手续费 · charged（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| avg_inclusion_fee_charged | — | 0 | 12 | FLOAT | NULLABLE | Average inclusion_fee_charged per transaction invoking this contract. | avg · inclusion · 手续费 · charged（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| avg_resource_fee | — | 0 | 15 | FLOAT | NULLABLE | Average resource_fee per transaction invoking this contract. | avg · 资源 · 手续费（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| contract_id | — | 0 | 2 | STRING | NULLABLE | The Soroban smart contract address (strkey `C...`) targeted by the transaction — either invoked directly (`invoke_host_function` / `invoke_contract`), deployed (`create_contract` / `create_contract_v2`), or touched via the transaction's Soroban footprint (`extend_footprint_ttl` / `restore_footprint` on `ContractData` entries). Never NULL or empty in this mart: rows without a resolvable contract_id are filtered out upstream. | 合约标识 <br>PUBLISHER_METADATA |
| failed_txn_count | — | 0 | 4 | INTEGER | NULLABLE | Number of failed Soroban transactions for this contract in the hour. Failed transactions are still charged inclusion_fee_charged and non_refundable_resource_fee_charged. | failed · txn · 数量（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| fee_efficiency | — | 0 | 10 | FLOAT | NULLABLE | Ratio of total_fee_charged to total_max_fee (where total_max_fee uses the effective ceiling via `coalesce(new_max_fee, max_fee)`). Bounded (0, 1&#93;. Values closer to 1.0 indicate callers are bidding close to what they actually pay; lower values indicate overbidding. | 手续费 · efficiency（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| hour_agg | — | 0 | 1 | TIMESTAMP | NULLABLE | Hour-truncated UTC timestamp of the aggregation window. Derived from `timestamp_trunc(closed_at, hour)`. | `hour_agg` 字段（TIMESTAMP，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| max_fee_charged | — | 0 | 8 | INTEGER | NULLABLE | Maximum fee_charged across transactions invoking this contract in the hour. | 最大 · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| surge_txn_count | — | 0 | 20 | INTEGER | NULLABLE | Number of Soroban transactions for this contract where inclusion_fee_charged exceeded the base fee (effective_operation_count * 100 stroops). During normal conditions the network charges exactly the base fee regardless of bid, so a higher charge indicates the transaction was included in a surge-priced ledger. | surge · txn · 数量（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| total_fee_charged | — | 0 | 6 | INTEGER | NULLABLE | Sum of fee_charged across all transactions invoking this contract in the hour. | 总计 · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| total_inclusion_fee_bid | — | 0 | 13 | INTEGER | NULLABLE | Sum of inclusion_fee_bid across transactions invoking this contract. Represents total willingness-to-pay for inclusion. | 总计 · inclusion · 手续费 · bid（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| total_inclusion_fee_charged | — | 0 | 11 | INTEGER | NULLABLE | Sum of inclusion_fee_charged across transactions invoking this contract. | 总计 · inclusion · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| total_max_fee | — | 0 | 9 | INTEGER | NULLABLE | Sum of the effective fee ceiling — `coalesce(new_max_fee, max_fee)` — across transactions invoking this contract. For fee-bump transactions, `new_max_fee` is the actual ceiling used by the network; `max_fee` is the inner transaction's original max and is not the binding constraint. Represents total willingness-to-pay. | 总计 · 最大 · 手续费 <br>PUBLISHER_METADATA |
| total_non_refundable_resource_fee | — | 0 | 16 | INTEGER | NULLABLE | Sum of non_refundable_resource_fee_charged across transactions. Covers CPU instructions, read bytes, write bytes, and bandwidth. Charged regardless of tx success/failure. | 总计 · non · refundable · 资源 · 手续费（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| total_refundable_resource_fee | — | 0 | 17 | INTEGER | NULLABLE | Sum of refundable_resource_fee_charged across transactions. Covers rent, events, and return value. Based on actual usage; 0 for failed transactions. | 总计 · refundable · 资源 · 手续费（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| total_rent_fee | — | 0 | 18 | INTEGER | NULLABLE | Sum of rent_fee_charged across transactions. The portion of refundable_resource_fee_charged that went to ledger entry TTL extensions. | 总计 · rent · 手续费（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| total_resource_fee | — | 0 | 14 | INTEGER | NULLABLE | Sum of resource_fee (pre-execution budget) across transactions invoking this contract. | 总计 · 资源 · 手续费 <br>PUBLISHER_METADATA |
| total_resource_fee_refund | — | 0 | 19 | INTEGER | NULLABLE | Sum of resource_fee_refund across transactions. Represents the unused portion of resource_fee returned to the account after execution. | 总计 · 资源 · 手续费 · refund（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| txn_count | — | 0 | 3 | INTEGER | NULLABLE | Total number of Soroban transactions invoking this contract in the hour. | txn · 数量（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| unique_fee_source_accounts | — | 0 | 5 | INTEGER | NULLABLE | Count of distinct fee-paying accounts for this contract in the hour, derived as `count(distinct coalesce(fee_account, txn_account))`. For fee-bump transactions this is the fee sponsor; for regular transactions this is the transaction originator. Useful for distinguishing between a single account driving a contract's fee volume vs. broad usage. | unique · 手续费 · 来源 · 账户（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |

#### ledger_fee_stats_agg

<!-- atlas-table "crypto-stellar.crypto_stellar_dbt.ledger_fee_stats_agg" -->

`TABLE` · 粒度 包含 ledger_sequence 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 Ledger-grain fee statistics for the Stellar network, splitting transactions into Classic and Soroban categories. Aggregates fee fields per ledger to support fee analysis, surge pricing detection, and resource cost monitoring. Soroban transactions have resource_fee &gt; 0; Classic transactions have resource_fee = 0.。

分区 TIME_UNIT_COLUMN / day_agg / DAY。 分区过滤 —。 聚簇 day_agg, ledger_sequence。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| airflow_start_ts | — | 0 | 54 | STRING | NULLABLE | Timestamp when the Airflow DAG run started. Used for pipeline metadata and debugging. | `airflow_start_ts` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| classic_failed_txn_count | — | 0 | 10 | INTEGER | NULLABLE | Number of failed Classic transactions in the ledger. | classic · failed · txn · 数量（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| classic_is_surge_ledger | — | 0 | 21 | BOOLEAN | NULLABLE | Boolean flag: true if any Classic transaction in the ledger experienced surge pricing. | classic · 是否 · surge · 账本（BOOLEAN）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| classic_max_fee_charged | — | 0 | 14 | INTEGER | NULLABLE | Maximum fee_charged across Classic transactions in the ledger. | classic · 最大 · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| classic_max_inclusion_fee_per_op | — | 0 | 17 | FLOAT | NULLABLE | Maximum inclusion fee per operation (fee_charged / effective_txn_operation_count) across Classic transactions. Fee-bump txns add 1 to the operation count. | classic · 最大 · inclusion · 手续费 · 每 · 操作（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| classic_max_max_fee | — | 0 | 16 | INTEGER | NULLABLE | Maximum of COALESCE(new_max_fee, max_fee) across Classic transactions in the ledger. | classic · 最大 · 最大 · 手续费（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| classic_min_inclusion_fee_per_op | — | 0 | 18 | FLOAT | NULLABLE | Minimum inclusion fee per operation across Classic transactions in the ledger. | classic · 最小 · inclusion · 手续费 · 每 · 操作（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| classic_sum_fee_charged | — | 0 | 13 | INTEGER | NULLABLE | Sum of fee_charged across Classic transactions. For Classic txns, fee_charged is the inclusion fee (no resource_fee component). | classic · sum · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| classic_sum_max_fee | — | 0 | 15 | INTEGER | NULLABLE | Sum of COALESCE(new_max_fee, max_fee) across Classic transactions. Represents total willingness-to-pay. | classic · sum · 最大 · 手续费（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| classic_surge_operation_count | — | 0 | 20 | INTEGER | NULLABLE | Total operations in Classic transactions that experienced surge pricing in the ledger. | classic · surge · 操作 · 数量（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| classic_surge_txn_count | — | 0 | 19 | INTEGER | NULLABLE | Number of Classic transactions in the ledger where fee_charged exceeded the base fee (100 stroops per operation), indicating surge pricing. | classic · surge · txn · 数量（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| classic_total_effective_operation_count | — | 0 | 11 | INTEGER | NULLABLE | Total number of effective operations across Classic transactions in the ledger. Uses effective_txn_operation_count, which adds 1 for fee-bump transactions. This is the same denominator used in classic_max_inclusion_fee_per_op and classic_min_inclusion_fee_per_op. | classic · 总计 · 实际生效 · 操作 · 数量（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| classic_total_raw_operation_count | — | 0 | 12 | INTEGER | NULLABLE | Total number of raw operations (txn_operation_count) across Classic transactions in the ledger. Unlike effective operation count, this does NOT include fee-bump transactions. Useful for reconciling with network-level operation counts. | classic · 总计 · 原始 · 操作 · 数量（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| classic_txn_count | — | 0 | 9 | INTEGER | NULLABLE | Number of Classic transactions in the ledger. Classic transactions have resource_fee = 0. | classic · txn · 数量（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| closed_at | — | 0 | 52 | TIMESTAMP | NULLABLE | Timestamp in UTC when the ledger closed and was committed to the network. Sourced from history_ledgers. Enables sub-daily time filtering (e.g. hourly aggregations) without requiring a join back to history_ledgers. | 关闭时间 <br>PUBLISHER_METADATA |
| day_agg | — | 0 | 1 | DATE | NULLABLE | Day when the ledger fee stats were aggregated. | `day_agg` 字段（DATE，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| failed_txn_count | — | 0 | 6 | INTEGER | NULLABLE | Number of failed transactions (Classic + Soroban) in the ledger. Failed transactions are still included in all fee aggregates because inclusion_fee_charged and non_refundable_resource_fee_charged are charged regardless of transaction success. | failed · txn · 数量（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| fee_pool | — | 0 | 53 | INTEGER | NULLABLE | The cumulative fee pool balance (in stroops) as of this ledger's close, sourced from history_ledgers. This is a running total of all transaction fees ever collected by the network, not the fees for this individual ledger. | 手续费 · 资金池 <br>PUBLISHER_METADATA |
| ledger_sequence | — | 0 | 2 | INTEGER | NULLABLE | The unique ledger sequence number. This is the grain of the table -- one row per ledger. | 账本序列号 <br>PUBLISHER_METADATA |
| max_fee_charged | — | 0 | 4 | INTEGER | NULLABLE | Maximum fee_charged across all transactions (Classic + Soroban) in the ledger. | 最大 · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_failed_txn_count | — | 0 | 23 | INTEGER | NULLABLE | Number of failed Soroban transactions in the ledger. Even failed Soroban transactions are charged inclusion_fee_charged and non_refundable_resource_fee_charged, so they are included in all fee aggregates. | Soroban · failed · txn · 数量（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_is_surge_ledger | — | 0 | 51 | BOOLEAN | NULLABLE | Boolean flag: true if any Soroban transaction in the ledger experienced surge pricing. | Soroban · 是否 · surge · 账本（BOOLEAN）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_max_fee_charged | — | 0 | 27 | INTEGER | NULLABLE | Maximum fee_charged across Soroban transactions in the ledger. | Soroban · 最大 · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_max_inclusion_fee_bid | — | 0 | 31 | INTEGER | NULLABLE | Maximum inclusion_fee_bid across Soroban transactions in the ledger. | Soroban · 最大 · inclusion · 手续费 · bid（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_max_inclusion_fee_charged | — | 0 | 29 | INTEGER | NULLABLE | Maximum inclusion_fee_charged across Soroban transactions in the ledger. | Soroban · 最大 · inclusion · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_max_inclusion_fee_per_op | — | 0 | 32 | FLOAT | NULLABLE | Maximum inclusion fee per operation (inclusion_fee_charged / effective_txn_operation_count) across Soroban transactions in the ledger. | Soroban · 最大 · inclusion · 手续费 · 每 · 操作（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_max_non_refundable_resource_fee_charged | — | 0 | 38 | INTEGER | NULLABLE | Maximum non_refundable_resource_fee_charged across Soroban transactions in the ledger. | Soroban · 最大 · non · refundable · 资源 · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_max_refundable_resource_fee_charged | — | 0 | 41 | INTEGER | NULLABLE | Maximum refundable_resource_fee_charged across Soroban transactions in the ledger. | Soroban · 最大 · refundable · 资源 · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_max_rent_fee_charged | — | 0 | 47 | INTEGER | NULLABLE | Maximum rent_fee_charged across Soroban transactions in the ledger. | Soroban · 最大 · rent · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_max_resource_fee | — | 0 | 35 | INTEGER | NULLABLE | Maximum resource_fee across Soroban transactions in the ledger. | Soroban · 最大 · 资源 · 手续费 <br>PUBLISHER_METADATA |
| soroban_max_resource_fee_refund | — | 0 | 44 | INTEGER | NULLABLE | Maximum resource_fee_refund across Soroban transactions. NOTE: Currently broken -- always 0. | Soroban · 最大 · 资源 · 手续费 · refund（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_min_inclusion_fee_per_op | — | 0 | 33 | FLOAT | NULLABLE | Minimum inclusion fee per operation across Soroban transactions in the ledger. | Soroban · 最小 · inclusion · 手续费 · 每 · 操作（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_min_non_refundable_resource_fee_charged | — | 0 | 39 | INTEGER | NULLABLE | Minimum non_refundable_resource_fee_charged across Soroban transactions in the ledger. | Soroban · 最小 · non · refundable · 资源 · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_min_refundable_resource_fee_charged | — | 0 | 42 | INTEGER | NULLABLE | Minimum refundable_resource_fee_charged across Soroban transactions in the ledger. | Soroban · 最小 · refundable · 资源 · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_min_rent_fee_charged | — | 0 | 48 | INTEGER | NULLABLE | Minimum rent_fee_charged across Soroban transactions in the ledger. Will be 0 for ledgers where all Soroban transactions failed, as rent is not charged on failed transactions. | Soroban · 最小 · rent · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_min_resource_fee | — | 0 | 36 | INTEGER | NULLABLE | Minimum resource_fee across Soroban transactions in the ledger. | Soroban · 最小 · 资源 · 手续费 <br>PUBLISHER_METADATA |
| soroban_min_resource_fee_refund | — | 0 | 45 | INTEGER | NULLABLE | Minimum resource_fee_refund across Soroban transactions. NOTE: Currently broken -- always 0. | Soroban · 最小 · 资源 · 手续费 · refund（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_sum_fee_charged | — | 0 | 26 | INTEGER | NULLABLE | Sum of fee_charged across Soroban transactions. fee_charged = inclusion_fee_charged + non_refundable_resource_fee_charged + refundable_resource_fee_charged. | Soroban · sum · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_sum_inclusion_fee_bid | — | 0 | 30 | INTEGER | NULLABLE | Sum of inclusion_fee_bid across Soroban transactions. inclusion_fee_bid = COALESCE(new_max_fee, max_fee) - resource_fee. | Soroban · sum · inclusion · 手续费 · bid（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_sum_inclusion_fee_charged | — | 0 | 28 | INTEGER | NULLABLE | Sum of inclusion_fee_charged across Soroban transactions. Soroban transactions contain exactly 1 operation (invokeHostFunction). The base inclusion fee is 100 stroops per operation. For fee-bump transactions, the effective operation count increases by 1, so the base inclusion fee becomes (1 + 1) * 100 = 200 stroops per transaction. If inclusion_fee_charged exceeds this base, the ledger experienced inclusion fee surge pricing. | Soroban · sum · inclusion · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_sum_non_refundable_resource_fee_charged | — | 0 | 37 | INTEGER | NULLABLE | Sum of non_refundable_resource_fee_charged across Soroban transactions. Covers CPU instructions, read bytes, write bytes, and bandwidth. Charged based on declared resources regardless of tx success/failure. | Soroban · sum · non · refundable · 资源 · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_sum_refundable_resource_fee_charged | — | 0 | 40 | INTEGER | NULLABLE | Sum of refundable_resource_fee_charged across Soroban transactions. Covers rent, events, and return value. Based on actual usage; 0 for failed transactions. | Soroban · sum · refundable · 资源 · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_sum_rent_fee_charged | — | 0 | 46 | INTEGER | NULLABLE | Sum of rent_fee_charged across Soroban transactions. This is the portion of refundable_resource_fee_charged that went to ledger entry TTL extensions. | Soroban · sum · rent · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_sum_resource_fee | — | 0 | 34 | INTEGER | NULLABLE | Sum of resource_fee (the pre-execution budget for Soroban resource consumption) across Soroban transactions in the ledger. | Soroban · sum · 资源 · 手续费（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_sum_resource_fee_refund | — | 0 | 43 | INTEGER | NULLABLE | Sum of resource_fee_refund across Soroban transactions. NOTE: Currently broken -- always 0. Should be: resource_fee - non_refundable_resource_fee_charged - refundable_resource_fee_charged. | Soroban · sum · 资源 · 手续费 · refund（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_surge_operation_count | — | 0 | 50 | INTEGER | NULLABLE | Total operations in Soroban transactions that experienced surge pricing in the ledger. | Soroban · surge · 操作 · 数量（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_surge_txn_count | — | 0 | 49 | INTEGER | NULLABLE | Number of Soroban transactions in the ledger where inclusion_fee_charged exceeded the base fee (100 stroops per operation), indicating surge pricing. | Soroban · surge · txn · 数量（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| soroban_total_effective_operation_count | — | 0 | 24 | INTEGER | NULLABLE | Total number of effective operations across Soroban transactions in the ledger. Uses effective_txn_operation_count, which adds 1 for fee-bump transactions. This is the same denominator used in soroban_max_inclusion_fee_per_op and soroban_min_inclusion_fee_per_op. | Soroban · 总计 · 实际生效 · 操作 · 数量 <br>PUBLISHER_METADATA |
| soroban_total_raw_operation_count | — | 0 | 25 | INTEGER | NULLABLE | Total number of raw operations (txn_operation_count) across Soroban transactions in the ledger. Unlike effective operation count, this does NOT include fee-bump transactions. Useful for reconciling with network-level operation counts. | Soroban · 总计 · 原始 · 操作 · 数量 <br>PUBLISHER_METADATA |
| soroban_txn_count | — | 0 | 22 | INTEGER | NULLABLE | Number of Soroban transactions in the ledger. Soroban transactions have resource_fee &gt; 0. | Soroban · txn · 数量（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| total_effective_txn_operation_count | — | 0 | 7 | INTEGER | NULLABLE | Total number of effective operations across all transactions (Classic + Soroban) in the ledger. Uses effective_txn_operation_count, which adds 1 to the operation count for fee-bump transactions (where new_max_fee is not null) to account for the extra inner transaction. This is the same denominator used when calculating per-operation fee metrics. | 总计 · 实际生效 · txn · 操作 · 数量（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| total_fee_charged | — | 0 | 3 | INTEGER | NULLABLE | Sum of fee_charged across all transactions (Classic + Soroban) in the ledger. This is the total fees actually paid. | 总计 · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| total_raw_txn_operation_count | — | 0 | 8 | INTEGER | NULLABLE | Total number of raw operations (txn_operation_count) across all transactions (Classic + Soroban) in the ledger. Unlike effective operation count, this does NOT include fee-bump transactions. Useful for reconciling with network-level operation counts reported elsewhere. | 总计 · 原始 · txn · 操作 · 数量（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| txn_count | — | 0 | 5 | INTEGER | NULLABLE | Total number of transactions (Classic + Soroban) in the ledger. | txn · 数量（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |

#### liquidity_pools_current

<!-- atlas-table "crypto-stellar.crypto_stellar_dbt.liquidity_pools_current" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 The `liquidity_pools_current` table is a nightly snapshotted table that represents the current status of all liquidity pools. The table returns the latest pool entry, which is defined as the highest `last_modified_ledger` per liquidity pool on the Stellar Network. Deleted pools are included in the table. For full state history, please use the `liquidity_pools` table.<br><br>**The `liquidity_pools_current` table is only updated nightly. Intraday ledger state changes are not captured in the table.**。

分区 — / — / —。 分区过滤 —。 聚簇 asset_a_code, asset_a_issuer, asset_b_code, asset_b_issuer。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| airflow_start_ts | — | 0 | 19 | STRING | NULLABLE | The timestamp when the airflow job starts. The airflow job writes data to the<br>bigquery tables. This can be used to know if data was added as backfill. Example; When close_date is old, however airflow_start_ts is recent. | `airflow_start_ts` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| asset_a_amount | — | 0 | 12 | FLOAT | NULLABLE | The raw number of tokens locked in the pool for one of the two asset pairs in the liquidity pool.<br><br>- Required Field | 资产 · a · 金额（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| asset_a_code | — | 0 | 6 | STRING | NULLABLE | The 4 or 12 character code of the sold asset within a trade<br>Notes:<br><br>Asset codes have no guarantees of uniqueness. The combination of asset code, issuer and type represents a distinct asset | 资产 · a · 代码（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| asset_a_issuer | — | 0 | 7 | STRING | NULLABLE | The account address of the original asset issuer for the sold asset within a trade | 资产 · a · 发行者（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| asset_a_type | — | 0 | 8 | STRING | NULLABLE | The identifier for type of asset code used for the sold asset within the trade<br>Notes:<br><br>XLM is the native asset to the network. XLM has no asset code or issuer representation and will instead be displayed with an asset type of 'native' | 资产 · a · 类型（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| asset_b_amount | — | 0 | 13 | FLOAT | NULLABLE | The raw number of tokens locked in the pool for one of the two asset pairs in the liquidity pool.<br><br>- Required Field | 资产 · b · 金额（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| asset_b_code | — | 0 | 9 | STRING | NULLABLE | The 4 or 12 character code of the bought asset within a trade<br>Notes:<br><br>Asset codes have no guarantees of uniqueness. The combination of asset code, issuer and type represents a distinct asset | 资产 · b · 代码（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| asset_b_issuer | — | 0 | 10 | STRING | NULLABLE | The account address of the original asset issuer for the bought asset within a trade | 资产 · b · 发行者（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| asset_b_type | — | 0 | 11 | STRING | NULLABLE | The identifier for type of asset code used for the bought asset within the trade<br>Notes:<br><br>XLM is the native asset to the network. XLM has no asset code or issuer representation and will instead be displayed with an asset type of 'native' | 资产 · b · 类型（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| asset_pair | — | 0 | 5 | STRING | NULLABLE | A concatenated representation of the pair of assets in the liquidity pool, in the form `asset_a_code:asset_b_code`. In the case when the pool contains `XLM`, `XLM` is written as an asset code even though the native asset normally has a null asset code. Asset pair intends to make a human readable name for a pool, but does **not** represent a unique pool id. Different asset issuers can mint asset codes of the same name. In these cases, there will be duplicate `asset_pair` names. The pool ids are unique. | 资产 · pair（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| batch_run_date | — | 0 | 18 | DATETIME | NULLABLE | The start date for the batch interval. When taken with the date in the batch_id, the date represents the interval of ledgers processed. The batch run date can be seen as a proxy of closed_at for a ledger. | 批任务运行日期 <br>PUBLISHER_METADATA |
| closed_at | — | 0 | 16 | TIMESTAMP | NULLABLE | Timestamp in UTC when this ledger closed and committed to the network. Ledgers are expected to close ~every 5 seconds | 关闭时间 <br>PUBLISHER_METADATA |
| deleted | — | 0 | 17 | BOOLEAN | NULLABLE | Indicates whether the ledger entry (account, claimable balance, trust line, offer, liquidity pool) has been deleted or not. Once an entry is deleted, it cannot be recovered.<br><br>All state tables maintain history for deleted ledger entries.<br><br>- Required Field | `deleted` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| fee | — | 0 | 2 | INTEGER | NULLABLE | The number of basis points charged as a percentage of the trade in order to complete the transaction. The fees earned on all trades are divided amongst pool shareholders and distributed as an incentive to keep money in the pools<br><br>- Required Field<br><br>#### Notes:<br><br>Fees are distributed immediately to accounts as the transaction completes. There is no schedule for fee distribution<br><br>&#124; Default Value &#124;<br>&#124; ------------- &#124;<br>&#124; 30            &#124; | 手续费 <br>PUBLISHER_METADATA |
| last_modified_ledger | — | 0 | 14 | INTEGER | NULLABLE | The ledger sequence number when the ledger entry was last modified. Deletions do not count as a modification and will report the prior modification sequence number<br><br>- Natural Key<br>- Cluster Field<br>- Required Field<br><br>#### Notes:<br><br>As an example, if an account updates a signer's weight at sequence 1234 and then decides to delete the signer at 2345, the deleted record will still have a modified sequence of 1234. The `last_modified_ledger` **is not** a proxy for entry deletion time and should not be used in such a manner. Deletion times can be approximated with `batch_run_date`. | 最近一次 · modified · 账本（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| ledger_entry_change | — | 0 | 15 | INTEGER | NULLABLE | Code that describes the ledger entry change type that was applied to the ledger entry.<br><br>- Required Field<br><br>#### Notes:<br><br>Not every ledger entry can be updated, some are only created or deleted. Pay attention to types that are not valid for certain ledger entries.<br><br>&#124; Value &#124; Description          &#124; **Not** Valid For  &#124;<br>&#124; ----- &#124; -------------------- &#124; ------------------ &#124;<br>&#124; 0     &#124; Ledger Entry Created &#124;                    &#124;<br>&#124; 1     &#124; Ledger Entry Updated &#124; claimable balances &#124;<br>&#124; 2     &#124; Ledger Entry Deleted &#124;                    &#124; | 账本 · 条目 · 变动 <br>PUBLISHER_METADATA |
| liquidity_pool_id | — | 0 | 1 | STRING | NULLABLE | Unique identifier for a liquidity pool. There cannot be duplicate pools for the same asset pair. Once a pool has been created for the asset pair, another cannot be created.<br><br>- Natural Key<br>- Cluster Field<br>- Required Field<br><br>#### Notes:<br><br>There is a good primer on AMMs &#91;here&#93;(https://developers.stellar.org/docs/glossary/liquidity-pool?q=glossary+liquidity+pool). | 流动性 · 资金池 · 标识 <br>PUBLISHER_METADATA |
| liquidity_pool_id_strkey | — | 0 | 20 | STRING | NULLABLE | The liquidity pool identifier encoded as a strkey, a base32 string starting with `L`. This is the form Horizon and the SDKs use; `liquidity_pool_id` holds the same identifier as hex. | 流动性 · 资金池 · 标识 · strkey（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| pool_share_count | — | 0 | 4 | FLOAT | NULLABLE | Participation in a liquidity pool is represented by a pool share.<br>The total number of pool shares is calculated by a constant product formula and is an arbitrary number representing the amount of participation in the pool.<br><br>- Required Field<br><br>#### Notes:<br><br>Shares are not transferable; the only way to increase the number of pool shares held is to deposit into a liquidity pool. Conversely, decreasing pools shares can only be accomplished through a withdraw operation. Shares cannot be sent in payments or sold using offers. | 资金池 · share · 数量（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| trustline_count | — | 0 | 3 | INTEGER | NULLABLE | Total number of accounts with trustlines authorized to the pool. To create a trustline, an account must trust both base assets before trusting a pool with the asset pair.<br><br>- Required Field<br><br>#### Notes:<br><br>If the issuer of A or B revokes authorization on the trustline, the account will automatically withdraw from every liquidity pool containing that asset and those pool trustlines will be deleted. | 信任线 · 数量 <br>PUBLISHER_METADATA |

#### offers_current

<!-- atlas-table "crypto-stellar.crypto_stellar_dbt.offers_current" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 The `offers_current` table is a nightly snapshotted table that represents the current orderbook of the Stellar Decentralized Exchange. The table returns the latest offer, which is defined as the highest `last_modified_ledger` per offer on the Stellar Network. Deleted offers are included in the table. An offer is deleted when the seller either updates their offer price to zero or an order is completely filled. For full orderbook history, please use the `offers` table.<br><br>**The `offers_current` table is only updated nightly. Intraday ledger state changes are not captured in the table.**<br><br>For more information on how the Stellar Decentralized Exchange works, please read &#91;these docs&#93;(https://developers.stellar.org/docs/encyclopedia/liquidity-on-stellar-sdex-liquidity-pools#order-books).。

分区 — / — / —。 分区过滤 —。 聚簇 selling_asset_code, selling_asset_issuer, buying_asset_code, buying_asset_issuer。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| airflow_start_ts | — | 0 | 20 | STRING | NULLABLE | The timestamp when the airflow job starts. The airflow job writes data to the<br>bigquery tables. This can be used to know if data was added as backfill. Example; When close_date is old, however airflow_start_ts is recent. | `airflow_start_ts` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| amount | — | 0 | 9 | FLOAT | NULLABLE | The raw number of units of an asset. Precision for an amount is 10^-7 of the asset token. For example, XLM is scaled down to a denomination of a **stroop,** where 10,000,000 stroops = 1 XLM. More information about amount precision can be found &#91;here&#93;(https://developers.stellar.org/docs/fundamentals-and-concepts/stellar-data-structures/assets#amount-precision).<br><br>- Required Field | 金额 <br>PUBLISHER_METADATA |
| batch_run_date | — | 0 | 19 | DATETIME | NULLABLE | The start date for the batch interval. When taken with the date in the batch_id, the date represents the interval of ledgers processed. The batch run date can be seen as a proxy of closed_at for a ledger. | 批任务运行日期 <br>PUBLISHER_METADATA |
| buying_asset_code | — | 0 | 7 | STRING | NULLABLE | The 4 or 12 character code representation of the asset on the network.<br><br>#### Notes:<br><br>Asset codes have no guarantees of uniqueness. The combination of asset code, issuer and type represents a distinct asset.<br><br>For contract tokens, `asset_code` is resolved via `int_asset_metadata` (defined in `stellar-dbt-public`), which coalesces the asset_code from SAC transfer events with the SEP-41 `symbol` from contract storage metadata. The value is null when a contract publishes neither a SAC asset_code nor a SEP-41 `symbol`; recognized assets are enriched upstream in the `recognized_assets` seed, so a null `asset_code` on a contract-token row means the contract publishes no on-chain identifying metadata. | 买入 · 资产 · 代码 <br>PUBLISHER_METADATA |
| buying_asset_issuer | — | 0 | 8 | STRING | NULLABLE | The account address of the original asset issuer that created the asset. | 买入 · 资产 · 发行者 <br>PUBLISHER_METADATA |
| buying_asset_type | — | 0 | 6 | STRING | NULLABLE | The identifier for type of asset code, can be an alphanumeric with 4 characters, 12 characters or the native asset to the network, XLM.<br><br>- Required Field<br><br>#### Notes:<br><br>XLM is the native asset to the network. XLM has no asset code or issuer representation and will instead be displayed with an asset type of 'native' | 买入 · 资产 · 类型 <br>PUBLISHER_METADATA |
| closed_at | — | 0 | 15 | TIMESTAMP | NULLABLE | Timestamp in UTC when this ledger closed and committed to the network. Ledgers are expected to close ~every 5 seconds | 关闭时间 <br>PUBLISHER_METADATA |
| deleted | — | 0 | 17 | BOOLEAN | NULLABLE | Indicates whether the ledger entry (account, claimable balance, trust line, offer, liquidity pool) has been deleted or not. Once an entry is deleted, it cannot be recovered.<br><br>All state tables maintain history for deleted ledger entries.<br><br>- Required Field | `deleted` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| flags | — | 0 | 13 | INTEGER | NULLABLE | Denotes the enabling and disabling of certain asset issuer privileges.<br><br>- Required Field<br><br>#### Notes:<br><br>Flags are set on the issuer accounts for an asset. When user accounts trust an asset, the flags applied to the asset originate from this account. Depending on the state table, flags can have various meanings.<br><br>#### `offers`:<br><br>&#124; Flag &#124; Meaning                                                                                &#124;<br>&#124; ---- &#124; -------------------------------------------------------------------------------------- &#124;<br>&#124; 0    &#124; Default                                                                                &#124;<br>&#124; 1    &#124; Passive (offer with this flag will not act on and take a reverse offer of equal price) &#124; | 标志位 <br>PUBLISHER_METADATA |
| last_modified_ledger | — | 0 | 14 | INTEGER | NULLABLE | The ledger sequence number when the ledger entry was last modified. Deletions do not count as a modification and will report the prior modification sequence number<br><br>- Natural Key<br>- Cluster Field<br>- Required Field<br><br>#### Notes:<br><br>As an example, if an account updates a signer's weight at sequence 1234 and then decides to delete the signer at 2345, the deleted record will still have a modified sequence of 1234. The `last_modified_ledger` **is not** a proxy for entry deletion time and should not be used in such a manner. Deletion times can be approximated with `batch_run_date`. | 最近一次 · modified · 账本（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| ledger_entry_change | — | 0 | 16 | INTEGER | NULLABLE | Code that describes the ledger entry change type that was applied to the ledger entry.<br><br>- Required Field<br><br>#### Notes:<br><br>Not every ledger entry can be updated, some are only created or deleted. Pay attention to types that are not valid for certain ledger entries.<br><br>&#124; Value &#124; Description          &#124; **Not** Valid For  &#124;<br>&#124; ----- &#124; -------------------- &#124; ------------------ &#124;<br>&#124; 0     &#124; Ledger Entry Created &#124;                    &#124;<br>&#124; 1     &#124; Ledger Entry Updated &#124; claimable balances &#124;<br>&#124; 2     &#124; Ledger Entry Deleted &#124;                    &#124; | 账本 · 条目 · 变动 <br>PUBLISHER_METADATA |
| offer_id | — | 0 | 2 | INTEGER | NULLABLE | The unique identifier for this offer.<br><br>- Required Field | 委托单 · 标识 <br>PUBLISHER_METADATA |
| price | — | 0 | 12 | FLOAT | NULLABLE | How many units of buying it takes to get 1 unit of selling. This number is the decimal form of pricen / priced.<br><br>- Required Field<br><br>#### Notes:<br><br>If an offer wants to sell 10 XLM for 1 USD, the price will be 0.10 USD. | 价格 <br>PUBLISHER_METADATA |
| priced | — | 0 | 11 | INTEGER | NULLABLE | The denominator of the precise represenation of the buy and sell price of assets on offer (The sell amount offered).<br><br>- Required Field<br><br>#### Notes:<br><br>If an offer wants to sell 10 XLM in exchange for 1 USD, the numerator will be 1. | `priced` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| pricen | — | 0 | 10 | INTEGER | NULLABLE | The numerator of the precise representation of the buy and sell price of assets on offer (The buy amount desired).<br><br>- Required Field<br><br>#### Notes:<br><br>If an offer wants to sell 10 XLM in exchange for 1 USD, the numerator will be 1. | `pricen` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| seller_id | — | 0 | 1 | STRING | NULLABLE | The account address that is making this offer.<br><br>- Cluster Field<br>- Required Field | 卖方 · 标识 <br>PUBLISHER_METADATA |
| selling_asset_code | — | 0 | 4 | STRING | NULLABLE | The 4 or 12 character code representation of the asset on the network.<br><br>#### Notes:<br><br>Asset codes have no guarantees of uniqueness. The combination of asset code, issuer and type represents a distinct asset.<br><br>For contract tokens, `asset_code` is resolved via `int_asset_metadata` (defined in `stellar-dbt-public`), which coalesces the asset_code from SAC transfer events with the SEP-41 `symbol` from contract storage metadata. The value is null when a contract publishes neither a SAC asset_code nor a SEP-41 `symbol`; recognized assets are enriched upstream in the `recognized_assets` seed, so a null `asset_code` on a contract-token row means the contract publishes no on-chain identifying metadata. | 卖出 · 资产 · 代码 <br>PUBLISHER_METADATA |
| selling_asset_issuer | — | 0 | 5 | STRING | NULLABLE | The account address of the original asset issuer that created the asset. | 卖出 · 资产 · 发行者 <br>PUBLISHER_METADATA |
| selling_asset_type | — | 0 | 3 | STRING | NULLABLE | The identifier for type of asset code, can be an alphanumeric with 4 characters, 12 characters or the native asset to the network, XLM.<br><br>- Required Field<br><br>#### Notes:<br><br>XLM is the native asset to the network. XLM has no asset code or issuer representation and will instead be displayed with an asset type of 'native' | 卖出 · 资产 · 类型 <br>PUBLISHER_METADATA |
| sponsor | — | 0 | 18 | STRING | NULLABLE | The account address of the sponsor who is paying the reserves for this ledger entry.<br><br>The following ledger entry types can be sponsored:<br><br>- accounts<br>- account signers<br>- claimable balances<br>- trust lines<br><br>#### Notes:<br><br>Sponsors of claimable balances are the accounts that created the balance. | 赞助账户 <br>PUBLISHER_METADATA |

#### soroban_core_metrics

<!-- atlas-table "crypto-stellar.crypto_stellar_dbt.soroban_core_metrics" -->

`TABLE` · 粒度 包含 ledger_sequence、transaction_hash 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 Denormalized Soroban host-emitted `core_metrics` diagnostic events extracted from `history_contract_events` and joined to the root contract from each transaction's `invoke_host_function` operation. One row per<br>`(transaction_hash, metric_key)`.<br><br>The Soroban host emits 19 core_metrics events at the end of every transaction summarizing the resources consumed by the invocation: CPU instructions, memory bytes, ledger entries read/written, event emission,<br>invocation time, and per-category read/write/key/code byte counters. These events live inside JSON columns (`topics_decoded`, `data_decoded`) on `history_contract_events`, which makes them expensive to query at<br>scale — dashboards that previously parsed JSON for every query now read pre-extracted INT64 columns from this mart.<br><br>`contract_id` is sourced via LEFT JOIN to `enriched_history_operations_soroban` filtered to `invoke_host_function` ops (`op_type = 24`) with a populated, non-empty `contract_id`. Rows where the join misses<br>(~0.001% of rows) are kept with `contract_id = NULL`; these correspond to:<br><br>* `invoke_host_function` with sub-type `upload_wasm` — no contract exists yet; the uploaded artifact is a `ContractCode` entry identified by its Wasm hash.<br>* `extend_footprint_ttl` / `restore_footprint` transactions with no accompanying `invoke_host_function` op.<br><br>Includes both successful and failed Soroban transactions, since the host emits core_metrics regardless of outcome and fees are charged on failed invocations.<br><br>Partitioned by `closed_at` (daily), clustered by `contract_id`. Backfilled from 2024-02-20 (Soroban launch).。

分区 TIME_UNIT_COLUMN / closed_at / DAY。 分区过滤 —。 聚簇 contract_id。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| airflow_start_ts | — | 0 | 7 | STRING | NULLABLE | Timestamp when the Airflow DAG run started. Used for pipeline metadata and debugging. | `airflow_start_ts` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| closed_at | — | 0 | 1 | TIMESTAMP | NULLABLE | Timestamp the ledger that included this transaction was closed by the Stellar network. Partition key for the table. | 关闭时间 <br>PUBLISHER_METADATA |
| contract_id | — | 0 | 4 | STRING | NULLABLE | The Soroban smart contract address (strkey `C...`) invoked at the root of this transaction's `invoke_host_function` operation. Reflects the contract the user's wallet directly called — *not* contracts called<br>internally via cross-contract invocation. Cluster key for the table.<br><br>NULL when the transaction has no `invoke_host_function` op with a populated root contract — i.e., `invoke_host_function` with sub-type `upload_wasm`, or transactions whose only Soroban ops are<br>`extend_footprint_ttl` / `restore_footprint`. These cases are kept (LEFT JOIN) so per-metric `COUNT(*)` and `SUM(metric_value)` totals match the raw `history_contract_events` source row-for-row. | 合约标识 <br>PUBLISHER_METADATA |
| ledger_sequence | — | 0 | 2 | INTEGER | NULLABLE | Sequence number of the ledger that included this transaction. Allows ledger-grain analysis (e.g., aggregating metric_value per ledger to compute per-ledger resource utilization against the protocol's<br>ledger-level limits). | 账本序列号 <br>PUBLISHER_METADATA |
| metric_key | — | 0 | 5 | STRING | NULLABLE | Symbol from `topics_decoded&#91;1&#93;.symbol` on the host-emitted `core_metrics` diagnostic event. One of 19 values the Soroban host emits per transaction:<br><br>* `cpu_insn` — CPU instructions consumed.<br>* `mem_byte` — Memory bytes allocated during invocation.<br>* `invoke_time_nsecs` — Invocation time in nanoseconds.<br>* `read_entry` / `write_entry` — Count of ledger entries read or written.<br>* `ledger_read_byte` / `ledger_write_byte` — Total bytes read/written to ledger.<br>* `read_data_byte` / `write_data_byte` — Bytes read/written specifically to `ContractData` entries.<br>* `read_code_byte` / `write_code_byte` — Bytes read/written to `ContractCode` entries.<br>* `read_key_byte` / `write_key_byte` — Bytes read/written for ledger entry keys.<br>* `max_rw_data_byte` / `max_rw_code_byte` / `max_rw_key_byte` — Resource limit caps per byte counter at execution.<br>* `emit_event` — Count of contract-emitted events.<br>* `emit_event_byte` — Total bytes of contract-emitted events.<br>* `max_emit_event_byte` — Resource limit cap for event byte size. | metric · 键（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| metric_value | — | 0 | 6 | INTEGER | NULLABLE | The u64 value of the corresponding `metric_key`, extracted from `data_decoded.u64` and cast to INT64. Always non-null and non-negative. Semantic interpretation depends on `metric_key`: a count for entry/event<br>metrics, a byte total for byte metrics, a nanosecond duration for `invoke_time_nsecs`, or the protocol-level resource limit for `max_*` metrics. | metric · 值（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| transaction_hash | — | 0 | 3 | STRING | NULLABLE | Hex hash of the Soroban transaction that produced this metric. Combined with `metric_key`, forms the table's unique grain (one row per metric per transaction). | 交易哈希 <br>PUBLISHER_METADATA |

#### trade_agg

<!-- atlas-table "crypto-stellar.crypto_stellar_dbt.trade_agg" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 This table contains the aggregated values for the trades involving different pairs of selling/buying assets, over different time periods in the past.。

分区 TIME_UNIT_COLUMN / day_agg / MONTH。 分区过滤 —。 聚簇 asset_a, asset_b。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| airflow_start_ts | — | 0 | 50 | STRING | NULLABLE | The timestamp when the airflow job starts. The airflow job writes data to the<br>bigquery tables. This can be used to know if data was added as backfill. Example; When close_date is old, however airflow_start_ts is recent. | `airflow_start_ts` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| asset_a | — | 0 | 5 | INTEGER | NULLABLE | Hashed id for the selling_asset. | 资产 · a（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| asset_a_code | — | 0 | 3 | STRING | NULLABLE | The 4 or 12 character code of the sold asset within a trade<br>Notes:<br><br>Asset codes have no guarantees of uniqueness. The combination of asset code, issuer and type represents a distinct asset | 资产 · a · 代码（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| asset_a_issuer | — | 0 | 4 | STRING | NULLABLE | The account address of the original asset issuer for the sold asset within a trade | 资产 · a · 发行者（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| asset_a_type | — | 0 | 2 | STRING | NULLABLE | The identifier for type of asset code used for the sold asset within the trade<br>Notes:<br><br>XLM is the native asset to the network. XLM has no asset code or issuer representation and will instead be displayed with an asset type of 'native' | 资产 · a · 类型（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| asset_a_volume_daily | — | 0 | 11 | FLOAT | NULLABLE | The total raw amount of the asset being sold in all trades within that day. | 资产 · a · volume · daily（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| asset_a_volume_monthly | — | 0 | 31 | FLOAT | NULLABLE | The total amount of the asset being sold in all trades during the past 30 days. | 资产 · a · volume · monthly（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| asset_a_volume_weekly | — | 0 | 21 | FLOAT | NULLABLE | The total amount of the asset being sold in all trades during the past 7 days. | 资产 · a · volume · weekly（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| asset_a_volume_yearly | — | 0 | 41 | FLOAT | NULLABLE | The total amount of the asset being sold in all trades during the past 365 days. | 资产 · a · volume · yearly（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| asset_b | — | 0 | 9 | INTEGER | NULLABLE | Hashed id for the buying_asset. | 资产 · b（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| asset_b_code | — | 0 | 6 | STRING | NULLABLE | The 4 or 12 character code of the sold asset within a trade<br>Notes:<br><br>Asset codes have no guarantees of uniqueness. The combination of asset code, issuer and type represents a distinct asset | 资产 · b · 代码（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| asset_b_issuer | — | 0 | 8 | STRING | NULLABLE | The account address of the original asset issuer for the sold asset within a trade | 资产 · b · 发行者（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| asset_b_type | — | 0 | 7 | STRING | NULLABLE | The identifier for type of asset code used for the sold asset within the trade<br>Notes:<br><br>XLM is the native asset to the network. XLM has no asset code or issuer representation and will instead be displayed with an asset type of 'native' | 资产 · b · 类型（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| asset_b_volume_daily | — | 0 | 12 | FLOAT | NULLABLE | The total raw amount of the asset being bought in all trades within that day. | 资产 · b · volume · daily（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| asset_b_volume_monthly | — | 0 | 32 | FLOAT | NULLABLE | The total amount of the asset being bought in all trades during the past 30 days. | 资产 · b · volume · monthly（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| asset_b_volume_weekly | — | 0 | 22 | FLOAT | NULLABLE | The total amount of the asset being bought in all trades during the past 7 days. | 资产 · b · volume · weekly（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| asset_b_volume_yearly | — | 0 | 42 | FLOAT | NULLABLE | The total amount of the asset being bought in all trades during the past 365 days. | 资产 · b · volume · yearly（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| avg_price_daily | — | 0 | 13 | FLOAT | NULLABLE | The total amount of the asset being bought in all trades divided by the total amount of the asset being sold in all trades, within that day. | avg · 价格 · daily（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| avg_price_monthly | — | 0 | 33 | FLOAT | NULLABLE | The total amount of the asset being bought in all trades divided by the total amount of the asset being sold in all trades, during the past 30 days. | avg · 价格 · monthly（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| avg_price_weekly | — | 0 | 23 | FLOAT | NULLABLE | The total amount of the asset being bought in all trades divided by the total amount of the asset being sold in all trades, during the past 7 days. | avg · 价格 · weekly（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| avg_price_yearly | — | 0 | 43 | FLOAT | NULLABLE | The total amount of the asset being bought in all trades divided by the total amount of the asset being sold in all trades, during the past 365 days. | avg · 价格 · yearly（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| close_d_daily | — | 0 | 19 | INTEGER | NULLABLE | The closing price of the denominator within that day, for the selling:buying asset prices ratio. | 关闭 · d · daily（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| close_d_monthly | — | 0 | 39 | INTEGER | NULLABLE | The closing price of the denominator during the past 30 days, for the selling:buying asset prices ratio. | 关闭 · d · monthly（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| close_d_weekly | — | 0 | 29 | INTEGER | NULLABLE | The closing price of the denominator during the past 7 days, for the selling:buying asset prices ratio. | 关闭 · d · weekly（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| close_d_yearly | — | 0 | 49 | INTEGER | NULLABLE | The closing price of the denominator during the past 365 days, for the selling:buying asset prices ratio. | 关闭 · d · yearly（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| close_n_daily | — | 0 | 18 | INTEGER | NULLABLE | The closing price of the numerator within that day, for the selling:buying asset prices ratio. | 关闭 · n · daily（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| close_n_monthly | — | 0 | 38 | INTEGER | NULLABLE | The closing price of the numerator during the past 30 days, for the selling:buying asset prices ratio. | 关闭 · n · monthly（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| close_n_weekly | — | 0 | 28 | INTEGER | NULLABLE | The closing price of the numerator during the past 7 days, for the selling:buying asset prices ratio. | 关闭 · n · weekly（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| close_n_yearly | — | 0 | 48 | INTEGER | NULLABLE | The closing price of the numerator during the past 365 days, for the selling:buying asset prices ratio. | 关闭 · n · yearly（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| day_agg | — | 0 | 1 | DATE | NULLABLE | Date from which all metrics are aggregated. In the Trade Aggregations table, the day_agg represents the day in which the daily aggregations were built. | `day_agg` 字段（DATE，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| high_price_daily | — | 0 | 14 | FLOAT | NULLABLE | the highest price obtained from the ratio between denominator and numerator for that day, for the selling:buying asset price. | 高 · 价格 · daily（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| high_price_monthly | — | 0 | 34 | FLOAT | NULLABLE | the highest price obtained from the ratio between denominator and numerator during the past 30 days, for the selling:buying asset price. | 高 · 价格 · monthly（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| high_price_weekly | — | 0 | 24 | FLOAT | NULLABLE | the highest price obtained from the ratio between denominator and numerator during the past 7 days, for the selling:buying asset price. | 高 · 价格 · weekly（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| high_price_yearly | — | 0 | 44 | FLOAT | NULLABLE | the highest price obtained from the ratio between denominator and numerator during the past 365 days, for the selling:buying asset price. | 高 · 价格 · yearly（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| low_price_daily | — | 0 | 15 | FLOAT | NULLABLE | the lowest price obtained from the ratio between denominator and numerator for that day, for the selling:buying asset price. | 低 · 价格 · daily（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| low_price_monthly | — | 0 | 35 | FLOAT | NULLABLE | the lowest price obtained from the ratio between denominator and numerator during the past 30 days, for the selling:buying asset price. | 低 · 价格 · monthly（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| low_price_weekly | — | 0 | 25 | FLOAT | NULLABLE | the lowest price obtained from the ratio between denominator and numerator during the past 7 days, for the selling:buying asset price. | 低 · 价格 · weekly（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| low_price_yearly | — | 0 | 45 | FLOAT | NULLABLE | the lowest price obtained from the ratio between denominator and numerator during the past 365 days, for the selling:buying asset price. | 低 · 价格 · yearly（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| open_d_daily | — | 0 | 17 | INTEGER | NULLABLE | The opening price of the denominator within that day, for the selling:buying asset prices ratio. | `open_d_daily` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| open_d_monthly | — | 0 | 37 | INTEGER | NULLABLE | The opening price of the denominator during the past 30 days, for the selling:buying asset prices ratio. | `open_d_monthly` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| open_d_weekly | — | 0 | 27 | INTEGER | NULLABLE | The opening price of the denominator during the past 7 days, for the selling:buying asset prices ratio. | `open_d_weekly` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| open_d_yearly | — | 0 | 47 | INTEGER | NULLABLE | The opening price of the denominator during the past 365 days, for the selling:buying asset prices ratio. | `open_d_yearly` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| open_n_daily | — | 0 | 16 | INTEGER | NULLABLE | The opening price of the numerator within that day, for the selling:buying asset prices ratio. | `open_n_daily` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| open_n_monthly | — | 0 | 36 | INTEGER | NULLABLE | The opening price of the numerator during the past 30 days, for the selling:buying asset prices ratio. | `open_n_monthly` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| open_n_weekly | — | 0 | 26 | INTEGER | NULLABLE | The opening price of the numerator during the past 7 days, for the selling:buying asset prices ratio. | `open_n_weekly` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| open_n_yearly | — | 0 | 46 | INTEGER | NULLABLE | The opening price of the numerator during the past 365 days, for the selling:buying asset prices ratio. | `open_n_yearly` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| trade_count_daily | — | 0 | 10 | INTEGER | NULLABLE | The count of trades executed against the network in a day. | 成交 · 数量 · daily（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| trade_count_monthly | — | 0 | 30 | INTEGER | NULLABLE | The count of trades executed against the network during the past 30 days. | 成交 · 数量 · monthly（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| trade_count_weekly | — | 0 | 20 | INTEGER | NULLABLE | The count of trades executed against the network during the past 7 days. | 成交 · 数量 · weekly（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| trade_count_yearly | — | 0 | 40 | INTEGER | NULLABLE | The count of trades executed against the network during the past 365 days. | 成交 · 数量 · yearly（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |

#### trust_lines_current

<!-- atlas-table "crypto-stellar.crypto_stellar_dbt.trust_lines_current" -->

`TABLE` · 粒度 包含 account_id 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 The `trust_lines_current` table is a nightly snapshotted table that represents the current state of account trustlines. The table returns the latest trustline entry, per account, which is defined as the highest `last_modified_ledger` per trustline/account on the Stellar Network. Deleted trust lines are included in the table. For full state history, please use the `trust_lines` table.<br><br>**The `trust_lines_current` table is only updated nightly. Intraday ledger state changes are not captured in the table.**<br><br>As a reminder, trustline ledger entries store detailed information for assets trusted by a given account. The balance reported in the trustlines table reflects the account’s trusted asset balances, `XLM` balance is reported in the `accounts` table.。

分区 — / — / —。 分区过滤 —。 聚簇 asset_code, asset_issuer。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| account_id | — | 0 | 1 | STRING | NULLABLE | The unique identifier of the account. | 账户 · 标识 <br>PUBLISHER_METADATA |
| airflow_start_ts | — | 0 | 18 | STRING | NULLABLE | The timestamp when the airflow job starts. The airflow job writes data to the<br>bigquery tables. This can be used to know if data was added as backfill. Example; When close_date is old, however airflow_start_ts is recent. | `airflow_start_ts` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| asset_code | — | 0 | 2 | STRING | NULLABLE | The 4 or 12 character code representation of the asset on the network.<br><br>#### Notes:<br><br>Asset codes have no guarantees of uniqueness. The combination of asset code, issuer and type represents a distinct asset.<br><br>For contract tokens, `asset_code` is resolved via `int_asset_metadata` (defined in `stellar-dbt-public`), which coalesces the asset_code from SAC transfer events with the SEP-41 `symbol` from contract storage metadata. The value is null when a contract publishes neither a SAC asset_code nor a SEP-41 `symbol`; recognized assets are enriched upstream in the `recognized_assets` seed, so a null `asset_code` on a contract-token row means the contract publishes no on-chain identifying metadata. | 资产 · 代码 <br>PUBLISHER_METADATA |
| asset_issuer | — | 0 | 3 | STRING | NULLABLE | The account address of the original asset issuer that created the asset. | 资产 · 发行者 <br>PUBLISHER_METADATA |
| asset_type | — | 0 | 4 | STRING | NULLABLE | The identifier for type of asset code, can be an alphanumeric with 4 characters, 12 characters or the native asset to the network, XLM.<br><br>- Required Field<br><br>#### Notes:<br><br>XLM is the native asset to the network. XLM has no asset code or issuer representation and will instead be displayed with an asset type of 'native' | 资产 · 类型 <br>PUBLISHER_METADATA |
| balance | — | 0 | 6 | FLOAT | NULLABLE | The number of units of XLM held by the account<br><br>- Required Field<br><br>#### Notes:<br><br>The `accounts` table only reports monetary balances for XLM. Any other asset class is reported in the `trust_lines` table. | 余额 <br>PUBLISHER_METADATA |
| batch_run_date | — | 0 | 17 | DATETIME | NULLABLE | The start date for the batch interval. When taken with the date in the batch_id, the date represents the interval of ledgers processed. The batch run date can be seen as a proxy of closed_at for a ledger. | 批任务运行日期 <br>PUBLISHER_METADATA |
| buying_liabilities | — | 0 | 7 | FLOAT | NULLABLE | The sum of all buy offers owned by this account for XLM only<br><br>- Required Field<br><br>#### Notes:<br><br>The `accounts` table only reports monetary balances for XLM. Any other asset class is reported in the `trust_lines` table. For buy offers, the account must hold the amount of asset to complete the transaction | 买入 · liabilities（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| closed_at | — | 0 | 14 | TIMESTAMP | NULLABLE | Timestamp in UTC when this ledger closed and committed to the network. Ledgers are expected to close ~every 5 seconds | 关闭时间 <br>PUBLISHER_METADATA |
| deleted | — | 0 | 15 | BOOLEAN | NULLABLE | Indicates whether the ledger entry (account, claimable balance, trust line, offer, liquidity pool) has been deleted or not. Once an entry is deleted, it cannot be recovered.<br><br>All state tables maintain history for deleted ledger entries.<br><br>- Required Field | `deleted` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| flags | — | 0 | 9 | INTEGER | NULLABLE | Denotes the enabling and disabling of certain asset issuer privileges.<br><br>- Required Field<br><br>#### Notes:<br><br>Flags are set on the issuer accounts for an asset. When user accounts trust an asset, the flags applied to the asset originate from this account. Depending on the state table, flags can have various meanings.<br><br>#### `trust_lines`:<br><br>&#124; Flag    &#124; Meaning                      &#124;<br>&#124;---------&#124;------------------------------&#124;<br>&#124; 0       &#124; None, Default                      &#124;<br>&#124; 1       &#124; Authorized (issuer has authorized account to perform transaction with its credit)        &#124;<br>&#124; 2       &#124; Authorized to Maintain Liabilities (issuer has authorized account to maintain and reduce liabilities for its credit)        &#124;<br>&#124; 4       &#124; Clawback Enabled (issuer has specified that it may clawback its credit, including claimable balances)     &#124; | 标志位 <br>PUBLISHER_METADATA |
| last_modified_ledger | — | 0 | 12 | INTEGER | NULLABLE | The ledger sequence number when the ledger entry was last modified. Deletions do not count as a modification and will report the prior modification sequence number<br><br>- Natural Key<br>- Cluster Field<br>- Required Field<br><br>#### Notes:<br><br>As an example, if an account updates a signer's weight at sequence 1234 and then decides to delete the signer at 2345, the deleted record will still have a modified sequence of 1234. The `last_modified_ledger` **is not** a proxy for entry deletion time and should not be used in such a manner. Deletion times can be approximated with `batch_run_date`. | 最近一次 · modified · 账本（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| ledger_entry_change | — | 0 | 13 | INTEGER | NULLABLE | Code that describes the ledger entry change type that was applied to the ledger entry.<br><br>- Required Field<br><br>#### Notes:<br><br>Not every ledger entry can be updated, some are only created or deleted. Pay attention to types that are not valid for certain ledger entries.<br><br>&#124; Value &#124; Description          &#124; **Not** Valid For  &#124;<br>&#124; ----- &#124; -------------------- &#124; ------------------ &#124;<br>&#124; 0     &#124; Ledger Entry Created &#124;                    &#124;<br>&#124; 1     &#124; Ledger Entry Updated &#124; claimable balances &#124;<br>&#124; 2     &#124; Ledger Entry Deleted &#124;                    &#124; | 账本 · 条目 · 变动 <br>PUBLISHER_METADATA |
| liquidity_pool_id | — | 0 | 5 | STRING | NULLABLE | Unique identifier for a liquidity pool. There cannot be duplicate pools for the same asset pair. Once a pool has been created for the asset pair, another cannot be created.<br><br>- Natural Key<br>- Cluster Field<br>- Required Field<br><br>#### Notes:<br><br>There is a good primer on AMMs &#91;here&#93;(https://developers.stellar.org/docs/glossary/liquidity-pool?q=glossary+liquidity+pool). | 流动性 · 资金池 · 标识 <br>PUBLISHER_METADATA |
| liquidity_pool_id_strkey | — | 0 | 19 | STRING | NULLABLE | The liquidity pool identifier encoded as a strkey, a base32 string starting with `L`. This is the form Horizon and the SDKs use; `liquidity_pool_id` holds the same identifier as hex. | 流动性 · 资金池 · 标识 · strkey（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| selling_liabilities | — | 0 | 8 | FLOAT | NULLABLE | The sum of all sell offers owned by this account for XLM only<br><br>- Required Field<br><br>#### Notes:<br><br>The `accounts` table only reports monetary balances for XLM. Any other asset class is reported in the `trust_lines` table. | 卖出 · liabilities（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| sponsor | — | 0 | 10 | STRING | NULLABLE | The account address of the sponsor who is paying the reserves for this ledger entry.<br><br>The following ledger entry types can be sponsored:<br><br>- accounts<br>- account signers<br>- claimable balances<br>- trust lines<br><br>#### Notes:<br><br>Sponsors of claimable balances are the accounts that created the balance. | 赞助账户 <br>PUBLISHER_METADATA |
| trust_line_limit | — | 0 | 11 | INTEGER | NULLABLE | The maximum amount of this asset that this account is willing to accept. The limit is specified when opening a trust line.<br><br>- Required Field | trust · line · 上限（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| unique_id | — | 0 | 16 | STRING | NULLABLE | Current snapshot tables (tables that end in `*_current`) require a singular, unique identifier so that only records that change are updated. This column is a concatenation of the natural keys to create a unique key. | unique · 标识（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |

#### ttl_current

<!-- atlas-table "crypto-stellar.crypto_stellar_dbt.ttl_current" -->

`TABLE` · 粒度 包含 ledger_sequence 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 This table maps a given key_hash (contract_id or wasm_hash ledgerKey hash) with its live until ledger sequence.。

分区 — / — / —。 分区过滤 —。 聚簇 key_hash。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| airflow_start_ts | — | 0 | 10 | STRING | NULLABLE | The timestamp when the airflow job starts. The airflow job writes data to the<br>bigquery tables. This can be used to know if data was added as backfill. Example; When close_date is old, however airflow_start_ts is recent. | `airflow_start_ts` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| batch_id | — | 0 | 8 | STRING | NULLABLE | String representation of the run id for a given DAG in Airflow. Takes the form of "scheduled__&lt;batch_end_date&gt;-&lt;dag_alias&gt;". Batch ids are unique to the batch and help with monitoring and rerun capabilities | 批次 · 标识 <br>PUBLISHER_METADATA |
| batch_run_date | — | 0 | 9 | DATETIME | NULLABLE | The start date for the batch interval. When taken with the date in the batch_id, the date represents the interval of ledgers processed. The batch run date can be seen as a proxy of closed_at for a ledger. | 批任务运行日期 <br>PUBLISHER_METADATA |
| closed_at | — | 0 | 6 | TIMESTAMP | NULLABLE | Timestamp in UTC when this ledger closed and committed to the network. Ledgers are expected to close ~every 5 seconds | 关闭时间 <br>PUBLISHER_METADATA |
| deleted | — | 0 | 7 | BOOLEAN | NULLABLE | Indicates whether the ledger entry (account, claimable balance, trust line, offer, liquidity pool) has been deleted or not. Once an entry is deleted, it cannot be recovered.<br><br>All state tables maintain history for deleted ledger entries.<br><br>- Required Field | `deleted` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| key_hash | — | 0 | 1 | STRING | NULLABLE | Either contract_id or contract_code_hash | 键 · 哈希值 <br>PUBLISHER_METADATA |
| last_modified_ledger | — | 0 | 4 | INTEGER | NULLABLE | The ledger sequence number when the ledger entry was last modified. Deletions do not count as a modification and will report the prior modification sequence number<br><br>- Natural Key<br>- Cluster Field<br>- Required Field<br><br>#### Notes:<br><br>As an example, if an account updates a signer's weight at sequence 1234 and then decides to delete the signer at 2345, the deleted record will still have a modified sequence of 1234. The `last_modified_ledger` **is not** a proxy for entry deletion time and should not be used in such a manner. Deletion times can be approximated with `batch_run_date`. | 最近一次 · modified · 账本（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| ledger_entry_change | — | 0 | 5 | INTEGER | NULLABLE | Code that describes the ledger entry change type that was applied to the ledger entry.<br><br>- Required Field<br><br>#### Notes:<br><br>Not every ledger entry can be updated, some are only created or deleted. Pay attention to types that are not valid for certain ledger entries.<br><br>&#124; Value &#124; Description          &#124; **Not** Valid For  &#124;<br>&#124; ----- &#124; -------------------- &#124; ------------------ &#124;<br>&#124; 0     &#124; Ledger Entry Created &#124;                    &#124;<br>&#124; 1     &#124; Ledger Entry Updated &#124; claimable balances &#124;<br>&#124; 2     &#124; Ledger Entry Deleted &#124;                    &#124; | 账本 · 条目 · 变动 <br>PUBLISHER_METADATA |
| ledger_sequence | — | 0 | 3 | INTEGER | NULLABLE | The sequence number of this ledger. It represents the order of the ledger within the Stellar blockchain. Each ledger has a unique sequence number that increments with every new ledger, ensuring that ledgers are processed in the correct order.<br><br>- Cluster Field<br>- Required Field | 账本序列号 <br>PUBLISHER_METADATA |
| live_until_ledger_seq | — | 0 | 2 | INTEGER | NULLABLE | Ledger sequence the contract or wasm will live unitl | live · until · 账本 · seq（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |

#### tvl_agg

<!-- atlas-table "crypto-stellar.crypto_stellar_dbt.tvl_agg" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 This table aggregates TVL from accounts, trustlines, and liquidity pools to calculate total TVL。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| accounts_tvl | — | 0 | 6 | FLOAT | NULLABLE | The total value locked (TVL) denominated in raw asset value (token amounts) for a given date. Aggregated across accounts selling liabilities | 账户 · tvl（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| asset_code | — | 0 | 3 | STRING | NULLABLE | The 4 or 12 character code representation of the asset on the network.<br><br>#### Notes:<br><br>Asset codes have no guarantees of uniqueness. The combination of asset code, issuer and type represents a distinct asset.<br><br>For contract tokens, `asset_code` is resolved via `int_asset_metadata` (defined in `stellar-dbt-public`), which coalesces the asset_code from SAC transfer events with the SEP-41 `symbol` from contract storage metadata. The value is null when a contract publishes neither a SAC asset_code nor a SEP-41 `symbol`; recognized assets are enriched upstream in the `recognized_assets` seed, so a null `asset_code` on a contract-token row means the contract publishes no on-chain identifying metadata. | 资产 · 代码 <br>PUBLISHER_METADATA |
| asset_issuer | — | 0 | 4 | STRING | NULLABLE | The account address of the original asset issuer that created the asset. | 资产 · 发行者 <br>PUBLISHER_METADATA |
| asset_type | — | 0 | 2 | STRING | NULLABLE | The identifier for type of asset code, can be an alphanumeric with 4 characters, 12 characters or the native asset to the network, XLM.<br><br>- Required Field<br><br>#### Notes:<br><br>XLM is the native asset to the network. XLM has no asset code or issuer representation and will instead be displayed with an asset type of 'native' | 资产 · 类型 <br>PUBLISHER_METADATA |
| contract_id | — | 0 | 5 | STRING | NULLABLE | Soroban contract id | 合约标识 <br>PUBLISHER_METADATA |
| day | — | 0 | 1 | DATE | NULLABLE | The date for the aggregation result. | `day` 字段（DATE，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| liquidity_pools_tvl | — | 0 | 8 | FLOAT | NULLABLE | The total value locked (TVL) denominated in the asset's native units for a given date. Aggregated across liquidity pool balances (AMM). | 流动性 · pools · tvl（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| total_tvl | — | 0 | 9 | FLOAT | NULLABLE | The total value locked (TVL) denominated in raw asset value (token amounts) for a given date. Aggregated across relevant ledger entries (e.g., accounts, trustlines, liquidity pools). | 总计 · tvl（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| trustlines_tvl | — | 0 | 7 | FLOAT | NULLABLE | The total value locked (TVL) denominated in raw asset value (token amounts) for a given date. Aggregated across trustlines selling liabilities | 信任线 · tvl（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |

### crypto-stellar.crypto_stellar_views

<!-- atlas-dataset crypto-stellar.crypto_stellar_views 21 623 1173 -->

**Mainnet / mainnet** · THIRD_PARTY · UNKNOWN · ACCESSIBLE

采集于 2026-11-26T11:46:54+00:00。位置 US。覆盖范围 —。

用途与来源说明 Views over the closed_at-partitioned tables in crypto_stellar, maintained by the Stellar Development Foundation.。 [发现来源](https://bigquery.googleapis.com/bigquery/v2/projects/crypto-stellar/datasets/crypto_stellar_views)

分类依据 Stellar Development Foundation Hubble 项目；Atlas 架构分类；侧链或执行子网按已采集范围标注；仅据 API 可访问性、结构与修订时间，生命周期待确认；公开目录上下文与数据集命名；未单列网络的链历史数据默认主网；项目所有者与发现来源。

[逻辑 ER 图源](../../diagrams/er/crypto-stellar.crypto_stellar_views.mmd) · 已采集 21 表、1173 字段路径。

#### 逻辑关联

| 起始表和字段 | 目标表和字段 | 证据 | 说明 |
| --- | --- | --- | --- |
| crypto-stellar.crypto_stellar_views.history_contract_events transaction_hash | crypto-stellar.crypto_stellar_views.history_transactions transaction_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| crypto-stellar.crypto_stellar_views.token_transfers_raw transaction_hash | crypto-stellar.crypto_stellar_views.history_transactions transaction_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| crypto-stellar.crypto_stellar_views.enriched_history_operations transaction_hash | crypto-stellar.crypto_stellar_views.history_transactions transaction_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |

#### account_signers

<!-- atlas-table "crypto-stellar.crypto_stellar_views.account_signers" -->

`VIEW` · 粒度 包含 ledger_sequence、account_id 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 account_signers partitioned by closed_at (day). Reads crypto_stellar.account_signers_v2.。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| account_id | — | 0 | 1 | STRING | NULLABLE | 未提供 | 账户 · 标识 <br>INFERRED |
| batch_id | — | 0 | 8 | STRING | NULLABLE | 未提供 | 批次 · 标识 <br>INFERRED |
| batch_insert_ts | — | 0 | 10 | TIMESTAMP | NULLABLE | 未提供 | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>INFERRED |
| batch_run_date | — | 0 | 9 | DATETIME | NULLABLE | 未提供 | 批任务运行日期 <br>INFERRED |
| closed_at | — | 0 | 11 | TIMESTAMP | NULLABLE | 未提供 | 关闭时间 <br>INFERRED |
| deleted | — | 0 | 7 | BOOLEAN | NULLABLE | 未提供 | `deleted` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>UNKNOWN |
| last_modified_ledger | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 最近一次 · modified · 账本（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| ledger_entry_change | — | 0 | 6 | INTEGER | NULLABLE | 未提供 | 账本 · 条目 · 变动 <br>INFERRED |
| ledger_sequence | — | 0 | 12 | INTEGER | NULLABLE | 未提供 | 账本序列号 <br>INFERRED |
| signer | — | 0 | 2 | STRING | NULLABLE | 未提供 | 签名方 <br>INFERRED |
| sponsor | — | 0 | 4 | STRING | NULLABLE | 未提供 | 赞助账户 <br>INFERRED |
| weight | — | 0 | 3 | FLOAT | NULLABLE | 未提供 | 权重 <br>INFERRED |

#### accounts

<!-- atlas-table "crypto-stellar.crypto_stellar_views.accounts" -->

`VIEW` · 粒度 账户或账户观测记录（按表名语义推定，未验证唯一键）。

原始表说明 accounts partitioned by closed_at (day). Reads crypto_stellar.accounts_v2.。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| account_id | — | 0 | 1 | STRING | NULLABLE | 未提供 | 账户 · 标识 <br>INFERRED |
| balance | — | 0 | 2 | FLOAT | NULLABLE | 未提供 | 余额 <br>INFERRED |
| batch_id | — | 0 | 17 | STRING | NULLABLE | 未提供 | 批次 · 标识 <br>INFERRED |
| batch_insert_ts | — | 0 | 19 | TIMESTAMP | NULLABLE | 未提供 | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>INFERRED |
| batch_run_date | — | 0 | 18 | DATETIME | NULLABLE | 未提供 | 批任务运行日期 <br>INFERRED |
| buying_liabilities | — | 0 | 3 | FLOAT | NULLABLE | 未提供 | 买入 · liabilities（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| closed_at | — | 0 | 25 | TIMESTAMP | NULLABLE | 未提供 | 关闭时间 <br>INFERRED |
| deleted | — | 0 | 16 | BOOLEAN | NULLABLE | 未提供 | `deleted` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>UNKNOWN |
| flags | — | 0 | 8 | INTEGER | NULLABLE | 未提供 | 标志位 <br>INFERRED |
| home_domain | — | 0 | 9 | STRING | NULLABLE | 未提供 | `home_domain` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| inflation_destination | — | 0 | 7 | STRING | NULLABLE | 未提供 | inflation · 目标（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| last_modified_ledger | — | 0 | 14 | INTEGER | NULLABLE | 未提供 | 最近一次 · modified · 账本（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| ledger_entry_change | — | 0 | 15 | INTEGER | NULLABLE | 未提供 | 账本 · 条目 · 变动 <br>INFERRED |
| ledger_sequence | — | 0 | 26 | INTEGER | NULLABLE | 未提供 | 账本序列号 <br>INFERRED |
| master_weight | — | 0 | 10 | INTEGER | NULLABLE | 未提供 | master · 权重（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| num_sponsored | — | 0 | 21 | INTEGER | NULLABLE | 未提供 | 数量或编号 · 受赞助 <br>INFERRED |
| num_sponsoring | — | 0 | 22 | INTEGER | NULLABLE | 未提供 | 数量或编号 · 赞助中的 <br>INFERRED |
| num_subentries | — | 0 | 6 | INTEGER | NULLABLE | 未提供 | 数量或编号 · subentries（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| selling_liabilities | — | 0 | 4 | FLOAT | NULLABLE | 未提供 | 卖出 · liabilities（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| sequence_ledger | — | 0 | 23 | INTEGER | NULLABLE | 未提供 | 序列号相关账本 <br>INFERRED |
| sequence_number | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 序列编号 <br>INFERRED |
| sequence_time | — | 0 | 24 | TIMESTAMP | NULLABLE | 未提供 | 序号 · 时间 <br>INFERRED |
| sponsor | — | 0 | 20 | STRING | NULLABLE | 未提供 | 赞助账户 <br>INFERRED |
| threshold_high | — | 0 | 13 | INTEGER | NULLABLE | 未提供 | 阈值 · 高 <br>INFERRED |
| threshold_low | — | 0 | 11 | INTEGER | NULLABLE | 未提供 | 阈值 · 低 <br>INFERRED |
| threshold_medium | — | 0 | 12 | INTEGER | NULLABLE | 未提供 | 阈值 · 中 <br>INFERRED |

#### claimable_balances

<!-- atlas-table "crypto-stellar.crypto_stellar_views.claimable_balances" -->

`VIEW` · 粒度 包含 ledger_sequence 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 claimable_balances partitioned by closed_at (day). Reads crypto_stellar.claimable_balances_v2.。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| asset_amount | — | 0 | 7 | FLOAT | NULLABLE | 未提供 | 资产 · 金额 <br>INFERRED |
| asset_code | — | 0 | 4 | STRING | NULLABLE | 未提供 | 资产 · 代码 <br>INFERRED |
| asset_id | — | 0 | 6 | INTEGER | NULLABLE | 未提供 | 资产 · 标识 <br>INFERRED |
| asset_issuer | — | 0 | 5 | STRING | NULLABLE | 未提供 | 资产 · 发行者 <br>INFERRED |
| asset_type | — | 0 | 3 | STRING | NULLABLE | 未提供 | 资产 · 类型 <br>INFERRED |
| balance_id | — | 0 | 1 | STRING | NULLABLE | 未提供 | 余额 · 标识 <br>INFERRED |
| balance_id_strkey | — | 0 | 18 | STRING | NULLABLE | 未提供 | 余额 · 标识 · strkey（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| batch_id | — | 0 | 13 | STRING | NULLABLE | 未提供 | 批次 · 标识 <br>INFERRED |
| batch_insert_ts | — | 0 | 15 | TIMESTAMP | NULLABLE | 未提供 | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>INFERRED |
| batch_run_date | — | 0 | 14 | DATETIME | NULLABLE | 未提供 | 批任务运行日期 <br>INFERRED |
| claimants | — | 0 | 2 | RECORD | REPEATED | 未提供 | 申领者 <br>INFERRED |
| claimants.destination | claimants | 1 | 1 | STRING | NULLABLE | 未提供 | 目标 <br>INFERRED |
| claimants.predicate | claimants | 1 | 2 | RECORD | REPEATED | 未提供 | 条件 <br>INFERRED |
| claimants.predicate.abs_before | claimants.predicate | 2 | 2 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.abs_before_epoch | claimants.predicate | 2 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.and | claimants.predicate | 2 | 5 | RECORD | REPEATED | 未提供 | 逻辑与 <br>INFERRED |
| claimants.predicate.and.abs_before | claimants.predicate.and | 3 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.and.abs_before_epoch | claimants.predicate.and | 3 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.and.and | claimants.predicate.and | 3 | 7 | RECORD | REPEATED | 未提供 | 逻辑与 <br>INFERRED |
| claimants.predicate.and.and.abs_before | claimants.predicate.and.and | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.and.and.abs_before_epoch | claimants.predicate.and.and | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.and.and.rel_before | claimants.predicate.and.and | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.and.and.unconditional | claimants.predicate.and.and | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.and.not | claimants.predicate.and | 3 | 5 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| claimants.predicate.and.not.abs_before | claimants.predicate.and.not | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.and.not.abs_before_epoch | claimants.predicate.and.not | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.and.not.rel_before | claimants.predicate.and.not | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.and.not.unconditional | claimants.predicate.and.not | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.and.or | claimants.predicate.and | 3 | 6 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| claimants.predicate.and.or.abs_before | claimants.predicate.and.or | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.and.or.abs_before_epoch | claimants.predicate.and.or | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.and.or.or | claimants.predicate.and.or | 4 | 5 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| claimants.predicate.and.or.or.abs_before | claimants.predicate.and.or.or | 5 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.and.or.or.abs_before_epoch | claimants.predicate.and.or.or | 5 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.and.or.or.rel_before | claimants.predicate.and.or.or | 5 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.and.or.or.unconditional | claimants.predicate.and.or.or | 5 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.and.or.rel_before | claimants.predicate.and.or | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.and.or.unconditional | claimants.predicate.and.or | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.and.rel_before | claimants.predicate.and | 3 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.and.unconditional | claimants.predicate.and | 3 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.not | claimants.predicate | 2 | 6 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| claimants.predicate.not.abs_before | claimants.predicate.not | 3 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.not.abs_before_epoch | claimants.predicate.not | 3 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.not.and | claimants.predicate.not | 3 | 5 | RECORD | REPEATED | 未提供 | 逻辑与 <br>INFERRED |
| claimants.predicate.not.and.abs_before | claimants.predicate.not.and | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.not.and.abs_before_epoch | claimants.predicate.not.and | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.not.and.rel_before | claimants.predicate.not.and | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.not.and.unconditional | claimants.predicate.not.and | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.not.not | claimants.predicate.not | 3 | 7 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| claimants.predicate.not.not.abs_before | claimants.predicate.not.not | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.not.not.abs_before_epoch | claimants.predicate.not.not | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.not.not.rel_before | claimants.predicate.not.not | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.not.not.unconditional | claimants.predicate.not.not | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.not.or | claimants.predicate.not | 3 | 6 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| claimants.predicate.not.or.abs_before | claimants.predicate.not.or | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.not.or.abs_before_epoch | claimants.predicate.not.or | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.not.or.rel_before | claimants.predicate.not.or | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.not.or.unconditional | claimants.predicate.not.or | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.not.rel_before | claimants.predicate.not | 3 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.not.unconditional | claimants.predicate.not | 3 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.or | claimants.predicate | 2 | 7 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| claimants.predicate.or.abs_before | claimants.predicate.or | 3 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.or.abs_before_epoch | claimants.predicate.or | 3 | 3 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.or.and | claimants.predicate.or | 3 | 7 | RECORD | REPEATED | 未提供 | 逻辑与 <br>INFERRED |
| claimants.predicate.or.and.abs_before | claimants.predicate.or.and | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.or.and.abs_before_epoch | claimants.predicate.or.and | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.or.and.not | claimants.predicate.or.and | 4 | 5 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| claimants.predicate.or.and.not.abs_before | claimants.predicate.or.and.not | 5 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.or.and.not.abs_before_epoch | claimants.predicate.or.and.not | 5 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.or.and.not.rel_before | claimants.predicate.or.and.not | 5 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.or.and.not.unconditional | claimants.predicate.or.and.not | 5 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.or.and.rel_before | claimants.predicate.or.and | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.or.and.unconditional | claimants.predicate.or.and | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.or.not | claimants.predicate.or | 3 | 4 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| claimants.predicate.or.not.abs_before | claimants.predicate.or.not | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.or.not.abs_before_epoch | claimants.predicate.or.not | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.or.not.rel_before | claimants.predicate.or.not | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.or.not.unconditional | claimants.predicate.or.not | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.or.or | claimants.predicate.or | 3 | 6 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| claimants.predicate.or.or.abs_before | claimants.predicate.or.or | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.or.or.abs_before_epoch | claimants.predicate.or.or | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.or.or.rel_before | claimants.predicate.or.or | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.or.or.unconditional | claimants.predicate.or.or | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.or.rel_before | claimants.predicate.or | 3 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.or.unconditional | claimants.predicate.or | 3 | 5 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.rel_before | claimants.predicate | 2 | 3 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.unconditional | claimants.predicate | 2 | 1 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| closed_at | — | 0 | 16 | TIMESTAMP | NULLABLE | 未提供 | 关闭时间 <br>INFERRED |
| deleted | — | 0 | 12 | BOOLEAN | NULLABLE | 未提供 | `deleted` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>UNKNOWN |
| flags | — | 0 | 9 | INTEGER | NULLABLE | 未提供 | 标志位 <br>INFERRED |
| last_modified_ledger | — | 0 | 10 | INTEGER | NULLABLE | 未提供 | 最近一次 · modified · 账本（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| ledger_entry_change | — | 0 | 11 | INTEGER | NULLABLE | 未提供 | 账本 · 条目 · 变动 <br>INFERRED |
| ledger_sequence | — | 0 | 17 | INTEGER | NULLABLE | 未提供 | 账本序列号 <br>INFERRED |
| sponsor | — | 0 | 8 | STRING | NULLABLE | 未提供 | 赞助账户 <br>INFERRED |

#### config_settings

<!-- atlas-table "crypto-stellar.crypto_stellar_views.config_settings" -->

`VIEW` · 粒度 包含 ledger_sequence 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 config_settings partitioned by closed_at (day). Reads crypto_stellar.config_settings_v2.。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| auto_bump_ledgers | — | 0 | 35 | INTEGER | NULLABLE | 未提供 | 自动 · 提高 · 账本 <br>INFERRED |
| ballot_timeout_increment_milliseconds | — | 0 | 72 | INTEGER | NULLABLE | 未提供 | `ballot_timeout_increment_milliseconds` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| ballot_timeout_initial_milliseconds | — | 0 | 71 | INTEGER | NULLABLE | 未提供 | ballot · timeout · 初始 · milliseconds（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| batch_id | — | 0 | 47 | STRING | NULLABLE | 未提供 | 批次 · 标识 <br>INFERRED |
| batch_insert_ts | — | 0 | 49 | TIMESTAMP | NULLABLE | 未提供 | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>INFERRED |
| batch_run_date | — | 0 | 48 | DATETIME | NULLABLE | 未提供 | 批任务运行日期 <br>INFERRED |
| bucket_list_size_window | — | 0 | 43 | INTEGER | REPEATED | 未提供 | 桶 · 列表 · 大小 · window（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| bucket_list_size_window_sample_size | — | 0 | 39 | INTEGER | NULLABLE | 未提供 | 桶 · 列表 · 大小 · window · sample · 大小（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| bucket_list_target_size_bytes | — | 0 | 18 | INTEGER | NULLABLE | 未提供 | 桶 · 列表 · 目标 · 大小 · 字节 <br>INFERRED |
| bucket_list_write_fee_growth_factor | — | 0 | 21 | INTEGER | NULLABLE | 未提供 | 桶 · 列表 · 写入 · 手续费 · growth · factor（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| closed_at | — | 0 | 50 | TIMESTAMP | NULLABLE | 未提供 | 关闭时间 <br>INFERRED |
| config_setting_id | — | 0 | 1 | INTEGER | NULLABLE | 未提供 | config · setting · 标识（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| contract_cost_params_cpu_insns | — | 0 | 28 | RECORD | REPEATED | 未提供 | 合约 · cost · 参数 · cpu · insns（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| contract_cost_params_cpu_insns.ConstTerm | contract_cost_params_cpu_insns | 1 | 2 | STRING | NULLABLE | 未提供 | `ConstTerm` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| contract_cost_params_cpu_insns.ExtV | contract_cost_params_cpu_insns | 1 | 1 | STRING | NULLABLE | 未提供 | ext · 签名恢复相关分量或协议专用字段，见原文（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| contract_cost_params_cpu_insns.LinearTerm | contract_cost_params_cpu_insns | 1 | 3 | STRING | NULLABLE | 未提供 | `LinearTerm` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| contract_cost_params_mem_bytes | — | 0 | 29 | RECORD | REPEATED | 未提供 | 合约 · cost · 参数 · mem · 字节（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| contract_cost_params_mem_bytes.ConstTerm | contract_cost_params_mem_bytes | 1 | 2 | STRING | NULLABLE | 未提供 | `ConstTerm` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| contract_cost_params_mem_bytes.ExtV | contract_cost_params_mem_bytes | 1 | 1 | STRING | NULLABLE | 未提供 | ext · 签名恢复相关分量或协议专用字段，见原文（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| contract_cost_params_mem_bytes.LinearTerm | contract_cost_params_mem_bytes | 1 | 3 | STRING | NULLABLE | 未提供 | `LinearTerm` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| contract_data_entry_size_bytes | — | 0 | 31 | INTEGER | NULLABLE | 未提供 | 合约 · 数据 · 条目 · 大小 · 字节 <br>INFERRED |
| contract_data_key_size_bytes | — | 0 | 30 | INTEGER | NULLABLE | 未提供 | 合约 · 数据 · 键 · 大小 · 字节 <br>INFERRED |
| contract_max_size_bytes | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 合约 · 最大 · 大小 · 字节 <br>INFERRED |
| deleted | — | 0 | 46 | BOOLEAN | NULLABLE | 未提供 | `deleted` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>UNKNOWN |
| eviction_scan_size | — | 0 | 40 | INTEGER | NULLABLE | 未提供 | eviction · scan · 大小（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| fee_contract_events_1kb | — | 0 | 24 | INTEGER | NULLABLE | 未提供 | 手续费 · 合约 · 事件 · 1kb（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| fee_disk_read_1kb | — | 0 | 58 | INTEGER | NULLABLE | 未提供 | 手续费 · disk · 读取 · 1kb（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| fee_disk_read_ledger_entry | — | 0 | 56 | INTEGER | NULLABLE | 未提供 | 手续费 · disk · 读取 · 账本 · 条目（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| fee_historical_1kb | — | 0 | 22 | INTEGER | NULLABLE | 未提供 | 手续费 · historical · 1kb（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| fee_rate_per_instructions_increment | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 手续费 · rate · 每 · 指令 · increment（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| fee_read_1kb | — | 0 | 17 | INTEGER | NULLABLE | 未提供 | 手续费 · 读取 · 1kb（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| fee_read_ledger_entry | — | 0 | 15 | INTEGER | NULLABLE | 未提供 | 手续费 · 读取 · 账本 · 条目 <br>INFERRED |
| fee_tx_size_1kb | — | 0 | 27 | INTEGER | NULLABLE | 未提供 | 手续费 · 交易 · 大小 · 1kb（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| fee_write_1kb | — | 0 | 57 | INTEGER | NULLABLE | 未提供 | 手续费 · 写入 · 1kb（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| fee_write_ledger_entry | — | 0 | 16 | INTEGER | NULLABLE | 未提供 | 手续费 · 写入 · 账本 · 条目 <br>INFERRED |
| freeze_bypass_txs | — | 0 | 76 | STRING | REPEATED | 未提供 | `freeze_bypass_txs` 字段（STRING，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| freeze_bypass_txs_to_add | — | 0 | 77 | STRING | REPEATED | 未提供 | freeze · bypass · txs · 接收方 · add（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| freeze_bypass_txs_to_remove | — | 0 | 78 | STRING | REPEATED | 未提供 | freeze · bypass · txs · 接收方 · remove（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| frozen_ledger_keys | — | 0 | 73 | STRING | REPEATED | 未提供 | frozen · 账本 · 键（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| frozen_ledger_keys_to_freeze | — | 0 | 74 | STRING | REPEATED | 未提供 | frozen · 账本 · 键 · 接收方 · freeze（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| frozen_ledger_keys_to_unfreeze | — | 0 | 75 | STRING | REPEATED | 未提供 | frozen · 账本 · 键 · 接收方 · unfreeze（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| last_modified_ledger | — | 0 | 44 | INTEGER | NULLABLE | 未提供 | 最近一次 · modified · 账本（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| ledger_entry_change | — | 0 | 45 | INTEGER | NULLABLE | 未提供 | 账本 · 条目 · 变动 <br>INFERRED |
| ledger_max_dependent_tx_clusters | — | 0 | 66 | INTEGER | NULLABLE | 未提供 | 账本 · 最大 · dependent · 交易 · clusters（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| ledger_max_disk_read_bytes | — | 0 | 53 | INTEGER | NULLABLE | 未提供 | 账本 · 最大 · disk · 读取 · 字节（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| ledger_max_disk_read_entries | — | 0 | 52 | INTEGER | NULLABLE | 未提供 | 账本 · 最大 · disk · 读取 · entries（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| ledger_max_instructions | — | 0 | 3 | INTEGER | NULLABLE | 未提供 | 账本 · 最大 · 指令 <br>INFERRED |
| ledger_max_read_bytes | — | 0 | 8 | INTEGER | NULLABLE | 未提供 | 账本 · 最大 · 读取 · 字节 <br>INFERRED |
| ledger_max_read_ledger_entries | — | 0 | 7 | INTEGER | NULLABLE | 未提供 | 账本 · 最大 · 读取 · 账本 · entries（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| ledger_max_tx_count | — | 0 | 42 | INTEGER | NULLABLE | 未提供 | 账本 · 最大 · 交易 · 数量 <br>INFERRED |
| ledger_max_txs_size_bytes | — | 0 | 25 | INTEGER | NULLABLE | 未提供 | 账本 · 最大 · txs · 大小 · 字节（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| ledger_max_write_bytes | — | 0 | 10 | INTEGER | NULLABLE | 未提供 | 账本 · 最大 · 写入 · 字节 <br>INFERRED |
| ledger_max_write_ledger_entries | — | 0 | 9 | INTEGER | NULLABLE | 未提供 | 账本 · 最大 · 写入 · 账本 · entries（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| ledger_sequence | — | 0 | 51 | INTEGER | NULLABLE | 未提供 | 账本序列号 <br>INFERRED |
| ledger_target_close_time_milliseconds | — | 0 | 68 | INTEGER | NULLABLE | 未提供 | 账本 · 目标 · 关闭 · 时间 · milliseconds（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| live_soroban_state_size_window | — | 0 | 65 | INTEGER | REPEATED | 未提供 | live · Soroban · 状态 · 大小 · window（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| live_soroban_state_size_window_sample_period | — | 0 | 64 | INTEGER | NULLABLE | 未提供 | live · Soroban · 状态 · 大小 · window · sample · 周期（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| live_soroban_state_size_window_sample_size | — | 0 | 63 | INTEGER | NULLABLE | 未提供 | live · Soroban · 状态 · 大小 · window · sample · 大小（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| max_entries_to_archive | — | 0 | 38 | INTEGER | NULLABLE | 未提供 | 最大 · entries · 接收方 · archive（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| max_entry_ttl | — | 0 | 32 | INTEGER | NULLABLE | 未提供 | 最大 · 条目 · 生存时间 <br>INFERRED |
| min_persistent_ttl | — | 0 | 34 | INTEGER | NULLABLE | 未提供 | 最小 · persistent · 生存时间（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| min_temporary_ttl | — | 0 | 33 | INTEGER | NULLABLE | 未提供 | 最小 · temporary · 生存时间（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| nomination_timeout_increment_milliseconds | — | 0 | 70 | INTEGER | NULLABLE | 未提供 | `nomination_timeout_increment_milliseconds` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| nomination_timeout_initial_milliseconds | — | 0 | 69 | INTEGER | NULLABLE | 未提供 | nomination · timeout · 初始 · milliseconds（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| persistent_rent_rate_denominator | — | 0 | 36 | INTEGER | NULLABLE | 未提供 | persistent · rent · rate · 分母（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| rent_fee_1kb_soroban_state_size_high | — | 0 | 61 | INTEGER | NULLABLE | 未提供 | rent · 手续费 · 1kb · Soroban · 状态 · 大小 · 高（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| rent_fee_1kb_soroban_state_size_low | — | 0 | 60 | INTEGER | NULLABLE | 未提供 | rent · 手续费 · 1kb · Soroban · 状态 · 大小 · 低（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| soroban_state_rent_fee_growth_factor | — | 0 | 62 | INTEGER | NULLABLE | 未提供 | Soroban · 状态 · rent · 手续费 · growth · factor（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| soroban_state_target_size_bytes | — | 0 | 59 | INTEGER | NULLABLE | 未提供 | Soroban · 状态 · 目标 · 大小 · 字节 <br>INFERRED |
| starting_eviction_scan_level | — | 0 | 41 | INTEGER | NULLABLE | 未提供 | starting · eviction · scan · 层级（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| temp_rent_rate_denominator | — | 0 | 37 | INTEGER | NULLABLE | 未提供 | temp · rent · rate · 分母（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| tx_max_contract_events_size_bytes | — | 0 | 23 | INTEGER | NULLABLE | 未提供 | 交易 · 最大 · 合约 · 事件 · 大小 · 字节 <br>INFERRED |
| tx_max_disk_read_bytes | — | 0 | 55 | INTEGER | NULLABLE | 未提供 | 交易 · 最大 · disk · 读取 · 字节（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| tx_max_disk_read_entries | — | 0 | 54 | INTEGER | NULLABLE | 未提供 | 交易 · 最大 · disk · 读取 · entries（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| tx_max_footprint_entries | — | 0 | 67 | INTEGER | NULLABLE | 未提供 | 交易 · 最大 · footprint · entries（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| tx_max_instructions | — | 0 | 4 | INTEGER | NULLABLE | 未提供 | 交易 · 最大 · 指令 <br>INFERRED |
| tx_max_read_bytes | — | 0 | 12 | INTEGER | NULLABLE | 未提供 | 交易 · 最大 · 读取 · 字节 <br>INFERRED |
| tx_max_read_ledger_entries | — | 0 | 11 | INTEGER | NULLABLE | 未提供 | 交易 · 最大 · 读取 · 账本 · entries（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| tx_max_size_bytes | — | 0 | 26 | INTEGER | NULLABLE | 未提供 | 交易 · 最大 · 大小 · 字节 <br>INFERRED |
| tx_max_write_bytes | — | 0 | 14 | INTEGER | NULLABLE | 未提供 | 交易 · 最大 · 写入 · 字节 <br>INFERRED |
| tx_max_write_ledger_entries | — | 0 | 13 | INTEGER | NULLABLE | 未提供 | 交易 · 最大 · 写入 · 账本 · entries（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| tx_memory_limit | — | 0 | 6 | INTEGER | NULLABLE | 未提供 | 交易 · memory · 上限（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| write_fee_1kb_bucket_list_high | — | 0 | 20 | INTEGER | NULLABLE | 未提供 | 写入 · 手续费 · 1kb · 桶 · 列表 · 高（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| write_fee_1kb_bucket_list_low | — | 0 | 19 | INTEGER | NULLABLE | 未提供 | 写入 · 手续费 · 1kb · 桶 · 列表 · 低（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |

#### contract_code

<!-- atlas-table "crypto-stellar.crypto_stellar_views.contract_code" -->

`VIEW` · 粒度 包含 ledger_sequence 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 contract_code partitioned by closed_at (day). Reads crypto_stellar.contract_code_v2.。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| batch_id | — | 0 | 6 | STRING | NULLABLE | 未提供 | 批次 · 标识 <br>INFERRED |
| batch_insert_ts | — | 0 | 8 | TIMESTAMP | NULLABLE | 未提供 | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>INFERRED |
| batch_run_date | — | 0 | 7 | DATETIME | NULLABLE | 未提供 | 批任务运行日期 <br>INFERRED |
| closed_at | — | 0 | 9 | TIMESTAMP | NULLABLE | 未提供 | 关闭时间 <br>INFERRED |
| contract_code_ext_v | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 合约 · 代码 · ext · 签名恢复相关分量或协议专用字段，见原文（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| contract_code_hash | — | 0 | 1 | STRING | NULLABLE | 未提供 | 合约 · 代码 · 哈希值 <br>INFERRED |
| deleted | — | 0 | 5 | BOOLEAN | NULLABLE | 未提供 | `deleted` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>UNKNOWN |
| last_modified_ledger | — | 0 | 3 | INTEGER | NULLABLE | 未提供 | 最近一次 · modified · 账本（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| ledger_entry_change | — | 0 | 4 | INTEGER | NULLABLE | 未提供 | 账本 · 条目 · 变动 <br>INFERRED |
| ledger_key_hash | — | 0 | 11 | STRING | NULLABLE | 未提供 | 账本 · 键 · 哈希值 <br>INFERRED |
| ledger_key_hash_base_64 | — | 0 | 22 | STRING | NULLABLE | 未提供 | 账本 · 键 · 哈希值 · 基础 · 64（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| ledger_sequence | — | 0 | 10 | INTEGER | NULLABLE | 未提供 | 账本序列号 <br>INFERRED |
| n_data_segment_bytes | — | 0 | 21 | INTEGER | NULLABLE | 未提供 | n · 数据 · segment · 字节（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| n_data_segments | — | 0 | 17 | INTEGER | NULLABLE | 未提供 | n · 数据 · segments（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| n_elem_segments | — | 0 | 18 | INTEGER | NULLABLE | 未提供 | `n_elem_segments` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| n_exports | — | 0 | 20 | INTEGER | NULLABLE | 未提供 | `n_exports` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| n_functions | — | 0 | 13 | INTEGER | NULLABLE | 未提供 | `n_functions` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| n_globals | — | 0 | 14 | INTEGER | NULLABLE | 未提供 | `n_globals` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| n_imports | — | 0 | 19 | INTEGER | NULLABLE | 未提供 | `n_imports` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| n_instructions | — | 0 | 12 | INTEGER | NULLABLE | 未提供 | n · 指令（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| n_table_entries | — | 0 | 15 | INTEGER | NULLABLE | 未提供 | `n_table_entries` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| n_types | — | 0 | 16 | INTEGER | NULLABLE | 未提供 | `n_types` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |

#### contract_data

<!-- atlas-table "crypto-stellar.crypto_stellar_views.contract_data" -->

`VIEW` · 粒度 包含 ledger_sequence 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 contract_data partitioned by closed_at (day). Reads crypto_stellar.contract_data_v2.。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| asset_code | — | 0 | 4 | STRING | NULLABLE | 未提供 | 资产 · 代码 <br>INFERRED |
| asset_issuer | — | 0 | 5 | STRING | NULLABLE | 未提供 | 资产 · 发行者 <br>INFERRED |
| asset_type | — | 0 | 6 | STRING | NULLABLE | 未提供 | 资产 · 类型 <br>INFERRED |
| balance | — | 0 | 8 | STRING | NULLABLE | 未提供 | 余额 <br>INFERRED |
| balance_holder | — | 0 | 7 | STRING | NULLABLE | 未提供 | 余额 · holder（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| batch_id | — | 0 | 12 | STRING | NULLABLE | 未提供 | 批次 · 标识 <br>INFERRED |
| batch_insert_ts | — | 0 | 14 | TIMESTAMP | NULLABLE | 未提供 | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>INFERRED |
| batch_run_date | — | 0 | 13 | DATETIME | NULLABLE | 未提供 | 批任务运行日期 <br>INFERRED |
| closed_at | — | 0 | 15 | TIMESTAMP | NULLABLE | 未提供 | 关闭时间 <br>INFERRED |
| contract_data_xdr | — | 0 | 22 | STRING | NULLABLE | 未提供 | 合约 · 数据 · XDR 编码 <br>INFERRED |
| contract_durability | — | 0 | 3 | STRING | NULLABLE | 未提供 | 合约 · 持久性类别 <br>INFERRED |
| contract_id | — | 0 | 1 | STRING | NULLABLE | 未提供 | 合约标识 <br>INFERRED |
| contract_key_type | — | 0 | 2 | STRING | NULLABLE | 未提供 | 合约 · 键 · 类型 <br>INFERRED |
| deleted | — | 0 | 11 | BOOLEAN | NULLABLE | 未提供 | `deleted` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>UNKNOWN |
| key | — | 0 | 18 | JSON | NULLABLE | 未提供 | 键 <br>INFERRED |
| key_decoded | — | 0 | 19 | JSON | NULLABLE | 未提供 | 键 · 已解码 <br>INFERRED |
| last_modified_ledger | — | 0 | 9 | INTEGER | NULLABLE | 未提供 | 最近一次 · modified · 账本（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| ledger_entry_change | — | 0 | 10 | INTEGER | NULLABLE | 未提供 | 账本 · 条目 · 变动 <br>INFERRED |
| ledger_key_hash | — | 0 | 17 | STRING | NULLABLE | 未提供 | 账本 · 键 · 哈希值 <br>INFERRED |
| ledger_key_hash_base_64 | — | 0 | 23 | STRING | NULLABLE | 未提供 | 账本 · 键 · 哈希值 · 基础 · 64（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| ledger_sequence | — | 0 | 16 | INTEGER | NULLABLE | 未提供 | 账本序列号 <br>INFERRED |
| val | — | 0 | 20 | JSON | NULLABLE | 未提供 | `val` 字段（JSON，单值）；中文业务含义待核验。 <br>UNKNOWN |
| val_decoded | — | 0 | 21 | JSON | NULLABLE | 未提供 | val · 已解码（JSON）；部分术语和业务口径待核验。 <br>INFERRED |

#### enriched_history_operations

<!-- atlas-table "crypto-stellar.crypto_stellar_views.enriched_history_operations" -->

`VIEW` · 粒度 包含 ledger_sequence、transaction_hash、address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 Reads crypto-stellar.crypto_stellar_dbt.enriched_history_operations.。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| account | — | 0 | 7 | STRING | NULLABLE | 未提供 | 账户 <br>INFERRED |
| account_muxed | — | 0 | 132 | STRING | NULLABLE | 未提供 | 账户 · 复用 <br>INFERRED |
| account_sequence | — | 0 | 121 | INTEGER | NULLABLE | 未提供 | 账户 · 序号 <br>INFERRED |
| address | — | 0 | 111 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| airflow_start_ts | — | 0 | 173 | STRING | NULLABLE | 未提供 | `airflow_start_ts` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| amount | — | 0 | 11 | FLOAT | NULLABLE | 未提供 | 金额 <br>INFERRED |
| asset | — | 0 | 12 | STRING | NULLABLE | 未提供 | 资产 <br>INFERRED |
| asset_balance_changes | — | 0 | 107 | RECORD | REPEATED | 未提供 | 资产 · 余额 · 变动 <br>INFERRED |
| asset_balance_changes.amount | asset_balance_changes | 1 | 1 | FLOAT | NULLABLE | 未提供 | 金额 <br>INFERRED |
| asset_balance_changes.asset_code | asset_balance_changes | 1 | 2 | STRING | NULLABLE | 未提供 | 资产 · 代码 <br>INFERRED |
| asset_balance_changes.asset_issuer | asset_balance_changes | 1 | 3 | STRING | NULLABLE | 未提供 | 资产 · 发行者 <br>INFERRED |
| asset_balance_changes.asset_type | asset_balance_changes | 1 | 4 | STRING | NULLABLE | 未提供 | 资产 · 类型 <br>INFERRED |
| asset_balance_changes.from | asset_balance_changes | 1 | 5 | STRING | NULLABLE | 未提供 | 发出方 <br>INFERRED |
| asset_balance_changes.to | asset_balance_changes | 1 | 6 | STRING | NULLABLE | 未提供 | 接收方 <br>INFERRED |
| asset_balance_changes.type | asset_balance_changes | 1 | 7 | STRING | NULLABLE | 未提供 | 类型 <br>INFERRED |
| asset_code | — | 0 | 13 | STRING | NULLABLE | 未提供 | 资产 · 代码 <br>INFERRED |
| asset_issuer | — | 0 | 14 | STRING | NULLABLE | 未提供 | 资产 · 发行者 <br>INFERRED |
| asset_type | — | 0 | 15 | STRING | NULLABLE | 未提供 | 资产 · 类型 <br>INFERRED |
| authorize | — | 0 | 16 | BOOLEAN | NULLABLE | 未提供 | `authorize` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>UNKNOWN |
| authorize_to_maintain_liabilities | — | 0 | 84 | BOOLEAN | NULLABLE | 未提供 | authorize · 接收方 · maintain · liabilities（BOOLEAN）；部分术语和业务口径待核验。 <br>INFERRED |
| balance_id | — | 0 | 17 | STRING | NULLABLE | 未提供 | 余额 · 标识 <br>INFERRED |
| base_fee | — | 0 | 155 | INTEGER | NULLABLE | 未提供 | 基础 · 手续费 <br>INFERRED |
| base_reserve | — | 0 | 156 | INTEGER | NULLABLE | 未提供 | 基础储备额 <br>INFERRED |
| batch_id | — | 0 | 162 | STRING | NULLABLE | 未提供 | 批次 · 标识 <br>INFERRED |
| batch_run_date | — | 0 | 163 | DATETIME | NULLABLE | 未提供 | 批任务运行日期 <br>INFERRED |
| begin_sponsor | — | 0 | 81 | STRING | NULLABLE | 未提供 | begin · 赞助账户（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| begin_sponsor_muxed | — | 0 | 82 | STRING | NULLABLE | 未提供 | begin · 赞助账户 · 复用（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| begin_sponsor_muxed_id | — | 0 | 83 | STRING | NULLABLE | 未提供 | begin · 赞助账户 · 复用 · 标识（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| bump_to | — | 0 | 78 | STRING | NULLABLE | 未提供 | 提高 · 接收方 <br>INFERRED |
| buying_asset_code | — | 0 | 24 | STRING | NULLABLE | 未提供 | 买入 · 资产 · 代码 <br>INFERRED |
| buying_asset_issuer | — | 0 | 25 | STRING | NULLABLE | 未提供 | 买入 · 资产 · 发行者 <br>INFERRED |
| buying_asset_type | — | 0 | 26 | STRING | NULLABLE | 未提供 | 买入 · 资产 · 类型 <br>INFERRED |
| claimant | — | 0 | 18 | STRING | NULLABLE | 未提供 | 申领者 <br>INFERRED |
| claimant_muxed | — | 0 | 19 | STRING | NULLABLE | 未提供 | 申领者 · 复用 <br>INFERRED |
| claimant_muxed_id | — | 0 | 20 | STRING | NULLABLE | 未提供 | 申领者 · 复用 · 标识 <br>INFERRED |
| claimants | — | 0 | 21 | RECORD | REPEATED | 未提供 | 申领者 <br>INFERRED |
| claimants.destination | claimants | 1 | 1 | STRING | NULLABLE | 未提供 | 目标 <br>INFERRED |
| claimants.predicate | claimants | 1 | 2 | RECORD | REPEATED | 未提供 | 条件 <br>INFERRED |
| claimants.predicate.abs_before | claimants.predicate | 2 | 2 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.abs_before_epoch | claimants.predicate | 2 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.and | claimants.predicate | 2 | 5 | RECORD | REPEATED | 未提供 | 逻辑与 <br>INFERRED |
| claimants.predicate.and.abs_before | claimants.predicate.and | 3 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.and.abs_before_epoch | claimants.predicate.and | 3 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.and.and | claimants.predicate.and | 3 | 7 | RECORD | REPEATED | 未提供 | 逻辑与 <br>INFERRED |
| claimants.predicate.and.and.abs_before | claimants.predicate.and.and | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.and.and.abs_before_epoch | claimants.predicate.and.and | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.and.and.rel_before | claimants.predicate.and.and | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.and.and.unconditional | claimants.predicate.and.and | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.and.not | claimants.predicate.and | 3 | 5 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| claimants.predicate.and.not.abs_before | claimants.predicate.and.not | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.and.not.abs_before_epoch | claimants.predicate.and.not | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.and.not.rel_before | claimants.predicate.and.not | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.and.not.unconditional | claimants.predicate.and.not | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.and.or | claimants.predicate.and | 3 | 6 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| claimants.predicate.and.or.abs_before | claimants.predicate.and.or | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.and.or.abs_before_epoch | claimants.predicate.and.or | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.and.or.or | claimants.predicate.and.or | 4 | 5 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| claimants.predicate.and.or.or.abs_before | claimants.predicate.and.or.or | 5 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.and.or.or.abs_before_epoch | claimants.predicate.and.or.or | 5 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.and.or.or.rel_before | claimants.predicate.and.or.or | 5 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.and.or.or.unconditional | claimants.predicate.and.or.or | 5 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.and.or.rel_before | claimants.predicate.and.or | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.and.or.unconditional | claimants.predicate.and.or | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.and.rel_before | claimants.predicate.and | 3 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.and.unconditional | claimants.predicate.and | 3 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.not | claimants.predicate | 2 | 6 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| claimants.predicate.not.abs_before | claimants.predicate.not | 3 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.not.abs_before_epoch | claimants.predicate.not | 3 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.not.and | claimants.predicate.not | 3 | 5 | RECORD | REPEATED | 未提供 | 逻辑与 <br>INFERRED |
| claimants.predicate.not.and.abs_before | claimants.predicate.not.and | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.not.and.abs_before_epoch | claimants.predicate.not.and | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.not.and.rel_before | claimants.predicate.not.and | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.not.and.unconditional | claimants.predicate.not.and | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.not.not | claimants.predicate.not | 3 | 7 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| claimants.predicate.not.not.abs_before | claimants.predicate.not.not | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.not.not.abs_before_epoch | claimants.predicate.not.not | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.not.not.rel_before | claimants.predicate.not.not | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.not.not.unconditional | claimants.predicate.not.not | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.not.or | claimants.predicate.not | 3 | 6 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| claimants.predicate.not.or.abs_before | claimants.predicate.not.or | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.not.or.abs_before_epoch | claimants.predicate.not.or | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.not.or.rel_before | claimants.predicate.not.or | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.not.or.unconditional | claimants.predicate.not.or | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.not.rel_before | claimants.predicate.not | 3 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.not.unconditional | claimants.predicate.not | 3 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.or | claimants.predicate | 2 | 7 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| claimants.predicate.or.abs_before | claimants.predicate.or | 3 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.or.abs_before_epoch | claimants.predicate.or | 3 | 3 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.or.and | claimants.predicate.or | 3 | 7 | RECORD | REPEATED | 未提供 | 逻辑与 <br>INFERRED |
| claimants.predicate.or.and.abs_before | claimants.predicate.or.and | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.or.and.abs_before_epoch | claimants.predicate.or.and | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.or.and.not | claimants.predicate.or.and | 4 | 5 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| claimants.predicate.or.and.not.abs_before | claimants.predicate.or.and.not | 5 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.or.and.not.abs_before_epoch | claimants.predicate.or.and.not | 5 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.or.and.not.rel_before | claimants.predicate.or.and.not | 5 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.or.and.not.unconditional | claimants.predicate.or.and.not | 5 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.or.and.rel_before | claimants.predicate.or.and | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.or.and.unconditional | claimants.predicate.or.and | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.or.not | claimants.predicate.or | 3 | 4 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| claimants.predicate.or.not.abs_before | claimants.predicate.or.not | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.or.not.abs_before_epoch | claimants.predicate.or.not | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.or.not.rel_before | claimants.predicate.or.not | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.or.not.unconditional | claimants.predicate.or.not | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.or.or | claimants.predicate.or | 3 | 6 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| claimants.predicate.or.or.abs_before | claimants.predicate.or.or | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| claimants.predicate.or.or.abs_before_epoch | claimants.predicate.or.or | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| claimants.predicate.or.or.rel_before | claimants.predicate.or.or | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.or.or.unconditional | claimants.predicate.or.or | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.or.rel_before | claimants.predicate.or | 3 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.or.unconditional | claimants.predicate.or | 3 | 5 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| claimants.predicate.rel_before | claimants.predicate | 2 | 3 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| claimants.predicate.unconditional | claimants.predicate | 2 | 1 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| clawback_enabled | — | 0 | 85 | BOOLEAN | NULLABLE | 未提供 | `clawback_enabled` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>UNKNOWN |
| clear_flags | — | 0 | 75 | INTEGER | REPEATED | 未提供 | clear · 标志位（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| clear_flags_s | — | 0 | 76 | STRING | REPEATED | 未提供 | clear · 标志位 · 签名的 s 分量或协议专用字段，见原文（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| closed_at | — | 0 | 151 | TIMESTAMP | NULLABLE | 未提供 | 关闭时间 <br>INFERRED |
| contract_code_hash | — | 0 | 115 | STRING | NULLABLE | 未提供 | 合约 · 代码 · 哈希值 <br>INFERRED |
| contract_id | — | 0 | 114 | STRING | NULLABLE | 未提供 | 合约标识 <br>INFERRED |
| d | — | 0 | 47 | INTEGER | NULLABLE | 未提供 | `d` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| data_account_id | — | 0 | 22 | STRING | NULLABLE | 未提供 | 数据 · 账户 · 标识 <br>INFERRED |
| data_name | — | 0 | 23 | STRING | NULLABLE | 未提供 | 数据 · 名称 <br>INFERRED |
| destination_min | — | 0 | 77 | STRING | NULLABLE | 未提供 | 目标 · 最小 <br>INFERRED |
| details_json | — | 0 | 161 | JSON | NULLABLE | 未提供 | details · JSON（JSON）；部分术语和业务口径待核验。 <br>INFERRED |
| extend_to | — | 0 | 113 | INTEGER | NULLABLE | 未提供 | extend · 接收方（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| extra_signers | — | 0 | 138 | STRING | REPEATED | 未提供 | 额外 · signers（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| failed_transaction_count | — | 0 | 160 | INTEGER | NULLABLE | 未提供 | failed · 交易 · 数量（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| fee_account | — | 0 | 130 | STRING | NULLABLE | 未提供 | 手续费 · 账户 <br>INFERRED |
| fee_account_muxed | — | 0 | 133 | STRING | NULLABLE | 未提供 | 手续费 · 账户 · 复用 <br>INFERRED |
| fee_charged | — | 0 | 129 | INTEGER | NULLABLE | 未提供 | 实际收取的手续费 <br>INFERRED |
| fee_pool | — | 0 | 154 | INTEGER | NULLABLE | 未提供 | 手续费 · 资金池 <br>INFERRED |
| from | — | 0 | 27 | STRING | NULLABLE | 未提供 | 发出方 <br>INFERRED |
| from_muxed | — | 0 | 28 | STRING | NULLABLE | 未提供 | 发出方 · 复用 <br>INFERRED |
| from_muxed_id | — | 0 | 29 | STRING | NULLABLE | 未提供 | 发出方 · 复用 · 标识 <br>INFERRED |
| function | — | 0 | 110 | STRING | NULLABLE | 未提供 | 函数 <br>INFERRED |
| funder | — | 0 | 30 | STRING | NULLABLE | 未提供 | `funder` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| funder_muxed | — | 0 | 31 | STRING | NULLABLE | 未提供 | funder · 复用（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| funder_muxed_id | — | 0 | 32 | STRING | NULLABLE | 未提供 | funder · 复用 · 标识（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| high_threshold | — | 0 | 33 | INTEGER | NULLABLE | 未提供 | 高 · 阈值 <br>INFERRED |
| home_domain | — | 0 | 34 | STRING | NULLABLE | 未提供 | `home_domain` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| inclusion_fee_bid | — | 0 | 144 | INTEGER | NULLABLE | 未提供 | inclusion · 手续费 · bid（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| inclusion_fee_charged | — | 0 | 145 | INTEGER | NULLABLE | 未提供 | inclusion · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| inflation_dest | — | 0 | 35 | STRING | NULLABLE | 未提供 | `inflation_dest` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| into | — | 0 | 36 | STRING | NULLABLE | 未提供 | `into` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| into_muxed | — | 0 | 37 | STRING | NULLABLE | 未提供 | into · 复用（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| into_muxed_id | — | 0 | 38 | STRING | NULLABLE | 未提供 | into · 复用 · 标识（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| ledger_bounds | — | 0 | 134 | STRING | NULLABLE | 未提供 | 账本 · bounds（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| ledger_hash | — | 0 | 147 | STRING | NULLABLE | 未提供 | 账本 · 哈希值 <br>INFERRED |
| ledger_id | — | 0 | 152 | INTEGER | NULLABLE | 未提供 | 账本 · 标识 <br>INFERRED |
| ledger_operation_count | — | 0 | 150 | INTEGER | NULLABLE | 未提供 | 账本 · 操作 · 数量 <br>INFERRED |
| ledger_sequence | — | 0 | 119 | INTEGER | NULLABLE | 未提供 | 账本序列号 <br>INFERRED |
| limit | — | 0 | 39 | FLOAT | NULLABLE | 未提供 | 上限 <br>INFERRED |
| liquidity_pool_id | — | 0 | 86 | STRING | NULLABLE | 未提供 | 流动性 · 资金池 · 标识 <br>INFERRED |
| low_threshold | — | 0 | 40 | INTEGER | NULLABLE | 未提供 | 低 · 阈值 <br>INFERRED |
| master_key_weight | — | 0 | 41 | INTEGER | NULLABLE | 未提供 | master · 键 · 权重（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| max_fee | — | 0 | 122 | INTEGER | NULLABLE | 未提供 | 最大 · 手续费 <br>INFERRED |
| max_price | — | 0 | 99 | FLOAT | NULLABLE | 未提供 | 最大 · 价格 <br>INFERRED |
| max_price_r | — | 0 | 100 | RECORD | REPEATED | 未提供 | 最大 · 价格 · 签名的 r 分量或协议专用字段，见原文 <br>INFERRED |
| max_price_r.d | max_price_r | 1 | 1 | INTEGER | NULLABLE | 未提供 | `d` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| max_price_r.n | max_price_r | 1 | 2 | INTEGER | NULLABLE | 未提供 | `n` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| max_tx_set_size | — | 0 | 157 | INTEGER | NULLABLE | 未提供 | 最大 · 交易 · set · 大小（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| med_threshold | — | 0 | 42 | INTEGER | NULLABLE | 未提供 | med · 阈值（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| memo | — | 0 | 126 | STRING | NULLABLE | 未提供 | 附言 <br>INFERRED |
| memo_type | — | 0 | 125 | STRING | NULLABLE | 未提供 | 附言 · 类型 <br>INFERRED |
| min_account_sequence | — | 0 | 135 | INTEGER | NULLABLE | 未提供 | 最小 · 账户 · 序号 <br>INFERRED |
| min_account_sequence_age | — | 0 | 136 | INTEGER | NULLABLE | 未提供 | 最小 · 账户 · 序号 · age（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| min_account_sequence_ledger_gap | — | 0 | 137 | INTEGER | NULLABLE | 未提供 | 最小 · 账户 · 序号 · 账本 · gap（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| min_price | — | 0 | 97 | FLOAT | NULLABLE | 未提供 | 最小 · 价格 <br>INFERRED |
| min_price_r | — | 0 | 98 | RECORD | REPEATED | 未提供 | 最小 · 价格 · 签名的 r 分量或协议专用字段，见原文 <br>INFERRED |
| min_price_r.d | min_price_r | 1 | 1 | INTEGER | NULLABLE | 未提供 | `d` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| min_price_r.n | min_price_r | 1 | 2 | INTEGER | NULLABLE | 未提供 | `n` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| n | — | 0 | 48 | INTEGER | NULLABLE | 未提供 | `n` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| name | — | 0 | 43 | STRING | NULLABLE | 未提供 | 名称 <br>INFERRED |
| new_max_fee | — | 0 | 131 | INTEGER | NULLABLE | 未提供 | new · 最大 · 手续费（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| node_id | — | 0 | 165 | STRING | NULLABLE | 未提供 | node · 标识（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| non_refundable_resource_fee_charged | — | 0 | 168 | INTEGER | NULLABLE | 未提供 | non · refundable · 资源 · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| offer_id | — | 0 | 44 | INTEGER | NULLABLE | 未提供 | 委托单 · 标识 <br>INFERRED |
| op_account_id | — | 0 | 9 | STRING | NULLABLE | 未提供 | 操作 · 账户 · 标识 <br>INFERRED |
| op_account_muxed | — | 0 | 8 | STRING | NULLABLE | 未提供 | 操作 · 账户 · 复用 <br>INFERRED |
| op_account_muxed_id | — | 0 | 10 | STRING | NULLABLE | 未提供 | 操作 · 账户 · 复用 · 标识 <br>INFERRED |
| op_id | — | 0 | 1 | INTEGER | NULLABLE | 未提供 | 操作 · 标识 <br>INFERRED |
| op_source_account | — | 0 | 2 | STRING | NULLABLE | 未提供 | 操作 · 来源 · 账户 <br>INFERRED |
| op_source_account_muxed | — | 0 | 3 | STRING | NULLABLE | 未提供 | 操作 · 来源 · 账户 · 复用 <br>INFERRED |
| operation_result_code | — | 0 | 116 | STRING | NULLABLE | 未提供 | 操作 · 结果 · 代码 <br>INFERRED |
| operation_trace_code | — | 0 | 117 | STRING | NULLABLE | 未提供 | 操作 · 执行轨迹 · 代码 <br>INFERRED |
| parameters | — | 0 | 108 | RECORD | REPEATED | 未提供 | `parameters` 字段（RECORD，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| parameters.type | parameters | 1 | 1 | STRING | NULLABLE | 未提供 | 类型 <br>INFERRED |
| parameters.value | parameters | 1 | 2 | STRING | NULLABLE | 未提供 | 值 <br>INFERRED |
| parameters_decoded | — | 0 | 109 | RECORD | REPEATED | 未提供 | parameters · 已解码（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| parameters_decoded.type | parameters_decoded | 1 | 1 | STRING | NULLABLE | 未提供 | 类型 <br>INFERRED |
| parameters_decoded.value | parameters_decoded | 1 | 2 | STRING | NULLABLE | 未提供 | 值 <br>INFERRED |
| path | — | 0 | 45 | RECORD | REPEATED | 未提供 | `path` 字段（RECORD，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| path.asset_code | path | 1 | 1 | STRING | NULLABLE | 未提供 | 资产 · 代码 <br>INFERRED |
| path.asset_issuer | path | 1 | 2 | STRING | NULLABLE | 未提供 | 资产 · 发行者 <br>INFERRED |
| path.asset_type | path | 1 | 3 | STRING | NULLABLE | 未提供 | 资产 · 类型 <br>INFERRED |
| previous_ledger_hash | — | 0 | 148 | STRING | NULLABLE | 未提供 | 前一账本的哈希 <br>INFERRED |
| price | — | 0 | 46 | FLOAT | NULLABLE | 未提供 | 价格 <br>INFERRED |
| protocol_version | — | 0 | 158 | INTEGER | NULLABLE | 未提供 | 协议 · 版本 <br>INFERRED |
| refundable_fee | — | 0 | 172 | INTEGER | NULLABLE | 未提供 | refundable · 手续费（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| refundable_resource_fee_charged | — | 0 | 169 | INTEGER | NULLABLE | 未提供 | refundable · 资源 · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| rent_fee_charged | — | 0 | 170 | INTEGER | NULLABLE | 未提供 | rent · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| reserve_a_asset_code | — | 0 | 88 | STRING | NULLABLE | 未提供 | reserve · a · 资产 · 代码（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| reserve_a_asset_issuer | — | 0 | 89 | STRING | NULLABLE | 未提供 | reserve · a · 资产 · 发行者（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| reserve_a_asset_type | — | 0 | 87 | STRING | NULLABLE | 未提供 | reserve · a · 资产 · 类型（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| reserve_a_deposit_amount | — | 0 | 91 | FLOAT | NULLABLE | 未提供 | reserve · a · 存入 · 金额（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| reserve_a_max_amount | — | 0 | 90 | FLOAT | NULLABLE | 未提供 | reserve · a · 最大 · 金额（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| reserve_a_min_amount | — | 0 | 102 | FLOAT | NULLABLE | 未提供 | reserve · a · 最小 · 金额（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| reserve_a_withdraw_amount | — | 0 | 105 | FLOAT | NULLABLE | 未提供 | reserve · a · withdraw · 金额（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| reserve_b_asset_code | — | 0 | 93 | STRING | NULLABLE | 未提供 | reserve · b · 资产 · 代码（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| reserve_b_asset_issuer | — | 0 | 94 | STRING | NULLABLE | 未提供 | reserve · b · 资产 · 发行者（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| reserve_b_asset_type | — | 0 | 92 | STRING | NULLABLE | 未提供 | reserve · b · 资产 · 类型（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| reserve_b_deposit_amount | — | 0 | 96 | FLOAT | NULLABLE | 未提供 | reserve · b · 存入 · 金额（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| reserve_b_max_amount | — | 0 | 95 | FLOAT | NULLABLE | 未提供 | reserve · b · 最大 · 金额（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| reserve_b_min_amount | — | 0 | 103 | FLOAT | NULLABLE | 未提供 | reserve · b · 最小 · 金额（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| reserve_b_withdraw_amount | — | 0 | 106 | FLOAT | NULLABLE | 未提供 | reserve · b · withdraw · 金额（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| resource_fee | — | 0 | 139 | INTEGER | NULLABLE | 未提供 | 资源 · 手续费 <br>INFERRED |
| resource_fee_refund | — | 0 | 146 | INTEGER | NULLABLE | 未提供 | 资源 · 手续费 · refund（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| selling_asset_code | — | 0 | 49 | STRING | NULLABLE | 未提供 | 卖出 · 资产 · 代码 <br>INFERRED |
| selling_asset_issuer | — | 0 | 50 | STRING | NULLABLE | 未提供 | 卖出 · 资产 · 发行者 <br>INFERRED |
| selling_asset_type | — | 0 | 51 | STRING | NULLABLE | 未提供 | 卖出 · 资产 · 类型 <br>INFERRED |
| set_flags | — | 0 | 52 | INTEGER | REPEATED | 未提供 | set · 标志位（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| set_flags_s | — | 0 | 53 | STRING | REPEATED | 未提供 | set · 标志位 · 签名的 s 分量或协议专用字段，见原文（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| shares | — | 0 | 104 | FLOAT | NULLABLE | 未提供 | `shares` 字段（FLOAT，单值）；中文业务含义待核验。 <br>UNKNOWN |
| shares_received | — | 0 | 101 | FLOAT | NULLABLE | 未提供 | `shares_received` 字段（FLOAT，单值）；中文业务含义待核验。 <br>UNKNOWN |
| signature | — | 0 | 166 | STRING | NULLABLE | 未提供 | 签名 <br>INFERRED |
| signer_account_id | — | 0 | 54 | STRING | NULLABLE | 未提供 | 签名方 · 账户 · 标识 <br>INFERRED |
| signer_key | — | 0 | 55 | STRING | NULLABLE | 未提供 | 签名方 · 键 <br>INFERRED |
| signer_weight | — | 0 | 56 | INTEGER | NULLABLE | 未提供 | 签名方 · 权重 <br>INFERRED |
| soroban_fee_write_1kb | — | 0 | 164 | INTEGER | NULLABLE | 未提供 | Soroban · 手续费 · 写入 · 1kb（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| soroban_operation_type | — | 0 | 112 | STRING | NULLABLE | 未提供 | Soroban · 操作 · 类型 <br>INFERRED |
| soroban_resources_instructions | — | 0 | 140 | INTEGER | NULLABLE | 未提供 | Soroban · resources · 指令（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| soroban_resources_read_bytes | — | 0 | 141 | INTEGER | NULLABLE | 未提供 | Soroban · resources · 读取 · 字节（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| soroban_resources_write_bytes | — | 0 | 142 | INTEGER | NULLABLE | 未提供 | Soroban · resources · 写入 · 字节（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| source_amount | — | 0 | 57 | FLOAT | NULLABLE | 未提供 | 来源 · 金额 <br>INFERRED |
| source_asset_code | — | 0 | 58 | STRING | NULLABLE | 未提供 | 来源 · 资产 · 代码 <br>INFERRED |
| source_asset_issuer | — | 0 | 59 | STRING | NULLABLE | 未提供 | 来源 · 资产 · 发行者 <br>INFERRED |
| source_asset_type | — | 0 | 60 | STRING | NULLABLE | 未提供 | 来源 · 资产 · 类型 <br>INFERRED |
| source_max | — | 0 | 61 | FLOAT | NULLABLE | 未提供 | 来源 · 最大 <br>INFERRED |
| sponsor | — | 0 | 79 | STRING | NULLABLE | 未提供 | 赞助账户 <br>INFERRED |
| sponsored_id | — | 0 | 80 | STRING | NULLABLE | 未提供 | 受赞助 · 标识 <br>INFERRED |
| starting_balance | — | 0 | 62 | FLOAT | NULLABLE | 未提供 | starting · 余额（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| successful | — | 0 | 128 | BOOLEAN | NULLABLE | 未提供 | `successful` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>UNKNOWN |
| successful_transaction_count | — | 0 | 159 | INTEGER | NULLABLE | 未提供 | successful · 交易 · 数量（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| time_bounds | — | 0 | 127 | STRING | NULLABLE | 未提供 | 时间 · bounds（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| to | — | 0 | 63 | STRING | NULLABLE | 未提供 | 接收方 <br>INFERRED |
| to_muxed | — | 0 | 64 | STRING | NULLABLE | 未提供 | 接收方 · 复用 <br>INFERRED |
| to_muxed_id | — | 0 | 65 | STRING | NULLABLE | 未提供 | 接收方 · 复用 · 标识 <br>INFERRED |
| total_byte_size_of_bucket_list | — | 0 | 167 | INTEGER | NULLABLE | 未提供 | 总计 · 字节 · 大小 · 的 · 桶 · 列表 <br>INFERRED |
| total_coins | — | 0 | 153 | INTEGER | NULLABLE | 未提供 | 币总量 <br>INFERRED |
| transaction_count | — | 0 | 149 | INTEGER | NULLABLE | 未提供 | 交易 · 数量 <br>INFERRED |
| transaction_hash | — | 0 | 118 | STRING | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |
| transaction_id | — | 0 | 4 | INTEGER | NULLABLE | 未提供 | 交易 · 标识 <br>INFERRED |
| transaction_result_code | — | 0 | 143 | STRING | NULLABLE | 未提供 | 交易 · 结果 · 代码 <br>INFERRED |
| trustee | — | 0 | 66 | STRING | NULLABLE | 未提供 | `trustee` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| trustee_muxed | — | 0 | 67 | STRING | NULLABLE | 未提供 | trustee · 复用（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| trustee_muxed_id | — | 0 | 68 | STRING | NULLABLE | 未提供 | trustee · 复用 · 标识（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| trustline_account_id | — | 0 | 72 | STRING | NULLABLE | 未提供 | 信任线 · 账户 · 标识 <br>INFERRED |
| trustline_asset | — | 0 | 73 | STRING | NULLABLE | 未提供 | 信任线 · 资产 <br>INFERRED |
| trustor | — | 0 | 69 | STRING | NULLABLE | 未提供 | `trustor` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| trustor_muxed | — | 0 | 70 | STRING | NULLABLE | 未提供 | trustor · 复用（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| trustor_muxed_id | — | 0 | 71 | STRING | NULLABLE | 未提供 | trustor · 复用 · 标识（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| tx_signers | — | 0 | 171 | STRING | REPEATED | 未提供 | 交易 · signers（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| txn_account | — | 0 | 120 | STRING | NULLABLE | 未提供 | txn · 账户（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| txn_created_at | — | 0 | 124 | TIMESTAMP | NULLABLE | 未提供 | txn · 创建 · 发生时间（TIMESTAMP）；部分术语和业务口径待核验。 <br>INFERRED |
| txn_operation_count | — | 0 | 123 | INTEGER | NULLABLE | 未提供 | txn · 操作 · 数量（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| type | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 类型 <br>INFERRED |
| type_string | — | 0 | 6 | STRING | NULLABLE | 未提供 | 类型 · 字符串 <br>INFERRED |
| value | — | 0 | 74 | STRING | NULLABLE | 未提供 | 值 <br>INFERRED |

#### history_assets

<!-- atlas-table "crypto-stellar.crypto_stellar_views.history_assets" -->

`VIEW` · 粒度 资产条目（按表名语义推定，未验证唯一键）。

原始表说明 Reads crypto-stellar.crypto_stellar_dbt.history_assets.。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| airflow_start_ts | — | 0 | 7 | STRING | NULLABLE | 未提供 | `airflow_start_ts` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| asset_code | — | 0 | 3 | STRING | NULLABLE | 未提供 | 资产 · 代码 <br>INFERRED |
| asset_id | — | 0 | 1 | INTEGER | NULLABLE | 未提供 | 资产 · 标识 <br>INFERRED |
| asset_issuer | — | 0 | 4 | STRING | NULLABLE | 未提供 | 资产 · 发行者 <br>INFERRED |
| asset_type | — | 0 | 2 | STRING | NULLABLE | 未提供 | 资产 · 类型 <br>INFERRED |
| batch_id | — | 0 | 5 | STRING | NULLABLE | 未提供 | 批次 · 标识 <br>INFERRED |
| batch_run_date | — | 0 | 6 | DATETIME | NULLABLE | 未提供 | 批任务运行日期 <br>INFERRED |

#### history_assets_staging

<!-- atlas-table "crypto-stellar.crypto_stellar_views.history_assets_staging" -->

`VIEW` · 粒度 包含 ledger_sequence 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 history_assets_staging partitioned by closed_at (day). Reads crypto_stellar.history_assets_staging_v2.。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| asset_code | — | 0 | 2 | STRING | NULLABLE | 未提供 | 资产 · 代码 <br>INFERRED |
| asset_id | — | 0 | 4 | INTEGER | NULLABLE | 未提供 | 资产 · 标识 <br>INFERRED |
| asset_issuer | — | 0 | 3 | STRING | NULLABLE | 未提供 | 资产 · 发行者 <br>INFERRED |
| asset_type | — | 0 | 1 | STRING | NULLABLE | 未提供 | 资产 · 类型 <br>INFERRED |
| batch_id | — | 0 | 5 | STRING | NULLABLE | 未提供 | 批次 · 标识 <br>INFERRED |
| batch_insert_ts | — | 0 | 7 | TIMESTAMP | NULLABLE | 未提供 | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>INFERRED |
| batch_run_date | — | 0 | 6 | DATETIME | NULLABLE | 未提供 | 批任务运行日期 <br>INFERRED |
| closed_at | — | 0 | 9 | TIMESTAMP | NULLABLE | 未提供 | 关闭时间 <br>INFERRED |
| ledger_sequence | — | 0 | 8 | INTEGER | NULLABLE | 未提供 | 账本序列号 <br>INFERRED |

#### history_contract_events

<!-- atlas-table "crypto-stellar.crypto_stellar_views.history_contract_events" -->

`VIEW` · 粒度 包含 ledger_sequence、operation_id、transaction_hash 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 history_contract_events partitioned by closed_at (day). Reads crypto_stellar.history_contract_events_v2.。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| batch_id | — | 0 | 13 | STRING | NULLABLE | 未提供 | 批次 · 标识 <br>INFERRED |
| batch_insert_ts | — | 0 | 15 | TIMESTAMP | NULLABLE | 未提供 | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>INFERRED |
| batch_run_date | — | 0 | 14 | DATETIME | NULLABLE | 未提供 | 批任务运行日期 <br>INFERRED |
| closed_at | — | 0 | 16 | TIMESTAMP | NULLABLE | 未提供 | 关闭时间 <br>INFERRED |
| contract_event_xdr | — | 0 | 12 | STRING | NULLABLE | 未提供 | 合约 · 事件 · XDR 编码 <br>INFERRED |
| contract_id | — | 0 | 5 | STRING | NULLABLE | 未提供 | 合约标识 <br>INFERRED |
| data | — | 0 | 10 | JSON | NULLABLE | 未提供 | 数据 <br>INFERRED |
| data_decoded | — | 0 | 11 | JSON | NULLABLE | 未提供 | 数据 · 已解码 <br>INFERRED |
| in_successful_contract_call | — | 0 | 4 | BOOLEAN | NULLABLE | 未提供 | in · successful · 合约 · 调用（BOOLEAN）；部分术语和业务口径待核验。 <br>INFERRED |
| ledger_sequence | — | 0 | 17 | INTEGER | NULLABLE | 未提供 | 账本序列号 <br>INFERRED |
| operation_id | — | 0 | 18 | INTEGER | NULLABLE | 未提供 | 操作 · 标识 <br>INFERRED |
| successful | — | 0 | 3 | BOOLEAN | NULLABLE | 未提供 | `successful` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>UNKNOWN |
| topics | — | 0 | 8 | JSON | NULLABLE | 未提供 | 主题 <br>INFERRED |
| topics_decoded | — | 0 | 9 | JSON | NULLABLE | 未提供 | 主题 · 已解码 <br>INFERRED |
| transaction_hash | — | 0 | 1 | STRING | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |
| transaction_id | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 交易 · 标识 <br>INFERRED |
| type | — | 0 | 6 | INTEGER | NULLABLE | 未提供 | 类型 <br>INFERRED |
| type_string | — | 0 | 7 | STRING | NULLABLE | 未提供 | 类型 · 字符串 <br>INFERRED |

#### history_effects

<!-- atlas-table "crypto-stellar.crypto_stellar_views.history_effects" -->

`VIEW` · 粒度 操作产生的影响（按表名语义推定，未验证唯一键）。

原始表说明 history_effects partitioned by closed_at (day). Reads crypto_stellar.history_effects_v2.。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 1 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| address_muxed | — | 0 | 2 | STRING | NULLABLE | 未提供 | 地址 · 复用 <br>INFERRED |
| batch_id | — | 0 | 7 | STRING | NULLABLE | 未提供 | 批次 · 标识 <br>INFERRED |
| batch_insert_ts | — | 0 | 9 | TIMESTAMP | NULLABLE | 未提供 | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>INFERRED |
| batch_run_date | — | 0 | 8 | DATETIME | NULLABLE | 未提供 | 批任务运行日期 <br>INFERRED |
| closed_at | — | 0 | 10 | TIMESTAMP | NULLABLE | 未提供 | 关闭时间 <br>INFERRED |
| details | — | 0 | 6 | RECORD | NULLABLE | 未提供 | `details` 字段（RECORD，单值）；中文业务含义待核验。 <br>UNKNOWN |
| details.amount | details | 1 | 42 | NUMERIC | NULLABLE | 未提供 | 金额 <br>INFERRED |
| details.asset | details | 1 | 33 | STRING | NULLABLE | 未提供 | 资产 <br>INFERRED |
| details.asset_code | details | 1 | 34 | STRING | NULLABLE | 未提供 | 资产 · 代码 <br>INFERRED |
| details.asset_issuer | details | 1 | 32 | STRING | NULLABLE | 未提供 | 资产 · 发行者 <br>INFERRED |
| details.asset_type | details | 1 | 41 | STRING | NULLABLE | 未提供 | 资产 · 类型 <br>INFERRED |
| details.auth_clawback_enabled_flag | details | 1 | 25 | BOOLEAN | NULLABLE | 未提供 | 授权 · clawback · enabled · flag（BOOLEAN）；部分术语和业务口径待核验。 <br>INFERRED |
| details.auth_immutable_flag | details | 1 | 21 | BOOLEAN | NULLABLE | 未提供 | 授权 · immutable · flag（BOOLEAN）；部分术语和业务口径待核验。 <br>INFERRED |
| details.auth_required_flag | details | 1 | 24 | BOOLEAN | NULLABLE | 未提供 | 授权 · 所需 · flag（BOOLEAN）；部分术语和业务口径待核验。 <br>INFERRED |
| details.auth_revocable_flag | details | 1 | 23 | BOOLEAN | NULLABLE | 未提供 | 授权 · revocable · flag（BOOLEAN）；部分术语和业务口径待核验。 <br>INFERRED |
| details.authorized_flag | details | 1 | 20 | BOOLEAN | NULLABLE | 未提供 | 已授权 · flag（BOOLEAN）；部分术语和业务口径待核验。 <br>INFERRED |
| details.authorized_to_maintain_liabilites | details | 1 | 22 | BOOLEAN | NULLABLE | 未提供 | 已授权 · 接收方 · maintain · liabilites（BOOLEAN）；部分术语和业务口径待核验。 <br>INFERRED |
| details.balance_id | details | 1 | 12 | STRING | NULLABLE | 未提供 | 余额 · 标识 <br>INFERRED |
| details.balance_id_strkey | details | 1 | 13 | STRING | NULLABLE | 未提供 | 余额 · 标识 · strkey（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.bought | details | 1 | 5 | RECORD | REPEATED | 未提供 | `bought` 字段（RECORD，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| details.bought.amount | details.bought | 2 | 2 | NUMERIC | NULLABLE | 未提供 | 金额 <br>INFERRED |
| details.bought.asset | details.bought | 2 | 1 | STRING | NULLABLE | 未提供 | 资产 <br>INFERRED |
| details.bought_amount | details | 1 | 52 | NUMERIC | NULLABLE | 未提供 | bought · 金额（NUMERIC）；部分术语和业务口径待核验。 <br>INFERRED |
| details.bought_asset_code | details | 1 | 54 | STRING | NULLABLE | 未提供 | bought · 资产 · 代码（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.bought_asset_issuer | details | 1 | 57 | STRING | NULLABLE | 未提供 | bought · 资产 · 发行者（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.bought_asset_type | details | 1 | 53 | STRING | NULLABLE | 未提供 | bought · 资产 · 类型（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.claimable_balance_clawback_enabled_flag | details | 1 | 26 | BOOLEAN | NULLABLE | 未提供 | 可申领 · 余额 · clawback · enabled · flag（BOOLEAN）；部分术语和业务口径待核验。 <br>INFERRED |
| details.clawback_enabled_flag | details | 1 | 27 | BOOLEAN | NULLABLE | 未提供 | `clawback_enabled_flag` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>UNKNOWN |
| details.contract | details | 1 | 60 | STRING | NULLABLE | 未提供 | 合约 <br>INFERRED |
| details.contract_event_type | details | 1 | 61 | STRING | NULLABLE | 未提供 | 合约 · 事件 · 类型 <br>INFERRED |
| details.data_name | details | 1 | 56 | STRING | NULLABLE | 未提供 | 数据 · 名称 <br>INFERRED |
| details.entries | details | 1 | 58 | STRING | REPEATED | 未提供 | `entries` 字段（STRING，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| details.extend_to | details | 1 | 59 | INTEGER | NULLABLE | 未提供 | extend · 接收方（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| details.former_sponsor | details | 1 | 38 | STRING | NULLABLE | 未提供 | former · 赞助账户（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.high_threshold | details | 1 | 28 | INTEGER | NULLABLE | 未提供 | 高 · 阈值 <br>INFERRED |
| details.home_domain | details | 1 | 31 | STRING | NULLABLE | 未提供 | `home_domain` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| details.inflation_destination | details | 1 | 19 | STRING | NULLABLE | 未提供 | inflation · 目标（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.limit | details | 1 | 18 | NUMERIC | NULLABLE | 未提供 | 上限 <br>INFERRED |
| details.liquidity_pool | details | 1 | 1 | RECORD | NULLABLE | 未提供 | 流动性池 <br>INFERRED |
| details.liquidity_pool.fee_bp | details.liquidity_pool | 2 | 1 | INTEGER | NULLABLE | 未提供 | 手续费 · bp（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| details.liquidity_pool.id | details.liquidity_pool | 2 | 2 | STRING | NULLABLE | 未提供 | 标识 <br>INFERRED |
| details.liquidity_pool.id_strkey | details.liquidity_pool | 2 | 3 | STRING | NULLABLE | 未提供 | 标识 · strkey（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.liquidity_pool.reserves | details.liquidity_pool | 2 | 7 | RECORD | REPEATED | 未提供 | `reserves` 字段（RECORD，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| details.liquidity_pool.reserves.amount | details.liquidity_pool.reserves | 3 | 2 | NUMERIC | NULLABLE | 未提供 | 金额 <br>INFERRED |
| details.liquidity_pool.reserves.asset | details.liquidity_pool.reserves | 3 | 1 | STRING | NULLABLE | 未提供 | 资产 <br>INFERRED |
| details.liquidity_pool.total_shares | details.liquidity_pool | 2 | 4 | NUMERIC | NULLABLE | 未提供 | 总计 · shares（NUMERIC）；部分术语和业务口径待核验。 <br>INFERRED |
| details.liquidity_pool.total_trustlines | details.liquidity_pool | 2 | 5 | INTEGER | NULLABLE | 未提供 | 总计 · 信任线 <br>INFERRED |
| details.liquidity_pool.type | details.liquidity_pool | 2 | 6 | STRING | NULLABLE | 未提供 | 类型 <br>INFERRED |
| details.liquidity_pool_id | details | 1 | 10 | STRING | NULLABLE | 未提供 | 流动性 · 资金池 · 标识 <br>INFERRED |
| details.liquidity_pool_id_strkey | details | 1 | 11 | STRING | NULLABLE | 未提供 | 流动性 · 资金池 · 标识 · strkey（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.low_threshold | details | 1 | 30 | INTEGER | NULLABLE | 未提供 | 低 · 阈值 <br>INFERRED |
| details.med_threshold | details | 1 | 29 | INTEGER | NULLABLE | 未提供 | med · 阈值（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| details.name | details | 1 | 15 | STRING | NULLABLE | 未提供 | 名称 <br>INFERRED |
| details.new_seq | details | 1 | 14 | INTEGER | NULLABLE | 未提供 | `new_seq` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| details.new_sponsor | details | 1 | 37 | STRING | NULLABLE | 未提供 | new · 赞助账户（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.offer_id | details | 1 | 47 | INTEGER | NULLABLE | 未提供 | 委托单 · 标识 <br>INFERRED |
| details.predicate | details | 1 | 55 | RECORD | REPEATED | 未提供 | 条件 <br>INFERRED |
| details.predicate.abs_before | details.predicate | 2 | 3 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.predicate.abs_before_epoch | details.predicate | 2 | 5 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.predicate.and | details.predicate | 2 | 6 | RECORD | REPEATED | 未提供 | 逻辑与 <br>INFERRED |
| details.predicate.and.abs_before | details.predicate.and | 3 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.predicate.and.abs_before_epoch | details.predicate.and | 3 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.predicate.and.and | details.predicate.and | 3 | 7 | RECORD | REPEATED | 未提供 | 逻辑与 <br>INFERRED |
| details.predicate.and.and.abs_before | details.predicate.and.and | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.predicate.and.and.abs_before_epoch | details.predicate.and.and | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.predicate.and.and.rel_before | details.predicate.and.and | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.predicate.and.and.unconditional | details.predicate.and.and | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.predicate.and.not | details.predicate.and | 3 | 5 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| details.predicate.and.not.abs_before | details.predicate.and.not | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.predicate.and.not.abs_before_epoch | details.predicate.and.not | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.predicate.and.not.rel_before | details.predicate.and.not | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.predicate.and.not.unconditional | details.predicate.and.not | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.predicate.and.or | details.predicate.and | 3 | 6 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| details.predicate.and.or.abs_before | details.predicate.and.or | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.predicate.and.or.abs_before_epoch | details.predicate.and.or | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.predicate.and.or.or | details.predicate.and.or | 4 | 5 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| details.predicate.and.or.or.abs_before | details.predicate.and.or.or | 5 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.predicate.and.or.or.abs_before_epoch | details.predicate.and.or.or | 5 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.predicate.and.or.or.rel_before | details.predicate.and.or.or | 5 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.predicate.and.or.or.unconditional | details.predicate.and.or.or | 5 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.predicate.and.or.rel_before | details.predicate.and.or | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.predicate.and.or.unconditional | details.predicate.and.or | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.predicate.and.rel_before | details.predicate.and | 3 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.predicate.and.unconditional | details.predicate.and | 3 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.predicate.not | details.predicate | 2 | 7 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| details.predicate.not.abs_before | details.predicate.not | 3 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.predicate.not.abs_before_epoch | details.predicate.not | 3 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.predicate.not.and | details.predicate.not | 3 | 5 | RECORD | REPEATED | 未提供 | 逻辑与 <br>INFERRED |
| details.predicate.not.and.abs_before | details.predicate.not.and | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.predicate.not.and.abs_before_epoch | details.predicate.not.and | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.predicate.not.and.rel_before | details.predicate.not.and | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.predicate.not.and.unconditional | details.predicate.not.and | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.predicate.not.not | details.predicate.not | 3 | 7 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| details.predicate.not.not.abs_before | details.predicate.not.not | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.predicate.not.not.abs_before_epoch | details.predicate.not.not | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.predicate.not.not.rel_before | details.predicate.not.not | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.predicate.not.not.unconditional | details.predicate.not.not | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.predicate.not.or | details.predicate.not | 3 | 6 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| details.predicate.not.or.abs_before | details.predicate.not.or | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.predicate.not.or.abs_before_epoch | details.predicate.not.or | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.predicate.not.or.rel_before | details.predicate.not.or | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.predicate.not.or.unconditional | details.predicate.not.or | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.predicate.not.rel_before | details.predicate.not | 3 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.predicate.not.unconditional | details.predicate.not | 3 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.predicate.or | details.predicate | 2 | 8 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| details.predicate.or.abs_before | details.predicate.or | 3 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.predicate.or.abs_before_epoch | details.predicate.or | 3 | 3 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.predicate.or.and | details.predicate.or | 3 | 7 | RECORD | REPEATED | 未提供 | 逻辑与 <br>INFERRED |
| details.predicate.or.and.abs_before | details.predicate.or.and | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.predicate.or.and.abs_before_epoch | details.predicate.or.and | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.predicate.or.and.not | details.predicate.or.and | 4 | 5 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| details.predicate.or.and.not.abs_before | details.predicate.or.and.not | 5 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.predicate.or.and.not.abs_before_epoch | details.predicate.or.and.not | 5 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.predicate.or.and.not.rel_before | details.predicate.or.and.not | 5 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.predicate.or.and.not.unconditional | details.predicate.or.and.not | 5 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.predicate.or.and.rel_before | details.predicate.or.and | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.predicate.or.and.unconditional | details.predicate.or.and | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.predicate.or.not | details.predicate.or | 3 | 4 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| details.predicate.or.not.abs_before | details.predicate.or.not | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.predicate.or.not.abs_before_epoch | details.predicate.or.not | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.predicate.or.not.rel_before | details.predicate.or.not | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.predicate.or.not.unconditional | details.predicate.or.not | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.predicate.or.or | details.predicate.or | 3 | 6 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| details.predicate.or.or.abs_before | details.predicate.or.or | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.predicate.or.or.abs_before_epoch | details.predicate.or.or | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.predicate.or.or.rel_before | details.predicate.or.or | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.predicate.or.or.unconditional | details.predicate.or.or | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.predicate.or.rel_before | details.predicate.or | 3 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.predicate.or.unconditional | details.predicate.or | 3 | 5 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.predicate.rel_before | details.predicate | 2 | 4 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.predicate.type | details.predicate | 2 | 1 | INTEGER | NULLABLE | 未提供 | 类型 <br>INFERRED |
| details.predicate.unconditional | details.predicate | 2 | 2 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.public_key | details | 1 | 40 | STRING | NULLABLE | 未提供 | 公开 · 键 <br>INFERRED |
| details.reserves_deposited | details | 1 | 3 | RECORD | REPEATED | 未提供 | `reserves_deposited` 字段（RECORD，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| details.reserves_deposited.amount | details.reserves_deposited | 2 | 2 | NUMERIC | NULLABLE | 未提供 | 金额 <br>INFERRED |
| details.reserves_deposited.asset | details.reserves_deposited | 2 | 1 | STRING | NULLABLE | 未提供 | 资产 <br>INFERRED |
| details.reserves_received | details | 1 | 2 | RECORD | REPEATED | 未提供 | `reserves_received` 字段（RECORD，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| details.reserves_received.amount | details.reserves_received | 2 | 2 | NUMERIC | NULLABLE | 未提供 | 金额 <br>INFERRED |
| details.reserves_received.asset | details.reserves_received | 2 | 1 | STRING | NULLABLE | 未提供 | 资产 <br>INFERRED |
| details.reserves_revoked | details | 1 | 4 | RECORD | REPEATED | 未提供 | reserves · 已撤销（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| details.reserves_revoked.amount | details.reserves_revoked | 2 | 2 | NUMERIC | NULLABLE | 未提供 | 金额 <br>INFERRED |
| details.reserves_revoked.asset | details.reserves_revoked | 2 | 1 | STRING | NULLABLE | 未提供 | 资产 <br>INFERRED |
| details.reserves_revoked.claimable_balance_id | details.reserves_revoked | 2 | 3 | STRING | NULLABLE | 未提供 | 可申领 · 余额 · 标识 <br>INFERRED |
| details.reserves_revoked.claimable_balance_id_strkey | details.reserves_revoked | 2 | 4 | STRING | NULLABLE | 未提供 | 可申领 · 余额 · 标识 · strkey（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.seller | details | 1 | 44 | STRING | NULLABLE | 未提供 | 卖方 <br>INFERRED |
| details.seller_muxed | details | 1 | 45 | STRING | NULLABLE | 未提供 | 卖方 · 复用 <br>INFERRED |
| details.seller_muxed_id | details | 1 | 46 | STRING | NULLABLE | 未提供 | 卖方 · 复用 · 标识 <br>INFERRED |
| details.shares_received | details | 1 | 8 | NUMERIC | NULLABLE | 未提供 | `shares_received` 字段（NUMERIC，单值）；中文业务含义待核验。 <br>UNKNOWN |
| details.shares_redeemed | details | 1 | 9 | NUMERIC | NULLABLE | 未提供 | `shares_redeemed` 字段（NUMERIC，单值）；中文业务含义待核验。 <br>UNKNOWN |
| details.shares_revoked | details | 1 | 7 | NUMERIC | NULLABLE | 未提供 | shares · 已撤销（NUMERIC）；部分术语和业务口径待核验。 <br>INFERRED |
| details.signer | details | 1 | 35 | STRING | NULLABLE | 未提供 | 签名方 <br>INFERRED |
| details.sold | details | 1 | 6 | RECORD | REPEATED | 未提供 | `sold` 字段（RECORD，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| details.sold.amount | details.sold | 2 | 2 | NUMERIC | NULLABLE | 未提供 | 金额 <br>INFERRED |
| details.sold.asset | details.sold | 2 | 1 | STRING | NULLABLE | 未提供 | 资产 <br>INFERRED |
| details.sold_amount | details | 1 | 48 | NUMERIC | NULLABLE | 未提供 | sold · 金额（NUMERIC）；部分术语和业务口径待核验。 <br>INFERRED |
| details.sold_asset_code | details | 1 | 50 | STRING | NULLABLE | 未提供 | sold · 资产 · 代码（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.sold_asset_issuer | details | 1 | 51 | STRING | NULLABLE | 未提供 | sold · 资产 · 发行者（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.sold_asset_type | details | 1 | 49 | STRING | NULLABLE | 未提供 | sold · 资产 · 类型（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.sponsor | details | 1 | 36 | STRING | NULLABLE | 未提供 | 赞助账户 <br>INFERRED |
| details.starting_balance | details | 1 | 43 | NUMERIC | NULLABLE | 未提供 | starting · 余额（NUMERIC）；部分术语和业务口径待核验。 <br>INFERRED |
| details.trustor | details | 1 | 17 | STRING | NULLABLE | 未提供 | `trustor` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| details.value | details | 1 | 16 | STRING | NULLABLE | 未提供 | 值 <br>INFERRED |
| details.weight | details | 1 | 39 | INTEGER | NULLABLE | 未提供 | 权重 <br>INFERRED |
| id | — | 0 | 13 | STRING | NULLABLE | 未提供 | 标识 <br>INFERRED |
| index | — | 0 | 12 | INTEGER | NULLABLE | 未提供 | 索引 <br>INFERRED |
| ledger_sequence | — | 0 | 11 | INTEGER | NULLABLE | 未提供 | 账本序列号 <br>INFERRED |
| operation_id | — | 0 | 3 | INTEGER | NULLABLE | 未提供 | 操作 · 标识 <br>INFERRED |
| type | — | 0 | 4 | INTEGER | NULLABLE | 未提供 | 类型 <br>INFERRED |
| type_string | — | 0 | 5 | STRING | NULLABLE | 未提供 | 类型 · 字符串 <br>INFERRED |

#### history_ledgers

<!-- atlas-table "crypto-stellar.crypto_stellar_views.history_ledgers" -->

`VIEW` · 粒度 账本关闭历史中的账本记录。v2 的唯一键与重复写入仍待核验。（文档支持 https://developers.stellar.org/docs/data/analytics/hubble/developer-guide/scheduling-and-orchestration/getting-started）。

原始表说明 history_ledgers partitioned by closed_at (day). Reads crypto_stellar.history_ledgers_v2.。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| base_fee | — | 0 | 10 | INTEGER | NULLABLE | 未提供 | 基础 · 手续费 <br>INFERRED |
| base_reserve | — | 0 | 11 | INTEGER | NULLABLE | 未提供 | 基础储备额 <br>INFERRED |
| batch_id | — | 0 | 18 | STRING | NULLABLE | 未提供 | 批次 · 标识 <br>INFERRED |
| batch_insert_ts | — | 0 | 20 | TIMESTAMP | NULLABLE | 未提供 | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>INFERRED |
| batch_run_date | — | 0 | 19 | DATETIME | NULLABLE | 未提供 | 批任务运行日期 <br>INFERRED |
| closed_at | — | 0 | 6 | TIMESTAMP | NULLABLE | 未提供 | 关闭时间 <br>INFERRED |
| evicted_ledger_keys_hash | — | 0 | 27 | STRING | REPEATED | 未提供 | evicted · 账本 · 键 · 哈希值（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| evicted_ledger_keys_type | — | 0 | 26 | STRING | REPEATED | 未提供 | evicted · 账本 · 键 · 类型（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| failed_transaction_count | — | 0 | 16 | INTEGER | NULLABLE | 未提供 | failed · 交易 · 数量（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| fee_pool | — | 0 | 9 | INTEGER | NULLABLE | 未提供 | 手续费 · 资金池 <br>INFERRED |
| id | — | 0 | 7 | INTEGER | NULLABLE | 未提供 | 标识 <br>INFERRED |
| ledger_hash | — | 0 | 2 | STRING | NULLABLE | 未提供 | 账本 · 哈希值 <br>INFERRED |
| ledger_header | — | 0 | 14 | BYTES | NULLABLE | 未提供 | 账本 · header（BYTES）；部分术语和业务口径待核验。 <br>INFERRED |
| max_tx_set_size | — | 0 | 12 | INTEGER | NULLABLE | 未提供 | 最大 · 交易 · set · 大小（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| node_id | — | 0 | 22 | STRING | NULLABLE | 未提供 | node · 标识（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| operation_count | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 操作 · 数量 <br>INFERRED |
| previous_ledger_hash | — | 0 | 3 | STRING | NULLABLE | 未提供 | 前一账本的哈希 <br>INFERRED |
| protocol_version | — | 0 | 13 | INTEGER | NULLABLE | 未提供 | 协议 · 版本 <br>INFERRED |
| sequence | — | 0 | 1 | INTEGER | NULLABLE | 未提供 | 序号 <br>INFERRED |
| signature | — | 0 | 23 | STRING | NULLABLE | 未提供 | 签名 <br>INFERRED |
| soroban_fee_write_1kb | — | 0 | 21 | INTEGER | NULLABLE | 未提供 | Soroban · 手续费 · 写入 · 1kb（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| successful_transaction_count | — | 0 | 15 | INTEGER | NULLABLE | 未提供 | successful · 交易 · 数量（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| total_byte_size_of_bucket_list | — | 0 | 24 | INTEGER | NULLABLE | 未提供 | 总计 · 字节 · 大小 · 的 · 桶 · 列表 <br>INFERRED |
| total_byte_size_of_live_soroban_state | — | 0 | 25 | INTEGER | NULLABLE | 未提供 | 总计 · 字节 · 大小 · 的 · live · Soroban · 状态（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| total_coins | — | 0 | 8 | INTEGER | NULLABLE | 未提供 | 币总量 <br>INFERRED |
| transaction_count | — | 0 | 4 | INTEGER | NULLABLE | 未提供 | 交易 · 数量 <br>INFERRED |
| tx_set_operation_count | — | 0 | 17 | INTEGER | NULLABLE | 未提供 | 交易 · set · 操作 · 数量（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |

#### history_operations

<!-- atlas-table "crypto-stellar.crypto_stellar_views.history_operations" -->

`VIEW` · 粒度 操作记录（按表名语义推定，未验证唯一键）。

原始表说明 history_operations partitioned by closed_at (day). Reads crypto_stellar.history_operations_v2.。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| batch_id | — | 0 | 8 | STRING | NULLABLE | 未提供 | 批次 · 标识 <br>INFERRED |
| batch_insert_ts | — | 0 | 10 | TIMESTAMP | NULLABLE | 未提供 | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>INFERRED |
| batch_run_date | — | 0 | 9 | DATETIME | NULLABLE | 未提供 | 批任务运行日期 <br>INFERRED |
| closed_at | — | 0 | 11 | TIMESTAMP | NULLABLE | 未提供 | 关闭时间 <br>INFERRED |
| details | — | 0 | 1 | RECORD | NULLABLE | 未提供 | `details` 字段（RECORD，单值）；中文业务含义待核验。 <br>UNKNOWN |
| details.account | details | 1 | 1 | STRING | NULLABLE | 未提供 | 账户 <br>INFERRED |
| details.account_id | details | 1 | 4 | STRING | NULLABLE | 未提供 | 账户 · 标识 <br>INFERRED |
| details.account_muxed | details | 1 | 2 | STRING | NULLABLE | 未提供 | 账户 · 复用 <br>INFERRED |
| details.account_muxed_id | details | 1 | 3 | STRING | NULLABLE | 未提供 | 账户 · 复用 · 标识 <br>INFERRED |
| details.address | details | 1 | 114 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| details.amount | details | 1 | 5 | FLOAT | NULLABLE | 未提供 | 金额 <br>INFERRED |
| details.asset | details | 1 | 6 | STRING | NULLABLE | 未提供 | 资产 <br>INFERRED |
| details.asset_balance_changes | details | 1 | 110 | RECORD | REPEATED | 未提供 | 资产 · 余额 · 变动 <br>INFERRED |
| details.asset_balance_changes.amount | details.asset_balance_changes | 2 | 1 | FLOAT | NULLABLE | 未提供 | 金额 <br>INFERRED |
| details.asset_balance_changes.asset_code | details.asset_balance_changes | 2 | 2 | STRING | NULLABLE | 未提供 | 资产 · 代码 <br>INFERRED |
| details.asset_balance_changes.asset_issuer | details.asset_balance_changes | 2 | 3 | STRING | NULLABLE | 未提供 | 资产 · 发行者 <br>INFERRED |
| details.asset_balance_changes.asset_type | details.asset_balance_changes | 2 | 4 | STRING | NULLABLE | 未提供 | 资产 · 类型 <br>INFERRED |
| details.asset_balance_changes.from | details.asset_balance_changes | 2 | 5 | STRING | NULLABLE | 未提供 | 发出方 <br>INFERRED |
| details.asset_balance_changes.to | details.asset_balance_changes | 2 | 6 | STRING | NULLABLE | 未提供 | 接收方 <br>INFERRED |
| details.asset_balance_changes.type | details.asset_balance_changes | 2 | 7 | STRING | NULLABLE | 未提供 | 类型 <br>INFERRED |
| details.asset_code | details | 1 | 7 | STRING | NULLABLE | 未提供 | 资产 · 代码 <br>INFERRED |
| details.asset_id | details | 1 | 9 | INTEGER | NULLABLE | 未提供 | 资产 · 标识 <br>INFERRED |
| details.asset_issuer | details | 1 | 8 | STRING | NULLABLE | 未提供 | 资产 · 发行者 <br>INFERRED |
| details.asset_type | details | 1 | 10 | STRING | NULLABLE | 未提供 | 资产 · 类型 <br>INFERRED |
| details.authorize | details | 1 | 11 | BOOLEAN | NULLABLE | 未提供 | `authorize` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>UNKNOWN |
| details.authorize_to_maintain_liabilities | details | 1 | 79 | BOOLEAN | NULLABLE | 未提供 | authorize · 接收方 · maintain · liabilities（BOOLEAN）；部分术语和业务口径待核验。 <br>INFERRED |
| details.balance_id | details | 1 | 12 | STRING | NULLABLE | 未提供 | 余额 · 标识 <br>INFERRED |
| details.balance_id_strkey | details | 1 | 13 | STRING | NULLABLE | 未提供 | 余额 · 标识 · strkey（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.begin_sponsor | details | 1 | 83 | STRING | NULLABLE | 未提供 | begin · 赞助账户（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.begin_sponsor_muxed | details | 1 | 84 | STRING | NULLABLE | 未提供 | begin · 赞助账户 · 复用（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.begin_sponsor_muxed_id | details | 1 | 85 | STRING | NULLABLE | 未提供 | begin · 赞助账户 · 复用 · 标识（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.bump_to | details | 1 | 78 | STRING | NULLABLE | 未提供 | 提高 · 接收方 <br>INFERRED |
| details.buying_asset_code | details | 1 | 14 | STRING | NULLABLE | 未提供 | 买入 · 资产 · 代码 <br>INFERRED |
| details.buying_asset_id | details | 1 | 16 | INTEGER | NULLABLE | 未提供 | 买入 · 资产 · 标识 <br>INFERRED |
| details.buying_asset_issuer | details | 1 | 15 | STRING | NULLABLE | 未提供 | 买入 · 资产 · 发行者 <br>INFERRED |
| details.buying_asset_type | details | 1 | 17 | STRING | NULLABLE | 未提供 | 买入 · 资产 · 类型 <br>INFERRED |
| details.claimable_balance_id | details | 1 | 18 | STRING | NULLABLE | 未提供 | 可申领 · 余额 · 标识 <br>INFERRED |
| details.claimable_balance_id_strkey | details | 1 | 19 | STRING | NULLABLE | 未提供 | 可申领 · 余额 · 标识 · strkey（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.claimant | details | 1 | 20 | STRING | NULLABLE | 未提供 | 申领者 <br>INFERRED |
| details.claimant_muxed | details | 1 | 21 | STRING | NULLABLE | 未提供 | 申领者 · 复用 <br>INFERRED |
| details.claimant_muxed_id | details | 1 | 22 | STRING | NULLABLE | 未提供 | 申领者 · 复用 · 标识 <br>INFERRED |
| details.claimants | details | 1 | 23 | RECORD | REPEATED | 未提供 | 申领者 <br>INFERRED |
| details.claimants.destination | details.claimants | 2 | 1 | STRING | NULLABLE | 未提供 | 目标 <br>INFERRED |
| details.claimants.predicate | details.claimants | 2 | 2 | RECORD | REPEATED | 未提供 | 条件 <br>INFERRED |
| details.claimants.predicate.abs_before | details.claimants.predicate | 3 | 2 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.claimants.predicate.abs_before_epoch | details.claimants.predicate | 3 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.claimants.predicate.and | details.claimants.predicate | 3 | 5 | RECORD | REPEATED | 未提供 | 逻辑与 <br>INFERRED |
| details.claimants.predicate.and.abs_before | details.claimants.predicate.and | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.claimants.predicate.and.abs_before_epoch | details.claimants.predicate.and | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.claimants.predicate.and.and | details.claimants.predicate.and | 4 | 7 | RECORD | REPEATED | 未提供 | 逻辑与 <br>INFERRED |
| details.claimants.predicate.and.and.abs_before | details.claimants.predicate.and.and | 5 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.claimants.predicate.and.and.abs_before_epoch | details.claimants.predicate.and.and | 5 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.claimants.predicate.and.and.rel_before | details.claimants.predicate.and.and | 5 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.claimants.predicate.and.and.unconditional | details.claimants.predicate.and.and | 5 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.claimants.predicate.and.not | details.claimants.predicate.and | 4 | 5 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| details.claimants.predicate.and.not.abs_before | details.claimants.predicate.and.not | 5 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.claimants.predicate.and.not.abs_before_epoch | details.claimants.predicate.and.not | 5 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.claimants.predicate.and.not.rel_before | details.claimants.predicate.and.not | 5 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.claimants.predicate.and.not.unconditional | details.claimants.predicate.and.not | 5 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.claimants.predicate.and.or | details.claimants.predicate.and | 4 | 6 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| details.claimants.predicate.and.or.abs_before | details.claimants.predicate.and.or | 5 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.claimants.predicate.and.or.abs_before_epoch | details.claimants.predicate.and.or | 5 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.claimants.predicate.and.or.or | details.claimants.predicate.and.or | 5 | 5 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| details.claimants.predicate.and.or.or.abs_before | details.claimants.predicate.and.or.or | 6 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.claimants.predicate.and.or.or.abs_before_epoch | details.claimants.predicate.and.or.or | 6 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.claimants.predicate.and.or.or.rel_before | details.claimants.predicate.and.or.or | 6 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.claimants.predicate.and.or.or.unconditional | details.claimants.predicate.and.or.or | 6 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.claimants.predicate.and.or.rel_before | details.claimants.predicate.and.or | 5 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.claimants.predicate.and.or.unconditional | details.claimants.predicate.and.or | 5 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.claimants.predicate.and.rel_before | details.claimants.predicate.and | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.claimants.predicate.and.unconditional | details.claimants.predicate.and | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.claimants.predicate.not | details.claimants.predicate | 3 | 6 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| details.claimants.predicate.not.abs_before | details.claimants.predicate.not | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.claimants.predicate.not.abs_before_epoch | details.claimants.predicate.not | 4 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.claimants.predicate.not.and | details.claimants.predicate.not | 4 | 5 | RECORD | REPEATED | 未提供 | 逻辑与 <br>INFERRED |
| details.claimants.predicate.not.and.abs_before | details.claimants.predicate.not.and | 5 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.claimants.predicate.not.and.abs_before_epoch | details.claimants.predicate.not.and | 5 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.claimants.predicate.not.and.rel_before | details.claimants.predicate.not.and | 5 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.claimants.predicate.not.and.unconditional | details.claimants.predicate.not.and | 5 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.claimants.predicate.not.not | details.claimants.predicate.not | 4 | 7 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| details.claimants.predicate.not.not.abs_before | details.claimants.predicate.not.not | 5 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.claimants.predicate.not.not.abs_before_epoch | details.claimants.predicate.not.not | 5 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.claimants.predicate.not.not.rel_before | details.claimants.predicate.not.not | 5 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.claimants.predicate.not.not.unconditional | details.claimants.predicate.not.not | 5 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.claimants.predicate.not.or | details.claimants.predicate.not | 4 | 6 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| details.claimants.predicate.not.or.abs_before | details.claimants.predicate.not.or | 5 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.claimants.predicate.not.or.abs_before_epoch | details.claimants.predicate.not.or | 5 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.claimants.predicate.not.or.rel_before | details.claimants.predicate.not.or | 5 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.claimants.predicate.not.or.unconditional | details.claimants.predicate.not.or | 5 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.claimants.predicate.not.rel_before | details.claimants.predicate.not | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.claimants.predicate.not.unconditional | details.claimants.predicate.not | 4 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.claimants.predicate.or | details.claimants.predicate | 3 | 7 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| details.claimants.predicate.or.abs_before | details.claimants.predicate.or | 4 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.claimants.predicate.or.abs_before_epoch | details.claimants.predicate.or | 4 | 3 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.claimants.predicate.or.and | details.claimants.predicate.or | 4 | 7 | RECORD | REPEATED | 未提供 | 逻辑与 <br>INFERRED |
| details.claimants.predicate.or.and.abs_before | details.claimants.predicate.or.and | 5 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.claimants.predicate.or.and.abs_before_epoch | details.claimants.predicate.or.and | 5 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.claimants.predicate.or.and.not | details.claimants.predicate.or.and | 5 | 5 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| details.claimants.predicate.or.and.not.abs_before | details.claimants.predicate.or.and.not | 6 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.claimants.predicate.or.and.not.abs_before_epoch | details.claimants.predicate.or.and.not | 6 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.claimants.predicate.or.and.not.rel_before | details.claimants.predicate.or.and.not | 6 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.claimants.predicate.or.and.not.unconditional | details.claimants.predicate.or.and.not | 6 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.claimants.predicate.or.and.rel_before | details.claimants.predicate.or.and | 5 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.claimants.predicate.or.and.unconditional | details.claimants.predicate.or.and | 5 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.claimants.predicate.or.not | details.claimants.predicate.or | 4 | 4 | RECORD | REPEATED | 未提供 | 逻辑非 <br>INFERRED |
| details.claimants.predicate.or.not.abs_before | details.claimants.predicate.or.not | 5 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.claimants.predicate.or.not.abs_before_epoch | details.claimants.predicate.or.not | 5 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.claimants.predicate.or.not.rel_before | details.claimants.predicate.or.not | 5 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.claimants.predicate.or.not.unconditional | details.claimants.predicate.or.not | 5 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.claimants.predicate.or.or | details.claimants.predicate.or | 4 | 6 | RECORD | REPEATED | 未提供 | 逻辑或 <br>INFERRED |
| details.claimants.predicate.or.or.abs_before | details.claimants.predicate.or.or | 5 | 1 | STRING | NULLABLE | 未提供 | 绝对 · 早于 <br>INFERRED |
| details.claimants.predicate.or.or.abs_before_epoch | details.claimants.predicate.or.or | 5 | 4 | INTEGER | NULLABLE | 未提供 | 绝对 · 早于 · 纪元 <br>INFERRED |
| details.claimants.predicate.or.or.rel_before | details.claimants.predicate.or.or | 5 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.claimants.predicate.or.or.unconditional | details.claimants.predicate.or.or | 5 | 3 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.claimants.predicate.or.rel_before | details.claimants.predicate.or | 4 | 2 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.claimants.predicate.or.unconditional | details.claimants.predicate.or | 4 | 5 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.claimants.predicate.rel_before | details.claimants.predicate | 3 | 3 | INTEGER | NULLABLE | 未提供 | 相对 · 早于 <br>INFERRED |
| details.claimants.predicate.unconditional | details.claimants.predicate | 3 | 1 | BOOLEAN | NULLABLE | 未提供 | 无条件 <br>INFERRED |
| details.clawback_enabled | details | 1 | 80 | BOOLEAN | NULLABLE | 未提供 | `clawback_enabled` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>UNKNOWN |
| details.clear_flags | details | 1 | 75 | INTEGER | REPEATED | 未提供 | clear · 标志位（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| details.clear_flags_s | details | 1 | 76 | STRING | REPEATED | 未提供 | clear · 标志位 · 签名的 s 分量或协议专用字段，见原文（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.contract_code_hash | details | 1 | 118 | STRING | NULLABLE | 未提供 | 合约 · 代码 · 哈希值 <br>INFERRED |
| details.contract_id | details | 1 | 117 | STRING | NULLABLE | 未提供 | 合约标识 <br>INFERRED |
| details.data_account_id | details | 1 | 24 | STRING | NULLABLE | 未提供 | 数据 · 账户 · 标识 <br>INFERRED |
| details.data_name | details | 1 | 25 | STRING | NULLABLE | 未提供 | 数据 · 名称 <br>INFERRED |
| details.destination_min | details | 1 | 77 | STRING | NULLABLE | 未提供 | 目标 · 最小 <br>INFERRED |
| details.extend_to | details | 1 | 116 | INTEGER | NULLABLE | 未提供 | extend · 接收方（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| details.from | details | 1 | 26 | STRING | NULLABLE | 未提供 | 发出方 <br>INFERRED |
| details.from_muxed | details | 1 | 27 | STRING | NULLABLE | 未提供 | 发出方 · 复用 <br>INFERRED |
| details.from_muxed_id | details | 1 | 28 | STRING | NULLABLE | 未提供 | 发出方 · 复用 · 标识 <br>INFERRED |
| details.function | details | 1 | 113 | STRING | NULLABLE | 未提供 | 函数 <br>INFERRED |
| details.funder | details | 1 | 29 | STRING | NULLABLE | 未提供 | `funder` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| details.funder_muxed | details | 1 | 30 | STRING | NULLABLE | 未提供 | funder · 复用（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.funder_muxed_id | details | 1 | 31 | STRING | NULLABLE | 未提供 | funder · 复用 · 标识（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.high_threshold | details | 1 | 32 | INTEGER | NULLABLE | 未提供 | 高 · 阈值 <br>INFERRED |
| details.home_domain | details | 1 | 33 | STRING | NULLABLE | 未提供 | `home_domain` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| details.inflation_dest | details | 1 | 34 | STRING | NULLABLE | 未提供 | `inflation_dest` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| details.into | details | 1 | 35 | STRING | NULLABLE | 未提供 | `into` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| details.into_muxed | details | 1 | 36 | STRING | NULLABLE | 未提供 | into · 复用（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.into_muxed_id | details | 1 | 37 | STRING | NULLABLE | 未提供 | into · 复用 · 标识（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.ledger_key_hash | details | 1 | 119 | STRING | REPEATED | 未提供 | 账本 · 键 · 哈希值 <br>INFERRED |
| details.limit | details | 1 | 38 | FLOAT | NULLABLE | 未提供 | 上限 <br>INFERRED |
| details.liquidity_pool_id | details | 1 | 86 | STRING | NULLABLE | 未提供 | 流动性 · 资金池 · 标识 <br>INFERRED |
| details.liquidity_pool_id_strkey | details | 1 | 87 | STRING | NULLABLE | 未提供 | 流动性 · 资金池 · 标识 · strkey（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.low_threshold | details | 1 | 39 | INTEGER | NULLABLE | 未提供 | 低 · 阈值 <br>INFERRED |
| details.master_key_weight | details | 1 | 40 | INTEGER | NULLABLE | 未提供 | master · 键 · 权重（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| details.max_price | details | 1 | 102 | FLOAT | NULLABLE | 未提供 | 最大 · 价格 <br>INFERRED |
| details.max_price_r | details | 1 | 103 | RECORD | REPEATED | 未提供 | 最大 · 价格 · 签名的 r 分量或协议专用字段，见原文 <br>INFERRED |
| details.max_price_r.d | details.max_price_r | 2 | 1 | INTEGER | NULLABLE | 未提供 | `d` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| details.max_price_r.n | details.max_price_r | 2 | 2 | INTEGER | NULLABLE | 未提供 | `n` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| details.med_threshold | details | 1 | 41 | INTEGER | NULLABLE | 未提供 | med · 阈值（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| details.min_price | details | 1 | 100 | FLOAT | NULLABLE | 未提供 | 最小 · 价格 <br>INFERRED |
| details.min_price_r | details | 1 | 101 | RECORD | REPEATED | 未提供 | 最小 · 价格 · 签名的 r 分量或协议专用字段，见原文 <br>INFERRED |
| details.min_price_r.d | details.min_price_r | 2 | 1 | INTEGER | NULLABLE | 未提供 | `d` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| details.min_price_r.n | details.min_price_r | 2 | 2 | INTEGER | NULLABLE | 未提供 | `n` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| details.name | details | 1 | 42 | STRING | NULLABLE | 未提供 | 名称 <br>INFERRED |
| details.offer_id | details | 1 | 43 | INTEGER | NULLABLE | 未提供 | 委托单 · 标识 <br>INFERRED |
| details.parameters | details | 1 | 111 | RECORD | REPEATED | 未提供 | `parameters` 字段（RECORD，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| details.parameters.type | details.parameters | 2 | 1 | STRING | NULLABLE | 未提供 | 类型 <br>INFERRED |
| details.parameters.value | details.parameters | 2 | 2 | STRING | NULLABLE | 未提供 | 值 <br>INFERRED |
| details.parameters_decoded | details | 1 | 112 | RECORD | REPEATED | 未提供 | parameters · 已解码（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| details.parameters_decoded.type | details.parameters_decoded | 2 | 1 | STRING | NULLABLE | 未提供 | 类型 <br>INFERRED |
| details.parameters_decoded.value | details.parameters_decoded | 2 | 2 | STRING | NULLABLE | 未提供 | 值 <br>INFERRED |
| details.parameters_json | details | 1 | 120 | JSON | NULLABLE | 未提供 | parameters · JSON（JSON）；部分术语和业务口径待核验。 <br>INFERRED |
| details.parameters_json_decoded | details | 1 | 121 | JSON | NULLABLE | 未提供 | parameters · JSON · 已解码（JSON）；部分术语和业务口径待核验。 <br>INFERRED |
| details.path | details | 1 | 44 | RECORD | REPEATED | 未提供 | `path` 字段（RECORD，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| details.path.asset_code | details.path | 2 | 1 | STRING | NULLABLE | 未提供 | 资产 · 代码 <br>INFERRED |
| details.path.asset_issuer | details.path | 2 | 2 | STRING | NULLABLE | 未提供 | 资产 · 发行者 <br>INFERRED |
| details.path.asset_type | details.path | 2 | 3 | STRING | NULLABLE | 未提供 | 资产 · 类型 <br>INFERRED |
| details.price | details | 1 | 45 | FLOAT | NULLABLE | 未提供 | 价格 <br>INFERRED |
| details.price_r | details | 1 | 46 | RECORD | NULLABLE | 未提供 | 价格 · 签名的 r 分量或协议专用字段，见原文 <br>INFERRED |
| details.price_r.d | details.price_r | 2 | 1 | INTEGER | NULLABLE | 未提供 | `d` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| details.price_r.n | details.price_r | 2 | 2 | INTEGER | NULLABLE | 未提供 | `n` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| details.reserve_a_asset_code | details | 1 | 89 | STRING | NULLABLE | 未提供 | reserve · a · 资产 · 代码（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.reserve_a_asset_id | details | 1 | 91 | INTEGER | NULLABLE | 未提供 | reserve · a · 资产 · 标识（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| details.reserve_a_asset_issuer | details | 1 | 90 | STRING | NULLABLE | 未提供 | reserve · a · 资产 · 发行者（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.reserve_a_asset_type | details | 1 | 88 | STRING | NULLABLE | 未提供 | reserve · a · 资产 · 类型（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.reserve_a_deposit_amount | details | 1 | 93 | FLOAT | NULLABLE | 未提供 | reserve · a · 存入 · 金额（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| details.reserve_a_max_amount | details | 1 | 92 | FLOAT | NULLABLE | 未提供 | reserve · a · 最大 · 金额（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| details.reserve_a_min_amount | details | 1 | 105 | FLOAT | NULLABLE | 未提供 | reserve · a · 最小 · 金额（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| details.reserve_a_withdraw_amount | details | 1 | 106 | FLOAT | NULLABLE | 未提供 | reserve · a · withdraw · 金额（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| details.reserve_b_asset_code | details | 1 | 95 | STRING | NULLABLE | 未提供 | reserve · b · 资产 · 代码（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.reserve_b_asset_id | details | 1 | 97 | INTEGER | NULLABLE | 未提供 | reserve · b · 资产 · 标识（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| details.reserve_b_asset_issuer | details | 1 | 96 | STRING | NULLABLE | 未提供 | reserve · b · 资产 · 发行者（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.reserve_b_asset_type | details | 1 | 94 | STRING | NULLABLE | 未提供 | reserve · b · 资产 · 类型（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.reserve_b_deposit_amount | details | 1 | 99 | FLOAT | NULLABLE | 未提供 | reserve · b · 存入 · 金额（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| details.reserve_b_max_amount | details | 1 | 98 | FLOAT | NULLABLE | 未提供 | reserve · b · 最大 · 金额（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| details.reserve_b_min_amount | details | 1 | 107 | FLOAT | NULLABLE | 未提供 | reserve · b · 最小 · 金额（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| details.reserve_b_withdraw_amount | details | 1 | 108 | FLOAT | NULLABLE | 未提供 | reserve · b · withdraw · 金额（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| details.selling_asset_code | details | 1 | 47 | STRING | NULLABLE | 未提供 | 卖出 · 资产 · 代码 <br>INFERRED |
| details.selling_asset_id | details | 1 | 49 | INTEGER | NULLABLE | 未提供 | 卖出 · 资产 · 标识 <br>INFERRED |
| details.selling_asset_issuer | details | 1 | 48 | STRING | NULLABLE | 未提供 | 卖出 · 资产 · 发行者 <br>INFERRED |
| details.selling_asset_type | details | 1 | 50 | STRING | NULLABLE | 未提供 | 卖出 · 资产 · 类型 <br>INFERRED |
| details.set_flags | details | 1 | 51 | INTEGER | REPEATED | 未提供 | set · 标志位（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| details.set_flags_s | details | 1 | 52 | STRING | REPEATED | 未提供 | set · 标志位 · 签名的 s 分量或协议专用字段，见原文（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.shares | details | 1 | 109 | FLOAT | NULLABLE | 未提供 | `shares` 字段（FLOAT，单值）；中文业务含义待核验。 <br>UNKNOWN |
| details.shares_received | details | 1 | 104 | FLOAT | NULLABLE | 未提供 | `shares_received` 字段（FLOAT，单值）；中文业务含义待核验。 <br>UNKNOWN |
| details.signer_account_id | details | 1 | 53 | STRING | NULLABLE | 未提供 | 签名方 · 账户 · 标识 <br>INFERRED |
| details.signer_key | details | 1 | 54 | STRING | NULLABLE | 未提供 | 签名方 · 键 <br>INFERRED |
| details.signer_weight | details | 1 | 55 | INTEGER | NULLABLE | 未提供 | 签名方 · 权重 <br>INFERRED |
| details.source_amount | details | 1 | 56 | FLOAT | NULLABLE | 未提供 | 来源 · 金额 <br>INFERRED |
| details.source_asset_code | details | 1 | 57 | STRING | NULLABLE | 未提供 | 来源 · 资产 · 代码 <br>INFERRED |
| details.source_asset_id | details | 1 | 59 | INTEGER | NULLABLE | 未提供 | 来源 · 资产 · 标识 <br>INFERRED |
| details.source_asset_issuer | details | 1 | 58 | STRING | NULLABLE | 未提供 | 来源 · 资产 · 发行者 <br>INFERRED |
| details.source_asset_type | details | 1 | 60 | STRING | NULLABLE | 未提供 | 来源 · 资产 · 类型 <br>INFERRED |
| details.source_max | details | 1 | 61 | FLOAT | NULLABLE | 未提供 | 来源 · 最大 <br>INFERRED |
| details.sponsor | details | 1 | 81 | STRING | NULLABLE | 未提供 | 赞助账户 <br>INFERRED |
| details.sponsored_id | details | 1 | 82 | STRING | NULLABLE | 未提供 | 受赞助 · 标识 <br>INFERRED |
| details.starting_balance | details | 1 | 62 | FLOAT | NULLABLE | 未提供 | starting · 余额（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| details.to | details | 1 | 63 | STRING | NULLABLE | 未提供 | 接收方 <br>INFERRED |
| details.to_muxed | details | 1 | 64 | STRING | NULLABLE | 未提供 | 接收方 · 复用 <br>INFERRED |
| details.to_muxed_id | details | 1 | 65 | STRING | NULLABLE | 未提供 | 接收方 · 复用 · 标识 <br>INFERRED |
| details.trustee | details | 1 | 66 | STRING | NULLABLE | 未提供 | `trustee` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| details.trustee_muxed | details | 1 | 67 | STRING | NULLABLE | 未提供 | trustee · 复用（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.trustee_muxed_id | details | 1 | 68 | STRING | NULLABLE | 未提供 | trustee · 复用 · 标识（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.trustline_account_id | details | 1 | 69 | STRING | NULLABLE | 未提供 | 信任线 · 账户 · 标识 <br>INFERRED |
| details.trustline_asset | details | 1 | 70 | STRING | NULLABLE | 未提供 | 信任线 · 资产 <br>INFERRED |
| details.trustor | details | 1 | 71 | STRING | NULLABLE | 未提供 | `trustor` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| details.trustor_muxed | details | 1 | 72 | STRING | NULLABLE | 未提供 | trustor · 复用（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.trustor_muxed_id | details | 1 | 73 | STRING | NULLABLE | 未提供 | trustor · 复用 · 标识（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| details.type | details | 1 | 115 | STRING | NULLABLE | 未提供 | 类型 <br>INFERRED |
| details.value | details | 1 | 74 | STRING | NULLABLE | 未提供 | 值 <br>INFERRED |
| details_json | — | 0 | 15 | JSON | NULLABLE | 未提供 | details · JSON（JSON）；部分术语和业务口径待核验。 <br>INFERRED |
| id | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 标识 <br>INFERRED |
| ledger_sequence | — | 0 | 14 | INTEGER | NULLABLE | 未提供 | 账本序列号 <br>INFERRED |
| operation_result_code | — | 0 | 12 | STRING | NULLABLE | 未提供 | 操作 · 结果 · 代码 <br>INFERRED |
| operation_trace_code | — | 0 | 13 | STRING | NULLABLE | 未提供 | 操作 · 执行轨迹 · 代码 <br>INFERRED |
| source_account | — | 0 | 3 | STRING | NULLABLE | 未提供 | 来源 · 账户 <br>INFERRED |
| source_account_muxed | — | 0 | 4 | STRING | NULLABLE | 未提供 | 来源 · 账户 · 复用 <br>INFERRED |
| transaction_id | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 交易 · 标识 <br>INFERRED |
| type | — | 0 | 6 | INTEGER | NULLABLE | 未提供 | 类型 <br>INFERRED |
| type_string | — | 0 | 7 | STRING | NULLABLE | 未提供 | 类型 · 字符串 <br>INFERRED |

#### history_trades

<!-- atlas-table "crypto-stellar.crypto_stellar_views.history_trades" -->

`VIEW` · 粒度 Stellar 账本关闭历史中的成交记录；业务唯一键仍待核验。（文档支持 https://developers.stellar.org/docs/data/analytics/hubble/developer-guide/scheduling-and-orchestration/getting-started）。

原始表说明 history_trades partitioned by closed_at (day). Reads crypto_stellar.history_trades_v2.。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| batch_id | — | 0 | 20 | STRING | NULLABLE | 未提供 | 批次 · 标识 <br>INFERRED |
| batch_insert_ts | — | 0 | 22 | TIMESTAMP | NULLABLE | 未提供 | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>INFERRED |
| batch_run_date | — | 0 | 21 | DATETIME | NULLABLE | 未提供 | 批任务运行日期 <br>INFERRED |
| buying_account_address | — | 0 | 10 | STRING | NULLABLE | 未提供 | 买入 · 账户 · 地址 <br>INFERRED |
| buying_amount | — | 0 | 15 | FLOAT | NULLABLE | 未提供 | 买入 · 金额 <br>INFERRED |
| buying_asset_code | — | 0 | 11 | STRING | NULLABLE | 未提供 | 买入 · 资产 · 代码 <br>INFERRED |
| buying_asset_id | — | 0 | 14 | INTEGER | NULLABLE | 未提供 | 买入 · 资产 · 标识 <br>INFERRED |
| buying_asset_issuer | — | 0 | 12 | STRING | NULLABLE | 未提供 | 买入 · 资产 · 发行者 <br>INFERRED |
| buying_asset_type | — | 0 | 13 | STRING | NULLABLE | 未提供 | 买入 · 资产 · 类型 <br>INFERRED |
| buying_offer_id | — | 0 | 19 | INTEGER | NULLABLE | 未提供 | 买入 · 委托单 · 标识 <br>INFERRED |
| closed_at | — | 0 | 29 | TIMESTAMP | NULLABLE | 未提供 | 关闭时间 <br>INFERRED |
| history_operation_id | — | 0 | 1 | INTEGER | NULLABLE | 未提供 | history · 操作 · 标识（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| ledger_closed_at | — | 0 | 3 | TIMESTAMP | NULLABLE | 未提供 | 账本 · 已关闭 · 发生时间 <br>INFERRED |
| liquidity_pool_fee | — | 0 | 24 | INTEGER | NULLABLE | 未提供 | 流动性 · 资金池 · 手续费 <br>INFERRED |
| order | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | `order` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| price_d | — | 0 | 17 | INTEGER | NULLABLE | 未提供 | 价格分母 <br>INFERRED |
| price_n | — | 0 | 16 | INTEGER | NULLABLE | 未提供 | 价格分子 <br>INFERRED |
| rounding_slippage | — | 0 | 26 | INTEGER | NULLABLE | 未提供 | `rounding_slippage` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| seller_is_exact | — | 0 | 27 | BOOLEAN | NULLABLE | 未提供 | 卖方 · 是否 · exact（BOOLEAN）；部分术语和业务口径待核验。 <br>INFERRED |
| selling_account_address | — | 0 | 4 | STRING | NULLABLE | 未提供 | 卖出 · 账户 · 地址 <br>INFERRED |
| selling_amount | — | 0 | 9 | FLOAT | NULLABLE | 未提供 | 卖出 · 金额 <br>INFERRED |
| selling_asset_code | — | 0 | 5 | STRING | NULLABLE | 未提供 | 卖出 · 资产 · 代码 <br>INFERRED |
| selling_asset_id | — | 0 | 8 | INTEGER | NULLABLE | 未提供 | 卖出 · 资产 · 标识 <br>INFERRED |
| selling_asset_issuer | — | 0 | 6 | STRING | NULLABLE | 未提供 | 卖出 · 资产 · 发行者 <br>INFERRED |
| selling_asset_type | — | 0 | 7 | STRING | NULLABLE | 未提供 | 卖出 · 资产 · 类型 <br>INFERRED |
| selling_liquidity_pool_id | — | 0 | 23 | STRING | NULLABLE | 未提供 | 卖出 · 流动性 · 资金池 · 标识 <br>INFERRED |
| selling_liquidity_pool_id_strkey | — | 0 | 28 | STRING | NULLABLE | 未提供 | 卖出 · 流动性 · 资金池 · 标识 · strkey（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| selling_offer_id | — | 0 | 18 | INTEGER | NULLABLE | 未提供 | 卖出 · 委托单 · 标识 <br>INFERRED |
| trade_type | — | 0 | 25 | INTEGER | NULLABLE | 未提供 | 成交 · 类型 <br>INFERRED |

#### history_transactions

<!-- atlas-table "crypto-stellar.crypto_stellar_views.history_transactions" -->

`VIEW` · 粒度 交易（按表名语义推定，未验证唯一键）。

原始表说明 history_transactions partitioned by closed_at (day). Reads crypto_stellar.history_transactions_v2.。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| account | — | 0 | 4 | STRING | NULLABLE | 未提供 | 账户 <br>INFERRED |
| account_muxed | — | 0 | 17 | STRING | NULLABLE | 未提供 | 账户 · 复用 <br>INFERRED |
| account_sequence | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 账户 · 序号 <br>INFERRED |
| batch_id | — | 0 | 19 | STRING | NULLABLE | 未提供 | 批次 · 标识 <br>INFERRED |
| batch_insert_ts | — | 0 | 21 | TIMESTAMP | NULLABLE | 未提供 | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>INFERRED |
| batch_run_date | — | 0 | 20 | DATETIME | NULLABLE | 未提供 | 批任务运行日期 <br>INFERRED |
| closed_at | — | 0 | 35 | TIMESTAMP | NULLABLE | 未提供 | 关闭时间 <br>INFERRED |
| created_at | — | 0 | 8 | TIMESTAMP | NULLABLE | 未提供 | 创建时间 <br>INFERRED |
| extra_signers | — | 0 | 30 | STRING | REPEATED | 未提供 | 额外 · signers（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| fee_account | — | 0 | 15 | STRING | NULLABLE | 未提供 | 手续费 · 账户 <br>INFERRED |
| fee_account_muxed | — | 0 | 18 | STRING | NULLABLE | 未提供 | 手续费 · 账户 · 复用 <br>INFERRED |
| fee_charged | — | 0 | 13 | INTEGER | NULLABLE | 未提供 | 实际收取的手续费 <br>INFERRED |
| id | — | 0 | 1 | INTEGER | NULLABLE | 未提供 | 标识 <br>INFERRED |
| inclusion_fee_bid | — | 0 | 37 | INTEGER | NULLABLE | 未提供 | inclusion · 手续费 · bid（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| inclusion_fee_charged | — | 0 | 38 | INTEGER | NULLABLE | 未提供 | inclusion · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| inner_transaction_hash | — | 0 | 14 | STRING | NULLABLE | 未提供 | 内部 · 交易 · 哈希值 <br>INFERRED |
| ledger_bounds | — | 0 | 22 | STRING | NULLABLE | 未提供 | 账本 · bounds（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| ledger_sequence | — | 0 | 3 | INTEGER | NULLABLE | 未提供 | 账本序列号 <br>INFERRED |
| max_fee | — | 0 | 6 | INTEGER | NULLABLE | 未提供 | 最大 · 手续费 <br>INFERRED |
| memo | — | 0 | 10 | STRING | NULLABLE | 未提供 | 附言 <br>INFERRED |
| memo_type | — | 0 | 9 | STRING | NULLABLE | 未提供 | 附言 · 类型 <br>INFERRED |
| min_account_sequence | — | 0 | 23 | INTEGER | NULLABLE | 未提供 | 最小 · 账户 · 序号 <br>INFERRED |
| min_account_sequence_age | — | 0 | 24 | INTEGER | NULLABLE | 未提供 | 最小 · 账户 · 序号 · age（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| min_account_sequence_ledger_gap | — | 0 | 25 | INTEGER | NULLABLE | 未提供 | 最小 · 账户 · 序号 · 账本 · gap（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| new_max_fee | — | 0 | 16 | INTEGER | NULLABLE | 未提供 | new · 最大 · 手续费（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| non_refundable_resource_fee_charged | — | 0 | 40 | INTEGER | NULLABLE | 未提供 | non · refundable · 资源 · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| operation_count | — | 0 | 7 | INTEGER | NULLABLE | 未提供 | 操作 · 数量 <br>INFERRED |
| refundable_resource_fee_charged | — | 0 | 41 | INTEGER | NULLABLE | 未提供 | refundable · 资源 · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| rent_fee_charged | — | 0 | 42 | INTEGER | NULLABLE | 未提供 | rent · 手续费 · charged（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| resource_fee | — | 0 | 31 | INTEGER | NULLABLE | 未提供 | 资源 · 手续费 <br>INFERRED |
| resource_fee_refund | — | 0 | 39 | INTEGER | NULLABLE | 未提供 | 资源 · 手续费 · refund（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| soroban_resources_archived_entries | — | 0 | 45 | INTEGER | REPEATED | 未提供 | Soroban · resources · archived · entries（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| soroban_resources_disk_read_bytes | — | 0 | 44 | INTEGER | NULLABLE | 未提供 | Soroban · resources · disk · 读取 · 字节（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| soroban_resources_instructions | — | 0 | 32 | INTEGER | NULLABLE | 未提供 | Soroban · resources · 指令（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| soroban_resources_read_bytes | — | 0 | 33 | INTEGER | NULLABLE | 未提供 | Soroban · resources · 读取 · 字节（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| soroban_resources_write_bytes | — | 0 | 34 | INTEGER | NULLABLE | 未提供 | Soroban · resources · 写入 · 字节（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| successful | — | 0 | 12 | BOOLEAN | NULLABLE | 未提供 | `successful` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>UNKNOWN |
| time_bounds | — | 0 | 11 | STRING | NULLABLE | 未提供 | 时间 · bounds（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| transaction_hash | — | 0 | 2 | STRING | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |
| transaction_result_code | — | 0 | 36 | STRING | NULLABLE | 未提供 | 交易 · 结果 · 代码 <br>INFERRED |
| tx_envelope | — | 0 | 26 | STRING | NULLABLE | 未提供 | 交易 · 信封 <br>INFERRED |
| tx_fee_meta | — | 0 | 29 | STRING | NULLABLE | 未提供 | 交易 · 手续费 · meta（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| tx_meta | — | 0 | 28 | STRING | NULLABLE | 未提供 | 交易 · meta（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| tx_result | — | 0 | 27 | STRING | NULLABLE | 未提供 | 交易 · 结果 <br>INFERRED |
| tx_signers | — | 0 | 43 | STRING | REPEATED | 未提供 | 交易 · signers（STRING）；部分术语和业务口径待核验。 <br>INFERRED |

#### liquidity_pools

<!-- atlas-table "crypto-stellar.crypto_stellar_views.liquidity_pools" -->

`VIEW` · 粒度 包含 ledger_sequence 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 liquidity_pools partitioned by closed_at (day). Reads crypto_stellar.liquidity_pools_v2.。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| asset_a_amount | — | 0 | 10 | FLOAT | NULLABLE | 未提供 | 资产 · a · 金额（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| asset_a_code | — | 0 | 7 | STRING | NULLABLE | 未提供 | 资产 · a · 代码（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| asset_a_id | — | 0 | 9 | INTEGER | NULLABLE | 未提供 | 资产 · a · 标识（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| asset_a_issuer | — | 0 | 8 | STRING | NULLABLE | 未提供 | 资产 · a · 发行者（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| asset_a_type | — | 0 | 6 | STRING | NULLABLE | 未提供 | 资产 · a · 类型（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| asset_b_amount | — | 0 | 15 | FLOAT | NULLABLE | 未提供 | 资产 · b · 金额（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| asset_b_code | — | 0 | 12 | STRING | NULLABLE | 未提供 | 资产 · b · 代码（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| asset_b_id | — | 0 | 14 | INTEGER | NULLABLE | 未提供 | 资产 · b · 标识（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| asset_b_issuer | — | 0 | 13 | STRING | NULLABLE | 未提供 | 资产 · b · 发行者（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| asset_b_type | — | 0 | 11 | STRING | NULLABLE | 未提供 | 资产 · b · 类型（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| batch_id | — | 0 | 19 | STRING | NULLABLE | 未提供 | 批次 · 标识 <br>INFERRED |
| batch_insert_ts | — | 0 | 21 | TIMESTAMP | NULLABLE | 未提供 | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>INFERRED |
| batch_run_date | — | 0 | 20 | DATETIME | NULLABLE | 未提供 | 批任务运行日期 <br>INFERRED |
| closed_at | — | 0 | 22 | TIMESTAMP | NULLABLE | 未提供 | 关闭时间 <br>INFERRED |
| deleted | — | 0 | 18 | BOOLEAN | NULLABLE | 未提供 | `deleted` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>UNKNOWN |
| fee | — | 0 | 3 | INTEGER | NULLABLE | 未提供 | 手续费 <br>INFERRED |
| last_modified_ledger | — | 0 | 16 | INTEGER | NULLABLE | 未提供 | 最近一次 · modified · 账本（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| ledger_entry_change | — | 0 | 17 | INTEGER | NULLABLE | 未提供 | 账本 · 条目 · 变动 <br>INFERRED |
| ledger_sequence | — | 0 | 23 | INTEGER | NULLABLE | 未提供 | 账本序列号 <br>INFERRED |
| liquidity_pool_id | — | 0 | 1 | STRING | NULLABLE | 未提供 | 流动性 · 资金池 · 标识 <br>INFERRED |
| liquidity_pool_id_strkey | — | 0 | 24 | STRING | NULLABLE | 未提供 | 流动性 · 资金池 · 标识 · strkey（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| pool_share_count | — | 0 | 5 | FLOAT | NULLABLE | 未提供 | 资金池 · share · 数量（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| trustline_count | — | 0 | 4 | INTEGER | NULLABLE | 未提供 | 信任线 · 数量 <br>INFERRED |
| type | — | 0 | 2 | STRING | NULLABLE | 未提供 | 类型 <br>INFERRED |

#### offers

<!-- atlas-table "crypto-stellar.crypto_stellar_views.offers" -->

`VIEW` · 粒度 包含 ledger_sequence 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 offers partitioned by closed_at (day). Reads crypto_stellar.offers_v2.。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| amount | — | 0 | 11 | FLOAT | NULLABLE | 未提供 | 金额 <br>INFERRED |
| batch_id | — | 0 | 20 | STRING | NULLABLE | 未提供 | 批次 · 标识 <br>INFERRED |
| batch_insert_ts | — | 0 | 22 | TIMESTAMP | NULLABLE | 未提供 | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>INFERRED |
| batch_run_date | — | 0 | 21 | DATETIME | NULLABLE | 未提供 | 批任务运行日期 <br>INFERRED |
| buying_asset_code | — | 0 | 8 | STRING | NULLABLE | 未提供 | 买入 · 资产 · 代码 <br>INFERRED |
| buying_asset_id | — | 0 | 10 | INTEGER | NULLABLE | 未提供 | 买入 · 资产 · 标识 <br>INFERRED |
| buying_asset_issuer | — | 0 | 9 | STRING | NULLABLE | 未提供 | 买入 · 资产 · 发行者 <br>INFERRED |
| buying_asset_type | — | 0 | 7 | STRING | NULLABLE | 未提供 | 买入 · 资产 · 类型 <br>INFERRED |
| closed_at | — | 0 | 23 | TIMESTAMP | NULLABLE | 未提供 | 关闭时间 <br>INFERRED |
| deleted | — | 0 | 18 | BOOLEAN | NULLABLE | 未提供 | `deleted` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>UNKNOWN |
| flags | — | 0 | 15 | INTEGER | NULLABLE | 未提供 | 标志位 <br>INFERRED |
| last_modified_ledger | — | 0 | 16 | INTEGER | NULLABLE | 未提供 | 最近一次 · modified · 账本（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| ledger_entry_change | — | 0 | 17 | INTEGER | NULLABLE | 未提供 | 账本 · 条目 · 变动 <br>INFERRED |
| ledger_sequence | — | 0 | 24 | INTEGER | NULLABLE | 未提供 | 账本序列号 <br>INFERRED |
| offer_id | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 委托单 · 标识 <br>INFERRED |
| price | — | 0 | 14 | FLOAT | NULLABLE | 未提供 | 价格 <br>INFERRED |
| priced | — | 0 | 13 | INTEGER | NULLABLE | 未提供 | `priced` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| pricen | — | 0 | 12 | INTEGER | NULLABLE | 未提供 | `pricen` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| seller_id | — | 0 | 1 | STRING | NULLABLE | 未提供 | 卖方 · 标识 <br>INFERRED |
| selling_asset_code | — | 0 | 4 | STRING | NULLABLE | 未提供 | 卖出 · 资产 · 代码 <br>INFERRED |
| selling_asset_id | — | 0 | 6 | INTEGER | NULLABLE | 未提供 | 卖出 · 资产 · 标识 <br>INFERRED |
| selling_asset_issuer | — | 0 | 5 | STRING | NULLABLE | 未提供 | 卖出 · 资产 · 发行者 <br>INFERRED |
| selling_asset_type | — | 0 | 3 | STRING | NULLABLE | 未提供 | 卖出 · 资产 · 类型 <br>INFERRED |
| sponsor | — | 0 | 19 | STRING | NULLABLE | 未提供 | 赞助账户 <br>INFERRED |

#### restored_key

<!-- atlas-table "crypto-stellar.crypto_stellar_views.restored_key" -->

`VIEW` · 粒度 包含 ledger_sequence 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 restored_key partitioned by closed_at (day). Reads crypto_stellar.restored_key_v2.。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| batch_id | — | 0 | 1 | STRING | NULLABLE | 未提供 | 批次 · 标识 <br>INFERRED |
| batch_insert_ts | — | 0 | 2 | TIMESTAMP | NULLABLE | 未提供 | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>INFERRED |
| batch_run_date | — | 0 | 3 | DATETIME | NULLABLE | 未提供 | 批任务运行日期 <br>INFERRED |
| closed_at | — | 0 | 4 | TIMESTAMP | NULLABLE | 未提供 | 关闭时间 <br>INFERRED |
| last_modified_ledger | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 最近一次 · modified · 账本（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| ledger_entry_type | — | 0 | 6 | STRING | NULLABLE | 未提供 | 账本 · 条目 · 类型 <br>INFERRED |
| ledger_key_hash | — | 0 | 7 | STRING | NULLABLE | 未提供 | 账本 · 键 · 哈希值 <br>INFERRED |
| ledger_sequence | — | 0 | 8 | INTEGER | NULLABLE | 未提供 | 账本序列号 <br>INFERRED |

#### token_transfers_raw

<!-- atlas-table "crypto-stellar.crypto_stellar_views.token_transfers_raw" -->

`VIEW` · 粒度 包含 ledger_sequence、operation_id、transaction_hash 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 token_transfers_raw partitioned by closed_at (day). Reads crypto_stellar.token_transfers_raw_v2.。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| amount | — | 0 | 11 | FLOAT | NULLABLE | 未提供 | 金额 <br>INFERRED |
| amount_raw | — | 0 | 12 | STRING | NULLABLE | 未提供 | 金额 · 原始 <br>INFERRED |
| asset | — | 0 | 7 | STRING | NULLABLE | 未提供 | 资产 <br>INFERRED |
| asset_code | — | 0 | 9 | STRING | NULLABLE | 未提供 | 资产 · 代码 <br>INFERRED |
| asset_issuer | — | 0 | 10 | STRING | NULLABLE | 未提供 | 资产 · 发行者 <br>INFERRED |
| asset_type | — | 0 | 8 | STRING | NULLABLE | 未提供 | 资产 · 类型 <br>INFERRED |
| batch_id | — | 0 | 18 | STRING | NULLABLE | 未提供 | 批次 · 标识 <br>INFERRED |
| batch_insert_ts | — | 0 | 20 | TIMESTAMP | NULLABLE | 未提供 | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>INFERRED |
| batch_run_date | — | 0 | 19 | DATETIME | NULLABLE | 未提供 | 批任务运行日期 <br>INFERRED |
| closed_at | — | 0 | 15 | TIMESTAMP | NULLABLE | 未提供 | 关闭时间 <br>INFERRED |
| contract_id | — | 0 | 13 | STRING | NULLABLE | 未提供 | 合约标识 <br>INFERRED |
| event_topic | — | 0 | 4 | STRING | NULLABLE | 未提供 | 事件 · 主题 <br>INFERRED |
| from | — | 0 | 5 | STRING | NULLABLE | 未提供 | 发出方 <br>INFERRED |
| ledger_sequence | — | 0 | 14 | INTEGER | NULLABLE | 未提供 | 账本序列号 <br>INFERRED |
| operation_id | — | 0 | 3 | INTEGER | NULLABLE | 未提供 | 操作 · 标识 <br>INFERRED |
| to | — | 0 | 6 | STRING | NULLABLE | 未提供 | 接收方 <br>INFERRED |
| to_muxed | — | 0 | 16 | STRING | NULLABLE | 未提供 | 接收方 · 复用 <br>INFERRED |
| to_muxed_id | — | 0 | 17 | STRING | NULLABLE | 未提供 | 接收方 · 复用 · 标识 <br>INFERRED |
| transaction_hash | — | 0 | 1 | STRING | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |
| transaction_id | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 交易 · 标识 <br>INFERRED |

#### trust_lines

<!-- atlas-table "crypto-stellar.crypto_stellar_views.trust_lines" -->

`VIEW` · 粒度 包含 ledger_sequence、account_id 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 trust_lines partitioned by closed_at (day). Reads crypto_stellar.trust_lines_v2.。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| account_id | — | 0 | 2 | STRING | NULLABLE | 未提供 | 账户 · 标识 <br>INFERRED |
| asset_code | — | 0 | 5 | STRING | NULLABLE | 未提供 | 资产 · 代码 <br>INFERRED |
| asset_id | — | 0 | 6 | INTEGER | NULLABLE | 未提供 | 资产 · 标识 <br>INFERRED |
| asset_issuer | — | 0 | 4 | STRING | NULLABLE | 未提供 | 资产 · 发行者 <br>INFERRED |
| asset_type | — | 0 | 3 | STRING | NULLABLE | 未提供 | 资产 · 类型 <br>INFERRED |
| balance | — | 0 | 8 | FLOAT | NULLABLE | 未提供 | 余额 <br>INFERRED |
| batch_id | — | 0 | 16 | STRING | NULLABLE | 未提供 | 批次 · 标识 <br>INFERRED |
| batch_insert_ts | — | 0 | 18 | TIMESTAMP | NULLABLE | 未提供 | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>INFERRED |
| batch_run_date | — | 0 | 17 | DATETIME | NULLABLE | 未提供 | 批任务运行日期 <br>INFERRED |
| buying_liabilities | — | 0 | 10 | FLOAT | NULLABLE | 未提供 | 买入 · liabilities（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| closed_at | — | 0 | 20 | TIMESTAMP | NULLABLE | 未提供 | 关闭时间 <br>INFERRED |
| deleted | — | 0 | 15 | BOOLEAN | NULLABLE | 未提供 | `deleted` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>UNKNOWN |
| flags | — | 0 | 12 | INTEGER | NULLABLE | 未提供 | 标志位 <br>INFERRED |
| last_modified_ledger | — | 0 | 13 | INTEGER | NULLABLE | 未提供 | 最近一次 · modified · 账本（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| ledger_entry_change | — | 0 | 14 | INTEGER | NULLABLE | 未提供 | 账本 · 条目 · 变动 <br>INFERRED |
| ledger_key | — | 0 | 1 | STRING | NULLABLE | 未提供 | 账本键 <br>INFERRED |
| ledger_sequence | — | 0 | 21 | INTEGER | NULLABLE | 未提供 | 账本序列号 <br>INFERRED |
| liquidity_pool_id | — | 0 | 7 | STRING | NULLABLE | 未提供 | 流动性 · 资金池 · 标识 <br>INFERRED |
| liquidity_pool_id_strkey | — | 0 | 22 | STRING | NULLABLE | 未提供 | 流动性 · 资金池 · 标识 · strkey（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| selling_liabilities | — | 0 | 11 | FLOAT | NULLABLE | 未提供 | 卖出 · liabilities（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| sponsor | — | 0 | 19 | STRING | NULLABLE | 未提供 | 赞助账户 <br>INFERRED |
| trust_line_limit | — | 0 | 9 | INTEGER | NULLABLE | 未提供 | trust · line · 上限（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |

#### ttl

<!-- atlas-table "crypto-stellar.crypto_stellar_views.ttl" -->

`VIEW` · 粒度 包含 ledger_sequence 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 ttl partitioned by closed_at (day). Reads crypto_stellar.ttl_v2.。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| batch_id | — | 0 | 6 | STRING | NULLABLE | 未提供 | 批次 · 标识 <br>INFERRED |
| batch_insert_ts | — | 0 | 8 | TIMESTAMP | NULLABLE | 未提供 | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>INFERRED |
| batch_run_date | — | 0 | 7 | DATETIME | NULLABLE | 未提供 | 批任务运行日期 <br>INFERRED |
| closed_at | — | 0 | 9 | TIMESTAMP | NULLABLE | 未提供 | 关闭时间 <br>INFERRED |
| deleted | — | 0 | 5 | BOOLEAN | NULLABLE | 未提供 | `deleted` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>UNKNOWN |
| key_hash | — | 0 | 1 | STRING | NULLABLE | 未提供 | 键 · 哈希值 <br>INFERRED |
| last_modified_ledger | — | 0 | 3 | INTEGER | NULLABLE | 未提供 | 最近一次 · modified · 账本（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| ledger_entry_change | — | 0 | 4 | INTEGER | NULLABLE | 未提供 | 账本 · 条目 · 变动 <br>INFERRED |
| ledger_sequence | — | 0 | 10 | INTEGER | NULLABLE | 未提供 | 账本序列号 <br>INFERRED |
| live_until_ledger_seq | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | live · until · 账本 · seq（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |

### crypto-stellar.snapshots

<!-- atlas-dataset crypto-stellar.snapshots 9 167 167 -->

**Mainnet / mainnet** · THIRD_PARTY · UNKNOWN · ACCESSIBLE

采集于 2026-11-26T11:46:54+00:00。位置 US。覆盖范围 —。

用途与来源说明 —。 [发现来源](https://bigquery.googleapis.com/bigquery/v2/projects/crypto-stellar/datasets/snapshots)

分类依据 Stellar Development Foundation Hubble 项目；Atlas 架构分类；侧链或执行子网按已采集范围标注；仅据 API 可访问性、结构与修订时间，生命周期待确认；公开目录上下文与数据集命名；未单列网络的链历史数据默认主网；项目所有者与发现来源。

[逻辑 ER 图源](../../diagrams/er/crypto-stellar.snapshots.mmd) · 已采集 9 表、167 字段路径。

#### accounts_snapshot

<!-- atlas-table "crypto-stellar.snapshots.accounts_snapshot" -->

`TABLE` · 粒度 包含 ledger_sequence、account_id 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 This table captures historical snapshots of accounts data from the Stellar network. The `valid_from` and `valid_to` timestamps help in identifying when each account record was active.。

分区 TIME_UNIT_COLUMN / valid_to / MONTH。 分区过滤 —。 聚簇 account_id。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| account_id | — | 0 | 1 | STRING | NULLABLE | The unique identifier of the account. | 账户 · 标识 <br>PUBLISHER_METADATA |
| airflow_start_ts | — | 0 | 27 | STRING | NULLABLE | The timestamp when the airflow job starts. The airflow job writes data to the<br>bigquery tables. This can be used to know if data was added as backfill. Example; When close_date is old, however airflow_start_ts is recent. | `airflow_start_ts` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| balance | — | 0 | 2 | FLOAT | NULLABLE | The number of units of XLM held by the account<br><br>- Required Field<br><br>#### Notes:<br><br>The `accounts` table only reports monetary balances for XLM. Any other asset class is reported in the `trust_lines` table. | 余额 <br>PUBLISHER_METADATA |
| batch_id | — | 0 | 22 | STRING | NULLABLE | String representation of the run id for a given DAG in Airflow. Takes the form of "scheduled__&lt;batch_end_date&gt;-&lt;dag_alias&gt;". Batch ids are unique to the batch and help with monitoring and rerun capabilities | 批次 · 标识 <br>PUBLISHER_METADATA |
| batch_insert_ts | — | 0 | 26 | TIMESTAMP | NULLABLE | The timestamp in UTC when a batch of records was inserted into the database. This field can help identify if a batch executed in real time or as part of a backfill. The timestamp should not be used during ad hoc analysis and is useful for data engineering purposes. | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| batch_run_date | — | 0 | 23 | DATETIME | NULLABLE | The start date for the batch interval. When taken with the date in the batch_id, the date represents the interval of ledgers processed. The batch run date can be seen as a proxy of closed_at for a ledger. | 批任务运行日期 <br>PUBLISHER_METADATA |
| buying_liabilities | — | 0 | 3 | FLOAT | NULLABLE | The sum of all buy offers owned by this account for XLM only<br><br>- Required Field<br><br>#### Notes:<br><br>The `accounts` table only reports monetary balances for XLM. Any other asset class is reported in the `trust_lines` table. For buy offers, the account must hold the amount of asset to complete the transaction | 买入 · liabilities（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| closed_at | — | 0 | 24 | TIMESTAMP | NULLABLE | Timestamp in UTC when this ledger closed and committed to the network. Ledgers are expected to close ~every 5 seconds | 关闭时间 <br>PUBLISHER_METADATA |
| closed_at_ms | — | 0 | 30 | TIMESTAMP | NULLABLE | 未提供 | 已关闭 · 发生时间 · 毫秒 <br>INFERRED |
| deleted | — | 0 | 16 | BOOLEAN | NULLABLE | Indicates whether the ledger entry (account, claimable balance, trust line, offer, liquidity pool) has been deleted or not. Once an entry is deleted, it cannot be recovered.<br><br>All state tables maintain history for deleted ledger entries.<br><br>- Required Field | `deleted` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| flags | — | 0 | 8 | INTEGER | NULLABLE | Denotes the enabling and disabling of certain asset issuer privileges.<br><br>- Required Field<br><br>#### Notes:<br><br>Flags are set on the issuer accounts for an asset. When user accounts trust an asset, the flags applied to the asset originate from this account. Depending on the state table, flags can have various meanings.<br><br>#### `accounts` and `claimable_balances`:<br><br>&#124; Flag    &#124; Meaning                &#124;<br>&#124;----------&#124;----------------------------&#124;<br>&#124; 0        &#124; None - Default             &#124;<br>&#124; 1        &#124; Auth Required (all trustlines by default are untrusted and require manual trust established)            &#124;<br>&#124; 2        &#124; Auth Revocable (allows trustlines to be revoked if account no longer trusts asset) &#124;<br>&#124; 4        &#124; Auth Immutable (all auth flags are read only when set)         &#124;<br>&#124; 8        &#124; Auth Clawback Enabled (asset can be clawed back from the user) &#124; | 标志位 <br>PUBLISHER_METADATA |
| home_domain | — | 0 | 9 | STRING | NULLABLE | URL of home domain linked to wallet | `home_domain` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| inflation_destination | — | 0 | 7 | STRING | NULLABLE | Deprecated: The account address to receive an inflation payment when they are disbursed on the network.<br><br>#### Notes:<br><br>Inflation was discontinued in 2019 by validator vote. | inflation · 目标（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| last_modified_ledger | — | 0 | 14 | INTEGER | NULLABLE | The ledger sequence number when the ledger entry was last modified. Deletions do not count as a modification and will report the prior modification sequence number<br><br>- Natural Key<br>- Cluster Field<br>- Required Field<br><br>#### Notes:<br><br>As an example, if an account updates a signer's weight at sequence 1234 and then decides to delete the signer at 2345, the deleted record will still have a modified sequence of 1234. The `last_modified_ledger` **is not** a proxy for entry deletion time and should not be used in such a manner. Deletion times can be approximated with `batch_run_date`. | 最近一次 · modified · 账本（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| ledger_entry_change | — | 0 | 15 | INTEGER | NULLABLE | Code that describes the ledger entry change type that was applied to the ledger entry.<br><br>- Required Field<br><br>#### Notes:<br><br>Not every ledger entry can be updated, some are only created or deleted. Pay attention to types that are not valid for certain ledger entries.<br><br>&#124; Value &#124; Description          &#124; **Not** Valid For  &#124;<br>&#124; ----- &#124; -------------------- &#124; ------------------ &#124;<br>&#124; 0     &#124; Ledger Entry Created &#124;                    &#124;<br>&#124; 1     &#124; Ledger Entry Updated &#124; claimable balances &#124;<br>&#124; 2     &#124; Ledger Entry Deleted &#124;                    &#124; | 账本 · 条目 · 变动 <br>PUBLISHER_METADATA |
| ledger_sequence | — | 0 | 25 | INTEGER | NULLABLE | The sequence number of this ledger. It represents the order of the ledger within the Stellar blockchain. Each ledger has a unique sequence number that increments with every new ledger, ensuring that ledgers are processed in the correct order.<br><br>- Cluster Field<br>- Required Field | 账本序列号 <br>PUBLISHER_METADATA |
| master_weight | — | 0 | 10 | INTEGER | NULLABLE | The weight of the master key, which is the private key for this account. If a master key is '0', the account is locked and cannot be used.<br><br>- Required Field<br><br>&#124; Accepted Values        &#124;<br>&#124; ---------------------- &#124;<br>&#124; Integers from 1 to 255 &#124; | master · 权重（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| num_sponsored | — | 0 | 18 | INTEGER | NULLABLE | The number of reserves sponsored for this account (meaning another account is paying for the minimum balance). Sponsored entries do not incur any reserve requirement on the account that owns the entry.<br><br>#### Notes:<br><br>Defaults to 0<br>Accounts, offers, trustlines, data and signers can be optionally sponsored. Claimable Balances must be sponsored. See more information on sponsorship &#91;here&#93;(https://developers.stellar.org/docs/encyclopedia/sponsored-reserves). | 数量或编号 · 受赞助 <br>PUBLISHER_METADATA |
| num_sponsoring | — | 0 | 19 | INTEGER | NULLABLE | The number of reserves sponsored by this account. Entries sponsored by this account incur a reserve requirement.<br><br>#### Notes:<br><br>Defaults to 0<br>Accounts, offers, trustlines, data and signers can be optionally sponsored. Claimable Balances must be sponsored. See more information on sponsorship &#91;here&#93;(https://developers.stellar.org/docs/encyclopedia/sponsored-reserves). | 数量或编号 · 赞助中的 <br>PUBLISHER_METADATA |
| num_subentries | — | 0 | 6 | INTEGER | NULLABLE | The total number of ledger entries connected to this account. Ledger entries include: trustlines, offers, signers, and data entries. (Claimable balances are counted under sponsoring entries, not subentries). Any newly created trustline, offer, signer or data entry will increase the number of subentries by 1. Accounts may have up to 1,000 subentries<br><br>- Required Field<br><br>#### Notes:<br><br>Each entry on a ledger takes up space, which is expensive to store on the blockchain. For each entry, an account is required to hold a &#91;minimum XLM balance&#93;(https://developers.stellar.org/docs/fundamentals-and-concepts/lumens#minimum-balance). The reserve is calculated by (2 + num_subentries - num_sponsoring + num_sponsored) * 0.5XLM | 数量或编号 · subentries（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| selling_liabilities | — | 0 | 4 | FLOAT | NULLABLE | The sum of all sell offers owned by this account for XLM only<br><br>- Required Field<br><br>#### Notes:<br><br>The `accounts` table only reports monetary balances for XLM. Any other asset class is reported in the `trust_lines` table. | 卖出 · liabilities（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| sequence_ledger | — | 0 | 20 | INTEGER | NULLABLE | The unsigned 32-bit ledger number of the sequence number's age.<br><br>#### Notes:<br><br>Reflects the last time an account touched its sequence number. Note that even if the Bump Sequence operation has no effect, eg it does not increase the sequence number, it still counts as a "touch" | 序列号相关账本 <br>PUBLISHER_METADATA |
| sequence_number | — | 0 | 5 | INTEGER | NULLABLE | The account's current sequence number. The sequence number controls operations applied to an account. Operations must submit a unique sequence number that is incremented by 1 in order to apply the operation to the account so that account changes will not collide within a ledger.<br><br>- Natural Key<br>- Required Field | 序列编号 <br>PUBLISHER_METADATA |
| sequence_time | — | 0 | 21 | TIMESTAMP | NULLABLE | The UNIX timestamp of the sequence number's age.<br><br>#### Notes:<br><br>Reflects the last time an account touched its sequence number. Note that even if the Bump Sequence operation has no effect, eg it does not increase the sequence number, it still counts as a "touch" | 序号 · 时间 <br>PUBLISHER_METADATA |
| sponsor | — | 0 | 17 | STRING | NULLABLE | The account address of the sponsor who is paying the reserves for this ledger entry.<br><br>The following ledger entry types can be sponsored:<br><br>- accounts<br>- account signers<br>- claimable balances<br>- trust lines<br><br>#### Notes:<br><br>Sponsors of claimable balances are the accounts that created the balance. | 赞助账户 <br>PUBLISHER_METADATA |
| threshold_high | — | 0 | 13 | INTEGER | NULLABLE | The sum of the weight of all signatures that sign a transaction for the high threshold operation. The weight must exceed the set threshold for the operation to succeed.<br><br>- Required Field<br><br>#### Notes:<br><br>Each operation falls under a specific threshold category: low, medium or high. Thresholds define the level of privilege an operation needs in order to succeed (this is a security measure)<br><br>&#124; Security &#124; Operations                                                                   &#124;<br>&#124; -------- &#124; ---------------------------------------------------------------------------- &#124;<br>&#124; Low      &#124; Allow Trust, Set Trust Line Flags, Bump Sequence and Claim Claimable Balance &#124;<br>&#124; Medium   &#124; Everything Else                                                              &#124;<br>&#124; High     &#124; Account Merge, Set Options                                                   &#124; | 阈值 · 高 <br>PUBLISHER_METADATA |
| threshold_low | — | 0 | 11 | INTEGER | NULLABLE | The sum of the weight of all signatures that sign a transaction for the low threshold operation. The weight must exceed the set threshold for the operation to succeed.<br><br>- Required Field<br><br>#### Notes:<br><br>Each operation falls under a specific threshold category: low, medium or high. Thresholds define the level of privilege an operation needs in order to succeed (this is a security measure)<br><br>&#124; Security &#124; Operations                                                                   &#124;<br>&#124; -------- &#124; ---------------------------------------------------------------------------- &#124;<br>&#124; Low      &#124; Allow Trust, Set Trust Line Flags, Bump Sequence and Claim Claimable Balance &#124;<br>&#124; Medium   &#124; Everything Else                                                              &#124;<br>&#124; High     &#124; Account Merge, Set Options                                                   &#124; | 阈值 · 低 <br>PUBLISHER_METADATA |
| threshold_medium | — | 0 | 12 | INTEGER | NULLABLE | The sum of the weight of all signatures that sign a transaction for the medium threshold operation. The weight must exceed the set threshold for the operation to succeed.<br><br>- Required Field<br><br>#### Notes:<br><br>Each operation falls under a specific threshold category: low, medium or high. Thresholds define the level of privilege an operation needs in order to succeed (this is a security measure)<br><br>&#124; Security &#124; Operations                                                                   &#124;<br>&#124; -------- &#124; ---------------------------------------------------------------------------- &#124;<br>&#124; Low      &#124; Allow Trust, Set Trust Line Flags, Bump Sequence and Claim Claimable Balance &#124;<br>&#124; Medium   &#124; Everything Else                                                              &#124;<br>&#124; High     &#124; Account Merge, Set Options                                                   &#124; | 阈值 · 中 <br>PUBLISHER_METADATA |
| valid_from | — | 0 | 28 | TIMESTAMP | NULLABLE | The timestamp when this snapshot row was first inserted and became effective. This helps in tracking changes over time. | valid · 发出方（TIMESTAMP）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| valid_to | — | 0 | 29 | TIMESTAMP | NULLABLE | The timestamp when this row is no longer valid. If `null`, the setting is currently active. | valid · 接收方（TIMESTAMP）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |

#### contract_data_snapshot

<!-- atlas-table "crypto-stellar.snapshots.contract_data_snapshot" -->

`TABLE` · 粒度 包含 ledger_sequence 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 This table captures historical snapshots of contract data from the Stellar network. The `valid_from` and `valid_to` timestamps help in identifying when each contract data record was active.。

分区 TIME_UNIT_COLUMN / valid_to / MONTH。 分区过滤 —。 聚簇 contract_id, ledger_key_hash。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| airflow_start_ts | — | 0 | 23 | STRING | NULLABLE | The timestamp when the airflow job starts. The airflow job writes data to the<br>bigquery tables. This can be used to know if data was added as backfill. Example; When close_date is old, however airflow_start_ts is recent. | `airflow_start_ts` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| asset_code | — | 0 | 4 | STRING | NULLABLE | The 4 or 12 character code representation of the asset on the network.<br><br>#### Notes:<br><br>Asset codes have no guarantees of uniqueness. The combination of asset code, issuer and type represents a distinct asset.<br><br>For contract tokens, `asset_code` is resolved via `int_asset_metadata` (defined in `stellar-dbt-public`), which coalesces the asset_code from SAC transfer events with the SEP-41 `symbol` from contract storage metadata. The value is null when a contract publishes neither a SAC asset_code nor a SEP-41 `symbol`; recognized assets are enriched upstream in the `recognized_assets` seed, so a null `asset_code` on a contract-token row means the contract publishes no on-chain identifying metadata. | 资产 · 代码 <br>PUBLISHER_METADATA |
| asset_issuer | — | 0 | 5 | STRING | NULLABLE | The account address of the original asset issuer that created the asset. | 资产 · 发行者 <br>PUBLISHER_METADATA |
| asset_type | — | 0 | 6 | STRING | NULLABLE | The identifier for type of asset code, can be an alphanumeric with 4 characters, 12 characters or the native asset to the network, XLM.<br><br>- Required Field<br><br>#### Notes:<br><br>XLM is the native asset to the network. XLM has no asset code or issuer representation and will instead be displayed with an asset type of 'native' | 资产 · 类型 <br>PUBLISHER_METADATA |
| balance | — | 0 | 8 | STRING | NULLABLE | The number of units of XLM held by the account<br><br>- Required Field<br><br>#### Notes:<br><br>The `accounts` table only reports monetary balances for XLM. Any other asset class is reported in the `trust_lines` table. | 余额 <br>PUBLISHER_METADATA |
| balance_holder | — | 0 | 7 | STRING | NULLABLE | The address/account that holds the balance of the asset in contract data | 余额 · holder（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| batch_id | — | 0 | 20 | STRING | NULLABLE | String representation of the run id for a given DAG in Airflow. Takes the form of "scheduled__&lt;batch_end_date&gt;-&lt;dag_alias&gt;". Batch ids are unique to the batch and help with monitoring and rerun capabilities | 批次 · 标识 <br>PUBLISHER_METADATA |
| batch_insert_ts | — | 0 | 22 | TIMESTAMP | NULLABLE | The timestamp in UTC when a batch of records was inserted into the database. This field can help identify if a batch executed in real time or as part of a backfill. The timestamp should not be used during ad hoc analysis and is useful for data engineering purposes. | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| batch_run_date | — | 0 | 21 | DATETIME | NULLABLE | The start date for the batch interval. When taken with the date in the batch_id, the date represents the interval of ledgers processed. The batch run date can be seen as a proxy of closed_at for a ledger. | 批任务运行日期 <br>PUBLISHER_METADATA |
| closed_at | — | 0 | 18 | TIMESTAMP | NULLABLE | Timestamp in UTC when this ledger closed and committed to the network. Ledgers are expected to close ~every 5 seconds | 关闭时间 <br>PUBLISHER_METADATA |
| closed_at_ms | — | 0 | 26 | TIMESTAMP | NULLABLE | 未提供 | 已关闭 · 发生时间 · 毫秒 <br>INFERRED |
| contract_data_xdr | — | 0 | 17 | STRING | NULLABLE | The XDR (External Data Representation) encoding of the contract data. XDR is a standard format used to serialize and deserialize data, ensuring interoperability across different systems. This field contains the raw, serialized contract data in XDR format. | 合约 · 数据 · XDR 编码 <br>PUBLISHER_METADATA |
| contract_durability | — | 0 | 3 | STRING | NULLABLE | Contract can either be temporary or persistent | 合约 · 持久性类别 <br>PUBLISHER_METADATA |
| contract_id | — | 0 | 1 | STRING | NULLABLE | Soroban contract id | 合约标识 <br>PUBLISHER_METADATA |
| contract_key_type | — | 0 | 2 | STRING | NULLABLE | Contract key type which is an ScVal that can have the following values<br><br>&#124; Type                                  &#124;<br>&#124; ------------------------------------- &#124;<br>&#124; ScValTypeScvContractInstance          &#124;<br>&#124; ScValTypeScvLedgerKeyContractInstance &#124;<br>&#124; ScValTypeScvLedgerKeyNonce            &#124; | 合约 · 键 · 类型 <br>PUBLISHER_METADATA |
| deleted | — | 0 | 19 | BOOLEAN | NULLABLE | Indicates whether the ledger entry (account, claimable balance, trust line, offer, liquidity pool) has been deleted or not. Once an entry is deleted, it cannot be recovered.<br><br>All state tables maintain history for deleted ledger entries.<br><br>- Required Field | `deleted` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| key | — | 0 | 13 | JSON | NULLABLE | The encoded key used to identify a specific piece of contract data. The encoded key has two components (type and value) where type describes the data type and the value describes the encoded value of the data type for the contract data. | 键 <br>PUBLISHER_METADATA |
| key_decoded | — | 0 | 14 | JSON | NULLABLE | The human-readable or decoded version of the key. This provides an understandable format of the key, making it easier to interpret and use in analysis. | 键 · 已解码 <br>PUBLISHER_METADATA |
| last_modified_ledger | — | 0 | 9 | INTEGER | NULLABLE | The ledger sequence number when the ledger entry was last modified. Deletions do not count as a modification and will report the prior modification sequence number<br><br>- Natural Key<br>- Cluster Field<br>- Required Field<br><br>#### Notes:<br><br>As an example, if an account updates a signer's weight at sequence 1234 and then decides to delete the signer at 2345, the deleted record will still have a modified sequence of 1234. The `last_modified_ledger` **is not** a proxy for entry deletion time and should not be used in such a manner. Deletion times can be approximated with `batch_run_date`. | 最近一次 · modified · 账本（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| ledger_entry_change | — | 0 | 10 | INTEGER | NULLABLE | Code that describes the ledger entry change type that was applied to the ledger entry.<br><br>- Required Field<br><br>#### Notes:<br><br>Not every ledger entry can be updated, some are only created or deleted. Pay attention to types that are not valid for certain ledger entries.<br><br>&#124; Value &#124; Description          &#124; **Not** Valid For  &#124;<br>&#124; ----- &#124; -------------------- &#124; ------------------ &#124;<br>&#124; 0     &#124; Ledger Entry Created &#124;                    &#124;<br>&#124; 1     &#124; Ledger Entry Updated &#124; claimable balances &#124;<br>&#124; 2     &#124; Ledger Entry Deleted &#124;                    &#124; | 账本 · 条目 · 变动 <br>PUBLISHER_METADATA |
| ledger_key_hash | — | 0 | 12 | STRING | NULLABLE | Hash of the ledgerKey which is a subset of the ledgerEntry. The subset of ledgerEntry fields depends on ledgerEntryType. | 账本 · 键 · 哈希值 <br>PUBLISHER_METADATA |
| ledger_sequence | — | 0 | 11 | INTEGER | NULLABLE | The sequence number of this ledger. It represents the order of the ledger within the Stellar blockchain. Each ledger has a unique sequence number that increments with every new ledger, ensuring that ledgers are processed in the correct order.<br><br>- Cluster Field<br>- Required Field | 账本序列号 <br>PUBLISHER_METADATA |
| val | — | 0 | 15 | JSON | NULLABLE | The encoded value associated with the key in the contract data. The encoded val has two components (type and value) where type describes the data type and the value describes the encoded value of the data type for the contract data. | `val` 字段（JSON，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| val_decoded | — | 0 | 16 | JSON | NULLABLE | The human-readable or decoded version of the value. This provides a clear and understandable representation of the value, making it easier to interpret and use in analysis. | val · 已解码（JSON）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| valid_from | — | 0 | 24 | TIMESTAMP | NULLABLE | The timestamp when this snapshot row was first inserted and became effective. This helps in tracking changes over time. | valid · 发出方（TIMESTAMP）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| valid_to | — | 0 | 25 | TIMESTAMP | NULLABLE | The timestamp when this row is no longer valid. If `null`, the setting is currently active. | valid · 接收方（TIMESTAMP）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |

#### evicted_keys_snapshot

<!-- atlas-table "crypto-stellar.snapshots.evicted_keys_snapshot" -->

`TABLE` · 粒度 包含 ledger_sequence 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 This table captures historical snapshots of evicted keys data from the Stellar network. The valid_from and valid_to timestamps help in identifying when each ledger key was evicted.。

分区 TIME_UNIT_COLUMN / valid_to / MONTH。 分区过滤 —。 聚簇 ledger_key_hash。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| closed_at | — | 0 | 2 | TIMESTAMP | NULLABLE | Timestamp in UTC when this ledger closed and committed to the network. Ledgers are expected to close ~every 5 seconds | 关闭时间 <br>PUBLISHER_METADATA |
| is_evicted | — | 0 | 3 | BOOLEAN | NULLABLE | Status flag indicates whether an entry is evicted or not. false signifies key has been restored. | 是否 · evicted（BOOLEAN）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| ledger_key_hash | — | 0 | 1 | STRING | NULLABLE | Hash of the ledgerKey which is a subset of the ledgerEntry. The subset of ledgerEntry fields depends on ledgerEntryType. | 账本 · 键 · 哈希值 <br>PUBLISHER_METADATA |
| ledger_sequence | — | 0 | 4 | INTEGER | NULLABLE | The sequence number of this ledger. It represents the order of the ledger within the Stellar blockchain. Each ledger has a unique sequence number that increments with every new ledger, ensuring that ledgers are processed in the correct order.<br><br>- Cluster Field<br>- Required Field | 账本序列号 <br>PUBLISHER_METADATA |
| valid_from | — | 0 | 5 | TIMESTAMP | NULLABLE | The timestamp when this snapshot row was first inserted and became effective. This helps in tracking changes over time. | valid · 发出方（TIMESTAMP）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| valid_to | — | 0 | 6 | TIMESTAMP | NULLABLE | The timestamp when this row is no longer valid. If `null`, the setting is currently active. | valid · 接收方（TIMESTAMP）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |

#### liquidity_pools_snapshot

<!-- atlas-table "crypto-stellar.snapshots.liquidity_pools_snapshot" -->

`TABLE` · 粒度 包含 ledger_sequence 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 This table captures historical snapshots of liquidity pools data from the Stellar network. The valid_from and valid_to timestamps help in identifying when each liquidity pool record was active.。

分区 TIME_UNIT_COLUMN / valid_to / MONTH。 分区过滤 —。 聚簇 liquidity_pool_id。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| airflow_start_ts | — | 0 | 24 | STRING | NULLABLE | The timestamp when the airflow job starts. The airflow job writes data to the<br>bigquery tables. This can be used to know if data was added as backfill. Example; When close_date is old, however airflow_start_ts is recent. | `airflow_start_ts` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| asset_a_amount | — | 0 | 10 | FLOAT | NULLABLE | The raw number of tokens locked in the pool for one of the two asset pairs in the liquidity pool.<br><br>- Required Field | 资产 · a · 金额（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| asset_a_code | — | 0 | 7 | STRING | NULLABLE | The 4 or 12 character code of the sold asset within a trade<br>Notes:<br><br>Asset codes have no guarantees of uniqueness. The combination of asset code, issuer and type represents a distinct asset | 资产 · a · 代码（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| asset_a_id | — | 0 | 9 | INTEGER | NULLABLE | The Farm Hash encoding of the Asset Code + Asset Issuer and Asset Type for one of the asset pairs in a liquidity pool. | 资产 · a · 标识（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| asset_a_issuer | — | 0 | 8 | STRING | NULLABLE | The account address of the original asset issuer for the sold asset within a trade | 资产 · a · 发行者（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| asset_a_type | — | 0 | 6 | STRING | NULLABLE | The identifier for type of asset code used for the sold asset within the trade<br>Notes:<br><br>XLM is the native asset to the network. XLM has no asset code or issuer representation and will instead be displayed with an asset type of 'native' | 资产 · a · 类型（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| asset_b_amount | — | 0 | 15 | FLOAT | NULLABLE | The raw number of tokens locked in the pool for one of the two asset pairs in the liquidity pool.<br><br>- Required Field | 资产 · b · 金额（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| asset_b_code | — | 0 | 12 | STRING | NULLABLE | The 4 or 12 character code of the sold asset within a trade<br>Notes:<br><br>Asset codes have no guarantees of uniqueness. The combination of asset code, issuer and type represents a distinct asset | 资产 · b · 代码（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| asset_b_id | — | 0 | 14 | INTEGER | NULLABLE | The Farm Hash encoding of the Asset Code + Asset Issuer and Asset Type for the corresponding asset in the liquidity pool. | 资产 · b · 标识（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| asset_b_issuer | — | 0 | 13 | STRING | NULLABLE | The account address of the original asset issuer for the sold asset within a trade | 资产 · b · 发行者（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| asset_b_type | — | 0 | 11 | STRING | NULLABLE | The identifier for type of asset code used for the sold asset within the trade<br>Notes:<br><br>XLM is the native asset to the network. XLM has no asset code or issuer representation and will instead be displayed with an asset type of 'native' | 资产 · b · 类型（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| batch_id | — | 0 | 19 | STRING | NULLABLE | String representation of the run id for a given DAG in Airflow. Takes the form of "scheduled__&lt;batch_end_date&gt;-&lt;dag_alias&gt;". Batch ids are unique to the batch and help with monitoring and rerun capabilities | 批次 · 标识 <br>PUBLISHER_METADATA |
| batch_insert_ts | — | 0 | 23 | TIMESTAMP | NULLABLE | The timestamp in UTC when a batch of records was inserted into the database. This field can help identify if a batch executed in real time or as part of a backfill. The timestamp should not be used during ad hoc analysis and is useful for data engineering purposes. | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| batch_run_date | — | 0 | 20 | DATETIME | NULLABLE | The start date for the batch interval. When taken with the date in the batch_id, the date represents the interval of ledgers processed. The batch run date can be seen as a proxy of closed_at for a ledger. | 批任务运行日期 <br>PUBLISHER_METADATA |
| closed_at | — | 0 | 21 | TIMESTAMP | NULLABLE | Timestamp in UTC when this ledger closed and committed to the network. Ledgers are expected to close ~every 5 seconds | 关闭时间 <br>PUBLISHER_METADATA |
| closed_at_ms | — | 0 | 27 | TIMESTAMP | NULLABLE | 未提供 | 已关闭 · 发生时间 · 毫秒 <br>INFERRED |
| deleted | — | 0 | 18 | BOOLEAN | NULLABLE | Indicates whether the ledger entry (account, claimable balance, trust line, offer, liquidity pool) has been deleted or not. Once an entry is deleted, it cannot be recovered.<br><br>All state tables maintain history for deleted ledger entries.<br><br>- Required Field | `deleted` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| fee | — | 0 | 3 | INTEGER | NULLABLE | The number of basis points charged as a percentage of the trade in order to complete the transaction. The fees earned on all trades are divided amongst pool shareholders and distributed as an incentive to keep money in the pools<br><br>- Required Field<br><br>#### Notes:<br><br>Fees are distributed immediately to accounts as the transaction completes. There is no schedule for fee distribution<br><br>&#124; Default Value &#124;<br>&#124; ------------- &#124;<br>&#124; 30            &#124; | 手续费 <br>PUBLISHER_METADATA |
| last_modified_ledger | — | 0 | 16 | INTEGER | NULLABLE | The ledger sequence number when the ledger entry was last modified. Deletions do not count as a modification and will report the prior modification sequence number<br><br>- Natural Key<br>- Cluster Field<br>- Required Field<br><br>#### Notes:<br><br>As an example, if an account updates a signer's weight at sequence 1234 and then decides to delete the signer at 2345, the deleted record will still have a modified sequence of 1234. The `last_modified_ledger` **is not** a proxy for entry deletion time and should not be used in such a manner. Deletion times can be approximated with `batch_run_date`. | 最近一次 · modified · 账本（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| ledger_entry_change | — | 0 | 17 | INTEGER | NULLABLE | Code that describes the ledger entry change type that was applied to the ledger entry.<br><br>- Required Field<br><br>#### Notes:<br><br>Not every ledger entry can be updated, some are only created or deleted. Pay attention to types that are not valid for certain ledger entries.<br><br>&#124; Value &#124; Description          &#124; **Not** Valid For  &#124;<br>&#124; ----- &#124; -------------------- &#124; ------------------ &#124;<br>&#124; 0     &#124; Ledger Entry Created &#124;                    &#124;<br>&#124; 1     &#124; Ledger Entry Updated &#124; claimable balances &#124;<br>&#124; 2     &#124; Ledger Entry Deleted &#124;                    &#124; | 账本 · 条目 · 变动 <br>PUBLISHER_METADATA |
| ledger_sequence | — | 0 | 22 | INTEGER | NULLABLE | The sequence number of this ledger. It represents the order of the ledger within the Stellar blockchain. Each ledger has a unique sequence number that increments with every new ledger, ensuring that ledgers are processed in the correct order.<br><br>- Cluster Field<br>- Required Field | 账本序列号 <br>PUBLISHER_METADATA |
| liquidity_pool_id | — | 0 | 1 | STRING | NULLABLE | Unique identifier for a liquidity pool. There cannot be duplicate pools for the same asset pair. Once a pool has been created for the asset pair, another cannot be created.<br><br>- Natural Key<br>- Cluster Field<br>- Required Field<br><br>#### Notes:<br><br>There is a good primer on AMMs &#91;here&#93;(https://developers.stellar.org/docs/glossary/liquidity-pool?q=glossary+liquidity+pool). | 流动性 · 资金池 · 标识 <br>PUBLISHER_METADATA |
| liquidity_pool_id_strkey | — | 0 | 28 | STRING | NULLABLE | 未提供 | 流动性 · 资金池 · 标识 · strkey（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| pool_share_count | — | 0 | 5 | FLOAT | NULLABLE | Participation in a liquidity pool is represented by a pool share.<br>The total number of pool shares is calculated by a constant product formula and is an arbitrary number representing the amount of participation in the pool.<br><br>- Required Field<br><br>#### Notes:<br><br>Shares are not transferable; the only way to increase the number of pool shares held is to deposit into a liquidity pool. Conversely, decreasing pools shares can only be accomplished through a withdraw operation. Shares cannot be sent in payments or sold using offers. | 资金池 · share · 数量（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| trustline_count | — | 0 | 4 | INTEGER | NULLABLE | Total number of accounts with trustlines authorized to the pool. To create a trustline, an account must trust both base assets before trusting a pool with the asset pair.<br><br>- Required Field<br><br>#### Notes:<br><br>If the issuer of A or B revokes authorization on the trustline, the account will automatically withdraw from every liquidity pool containing that asset and those pool trustlines will be deleted. | 信任线 · 数量 <br>PUBLISHER_METADATA |
| type | — | 0 | 2 | STRING | NULLABLE | The mechanism that calculates pricing and division of shares for the pool. With the initial AMM rollout, the only type of liquidity pool allowed to be created is a constant product pool.<br><br>- Required Field<br><br>#### Notes:<br><br>For more information regarding pricing and deposit calculations, read &#91;Cap-38&#93;(https://github.com/stellar/stellar-protocol/blob/master/core/cap-0038.md).<br><br>&#124; Default Value    &#124;<br>&#124; ---------------- &#124;<br>&#124; constant_product &#124; | 类型 <br>PUBLISHER_METADATA |
| valid_from | — | 0 | 25 | TIMESTAMP | NULLABLE | The timestamp when this snapshot row was first inserted and became effective. This helps in tracking changes over time. | valid · 发出方（TIMESTAMP）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| valid_to | — | 0 | 26 | TIMESTAMP | NULLABLE | The timestamp when this row is no longer valid. If `null`, the setting is currently active. | valid · 接收方（TIMESTAMP）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |

#### reflector_prices_data_cex_snapshot

<!-- atlas-table "crypto-stellar.snapshots.reflector_prices_data_cex_snapshot" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 This table captures historical snapshots of exchange price of bridged assets or tokens in their native chains. The valid_from and valid_to timestamps help in identifying when each record was active.。

分区 — / — / —。 分区过滤 —。 聚簇 asset_code。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| asset_code | — | 0 | 2 | STRING | NULLABLE | The 4 or 12 character code representation of the asset on the network.<br><br>#### Notes:<br><br>Asset codes have no guarantees of uniqueness. The combination of asset code, issuer and type represents a distinct asset.<br><br>For contract tokens, `asset_code` is resolved via `int_asset_metadata` (defined in `stellar-dbt-public`), which coalesces the asset_code from SAC transfer events with the SEP-41 `symbol` from contract storage metadata. The value is null when a contract publishes neither a SAC asset_code nor a SEP-41 `symbol`; recognized assets are enriched upstream in the `recognized_assets` seed, so a null `asset_code` on a contract-token row means the contract publishes no on-chain identifying metadata. | 资产 · 代码 <br>PUBLISHER_METADATA |
| close_usd | — | 0 | 6 | FLOAT | NULLABLE | The close price in USD for the day. | 关闭 · usd（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| day | — | 0 | 1 | DATE | NULLABLE | The day when the asset price is valid. | `day` 字段（DATE，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| high_usd | — | 0 | 4 | FLOAT | NULLABLE | The high price in USD for the day. | 高 · usd（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| low_usd | — | 0 | 5 | FLOAT | NULLABLE | The low price in USD for the day. | 低 · usd（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| open_usd | — | 0 | 3 | FLOAT | NULLABLE | The open price in USD for the day. | `open_usd` 字段（FLOAT，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| valid_from | — | 0 | 7 | TIMESTAMP | NULLABLE | The timestamp when this snapshot row was first inserted and became effective. This helps in tracking changes over time. | valid · 发出方（TIMESTAMP）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| valid_to | — | 0 | 8 | TIMESTAMP | NULLABLE | The timestamp when this row is no longer valid. If `null`, the setting is currently active. | valid · 接收方（TIMESTAMP）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |

#### reflector_prices_data_fex_snapshot

<!-- atlas-table "crypto-stellar.snapshots.reflector_prices_data_fex_snapshot" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 This table captures historical snapshots of exchange price of fiat currencies (Foreign exchange). The valid_from and valid_to timestamps help in identifying when each record was active.。

分区 — / — / —。 分区过滤 —。 聚簇 asset_code。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| asset_code | — | 0 | 2 | STRING | NULLABLE | The 4 or 12 character code representation of the asset on the network.<br><br>#### Notes:<br><br>Asset codes have no guarantees of uniqueness. The combination of asset code, issuer and type represents a distinct asset.<br><br>For contract tokens, `asset_code` is resolved via `int_asset_metadata` (defined in `stellar-dbt-public`), which coalesces the asset_code from SAC transfer events with the SEP-41 `symbol` from contract storage metadata. The value is null when a contract publishes neither a SAC asset_code nor a SEP-41 `symbol`; recognized assets are enriched upstream in the `recognized_assets` seed, so a null `asset_code` on a contract-token row means the contract publishes no on-chain identifying metadata. | 资产 · 代码 <br>PUBLISHER_METADATA |
| close_usd | — | 0 | 6 | FLOAT | NULLABLE | The close price in USD for the day. | 关闭 · usd（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| day | — | 0 | 1 | DATE | NULLABLE | The day when the asset price is valid. | `day` 字段（DATE，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| high_usd | — | 0 | 4 | FLOAT | NULLABLE | The high price in USD for the day. | 高 · usd（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| low_usd | — | 0 | 5 | FLOAT | NULLABLE | The low price in USD for the day. | 低 · usd（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| open_usd | — | 0 | 3 | FLOAT | NULLABLE | The open price in USD for the day. | `open_usd` 字段（FLOAT，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| valid_from | — | 0 | 7 | TIMESTAMP | NULLABLE | The timestamp when this snapshot row was first inserted and became effective. This helps in tracking changes over time. | valid · 发出方（TIMESTAMP）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| valid_to | — | 0 | 8 | TIMESTAMP | NULLABLE | The timestamp when this row is no longer valid. If `null`, the setting is currently active. | valid · 接收方（TIMESTAMP）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |

#### reflector_prices_data_sdex_snapshot

<!-- atlas-table "crypto-stellar.snapshots.reflector_prices_data_sdex_snapshot" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 This table captures historical snapshots of exchange price of assets minted on Stellar network. The valid_from and valid_to timestamps help in identifying when each record was active.。

分区 — / — / —。 分区过滤 —。 聚簇 asset_contract_id。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| asset_code | — | 0 | 2 | STRING | NULLABLE | The 4 or 12 character code representation of the asset on the network.<br><br>#### Notes:<br><br>Asset codes have no guarantees of uniqueness. The combination of asset code, issuer and type represents a distinct asset.<br><br>For contract tokens, `asset_code` is resolved via `int_asset_metadata` (defined in `stellar-dbt-public`), which coalesces the asset_code from SAC transfer events with the SEP-41 `symbol` from contract storage metadata. The value is null when a contract publishes neither a SAC asset_code nor a SEP-41 `symbol`; recognized assets are enriched upstream in the `recognized_assets` seed, so a null `asset_code` on a contract-token row means the contract publishes no on-chain identifying metadata. | 资产 · 代码 <br>PUBLISHER_METADATA |
| asset_contract_id | — | 0 | 5 | STRING | NULLABLE | contract id of the SAC or contract token. | 资产 · 合约 · 标识 <br>PUBLISHER_METADATA |
| asset_issuer | — | 0 | 3 | STRING | NULLABLE | The account address of the original asset issuer that created the asset. | 资产 · 发行者 <br>PUBLISHER_METADATA |
| asset_type | — | 0 | 4 | STRING | NULLABLE | The identifier for type of asset code, can be an alphanumeric with 4 characters, 12 characters or the native asset to the network, XLM.<br><br>- Required Field<br><br>#### Notes:<br><br>XLM is the native asset to the network. XLM has no asset code or issuer representation and will instead be displayed with an asset type of 'native' | 资产 · 类型 <br>PUBLISHER_METADATA |
| close_usd | — | 0 | 9 | FLOAT | NULLABLE | The close price in USD for the day. | 关闭 · usd（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| day | — | 0 | 1 | DATE | NULLABLE | The day when the asset price is valid. | `day` 字段（DATE，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| high_usd | — | 0 | 7 | FLOAT | NULLABLE | The high price in USD for the day. | 高 · usd（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| low_usd | — | 0 | 8 | FLOAT | NULLABLE | The low price in USD for the day. | 低 · usd（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| open_usd | — | 0 | 6 | FLOAT | NULLABLE | The open price in USD for the day. | `open_usd` 字段（FLOAT，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| valid_from | — | 0 | 10 | TIMESTAMP | NULLABLE | The timestamp when this snapshot row was first inserted and became effective. This helps in tracking changes over time. | valid · 发出方（TIMESTAMP）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| valid_to | — | 0 | 11 | TIMESTAMP | NULLABLE | The timestamp when this row is no longer valid. If `null`, the setting is currently active. | valid · 接收方（TIMESTAMP）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |

#### trustlines_snapshot

<!-- atlas-table "crypto-stellar.snapshots.trustlines_snapshot" -->

`TABLE` · 粒度 包含 ledger_sequence、account_id 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 This table captures historical snapshots of trustine data from the Stellar network. The valid_from and valid_to timestamps help in identifying when each trustline record was active.。

分区 TIME_UNIT_COLUMN / valid_to / MONTH。 分区过滤 —。 聚簇 account_id, asset_id。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| account_id | — | 0 | 2 | STRING | NULLABLE | The unique identifier of the account. | 账户 · 标识 <br>PUBLISHER_METADATA |
| airflow_start_ts | — | 0 | 22 | STRING | NULLABLE | The timestamp when the airflow job starts. The airflow job writes data to the<br>bigquery tables. This can be used to know if data was added as backfill. Example; When close_date is old, however airflow_start_ts is recent. | `airflow_start_ts` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| asset_code | — | 0 | 5 | STRING | NULLABLE | The 4 or 12 character code representation of the asset on the network.<br><br>#### Notes:<br><br>Asset codes have no guarantees of uniqueness. The combination of asset code, issuer and type represents a distinct asset.<br><br>For contract tokens, `asset_code` is resolved via `int_asset_metadata` (defined in `stellar-dbt-public`), which coalesces the asset_code from SAC transfer events with the SEP-41 `symbol` from contract storage metadata. The value is null when a contract publishes neither a SAC asset_code nor a SEP-41 `symbol`; recognized assets are enriched upstream in the `recognized_assets` seed, so a null `asset_code` on a contract-token row means the contract publishes no on-chain identifying metadata. | 资产 · 代码 <br>PUBLISHER_METADATA |
| asset_id | — | 0 | 6 | INTEGER | NULLABLE | asset id | 资产 · 标识 <br>PUBLISHER_METADATA |
| asset_issuer | — | 0 | 4 | STRING | NULLABLE | The account address of the original asset issuer that created the asset. | 资产 · 发行者 <br>PUBLISHER_METADATA |
| asset_type | — | 0 | 3 | STRING | NULLABLE | The identifier for type of asset code, can be an alphanumeric with 4 characters, 12 characters or the native asset to the network, XLM.<br><br>- Required Field<br><br>#### Notes:<br><br>XLM is the native asset to the network. XLM has no asset code or issuer representation and will instead be displayed with an asset type of 'native' | 资产 · 类型 <br>PUBLISHER_METADATA |
| balance | — | 0 | 8 | FLOAT | NULLABLE | The number of units of an asset held by this account.<br><br>- Required Field | 余额 <br>PUBLISHER_METADATA |
| batch_id | — | 0 | 17 | STRING | NULLABLE | String representation of the run id for a given DAG in Airflow. Takes the form of "scheduled__&lt;batch_end_date&gt;-&lt;dag_alias&gt;". Batch ids are unique to the batch and help with monitoring and rerun capabilities | 批次 · 标识 <br>PUBLISHER_METADATA |
| batch_insert_ts | — | 0 | 21 | TIMESTAMP | NULLABLE | The timestamp in UTC when a batch of records was inserted into the database. This field can help identify if a batch executed in real time or as part of a backfill. The timestamp should not be used during ad hoc analysis and is useful for data engineering purposes. | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| batch_run_date | — | 0 | 18 | DATETIME | NULLABLE | The start date for the batch interval. When taken with the date in the batch_id, the date represents the interval of ledgers processed. The batch run date can be seen as a proxy of closed_at for a ledger. | 批任务运行日期 <br>PUBLISHER_METADATA |
| buying_liabilities | — | 0 | 10 | FLOAT | NULLABLE | The sum of all buy offers owned by this account for XLM only<br><br>- Required Field<br><br>#### Notes:<br><br>The `accounts` table only reports monetary balances for XLM. Any other asset class is reported in the `trust_lines` table. For buy offers, the account must hold the amount of asset to complete the transaction | 买入 · liabilities（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| closed_at | — | 0 | 19 | TIMESTAMP | NULLABLE | Timestamp in UTC when this ledger closed and committed to the network. Ledgers are expected to close ~every 5 seconds | 关闭时间 <br>PUBLISHER_METADATA |
| closed_at_ms | — | 0 | 25 | TIMESTAMP | NULLABLE | 未提供 | 已关闭 · 发生时间 · 毫秒 <br>INFERRED |
| deleted | — | 0 | 15 | BOOLEAN | NULLABLE | Indicates whether the ledger entry (account, claimable balance, trust line, offer, liquidity pool) has been deleted or not. Once an entry is deleted, it cannot be recovered.<br><br>All state tables maintain history for deleted ledger entries.<br><br>- Required Field | `deleted` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| flags | — | 0 | 12 | INTEGER | NULLABLE | Denotes the enabling and disabling of certain asset issuer privileges.<br><br>- Required Field<br><br>#### Notes:<br><br>Flags are set on the issuer accounts for an asset. When user accounts trust an asset, the flags applied to the asset originate from this account. Depending on the state table, flags can have various meanings.<br><br>#### `trust_lines`:<br><br>&#124; Flag    &#124; Meaning                      &#124;<br>&#124;---------&#124;------------------------------&#124;<br>&#124; 0       &#124; None, Default                      &#124;<br>&#124; 1       &#124; Authorized (issuer has authorized account to perform transaction with its credit)        &#124;<br>&#124; 2       &#124; Authorized to Maintain Liabilities (issuer has authorized account to maintain and reduce liabilities for its credit)        &#124;<br>&#124; 4       &#124; Clawback Enabled (issuer has specified that it may clawback its credit, including claimable balances)     &#124; | 标志位 <br>PUBLISHER_METADATA |
| last_modified_ledger | — | 0 | 13 | INTEGER | NULLABLE | The ledger sequence number when the ledger entry was last modified. Deletions do not count as a modification and will report the prior modification sequence number<br><br>- Natural Key<br>- Cluster Field<br>- Required Field<br><br>#### Notes:<br><br>As an example, if an account updates a signer's weight at sequence 1234 and then decides to delete the signer at 2345, the deleted record will still have a modified sequence of 1234. The `last_modified_ledger` **is not** a proxy for entry deletion time and should not be used in such a manner. Deletion times can be approximated with `batch_run_date`. | 最近一次 · modified · 账本（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| ledger_entry_change | — | 0 | 14 | INTEGER | NULLABLE | Code that describes the ledger entry change type that was applied to the ledger entry.<br><br>- Required Field<br><br>#### Notes:<br><br>Not every ledger entry can be updated, some are only created or deleted. Pay attention to types that are not valid for certain ledger entries.<br><br>&#124; Value &#124; Description          &#124; **Not** Valid For  &#124;<br>&#124; ----- &#124; -------------------- &#124; ------------------ &#124;<br>&#124; 0     &#124; Ledger Entry Created &#124;                    &#124;<br>&#124; 1     &#124; Ledger Entry Updated &#124; claimable balances &#124;<br>&#124; 2     &#124; Ledger Entry Deleted &#124;                    &#124; | 账本 · 条目 · 变动 <br>PUBLISHER_METADATA |
| ledger_key | — | 0 | 1 | STRING | NULLABLE | The unique ledger key when the trust line state last changed.<br><br>- Natural Key<br>- Required Field | 账本键 <br>PUBLISHER_METADATA |
| ledger_sequence | — | 0 | 20 | INTEGER | NULLABLE | The sequence number of this ledger. It represents the order of the ledger within the Stellar blockchain. Each ledger has a unique sequence number that increments with every new ledger, ensuring that ledgers are processed in the correct order.<br><br>- Cluster Field<br>- Required Field | 账本序列号 <br>PUBLISHER_METADATA |
| liquidity_pool_id | — | 0 | 7 | STRING | NULLABLE | Unique identifier for a liquidity pool. There cannot be duplicate pools for the same asset pair. Once a pool has been created for the asset pair, another cannot be created.<br><br>- Natural Key<br>- Cluster Field<br>- Required Field<br><br>#### Notes:<br><br>There is a good primer on AMMs &#91;here&#93;(https://developers.stellar.org/docs/glossary/liquidity-pool?q=glossary+liquidity+pool). | 流动性 · 资金池 · 标识 <br>PUBLISHER_METADATA |
| liquidity_pool_id_strkey | — | 0 | 26 | STRING | NULLABLE | 未提供 | 流动性 · 资金池 · 标识 · strkey（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| selling_liabilities | — | 0 | 11 | FLOAT | NULLABLE | The sum of all sell offers owned by this account for XLM only<br><br>- Required Field<br><br>#### Notes:<br><br>The `accounts` table only reports monetary balances for XLM. Any other asset class is reported in the `trust_lines` table. | 卖出 · liabilities（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| sponsor | — | 0 | 16 | STRING | NULLABLE | The account address of the sponsor who is paying the reserves for this ledger entry.<br><br>The following ledger entry types can be sponsored:<br><br>- accounts<br>- account signers<br>- claimable balances<br>- trust lines<br><br>#### Notes:<br><br>Sponsors of claimable balances are the accounts that created the balance. | 赞助账户 <br>PUBLISHER_METADATA |
| trust_line_limit | — | 0 | 9 | INTEGER | NULLABLE | The maximum amount of this asset that this account is willing to accept. The limit is specified when opening a trust line.<br><br>- Required Field | trust · line · 上限（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| valid_from | — | 0 | 23 | TIMESTAMP | NULLABLE | The timestamp when this snapshot row was first inserted and became effective. This helps in tracking changes over time. | valid · 发出方（TIMESTAMP）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| valid_to | — | 0 | 24 | TIMESTAMP | NULLABLE | The timestamp when this row is no longer valid. If `null`, the setting is currently active. | valid · 接收方（TIMESTAMP）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |

#### trustlines_snapshot_prefix_20260729

<!-- atlas-table "crypto-stellar.snapshots.trustlines_snapshot_prefix_20260729" -->

`CLONE` · 粒度 包含 ledger_sequence、account_id 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 This table captures historical snapshots of trustine data from the Stellar network. The valid_from and valid_to timestamps help in identifying when each trustline record was active.。

分区 TIME_UNIT_COLUMN / valid_to / MONTH。 分区过滤 —。 聚簇 account_id, asset_id。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| account_id | — | 0 | 2 | STRING | NULLABLE | The unique identifier of the account. | 账户 · 标识 <br>PUBLISHER_METADATA |
| airflow_start_ts | — | 0 | 22 | STRING | NULLABLE | 未提供 | `airflow_start_ts` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| asset_code | — | 0 | 5 | STRING | NULLABLE | The 4 or 12 character code representation of the asset on the network.<br><br>#### Notes:<br><br>Asset codes have no guarantees of uniqueness. The combination of asset code, issuer and type represents a distinct asset.<br><br>For contract tokens, `asset_code` is resolved via `int_asset_metadata` (defined in `stellar-dbt-public`), which coalesces the asset_code from SAC transfer events with the SEP-41 `symbol` from contract storage metadata. The value is null when a contract publishes neither a SAC asset_code nor a SEP-41 `symbol`; recognized assets are enriched upstream in the `recognized_assets` seed, so a null `asset_code` on a contract-token row means the contract publishes no on-chain identifying metadata. | 资产 · 代码 <br>PUBLISHER_METADATA |
| asset_id | — | 0 | 6 | INTEGER | NULLABLE | asset id | 资产 · 标识 <br>PUBLISHER_METADATA |
| asset_issuer | — | 0 | 4 | STRING | NULLABLE | The account address of the original asset issuer that created the asset. | 资产 · 发行者 <br>PUBLISHER_METADATA |
| asset_type | — | 0 | 3 | STRING | NULLABLE | The identifier for type of asset code, can be an alphanumeric with 4 characters, 12 characters or the native asset to the network, XLM.<br><br>- Required Field<br><br>#### Notes:<br><br>XLM is the native asset to the network. XLM has no asset code or issuer representation and will instead be displayed with an asset type of 'native' | 资产 · 类型 <br>PUBLISHER_METADATA |
| balance | — | 0 | 8 | FLOAT | NULLABLE | The number of units of an asset held by this account.<br><br>- Required Field | 余额 <br>PUBLISHER_METADATA |
| batch_id | — | 0 | 17 | STRING | NULLABLE | String representation of the run id for a given DAG in Airflow. Takes the form of "scheduled__&lt;batch_end_date&gt;-&lt;dag_alias&gt;". Batch ids are unique to the batch and help with monitoring and rerun capabilities | 批次 · 标识 <br>PUBLISHER_METADATA |
| batch_insert_ts | — | 0 | 21 | TIMESTAMP | NULLABLE | The timestamp in UTC when a batch of records was inserted into the database. This field can help identify if a batch executed in real time or as part of a backfill. The timestamp should not be used during ad hoc analysis and is useful for data engineering purposes. | 批次 · insert · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| batch_run_date | — | 0 | 18 | DATETIME | NULLABLE | The start date for the batch interval. When taken with the date in the batch_id, the date represents the interval of ledgers processed. The batch run date can be seen as a proxy of closed_at for a ledger. | 批任务运行日期 <br>PUBLISHER_METADATA |
| buying_liabilities | — | 0 | 10 | FLOAT | NULLABLE | The sum of all buy offers owned by this account for XLM only<br><br>- Required Field<br><br>#### Notes:<br><br>The `accounts` table only reports monetary balances for XLM. Any other asset class is reported in the `trust_lines` table. For buy offers, the account must hold the amount of asset to complete the transaction | 买入 · liabilities（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| closed_at | — | 0 | 19 | TIMESTAMP | NULLABLE | Timestamp in UTC when this ledger closed and committed to the network. Ledgers are expected to close ~every 5 seconds | 关闭时间 <br>PUBLISHER_METADATA |
| deleted | — | 0 | 15 | BOOLEAN | NULLABLE | Indicates whether the ledger entry (account, claimable balance, trust line, offer, liquidity pool) has been deleted or not. Once an entry is deleted, it cannot be recovered.<br><br>All state tables maintain history for deleted ledger entries.<br><br>- Required Field | `deleted` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| flags | — | 0 | 12 | INTEGER | NULLABLE | Denotes the enabling and disabling of certain asset issuer privileges.<br><br>- Required Field<br><br>#### Notes:<br><br>Flags are set on the issuer accounts for an asset. When user accounts trust an asset, the flags applied to the asset originate from this account. Depending on the state table, flags can have various meanings.<br><br>#### `trust_lines`:<br><br>&#124; Flag    &#124; Meaning                      &#124;<br>&#124;---------&#124;------------------------------&#124;<br>&#124; 0       &#124; None, Default                      &#124;<br>&#124; 1       &#124; Authorized (issuer has authorized account to perform transaction with its credit)        &#124;<br>&#124; 2       &#124; Authorized to Maintain Liabilities (issuer has authorized account to maintain and reduce liabilities for its credit)        &#124;<br>&#124; 4       &#124; Clawback Enabled (issuer has specified that it may clawback its credit, including claimable balances)     &#124; | 标志位 <br>PUBLISHER_METADATA |
| last_modified_ledger | — | 0 | 13 | INTEGER | NULLABLE | The ledger sequence number when the ledger entry was last modified. Deletions do not count as a modification and will report the prior modification sequence number<br><br>- Natural Key<br>- Cluster Field<br>- Required Field<br><br>#### Notes:<br><br>As an example, if an account updates a signer's weight at sequence 1234 and then decides to delete the signer at 2345, the deleted record will still have a modified sequence of 1234. The `last_modified_ledger` **is not** a proxy for entry deletion time and should not be used in such a manner. Deletion times can be approximated with `batch_run_date`. | 最近一次 · modified · 账本（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| ledger_entry_change | — | 0 | 14 | INTEGER | NULLABLE | Code that describes the ledger entry change type that was applied to the ledger entry.<br><br>- Required Field<br><br>#### Notes:<br><br>Not every ledger entry can be updated, some are only created or deleted. Pay attention to types that are not valid for certain ledger entries.<br><br>&#124; Value &#124; Description          &#124; **Not** Valid For  &#124;<br>&#124; ----- &#124; -------------------- &#124; ------------------ &#124;<br>&#124; 0     &#124; Ledger Entry Created &#124;                    &#124;<br>&#124; 1     &#124; Ledger Entry Updated &#124; claimable balances &#124;<br>&#124; 2     &#124; Ledger Entry Deleted &#124;                    &#124; | 账本 · 条目 · 变动 <br>PUBLISHER_METADATA |
| ledger_key | — | 0 | 1 | STRING | NULLABLE | The unique ledger key when the trust line state last changed.<br><br>- Natural Key<br>- Required Field | 账本键 <br>PUBLISHER_METADATA |
| ledger_sequence | — | 0 | 20 | INTEGER | NULLABLE | The sequence number of this ledger. It represents the order of the ledger within the Stellar blockchain. Each ledger has a unique sequence number that increments with every new ledger, ensuring that ledgers are processed in the correct order.<br><br>- Cluster Field<br>- Required Field | 账本序列号 <br>PUBLISHER_METADATA |
| liquidity_pool_id | — | 0 | 7 | STRING | NULLABLE | Unique identifier for a liquidity pool. There cannot be duplicate pools for the same asset pair. Once a pool has been created for the asset pair, another cannot be created.<br><br>- Natural Key<br>- Cluster Field<br>- Required Field<br><br>#### Notes:<br><br>There is a good primer on AMMs &#91;here&#93;(https://developers.stellar.org/docs/glossary/liquidity-pool?q=glossary+liquidity+pool). | 流动性 · 资金池 · 标识 <br>PUBLISHER_METADATA |
| selling_liabilities | — | 0 | 11 | FLOAT | NULLABLE | The sum of all sell offers owned by this account for XLM only<br><br>- Required Field<br><br>#### Notes:<br><br>The `accounts` table only reports monetary balances for XLM. Any other asset class is reported in the `trust_lines` table. | 卖出 · liabilities（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| sponsor | — | 0 | 16 | STRING | NULLABLE | The account address of the sponsor who is paying the reserves for this ledger entry.<br><br>The following ledger entry types can be sponsored:<br><br>- accounts<br>- account signers<br>- claimable balances<br>- trust lines<br><br>#### Notes:<br><br>Sponsors of claimable balances are the accounts that created the balance. | 赞助账户 <br>PUBLISHER_METADATA |
| trust_line_limit | — | 0 | 9 | INTEGER | NULLABLE | The maximum amount of this asset that this account is willing to accept. The limit is specified when opening a trust line.<br><br>- Required Field | trust · line · 上限（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| valid_from | — | 0 | 23 | TIMESTAMP | NULLABLE | The timestamp when this snapshot row was first inserted and became effective. This helps in tracking changes over time. | valid · 发出方（TIMESTAMP）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| valid_to | — | 0 | 24 | TIMESTAMP | NULLABLE | The timestamp when this row is no longer valid. If `null`, the setting is currently active. | valid · 接收方（TIMESTAMP）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |

## 同链版本与跨链对照

- **crypto-stellar.crypto_stellar** ↔ **crypto-stellar.crypto_stellar_dbt**。仅左 `account_signers`, `account_signers_v2`, `accounts`, `accounts_v2`, `claimable_balances`, `claimable_balances_v2`, `config_settings`, `config_settings_v2`, `contract_code`, `contract_code_v2`, `contract_data`, `contract_data_v2`, `history_assets_staging`, `history_assets_staging_v2`, `history_contract_events`, `history_contract_events_v2`, `history_effects`, `history_effects_v2`, `history_ledgers`, `history_ledgers_v2`, `history_operations`, `history_operations_v2`, `history_trades`, `history_trades_v2`, `history_transactions`, `history_transactions_v2`, `liquidity_pools`, `liquidity_pools_v2`, `offers`, `offers_v2`, `restored_key`, `restored_key_v2`, `token_transfers_raw`, `token_transfers_raw_v2`, `trust_lines`, `trust_lines_v2`, `ttl`, `ttl_v2`，仅右 `account_balances__daily_agg`, `account_signers_current`, `accounts_current`, `asset_balances__daily_agg`, `claimable_balances_current`, `config_settings_current`, `config_settings_snapshot`, `contract_code_current`, `contract_data_current`, `daily_fee_stats_agg`, `enriched_history_operations_soroban`, `evicted_keys`, `fee_stats_agg`, `hourly_fee_agg_account`, `hourly_soroban_fee_agg_contract`, `ledger_fee_stats_agg`, `liquidity_pools_current`, `offers_current`, `soroban_core_metrics`, `trade_agg`, `trust_lines_current`, `ttl_current`, `tvl_agg`，同名结构有变 `enriched_history_operations`, `history_assets`，物理设计有变 `enriched_history_operations`, `history_assets`。
- **crypto-stellar.crypto_stellar** ↔ **crypto-stellar.crypto_stellar_views**。仅左 `account_signers_v2`, `accounts_v2`, `claimable_balances_v2`, `config_settings_v2`, `contract_code_v2`, `contract_data_v2`, `history_assets_staging_v2`, `history_contract_events_v2`, `history_effects_v2`, `history_ledgers_v2`, `history_operations_v2`, `history_trades_v2`, `history_transactions_v2`, `liquidity_pools_v2`, `offers_v2`, `restored_key_v2`, `token_transfers_raw_v2`, `trust_lines_v2`, `ttl_v2`，仅右 —，同名结构有变 `account_signers`, `accounts`, `claimable_balances`, `config_settings`, `contract_code`, `contract_data`, `enriched_history_operations`, `history_assets`, `history_assets_staging`, `history_contract_events`, `history_effects`, `history_ledgers`, `history_operations`, `history_trades`, `history_transactions`, `liquidity_pools`, `offers`, `restored_key`, `token_transfers_raw`, `trust_lines`, `ttl`，物理设计有变 `account_signers`, `accounts`, `claimable_balances`, `config_settings`, `contract_code`, `contract_data`, `history_assets_staging`, `history_contract_events`, `history_effects`, `history_ledgers`, `history_operations`, `history_trades`, `history_transactions`, `liquidity_pools`, `offers`, `restored_key`, `token_transfers_raw`, `trust_lines`, `ttl`。
- **crypto-stellar.crypto_stellar** ↔ **crypto-stellar.snapshots**。仅左 `account_signers`, `account_signers_v2`, `accounts`, `accounts_v2`, `claimable_balances`, `claimable_balances_v2`, `config_settings`, `config_settings_v2`, `contract_code`, `contract_code_v2`, `contract_data`, `contract_data_v2`, `enriched_history_operations`, `history_assets`, `history_assets_staging`, `history_assets_staging_v2`, `history_contract_events`, `history_contract_events_v2`, `history_effects`, `history_effects_v2`, `history_ledgers`, `history_ledgers_v2`, `history_operations`, `history_operations_v2`, `history_trades`, `history_trades_v2`, `history_transactions`, `history_transactions_v2`, `liquidity_pools`, `liquidity_pools_v2`, `offers`, `offers_v2`, `restored_key`, `restored_key_v2`, `token_transfers_raw`, `token_transfers_raw_v2`, `trust_lines`, `trust_lines_v2`, `ttl`, `ttl_v2`，仅右 `accounts_snapshot`, `contract_data_snapshot`, `evicted_keys_snapshot`, `liquidity_pools_snapshot`, `reflector_prices_data_cex_snapshot`, `reflector_prices_data_fex_snapshot`, `reflector_prices_data_sdex_snapshot`, `trustlines_snapshot`, `trustlines_snapshot_prefix_20260729`，同名结构有变 —，物理设计有变 —。
- **crypto-stellar.crypto_stellar_dbt** ↔ **crypto-stellar.crypto_stellar_views**。仅左 `account_balances__daily_agg`, `account_signers_current`, `accounts_current`, `asset_balances__daily_agg`, `claimable_balances_current`, `config_settings_current`, `config_settings_snapshot`, `contract_code_current`, `contract_data_current`, `daily_fee_stats_agg`, `enriched_history_operations_soroban`, `evicted_keys`, `fee_stats_agg`, `hourly_fee_agg_account`, `hourly_soroban_fee_agg_contract`, `ledger_fee_stats_agg`, `liquidity_pools_current`, `offers_current`, `soroban_core_metrics`, `trade_agg`, `trust_lines_current`, `ttl_current`, `tvl_agg`，仅右 `account_signers`, `accounts`, `claimable_balances`, `config_settings`, `contract_code`, `contract_data`, `history_assets_staging`, `history_contract_events`, `history_effects`, `history_ledgers`, `history_operations`, `history_trades`, `history_transactions`, `liquidity_pools`, `offers`, `restored_key`, `token_transfers_raw`, `trust_lines`, `ttl`，同名结构有变 `enriched_history_operations`，物理设计有变 `enriched_history_operations`, `history_assets`。
- **crypto-stellar.crypto_stellar_dbt** ↔ **crypto-stellar.snapshots**。仅左 `account_balances__daily_agg`, `account_signers_current`, `accounts_current`, `asset_balances__daily_agg`, `claimable_balances_current`, `config_settings_current`, `config_settings_snapshot`, `contract_code_current`, `contract_data_current`, `daily_fee_stats_agg`, `enriched_history_operations`, `enriched_history_operations_soroban`, `evicted_keys`, `fee_stats_agg`, `history_assets`, `hourly_fee_agg_account`, `hourly_soroban_fee_agg_contract`, `ledger_fee_stats_agg`, `liquidity_pools_current`, `offers_current`, `soroban_core_metrics`, `trade_agg`, `trust_lines_current`, `ttl_current`, `tvl_agg`，仅右 `accounts_snapshot`, `contract_data_snapshot`, `evicted_keys_snapshot`, `liquidity_pools_snapshot`, `reflector_prices_data_cex_snapshot`, `reflector_prices_data_fex_snapshot`, `reflector_prices_data_sdex_snapshot`, `trustlines_snapshot`, `trustlines_snapshot_prefix_20260729`，同名结构有变 —，物理设计有变 —。
- **crypto-stellar.crypto_stellar_views** ↔ **crypto-stellar.snapshots**。仅左 `account_signers`, `accounts`, `claimable_balances`, `config_settings`, `contract_code`, `contract_data`, `enriched_history_operations`, `history_assets`, `history_assets_staging`, `history_contract_events`, `history_effects`, `history_ledgers`, `history_operations`, `history_trades`, `history_transactions`, `liquidity_pools`, `offers`, `restored_key`, `token_transfers_raw`, `trust_lines`, `ttl`，仅右 `accounts_snapshot`, `contract_data_snapshot`, `evicted_keys_snapshot`, `liquidity_pools_snapshot`, `reflector_prices_data_cex_snapshot`, `reflector_prices_data_fex_snapshot`, `reflector_prices_data_sdex_snapshot`, `trustlines_snapshot`, `trustlines_snapshot_prefix_20260729`，同名结构有变 —，物理设计有变 —。

## 已知限制

中文说明为 Atlas 术语解释。业务含义待核验的字段保留 API 类型与模式。同名字段可能具有不同业务语义。逻辑关联未用链上数据验证唯一性、引用完整性或基数。
