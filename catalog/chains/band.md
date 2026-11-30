# Band Protocol · BigQuery 数据字典

快照 UTC **2026-11-26-review**。

架构标签 Account-based。Atlas 研究分类；支持重叠；所覆盖网络与数据范围见 dwd_datasets。

[返回全局目录](../index.md) · [分析口径](../data_dictionary.md)

## 数据集与表

### bigquery-public-data.crypto_band

<!-- atlas-dataset bigquery-public-data.crypto_band 7 80 261 -->

**Mainnet / mainnet** · GOOGLE_CATALOG · STALE_METADATA_365D · ACCESSIBLE

采集于 2026-11-26T11:46:51+00:00。位置 US。覆盖范围 —。

用途与来源说明 Data Updated On : 2021-09-30<br>。 [发现来源](https://bigquery.googleapis.com/bigquery/v2/projects/bigquery-public-data/datasets/crypto_band)

分类依据 数据集标识与链名称映射；Atlas 架构分类；侧链或执行子网按已采集范围标注；最近一张表的 API 最后修改时间超过 365 天；仅为元数据静默信号；公开目录上下文与数据集命名；未单列网络的链历史数据默认主网；Google 公共目录所有者；维护方未独立确认。

[逻辑 ER 图源](../../diagrams/er/bigquery-public-data.crypto_band.mmd) · 已采集 7 表、261 字段路径。

#### block_events

<!-- atlas-table "bigquery-public-data.crypto_band.block_events" -->

`TABLE` · 粒度 包含 block_height 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / block_timestamp_truncated / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| attributes | — | 0 | 6 | RECORD | REPEATED | 未提供 | 属性 <br>INFERRED |
| attributes.key | attributes | 1 | 1 | STRING | NULLABLE | 未提供 | 键 <br>INFERRED |
| attributes.value | attributes | 1 | 2 | STRING | NULLABLE | 未提供 | 值 <br>INFERRED |
| block_event_type | — | 0 | 5 | STRING | REQUIRED | 未提供 | 区块 · 事件 · 类型 <br>INFERRED |
| block_height | — | 0 | 1 | INTEGER | NULLABLE | 未提供 | 区块 · 高度 <br>INFERRED |
| block_timestamp | — | 0 | 2 | STRING | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| block_timestamp_truncated | — | 0 | 3 | TIMESTAMP | NULLABLE | 未提供 | 截断到指定时间粒度的区块时间戳 <br>INFERRED |
| event_type | — | 0 | 4 | STRING | REQUIRED | 未提供 | 事件 · 类型 <br>INFERRED |

#### blocks

<!-- atlas-table "bigquery-public-data.crypto_band.blocks" -->

`TABLE` · 粒度 区块（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / block_timestamp_truncated / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| app_hash | — | 0 | 11 | STRING | REQUIRED | 未提供 | app · 哈希值（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| block_hash | — | 0 | 4 | STRING | NULLABLE | 未提供 | 区块哈希 <br>INFERRED |
| block_height | — | 0 | 1 | INTEGER | REQUIRED | 未提供 | 区块 · 高度 <br>INFERRED |
| block_timestamp | — | 0 | 2 | STRING | REQUIRED | 未提供 | 区块时间戳 <br>INFERRED |
| block_timestamp_truncated | — | 0 | 3 | TIMESTAMP | REQUIRED | 未提供 | 截断到指定时间粒度的区块时间戳 <br>INFERRED |
| consensus_hash | — | 0 | 10 | STRING | REQUIRED | 未提供 | 共识 · 哈希值 <br>INFERRED |
| data_hash | — | 0 | 7 | STRING | REQUIRED | 未提供 | 数据 · 哈希值 <br>INFERRED |
| evidence_hash | — | 0 | 13 | STRING | REQUIRED | 未提供 | evidence · 哈希值（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| last_commit_hash | — | 0 | 6 | STRING | REQUIRED | 未提供 | 最近一次 · commit · 哈希值（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| last_results_hash | — | 0 | 12 | STRING | REQUIRED | 未提供 | 最近一次 · results · 哈希值（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| next_validators_hash | — | 0 | 9 | STRING | REQUIRED | 未提供 | next · validators · 哈希值（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| proposer_address | — | 0 | 5 | STRING | REQUIRED | 未提供 | 提议者 · 地址 <br>INFERRED |
| signatures | — | 0 | 14 | RECORD | REPEATED | 未提供 | 签名 <br>INFERRED |
| signatures.block_id_flag | signatures | 1 | 1 | INTEGER | NULLABLE | 未提供 | 区块 · 标识 · flag（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| signatures.signatures | signatures | 1 | 4 | RECORD | NULLABLE | 未提供 | 签名 <br>INFERRED |
| signatures.signatures.block_id_flag | signatures.signatures | 2 | 1 | INTEGER | NULLABLE | 未提供 | 区块 · 标识 · flag（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| signatures.signatures.signature | signatures.signatures | 2 | 4 | STRING | NULLABLE | 未提供 | 签名 <br>INFERRED |
| signatures.signatures.timestamp | signatures.signatures | 2 | 3 | TIMESTAMP | NULLABLE | 未提供 | 时间戳 <br>INFERRED |
| signatures.signatures.validator_address | signatures.signatures | 2 | 2 | STRING | NULLABLE | 未提供 | 验证者 · 地址 <br>INFERRED |
| signatures.timestamp | signatures | 1 | 3 | TIMESTAMP | NULLABLE | 未提供 | 时间戳 <br>INFERRED |
| signatures.validator_address | signatures | 1 | 2 | STRING | NULLABLE | 未提供 | 验证者 · 地址 <br>INFERRED |
| validators_hash | — | 0 | 8 | STRING | REQUIRED | 未提供 | validators · 哈希值（STRING）；部分术语和业务口径待核验。 <br>INFERRED |

#### errors

<!-- atlas-table "bigquery-public-data.crypto_band.errors" -->

`TABLE` · 粒度 处理异常条目（按表名语义推定，未验证唯一键）。

原始表说明 Band ETL Streaming Errors。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| errors | — | 0 | 2 | STRING | NULLABLE | Insert errors serialized to json string | `errors` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| tableRow | — | 0 | 1 | STRING | NULLABLE | Failed TableRow serialized to json string | `tableRow` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |

#### logs

<!-- atlas-table "bigquery-public-data.crypto_band.logs" -->

`TABLE` · 粒度 日志条目（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / block_timestamp_truncated / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_height | — | 0 | 1 | INTEGER | NULLABLE | 未提供 | 区块 · 高度 <br>INFERRED |
| block_timestamp | — | 0 | 2 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| block_timestamp_truncated | — | 0 | 3 | TIMESTAMP | NULLABLE | 未提供 | 截断到指定时间粒度的区块时间戳 <br>INFERRED |
| events | — | 0 | 8 | RECORD | REPEATED | 未提供 | 事件 <br>INFERRED |
| events.attributes | events | 1 | 2 | RECORD | REPEATED | 未提供 | 属性 <br>INFERRED |
| events.attributes.key | events.attributes | 2 | 1 | STRING | NULLABLE | 未提供 | 键 <br>INFERRED |
| events.attributes.value | events.attributes | 2 | 2 | STRING | NULLABLE | 未提供 | 值 <br>INFERRED |
| events.type | events | 1 | 1 | STRING | NULLABLE | 未提供 | 类型 <br>INFERRED |
| log | — | 0 | 7 | STRING | NULLABLE | 未提供 | 日志 <br>INFERRED |
| log_index | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 日志的索引 <br>INFERRED |
| msg_index | — | 0 | 6 | INTEGER | NULLABLE | 未提供 | msg · 索引（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| txhash | — | 0 | 4 | STRING | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |

#### messages

<!-- atlas-table "bigquery-public-data.crypto_band.messages" -->

`TABLE` · 粒度 消息（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / block_timestamp_truncated / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_height | — | 0 | 1 | INTEGER | REQUIRED | 未提供 | 区块 · 高度 <br>INFERRED |
| block_timestamp | — | 0 | 2 | STRING | REQUIRED | 未提供 | 区块时间戳 <br>INFERRED |
| block_timestamp_truncated | — | 0 | 3 | TIMESTAMP | REQUIRED | 未提供 | 截断到指定时间粒度的区块时间戳 <br>INFERRED |
| cosmos_sdk_MsgBeginRedelegate | — | 0 | 19 | RECORD | NULLABLE | 未提供 | Cosmos · SDK · msg · begin · redelegate（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| cosmos_sdk_MsgBeginRedelegate.amount | cosmos_sdk_MsgBeginRedelegate | 1 | 4 | RECORD | NULLABLE | 未提供 | 金额 <br>INFERRED |
| cosmos_sdk_MsgBeginRedelegate.amount.amount | cosmos_sdk_MsgBeginRedelegate.amount | 2 | 1 | INTEGER | NULLABLE | 未提供 | 金额 <br>INFERRED |
| cosmos_sdk_MsgBeginRedelegate.amount.denom | cosmos_sdk_MsgBeginRedelegate.amount | 2 | 2 | STRING | NULLABLE | 未提供 | 币种或面额标识 <br>INFERRED |
| cosmos_sdk_MsgBeginRedelegate.delegator_address | cosmos_sdk_MsgBeginRedelegate | 1 | 1 | STRING | NULLABLE | 未提供 | 委托者 · 地址 <br>INFERRED |
| cosmos_sdk_MsgBeginRedelegate.validator_dst_address | cosmos_sdk_MsgBeginRedelegate | 1 | 3 | STRING | NULLABLE | 未提供 | 验证者 · dst · 地址（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| cosmos_sdk_MsgBeginRedelegate.validator_src_address | cosmos_sdk_MsgBeginRedelegate | 1 | 2 | STRING | NULLABLE | 未提供 | 验证者 · src · 地址（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| cosmos_sdk_MsgCreateValidator | — | 0 | 20 | RECORD | NULLABLE | 未提供 | Cosmos · SDK · msg · create · 验证者（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| cosmos_sdk_MsgCreateValidator.commission | cosmos_sdk_MsgCreateValidator | 1 | 2 | RECORD | NULLABLE | 未提供 | 佣金 <br>INFERRED |
| cosmos_sdk_MsgCreateValidator.commission.max_change_rate | cosmos_sdk_MsgCreateValidator.commission | 2 | 3 | STRING | NULLABLE | 未提供 | 最大 · 变动 · rate（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| cosmos_sdk_MsgCreateValidator.commission.max_rate | cosmos_sdk_MsgCreateValidator.commission | 2 | 2 | STRING | NULLABLE | 未提供 | 最大 · rate（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| cosmos_sdk_MsgCreateValidator.commission.rate | cosmos_sdk_MsgCreateValidator.commission | 2 | 1 | STRING | NULLABLE | 未提供 | `rate` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| cosmos_sdk_MsgCreateValidator.delegator_address | cosmos_sdk_MsgCreateValidator | 1 | 4 | STRING | NULLABLE | 未提供 | 委托者 · 地址 <br>INFERRED |
| cosmos_sdk_MsgCreateValidator.description | cosmos_sdk_MsgCreateValidator | 1 | 1 | RECORD | NULLABLE | 未提供 | 说明 <br>INFERRED |
| cosmos_sdk_MsgCreateValidator.description.details | cosmos_sdk_MsgCreateValidator.description | 2 | 5 | STRING | NULLABLE | 未提供 | `details` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| cosmos_sdk_MsgCreateValidator.description.identity | cosmos_sdk_MsgCreateValidator.description | 2 | 2 | STRING | NULLABLE | 未提供 | `identity` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| cosmos_sdk_MsgCreateValidator.description.moniker | cosmos_sdk_MsgCreateValidator.description | 2 | 1 | STRING | NULLABLE | 未提供 | `moniker` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| cosmos_sdk_MsgCreateValidator.description.security_contact | cosmos_sdk_MsgCreateValidator.description | 2 | 4 | STRING | NULLABLE | 未提供 | `security_contact` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| cosmos_sdk_MsgCreateValidator.description.website | cosmos_sdk_MsgCreateValidator.description | 2 | 3 | STRING | NULLABLE | 未提供 | `website` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| cosmos_sdk_MsgCreateValidator.min_self_delegation | cosmos_sdk_MsgCreateValidator | 1 | 3 | INTEGER | NULLABLE | 未提供 | 最小 · self · 委托（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| cosmos_sdk_MsgCreateValidator.pubkey | cosmos_sdk_MsgCreateValidator | 1 | 6 | STRING | NULLABLE | 未提供 | 公钥 <br>INFERRED |
| cosmos_sdk_MsgCreateValidator.validator_address | cosmos_sdk_MsgCreateValidator | 1 | 5 | STRING | NULLABLE | 未提供 | 验证者 · 地址 <br>INFERRED |
| cosmos_sdk_MsgCreateValidator.value | cosmos_sdk_MsgCreateValidator | 1 | 7 | RECORD | NULLABLE | 未提供 | 值 <br>INFERRED |
| cosmos_sdk_MsgCreateValidator.value.amount | cosmos_sdk_MsgCreateValidator.value | 2 | 1 | INTEGER | NULLABLE | 未提供 | 金额 <br>INFERRED |
| cosmos_sdk_MsgCreateValidator.value.denom | cosmos_sdk_MsgCreateValidator.value | 2 | 2 | STRING | NULLABLE | 未提供 | 币种或面额标识 <br>INFERRED |
| cosmos_sdk_MsgDelegate | — | 0 | 14 | RECORD | NULLABLE | 未提供 | Cosmos · SDK · msg · 受托方（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| cosmos_sdk_MsgDelegate.amount | cosmos_sdk_MsgDelegate | 1 | 1 | RECORD | NULLABLE | 未提供 | 金额 <br>INFERRED |
| cosmos_sdk_MsgDelegate.amount.amount | cosmos_sdk_MsgDelegate.amount | 2 | 1 | INTEGER | NULLABLE | 未提供 | 金额 <br>INFERRED |
| cosmos_sdk_MsgDelegate.amount.denom | cosmos_sdk_MsgDelegate.amount | 2 | 2 | STRING | NULLABLE | 未提供 | 币种或面额标识 <br>INFERRED |
| cosmos_sdk_MsgDelegate.delegator_address | cosmos_sdk_MsgDelegate | 1 | 3 | STRING | NULLABLE | 未提供 | 委托者 · 地址 <br>INFERRED |
| cosmos_sdk_MsgDelegate.validator_address | cosmos_sdk_MsgDelegate | 1 | 2 | STRING | NULLABLE | 未提供 | 验证者 · 地址 <br>INFERRED |
| cosmos_sdk_MsgDeposit | — | 0 | 21 | RECORD | NULLABLE | 未提供 | Cosmos · SDK · msg · 存入（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| cosmos_sdk_MsgDeposit.amount | cosmos_sdk_MsgDeposit | 1 | 3 | RECORD | NULLABLE | 未提供 | 金额 <br>INFERRED |
| cosmos_sdk_MsgDeposit.amount.amount | cosmos_sdk_MsgDeposit.amount | 2 | 1 | INTEGER | NULLABLE | 未提供 | 金额 <br>INFERRED |
| cosmos_sdk_MsgDeposit.amount.denom | cosmos_sdk_MsgDeposit.amount | 2 | 2 | STRING | NULLABLE | 未提供 | 币种或面额标识 <br>INFERRED |
| cosmos_sdk_MsgDeposit.depositor | cosmos_sdk_MsgDeposit | 1 | 2 | STRING | NULLABLE | 未提供 | `depositor` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| cosmos_sdk_MsgDeposit.proposal_id | cosmos_sdk_MsgDeposit | 1 | 1 | INTEGER | NULLABLE | 未提供 | proposal · 标识（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| cosmos_sdk_MsgEditValidator | — | 0 | 15 | RECORD | NULLABLE | 未提供 | Cosmos · SDK · msg · edit · 验证者（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| cosmos_sdk_MsgEditValidator.address | cosmos_sdk_MsgEditValidator | 1 | 2 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| cosmos_sdk_MsgEditValidator.commission_rate | cosmos_sdk_MsgEditValidator | 1 | 1 | STRING | NULLABLE | 未提供 | 佣金 · rate（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| cosmos_sdk_MsgEditValidator.description | cosmos_sdk_MsgEditValidator | 1 | 4 | RECORD | NULLABLE | 未提供 | 说明 <br>INFERRED |
| cosmos_sdk_MsgEditValidator.description.details | cosmos_sdk_MsgEditValidator.description | 2 | 1 | STRING | NULLABLE | 未提供 | `details` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| cosmos_sdk_MsgEditValidator.description.identity | cosmos_sdk_MsgEditValidator.description | 2 | 4 | STRING | NULLABLE | 未提供 | `identity` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| cosmos_sdk_MsgEditValidator.description.moniker | cosmos_sdk_MsgEditValidator.description | 2 | 5 | STRING | NULLABLE | 未提供 | `moniker` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| cosmos_sdk_MsgEditValidator.description.security_contact | cosmos_sdk_MsgEditValidator.description | 2 | 2 | STRING | NULLABLE | 未提供 | `security_contact` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| cosmos_sdk_MsgEditValidator.description.website | cosmos_sdk_MsgEditValidator.description | 2 | 3 | STRING | NULLABLE | 未提供 | `website` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| cosmos_sdk_MsgEditValidator.min_self_delegation | cosmos_sdk_MsgEditValidator | 1 | 3 | STRING | NULLABLE | 未提供 | 最小 · self · 委托（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| cosmos_sdk_MsgFundCommunityPool | — | 0 | 22 | RECORD | NULLABLE | 未提供 | Cosmos · SDK · msg · fund · community · 资金池（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| cosmos_sdk_MsgFundCommunityPool.amount | cosmos_sdk_MsgFundCommunityPool | 1 | 2 | RECORD | NULLABLE | 未提供 | 金额 <br>INFERRED |
| cosmos_sdk_MsgFundCommunityPool.amount.amount | cosmos_sdk_MsgFundCommunityPool.amount | 2 | 1 | INTEGER | NULLABLE | 未提供 | 金额 <br>INFERRED |
| cosmos_sdk_MsgFundCommunityPool.amount.denom | cosmos_sdk_MsgFundCommunityPool.amount | 2 | 2 | STRING | NULLABLE | 未提供 | 币种或面额标识 <br>INFERRED |
| cosmos_sdk_MsgFundCommunityPool.depositor | cosmos_sdk_MsgFundCommunityPool | 1 | 1 | STRING | NULLABLE | 未提供 | `depositor` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| cosmos_sdk_MsgModifyWithdrawAddress | — | 0 | 23 | RECORD | NULLABLE | 未提供 | Cosmos · SDK · msg · modify · withdraw · 地址（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| cosmos_sdk_MsgModifyWithdrawAddress.delegator_address | cosmos_sdk_MsgModifyWithdrawAddress | 1 | 1 | STRING | NULLABLE | 未提供 | 委托者 · 地址 <br>INFERRED |
| cosmos_sdk_MsgModifyWithdrawAddress.withdraw_address | cosmos_sdk_MsgModifyWithdrawAddress | 1 | 2 | STRING | NULLABLE | 未提供 | withdraw · 地址（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| cosmos_sdk_MsgMultiSend | — | 0 | 16 | RECORD | NULLABLE | 未提供 | Cosmos · SDK · msg · multi · send（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| cosmos_sdk_MsgMultiSend.inputs | cosmos_sdk_MsgMultiSend | 1 | 2 | RECORD | REPEATED | 未提供 | 输入项 <br>INFERRED |
| cosmos_sdk_MsgMultiSend.inputs.address | cosmos_sdk_MsgMultiSend.inputs | 2 | 2 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| cosmos_sdk_MsgMultiSend.inputs.coins | cosmos_sdk_MsgMultiSend.inputs | 2 | 1 | RECORD | REPEATED | 未提供 | 币 <br>INFERRED |
| cosmos_sdk_MsgMultiSend.inputs.coins.amount | cosmos_sdk_MsgMultiSend.inputs.coins | 3 | 1 | INTEGER | NULLABLE | 未提供 | 金额 <br>INFERRED |
| cosmos_sdk_MsgMultiSend.inputs.coins.denom | cosmos_sdk_MsgMultiSend.inputs.coins | 3 | 2 | STRING | NULLABLE | 未提供 | 币种或面额标识 <br>INFERRED |
| cosmos_sdk_MsgMultiSend.outputs | cosmos_sdk_MsgMultiSend | 1 | 1 | RECORD | REPEATED | 未提供 | 输出项 <br>INFERRED |
| cosmos_sdk_MsgMultiSend.outputs.address | cosmos_sdk_MsgMultiSend.outputs | 2 | 2 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| cosmos_sdk_MsgMultiSend.outputs.coins | cosmos_sdk_MsgMultiSend.outputs | 2 | 1 | RECORD | REPEATED | 未提供 | 币 <br>INFERRED |
| cosmos_sdk_MsgMultiSend.outputs.coins.amount | cosmos_sdk_MsgMultiSend.outputs.coins | 3 | 1 | INTEGER | NULLABLE | 未提供 | 金额 <br>INFERRED |
| cosmos_sdk_MsgMultiSend.outputs.coins.denom | cosmos_sdk_MsgMultiSend.outputs.coins | 3 | 2 | STRING | NULLABLE | 未提供 | 币种或面额标识 <br>INFERRED |
| cosmos_sdk_MsgSend | — | 0 | 17 | RECORD | NULLABLE | 未提供 | Cosmos · SDK · msg · send（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| cosmos_sdk_MsgSend.amount | cosmos_sdk_MsgSend | 1 | 2 | RECORD | REPEATED | 未提供 | 金额 <br>INFERRED |
| cosmos_sdk_MsgSend.amount.amount | cosmos_sdk_MsgSend.amount | 2 | 1 | INTEGER | NULLABLE | 未提供 | 金额 <br>INFERRED |
| cosmos_sdk_MsgSend.amount.denom | cosmos_sdk_MsgSend.amount | 2 | 2 | STRING | NULLABLE | 未提供 | 币种或面额标识 <br>INFERRED |
| cosmos_sdk_MsgSend.from_address | cosmos_sdk_MsgSend | 1 | 3 | STRING | NULLABLE | 未提供 | 发送方地址 <br>INFERRED |
| cosmos_sdk_MsgSend.to_address | cosmos_sdk_MsgSend | 1 | 1 | STRING | NULLABLE | 未提供 | 接收方地址 <br>INFERRED |
| cosmos_sdk_MsgSubmitEvidence | — | 0 | 24 | RECORD | NULLABLE | 未提供 | Cosmos · SDK · msg · submit · evidence（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| cosmos_sdk_MsgSubmitEvidence.evidence | cosmos_sdk_MsgSubmitEvidence | 1 | 2 | STRING | NULLABLE | 未提供 | `evidence` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| cosmos_sdk_MsgSubmitEvidence.submitter | cosmos_sdk_MsgSubmitEvidence | 1 | 1 | STRING | NULLABLE | 未提供 | `submitter` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| cosmos_sdk_MsgSubmitProposal | — | 0 | 25 | RECORD | NULLABLE | 未提供 | Cosmos · SDK · msg · submit · proposal（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| cosmos_sdk_MsgSubmitProposal.content | cosmos_sdk_MsgSubmitProposal | 1 | 1 | STRING | NULLABLE | 未提供 | 内容 <br>INFERRED |
| cosmos_sdk_MsgSubmitProposal.initial_deposit | cosmos_sdk_MsgSubmitProposal | 1 | 3 | RECORD | NULLABLE | 未提供 | 初始 · 存入 <br>INFERRED |
| cosmos_sdk_MsgSubmitProposal.initial_deposit.amount | cosmos_sdk_MsgSubmitProposal.initial_deposit | 2 | 1 | INTEGER | NULLABLE | 未提供 | 金额 <br>INFERRED |
| cosmos_sdk_MsgSubmitProposal.initial_deposit.denom | cosmos_sdk_MsgSubmitProposal.initial_deposit | 2 | 2 | STRING | NULLABLE | 未提供 | 币种或面额标识 <br>INFERRED |
| cosmos_sdk_MsgSubmitProposal.proposer | cosmos_sdk_MsgSubmitProposal | 1 | 2 | STRING | NULLABLE | 未提供 | 提议者 <br>INFERRED |
| cosmos_sdk_MsgUndelegate | — | 0 | 26 | RECORD | NULLABLE | 未提供 | Cosmos · SDK · msg · undelegate（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| cosmos_sdk_MsgUndelegate.amount | cosmos_sdk_MsgUndelegate | 1 | 3 | RECORD | NULLABLE | 未提供 | 金额 <br>INFERRED |
| cosmos_sdk_MsgUndelegate.amount.amount | cosmos_sdk_MsgUndelegate.amount | 2 | 1 | INTEGER | NULLABLE | 未提供 | 金额 <br>INFERRED |
| cosmos_sdk_MsgUndelegate.amount.denom | cosmos_sdk_MsgUndelegate.amount | 2 | 2 | STRING | NULLABLE | 未提供 | 币种或面额标识 <br>INFERRED |
| cosmos_sdk_MsgUndelegate.delegator_address | cosmos_sdk_MsgUndelegate | 1 | 1 | STRING | NULLABLE | 未提供 | 委托者 · 地址 <br>INFERRED |
| cosmos_sdk_MsgUndelegate.validator_address | cosmos_sdk_MsgUndelegate | 1 | 2 | STRING | NULLABLE | 未提供 | 验证者 · 地址 <br>INFERRED |
| cosmos_sdk_MsgUnjail | — | 0 | 27 | RECORD | NULLABLE | 未提供 | Cosmos · SDK · msg · unjail（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| cosmos_sdk_MsgUnjail.address | cosmos_sdk_MsgUnjail | 1 | 1 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| cosmos_sdk_MsgVerifyInvariant | — | 0 | 28 | RECORD | NULLABLE | 未提供 | Cosmos · SDK · msg · verify · invariant（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| cosmos_sdk_MsgVerifyInvariant.invariant_module_name | cosmos_sdk_MsgVerifyInvariant | 1 | 2 | STRING | NULLABLE | 未提供 | invariant · 模块 · 名称（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| cosmos_sdk_MsgVerifyInvariant.invariant_route | cosmos_sdk_MsgVerifyInvariant | 1 | 3 | STRING | NULLABLE | 未提供 | `invariant_route` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| cosmos_sdk_MsgVerifyInvariant.sender | cosmos_sdk_MsgVerifyInvariant | 1 | 1 | STRING | NULLABLE | 未提供 | 发送方 <br>INFERRED |
| cosmos_sdk_MsgVote | — | 0 | 29 | RECORD | NULLABLE | 未提供 | Cosmos · SDK · msg · vote（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| cosmos_sdk_MsgVote.option | cosmos_sdk_MsgVote | 1 | 3 | INTEGER | NULLABLE | 未提供 | `option` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| cosmos_sdk_MsgVote.proposal_id | cosmos_sdk_MsgVote | 1 | 1 | INTEGER | NULLABLE | 未提供 | proposal · 标识（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| cosmos_sdk_MsgVote.voter | cosmos_sdk_MsgVote | 1 | 2 | STRING | NULLABLE | 未提供 | `voter` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| cosmos_sdk_MsgWithdrawDelegationReward | — | 0 | 30 | RECORD | NULLABLE | 未提供 | Cosmos · SDK · msg · withdraw · 委托 · 奖励（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| cosmos_sdk_MsgWithdrawDelegationReward.delegator_address | cosmos_sdk_MsgWithdrawDelegationReward | 1 | 1 | STRING | NULLABLE | 未提供 | 委托者 · 地址 <br>INFERRED |
| cosmos_sdk_MsgWithdrawDelegationReward.validator_address | cosmos_sdk_MsgWithdrawDelegationReward | 1 | 2 | STRING | NULLABLE | 未提供 | 验证者 · 地址 <br>INFERRED |
| cosmos_sdk_MsgWithdrawValidatorCommission | — | 0 | 31 | RECORD | NULLABLE | 未提供 | Cosmos · SDK · msg · withdraw · 验证者 · 佣金（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| cosmos_sdk_MsgWithdrawValidatorCommission.validator_address | cosmos_sdk_MsgWithdrawValidatorCommission | 1 | 1 | STRING | NULLABLE | 未提供 | 验证者 · 地址 <br>INFERRED |
| message_type | — | 0 | 5 | STRING | REQUIRED | 未提供 | 消息 · 类型 <br>INFERRED |
| oracle_Activate | — | 0 | 6 | RECORD | NULLABLE | 未提供 | 预言机 · activate（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| oracle_Activate.validator | oracle_Activate | 1 | 1 | STRING | NULLABLE | 未提供 | 验证者 <br>INFERRED |
| oracle_AddReporter | — | 0 | 7 | RECORD | NULLABLE | 未提供 | 预言机 · add · 报告者（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| oracle_AddReporter.reporter | oracle_AddReporter | 1 | 1 | STRING | NULLABLE | 未提供 | 报告者 <br>INFERRED |
| oracle_AddReporter.validator | oracle_AddReporter | 1 | 2 | STRING | NULLABLE | 未提供 | 验证者 <br>INFERRED |
| oracle_CreateDataSource | — | 0 | 8 | RECORD | NULLABLE | 未提供 | 预言机 · create · 数据 · 来源（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| oracle_CreateDataSource.description | oracle_CreateDataSource | 1 | 2 | STRING | NULLABLE | 未提供 | 说明 <br>INFERRED |
| oracle_CreateDataSource.executable | oracle_CreateDataSource | 1 | 1 | BYTES | NULLABLE | 未提供 | 是否可执行 <br>INFERRED |
| oracle_CreateDataSource.name | oracle_CreateDataSource | 1 | 3 | STRING | NULLABLE | 未提供 | 名称 <br>INFERRED |
| oracle_CreateDataSource.owner | oracle_CreateDataSource | 1 | 5 | STRING | NULLABLE | 未提供 | 所有者 <br>INFERRED |
| oracle_CreateDataSource.sender | oracle_CreateDataSource | 1 | 4 | STRING | NULLABLE | 未提供 | 发送方 <br>INFERRED |
| oracle_CreateOracleScript | — | 0 | 9 | RECORD | NULLABLE | 未提供 | 预言机 · create · 预言机 · 脚本（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| oracle_CreateOracleScript.code | oracle_CreateOracleScript | 1 | 5 | BYTES | NULLABLE | 未提供 | 代码 <br>INFERRED |
| oracle_CreateOracleScript.description | oracle_CreateOracleScript | 1 | 3 | STRING | NULLABLE | 未提供 | 说明 <br>INFERRED |
| oracle_CreateOracleScript.name | oracle_CreateOracleScript | 1 | 4 | STRING | NULLABLE | 未提供 | 名称 <br>INFERRED |
| oracle_CreateOracleScript.owner | oracle_CreateOracleScript | 1 | 6 | STRING | NULLABLE | 未提供 | 所有者 <br>INFERRED |
| oracle_CreateOracleScript.schema | oracle_CreateOracleScript | 1 | 2 | STRING | NULLABLE | 未提供 | 结构定义 <br>INFERRED |
| oracle_CreateOracleScript.sender | oracle_CreateOracleScript | 1 | 1 | STRING | NULLABLE | 未提供 | 发送方 <br>INFERRED |
| oracle_EditDataSource | — | 0 | 10 | RECORD | NULLABLE | 未提供 | 预言机 · edit · 数据 · 来源（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| oracle_EditDataSource.data_source_id | oracle_EditDataSource | 1 | 6 | INTEGER | NULLABLE | 未提供 | 数据 · 来源 · 标识 <br>INFERRED |
| oracle_EditDataSource.description | oracle_EditDataSource | 1 | 3 | STRING | NULLABLE | 未提供 | 说明 <br>INFERRED |
| oracle_EditDataSource.executable | oracle_EditDataSource | 1 | 2 | STRING | NULLABLE | 未提供 | 是否可执行 <br>INFERRED |
| oracle_EditDataSource.name | oracle_EditDataSource | 1 | 4 | STRING | NULLABLE | 未提供 | 名称 <br>INFERRED |
| oracle_EditDataSource.owner | oracle_EditDataSource | 1 | 5 | STRING | NULLABLE | 未提供 | 所有者 <br>INFERRED |
| oracle_EditDataSource.sender | oracle_EditDataSource | 1 | 1 | STRING | NULLABLE | 未提供 | 发送方 <br>INFERRED |
| oracle_EditOracleScript | — | 0 | 11 | RECORD | NULLABLE | 未提供 | 预言机 · edit · 预言机 · 脚本（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| oracle_EditOracleScript.code | oracle_EditOracleScript | 1 | 6 | BYTES | NULLABLE | 未提供 | 代码 <br>INFERRED |
| oracle_EditOracleScript.description | oracle_EditOracleScript | 1 | 4 | STRING | NULLABLE | 未提供 | 说明 <br>INFERRED |
| oracle_EditOracleScript.name | oracle_EditOracleScript | 1 | 5 | STRING | NULLABLE | 未提供 | 名称 <br>INFERRED |
| oracle_EditOracleScript.oracle_script_id | oracle_EditOracleScript | 1 | 8 | INTEGER | NULLABLE | 未提供 | 预言机 · 脚本 · 标识 <br>INFERRED |
| oracle_EditOracleScript.owner | oracle_EditOracleScript | 1 | 7 | STRING | NULLABLE | 未提供 | 所有者 <br>INFERRED |
| oracle_EditOracleScript.schema | oracle_EditOracleScript | 1 | 3 | STRING | NULLABLE | 未提供 | 结构定义 <br>INFERRED |
| oracle_EditOracleScript.sender | oracle_EditOracleScript | 1 | 1 | STRING | NULLABLE | 未提供 | 发送方 <br>INFERRED |
| oracle_EditOracleScript.source_code_url | oracle_EditOracleScript | 1 | 2 | STRING | NULLABLE | 未提供 | 来源 · 代码 · url（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| oracle_RemoveReporter | — | 0 | 18 | RECORD | NULLABLE | 未提供 | 预言机 · remove · 报告者（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| oracle_RemoveReporter.reporter | oracle_RemoveReporter | 1 | 2 | STRING | NULLABLE | 未提供 | 报告者 <br>INFERRED |
| oracle_RemoveReporter.validator | oracle_RemoveReporter | 1 | 1 | STRING | NULLABLE | 未提供 | 验证者 <br>INFERRED |
| oracle_Report | — | 0 | 12 | RECORD | NULLABLE | 未提供 | 预言机 · report（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| oracle_Report.raw_reports | oracle_Report | 1 | 3 | RECORD | REPEATED | 未提供 | 原始 · reports（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| oracle_Report.raw_reports.data | oracle_Report.raw_reports | 2 | 2 | STRING | NULLABLE | 未提供 | 数据 <br>INFERRED |
| oracle_Report.raw_reports.exit_code | oracle_Report.raw_reports | 2 | 1 | INTEGER | NULLABLE | 未提供 | 退出 · 代码 <br>INFERRED |
| oracle_Report.raw_reports.external_id | oracle_Report.raw_reports | 2 | 3 | INTEGER | NULLABLE | 未提供 | 外部 · 标识 <br>INFERRED |
| oracle_Report.reporter | oracle_Report | 1 | 2 | STRING | NULLABLE | 未提供 | 报告者 <br>INFERRED |
| oracle_Report.request_id | oracle_Report | 1 | 4 | INTEGER | NULLABLE | 未提供 | 请求 · 标识 <br>INFERRED |
| oracle_Report.validator | oracle_Report | 1 | 1 | STRING | NULLABLE | 未提供 | 验证者 <br>INFERRED |
| oracle_Request | — | 0 | 13 | RECORD | NULLABLE | 未提供 | 预言机 · 请求 <br>INFERRED |
| oracle_Request.ask_count | oracle_Request | 1 | 2 | INTEGER | NULLABLE | 未提供 | ask · 数量（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| oracle_Request.calldata | oracle_Request | 1 | 3 | STRING | NULLABLE | 未提供 | 调用参数数据 <br>INFERRED |
| oracle_Request.min_count | oracle_Request | 1 | 4 | INTEGER | NULLABLE | 未提供 | 最小 · 数量 <br>INFERRED |
| oracle_Request.oracle_script_id | oracle_Request | 1 | 5 | INTEGER | NULLABLE | 未提供 | 预言机 · 脚本 · 标识 <br>INFERRED |
| oracle_Request.sender | oracle_Request | 1 | 1 | STRING | NULLABLE | 未提供 | 发送方 <br>INFERRED |
| txhash | — | 0 | 4 | STRING | REQUIRED | 未提供 | 交易哈希 <br>INFERRED |

#### oracle_requests

<!-- atlas-table "bigquery-public-data.crypto_band.oracle_requests" -->

`TABLE` · 粒度 包含 block_height 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / block_timestamp_truncated / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_height | — | 0 | 1 | INTEGER | NULLABLE | 未提供 | 区块 · 高度 <br>INFERRED |
| block_timestamp | — | 0 | 2 | STRING | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| block_timestamp_truncated | — | 0 | 3 | TIMESTAMP | NULLABLE | 未提供 | 截断到指定时间粒度的区块时间戳 <br>INFERRED |
| decoded_result | — | 0 | 8 | RECORD | NULLABLE | 未提供 | 已解码 · 结果 <br>INFERRED |
| decoded_result.calldata | decoded_result | 1 | 1 | STRING | NULLABLE | 未提供 | 调用参数数据 <br>INFERRED |
| decoded_result.result | decoded_result | 1 | 2 | STRING | NULLABLE | 未提供 | 结果 <br>INFERRED |
| oracle_request_id | — | 0 | 4 | INTEGER | NULLABLE | 未提供 | 预言机 · 请求 · 标识 <br>INFERRED |
| oracle_script | — | 0 | 9 | RECORD | NULLABLE | 未提供 | 预言机 · 脚本 <br>INFERRED |
| oracle_script.description | oracle_script | 1 | 3 | STRING | NULLABLE | 未提供 | 说明 <br>INFERRED |
| oracle_script.filename | oracle_script | 1 | 4 | STRING | NULLABLE | 未提供 | `filename` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| oracle_script.name | oracle_script | 1 | 2 | STRING | NULLABLE | 未提供 | 名称 <br>INFERRED |
| oracle_script.owner | oracle_script | 1 | 1 | STRING | NULLABLE | 未提供 | 所有者 <br>INFERRED |
| oracle_script.schema | oracle_script | 1 | 5 | STRING | NULLABLE | 未提供 | 结构定义 <br>INFERRED |
| oracle_script.source_code_url | oracle_script | 1 | 6 | STRING | NULLABLE | 未提供 | 来源 · 代码 · url（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| reports | — | 0 | 6 | RECORD | REPEATED | 未提供 | `reports` 字段（RECORD，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| reports.in_before_resolve | reports | 1 | 2 | BOOLEAN | NULLABLE | 未提供 | in · 早于 · resolve（BOOLEAN）；部分术语和业务口径待核验。 <br>INFERRED |
| reports.raw_reports | reports | 1 | 1 | RECORD | REPEATED | 未提供 | 原始 · reports（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| reports.raw_reports.data | reports.raw_reports | 2 | 2 | BYTES | NULLABLE | 未提供 | 数据 <br>INFERRED |
| reports.raw_reports.exit_code | reports.raw_reports | 2 | 1 | INTEGER | NULLABLE | 未提供 | 退出 · 代码 <br>INFERRED |
| reports.raw_reports.external_id | reports.raw_reports | 2 | 3 | INTEGER | NULLABLE | 未提供 | 外部 · 标识 <br>INFERRED |
| reports.validator | reports | 1 | 3 | STRING | NULLABLE | 未提供 | 验证者 <br>INFERRED |
| request | — | 0 | 5 | RECORD | NULLABLE | 未提供 | 请求 <br>INFERRED |
| request.calldata | request | 1 | 2 | STRING | NULLABLE | 未提供 | 调用参数数据 <br>INFERRED |
| request.min_count | request | 1 | 4 | INTEGER | NULLABLE | 未提供 | 最小 · 数量 <br>INFERRED |
| request.oracle_script_id | request | 1 | 1 | INTEGER | NULLABLE | 未提供 | 预言机 · 脚本 · 标识 <br>INFERRED |
| request.raw_requests | request | 1 | 7 | RECORD | REPEATED | 未提供 | 原始 · requests（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| request.raw_requests.calldata | request.raw_requests | 2 | 3 | STRING | NULLABLE | 未提供 | 调用参数数据 <br>INFERRED |
| request.raw_requests.data_source_id | request.raw_requests | 2 | 2 | INTEGER | NULLABLE | 未提供 | 数据 · 来源 · 标识 <br>INFERRED |
| request.raw_requests.external_id | request.raw_requests | 2 | 1 | INTEGER | NULLABLE | 未提供 | 外部 · 标识 <br>INFERRED |
| request.request_height | request | 1 | 5 | INTEGER | NULLABLE | 未提供 | 请求 · 高度 <br>INFERRED |
| request.request_time | request | 1 | 6 | TIMESTAMP | NULLABLE | 未提供 | 请求 · 时间 <br>INFERRED |
| request.requested_validators | request | 1 | 3 | STRING | REPEATED | 未提供 | `requested_validators` 字段（STRING，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| result | — | 0 | 7 | RECORD | NULLABLE | 未提供 | 结果 <br>INFERRED |
| result.request_packet_data | result | 1 | 1 | RECORD | NULLABLE | 未提供 | 请求 · packet · 数据（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| result.request_packet_data.ask_count | result.request_packet_data | 2 | 3 | INTEGER | NULLABLE | 未提供 | ask · 数量（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| result.request_packet_data.calldata | result.request_packet_data | 2 | 2 | STRING | NULLABLE | 未提供 | 调用参数数据 <br>INFERRED |
| result.request_packet_data.min_count | result.request_packet_data | 2 | 4 | INTEGER | NULLABLE | 未提供 | 最小 · 数量 <br>INFERRED |
| result.request_packet_data.oracle_script_id | result.request_packet_data | 2 | 1 | INTEGER | NULLABLE | 未提供 | 预言机 · 脚本 · 标识 <br>INFERRED |
| result.response_packet_data | result | 1 | 2 | RECORD | NULLABLE | 未提供 | response · packet · 数据（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| result.response_packet_data.ans_count | result.response_packet_data | 2 | 2 | INTEGER | NULLABLE | 未提供 | ans · 数量（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| result.response_packet_data.request_id | result.response_packet_data | 2 | 1 | INTEGER | NULLABLE | 未提供 | 请求 · 标识 <br>INFERRED |
| result.response_packet_data.request_time | result.response_packet_data | 2 | 3 | INTEGER | NULLABLE | 未提供 | 请求 · 时间 <br>INFERRED |
| result.response_packet_data.resolve_status | result.response_packet_data | 2 | 5 | INTEGER | NULLABLE | 未提供 | resolve · 状态码（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| result.response_packet_data.resolve_time | result.response_packet_data | 2 | 4 | INTEGER | NULLABLE | 未提供 | resolve · 时间（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| result.response_packet_data.result | result.response_packet_data | 2 | 6 | STRING | NULLABLE | 未提供 | 结果 <br>INFERRED |

#### transactions

<!-- atlas-table "bigquery-public-data.crypto_band.transactions" -->

`TABLE` · 粒度 交易（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / block_timestamp_truncated / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_height | — | 0 | 1 | INTEGER | REQUIRED | 未提供 | 区块 · 高度 <br>INFERRED |
| block_timestamp | — | 0 | 2 | STRING | REQUIRED | 未提供 | 区块时间戳 <br>INFERRED |
| block_timestamp_truncated | — | 0 | 3 | TIMESTAMP | REQUIRED | 未提供 | 截断到指定时间粒度的区块时间戳 <br>INFERRED |
| fee | — | 0 | 9 | RECORD | NULLABLE | 未提供 | 手续费 <br>INFERRED |
| fee.amount | fee | 1 | 1 | RECORD | REPEATED | 未提供 | 金额 <br>INFERRED |
| fee.amount.amount | fee.amount | 2 | 1 | INTEGER | NULLABLE | 未提供 | 金额 <br>INFERRED |
| fee.amount.denom | fee.amount | 2 | 2 | STRING | NULLABLE | 未提供 | 币种或面额标识 <br>INFERRED |
| fee.gas | fee | 1 | 2 | INTEGER | NULLABLE | 未提供 | Gas <br>INFERRED |
| gas_used | — | 0 | 7 | NUMERIC | NULLABLE | 未提供 | 已消耗的 Gas <br>INFERRED |
| gas_wanted | — | 0 | 6 | NUMERIC | NULLABLE | 未提供 | Gas · wanted（NUMERIC）；部分术语和业务口径待核验。 <br>INFERRED |
| memo | — | 0 | 10 | STRING | NULLABLE | 未提供 | 附言 <br>INFERRED |
| sender | — | 0 | 8 | STRING | NULLABLE | 未提供 | 发送方 <br>INFERRED |
| transaction_type | — | 0 | 5 | STRING | NULLABLE | 未提供 | 交易 · 类型 <br>INFERRED |
| txhash | — | 0 | 4 | STRING | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |

### public-data-finance.crypto_band

<!-- atlas-dataset public-data-finance.crypto_band 7 80 261 -->

**Mainnet / mainnet** · THIRD_PARTY · STALE_METADATA_365D · ACCESSIBLE

采集于 2026-11-26T11:46:58+00:00。位置 US。覆盖范围 —。

用途与来源说明 —。 [发现来源](https://raw.githubusercontent.com/blockchain-etl/public-datasets/master/README.md)

分类依据 数据集标识与链名称映射；Atlas 架构分类；侧链或执行子网按已采集范围标注；最近一张表的 API 最后修改时间超过 365 天；仅为元数据静默信号；公开目录上下文与数据集命名；未单列网络的链历史数据默认主网；项目所有者与发现来源。

[逻辑 ER 图源](../../diagrams/er/public-data-finance.crypto_band.mmd) · 已采集 7 表、261 字段路径。

#### block_events

<!-- atlas-table "public-data-finance.crypto_band.block_events" -->

`TABLE` · 粒度 包含 block_height 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / block_timestamp_truncated / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| attributes | — | 0 | 6 | RECORD | REPEATED | 未提供 | 属性 <br>INFERRED |
| attributes.key | attributes | 1 | 1 | STRING | NULLABLE | 未提供 | 键 <br>INFERRED |
| attributes.value | attributes | 1 | 2 | STRING | NULLABLE | 未提供 | 值 <br>INFERRED |
| block_event_type | — | 0 | 5 | STRING | REQUIRED | 未提供 | 区块 · 事件 · 类型 <br>INFERRED |
| block_height | — | 0 | 1 | INTEGER | NULLABLE | 未提供 | 区块 · 高度 <br>INFERRED |
| block_timestamp | — | 0 | 2 | STRING | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| block_timestamp_truncated | — | 0 | 3 | TIMESTAMP | NULLABLE | 未提供 | 截断到指定时间粒度的区块时间戳 <br>INFERRED |
| event_type | — | 0 | 4 | STRING | REQUIRED | 未提供 | 事件 · 类型 <br>INFERRED |

#### blocks

<!-- atlas-table "public-data-finance.crypto_band.blocks" -->

`TABLE` · 粒度 区块（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / block_timestamp_truncated / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| app_hash | — | 0 | 11 | STRING | REQUIRED | 未提供 | app · 哈希值（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| block_hash | — | 0 | 4 | STRING | NULLABLE | 未提供 | 区块哈希 <br>INFERRED |
| block_height | — | 0 | 1 | INTEGER | REQUIRED | 未提供 | 区块 · 高度 <br>INFERRED |
| block_timestamp | — | 0 | 2 | STRING | REQUIRED | 未提供 | 区块时间戳 <br>INFERRED |
| block_timestamp_truncated | — | 0 | 3 | TIMESTAMP | REQUIRED | 未提供 | 截断到指定时间粒度的区块时间戳 <br>INFERRED |
| consensus_hash | — | 0 | 10 | STRING | REQUIRED | 未提供 | 共识 · 哈希值 <br>INFERRED |
| data_hash | — | 0 | 7 | STRING | REQUIRED | 未提供 | 数据 · 哈希值 <br>INFERRED |
| evidence_hash | — | 0 | 13 | STRING | REQUIRED | 未提供 | evidence · 哈希值（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| last_commit_hash | — | 0 | 6 | STRING | REQUIRED | 未提供 | 最近一次 · commit · 哈希值（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| last_results_hash | — | 0 | 12 | STRING | REQUIRED | 未提供 | 最近一次 · results · 哈希值（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| next_validators_hash | — | 0 | 9 | STRING | REQUIRED | 未提供 | next · validators · 哈希值（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| proposer_address | — | 0 | 5 | STRING | REQUIRED | 未提供 | 提议者 · 地址 <br>INFERRED |
| signatures | — | 0 | 14 | RECORD | REPEATED | 未提供 | 签名 <br>INFERRED |
| signatures.block_id_flag | signatures | 1 | 1 | INTEGER | NULLABLE | 未提供 | 区块 · 标识 · flag（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| signatures.signatures | signatures | 1 | 4 | RECORD | NULLABLE | 未提供 | 签名 <br>INFERRED |
| signatures.signatures.block_id_flag | signatures.signatures | 2 | 1 | INTEGER | NULLABLE | 未提供 | 区块 · 标识 · flag（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| signatures.signatures.signature | signatures.signatures | 2 | 4 | STRING | NULLABLE | 未提供 | 签名 <br>INFERRED |
| signatures.signatures.timestamp | signatures.signatures | 2 | 3 | TIMESTAMP | NULLABLE | 未提供 | 时间戳 <br>INFERRED |
| signatures.signatures.validator_address | signatures.signatures | 2 | 2 | STRING | NULLABLE | 未提供 | 验证者 · 地址 <br>INFERRED |
| signatures.timestamp | signatures | 1 | 3 | TIMESTAMP | NULLABLE | 未提供 | 时间戳 <br>INFERRED |
| signatures.validator_address | signatures | 1 | 2 | STRING | NULLABLE | 未提供 | 验证者 · 地址 <br>INFERRED |
| validators_hash | — | 0 | 8 | STRING | REQUIRED | 未提供 | validators · 哈希值（STRING）；部分术语和业务口径待核验。 <br>INFERRED |

#### errors

<!-- atlas-table "public-data-finance.crypto_band.errors" -->

`TABLE` · 粒度 处理异常条目（按表名语义推定，未验证唯一键）。

原始表说明 Band ETL Streaming Errors。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| errors | — | 0 | 2 | STRING | NULLABLE | Insert errors serialized to json string | `errors` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| tableRow | — | 0 | 1 | STRING | NULLABLE | Failed TableRow serialized to json string | `tableRow` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |

#### logs

<!-- atlas-table "public-data-finance.crypto_band.logs" -->

`TABLE` · 粒度 日志条目（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / block_timestamp_truncated / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_height | — | 0 | 1 | INTEGER | NULLABLE | 未提供 | 区块 · 高度 <br>INFERRED |
| block_timestamp | — | 0 | 2 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| block_timestamp_truncated | — | 0 | 3 | TIMESTAMP | NULLABLE | 未提供 | 截断到指定时间粒度的区块时间戳 <br>INFERRED |
| events | — | 0 | 8 | RECORD | REPEATED | 未提供 | 事件 <br>INFERRED |
| events.attributes | events | 1 | 2 | RECORD | REPEATED | 未提供 | 属性 <br>INFERRED |
| events.attributes.key | events.attributes | 2 | 1 | STRING | NULLABLE | 未提供 | 键 <br>INFERRED |
| events.attributes.value | events.attributes | 2 | 2 | STRING | NULLABLE | 未提供 | 值 <br>INFERRED |
| events.type | events | 1 | 1 | STRING | NULLABLE | 未提供 | 类型 <br>INFERRED |
| log | — | 0 | 7 | STRING | NULLABLE | 未提供 | 日志 <br>INFERRED |
| log_index | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 日志的索引 <br>INFERRED |
| msg_index | — | 0 | 6 | INTEGER | NULLABLE | 未提供 | msg · 索引（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| txhash | — | 0 | 4 | STRING | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |

#### messages

<!-- atlas-table "public-data-finance.crypto_band.messages" -->

`TABLE` · 粒度 消息（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / block_timestamp_truncated / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_height | — | 0 | 1 | INTEGER | REQUIRED | 未提供 | 区块 · 高度 <br>INFERRED |
| block_timestamp | — | 0 | 2 | STRING | REQUIRED | 未提供 | 区块时间戳 <br>INFERRED |
| block_timestamp_truncated | — | 0 | 3 | TIMESTAMP | REQUIRED | 未提供 | 截断到指定时间粒度的区块时间戳 <br>INFERRED |
| cosmos_sdk_MsgBeginRedelegate | — | 0 | 19 | RECORD | NULLABLE | 未提供 | Cosmos · SDK · msg · begin · redelegate（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| cosmos_sdk_MsgBeginRedelegate.amount | cosmos_sdk_MsgBeginRedelegate | 1 | 4 | RECORD | NULLABLE | 未提供 | 金额 <br>INFERRED |
| cosmos_sdk_MsgBeginRedelegate.amount.amount | cosmos_sdk_MsgBeginRedelegate.amount | 2 | 1 | INTEGER | NULLABLE | 未提供 | 金额 <br>INFERRED |
| cosmos_sdk_MsgBeginRedelegate.amount.denom | cosmos_sdk_MsgBeginRedelegate.amount | 2 | 2 | STRING | NULLABLE | 未提供 | 币种或面额标识 <br>INFERRED |
| cosmos_sdk_MsgBeginRedelegate.delegator_address | cosmos_sdk_MsgBeginRedelegate | 1 | 1 | STRING | NULLABLE | 未提供 | 委托者 · 地址 <br>INFERRED |
| cosmos_sdk_MsgBeginRedelegate.validator_dst_address | cosmos_sdk_MsgBeginRedelegate | 1 | 3 | STRING | NULLABLE | 未提供 | 验证者 · dst · 地址（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| cosmos_sdk_MsgBeginRedelegate.validator_src_address | cosmos_sdk_MsgBeginRedelegate | 1 | 2 | STRING | NULLABLE | 未提供 | 验证者 · src · 地址（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| cosmos_sdk_MsgCreateValidator | — | 0 | 20 | RECORD | NULLABLE | 未提供 | Cosmos · SDK · msg · create · 验证者（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| cosmos_sdk_MsgCreateValidator.commission | cosmos_sdk_MsgCreateValidator | 1 | 2 | RECORD | NULLABLE | 未提供 | 佣金 <br>INFERRED |
| cosmos_sdk_MsgCreateValidator.commission.max_change_rate | cosmos_sdk_MsgCreateValidator.commission | 2 | 3 | STRING | NULLABLE | 未提供 | 最大 · 变动 · rate（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| cosmos_sdk_MsgCreateValidator.commission.max_rate | cosmos_sdk_MsgCreateValidator.commission | 2 | 2 | STRING | NULLABLE | 未提供 | 最大 · rate（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| cosmos_sdk_MsgCreateValidator.commission.rate | cosmos_sdk_MsgCreateValidator.commission | 2 | 1 | STRING | NULLABLE | 未提供 | `rate` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| cosmos_sdk_MsgCreateValidator.delegator_address | cosmos_sdk_MsgCreateValidator | 1 | 4 | STRING | NULLABLE | 未提供 | 委托者 · 地址 <br>INFERRED |
| cosmos_sdk_MsgCreateValidator.description | cosmos_sdk_MsgCreateValidator | 1 | 1 | RECORD | NULLABLE | 未提供 | 说明 <br>INFERRED |
| cosmos_sdk_MsgCreateValidator.description.details | cosmos_sdk_MsgCreateValidator.description | 2 | 5 | STRING | NULLABLE | 未提供 | `details` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| cosmos_sdk_MsgCreateValidator.description.identity | cosmos_sdk_MsgCreateValidator.description | 2 | 2 | STRING | NULLABLE | 未提供 | `identity` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| cosmos_sdk_MsgCreateValidator.description.moniker | cosmos_sdk_MsgCreateValidator.description | 2 | 1 | STRING | NULLABLE | 未提供 | `moniker` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| cosmos_sdk_MsgCreateValidator.description.security_contact | cosmos_sdk_MsgCreateValidator.description | 2 | 4 | STRING | NULLABLE | 未提供 | `security_contact` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| cosmos_sdk_MsgCreateValidator.description.website | cosmos_sdk_MsgCreateValidator.description | 2 | 3 | STRING | NULLABLE | 未提供 | `website` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| cosmos_sdk_MsgCreateValidator.min_self_delegation | cosmos_sdk_MsgCreateValidator | 1 | 3 | INTEGER | NULLABLE | 未提供 | 最小 · self · 委托（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| cosmos_sdk_MsgCreateValidator.pubkey | cosmos_sdk_MsgCreateValidator | 1 | 6 | STRING | NULLABLE | 未提供 | 公钥 <br>INFERRED |
| cosmos_sdk_MsgCreateValidator.validator_address | cosmos_sdk_MsgCreateValidator | 1 | 5 | STRING | NULLABLE | 未提供 | 验证者 · 地址 <br>INFERRED |
| cosmos_sdk_MsgCreateValidator.value | cosmos_sdk_MsgCreateValidator | 1 | 7 | RECORD | NULLABLE | 未提供 | 值 <br>INFERRED |
| cosmos_sdk_MsgCreateValidator.value.amount | cosmos_sdk_MsgCreateValidator.value | 2 | 1 | INTEGER | NULLABLE | 未提供 | 金额 <br>INFERRED |
| cosmos_sdk_MsgCreateValidator.value.denom | cosmos_sdk_MsgCreateValidator.value | 2 | 2 | STRING | NULLABLE | 未提供 | 币种或面额标识 <br>INFERRED |
| cosmos_sdk_MsgDelegate | — | 0 | 14 | RECORD | NULLABLE | 未提供 | Cosmos · SDK · msg · 受托方（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| cosmos_sdk_MsgDelegate.amount | cosmos_sdk_MsgDelegate | 1 | 1 | RECORD | NULLABLE | 未提供 | 金额 <br>INFERRED |
| cosmos_sdk_MsgDelegate.amount.amount | cosmos_sdk_MsgDelegate.amount | 2 | 1 | INTEGER | NULLABLE | 未提供 | 金额 <br>INFERRED |
| cosmos_sdk_MsgDelegate.amount.denom | cosmos_sdk_MsgDelegate.amount | 2 | 2 | STRING | NULLABLE | 未提供 | 币种或面额标识 <br>INFERRED |
| cosmos_sdk_MsgDelegate.delegator_address | cosmos_sdk_MsgDelegate | 1 | 3 | STRING | NULLABLE | 未提供 | 委托者 · 地址 <br>INFERRED |
| cosmos_sdk_MsgDelegate.validator_address | cosmos_sdk_MsgDelegate | 1 | 2 | STRING | NULLABLE | 未提供 | 验证者 · 地址 <br>INFERRED |
| cosmos_sdk_MsgDeposit | — | 0 | 21 | RECORD | NULLABLE | 未提供 | Cosmos · SDK · msg · 存入（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| cosmos_sdk_MsgDeposit.amount | cosmos_sdk_MsgDeposit | 1 | 3 | RECORD | NULLABLE | 未提供 | 金额 <br>INFERRED |
| cosmos_sdk_MsgDeposit.amount.amount | cosmos_sdk_MsgDeposit.amount | 2 | 1 | INTEGER | NULLABLE | 未提供 | 金额 <br>INFERRED |
| cosmos_sdk_MsgDeposit.amount.denom | cosmos_sdk_MsgDeposit.amount | 2 | 2 | STRING | NULLABLE | 未提供 | 币种或面额标识 <br>INFERRED |
| cosmos_sdk_MsgDeposit.depositor | cosmos_sdk_MsgDeposit | 1 | 2 | STRING | NULLABLE | 未提供 | `depositor` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| cosmos_sdk_MsgDeposit.proposal_id | cosmos_sdk_MsgDeposit | 1 | 1 | INTEGER | NULLABLE | 未提供 | proposal · 标识（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| cosmos_sdk_MsgEditValidator | — | 0 | 15 | RECORD | NULLABLE | 未提供 | Cosmos · SDK · msg · edit · 验证者（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| cosmos_sdk_MsgEditValidator.address | cosmos_sdk_MsgEditValidator | 1 | 2 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| cosmos_sdk_MsgEditValidator.commission_rate | cosmos_sdk_MsgEditValidator | 1 | 1 | STRING | NULLABLE | 未提供 | 佣金 · rate（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| cosmos_sdk_MsgEditValidator.description | cosmos_sdk_MsgEditValidator | 1 | 4 | RECORD | NULLABLE | 未提供 | 说明 <br>INFERRED |
| cosmos_sdk_MsgEditValidator.description.details | cosmos_sdk_MsgEditValidator.description | 2 | 1 | STRING | NULLABLE | 未提供 | `details` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| cosmos_sdk_MsgEditValidator.description.identity | cosmos_sdk_MsgEditValidator.description | 2 | 4 | STRING | NULLABLE | 未提供 | `identity` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| cosmos_sdk_MsgEditValidator.description.moniker | cosmos_sdk_MsgEditValidator.description | 2 | 5 | STRING | NULLABLE | 未提供 | `moniker` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| cosmos_sdk_MsgEditValidator.description.security_contact | cosmos_sdk_MsgEditValidator.description | 2 | 2 | STRING | NULLABLE | 未提供 | `security_contact` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| cosmos_sdk_MsgEditValidator.description.website | cosmos_sdk_MsgEditValidator.description | 2 | 3 | STRING | NULLABLE | 未提供 | `website` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| cosmos_sdk_MsgEditValidator.min_self_delegation | cosmos_sdk_MsgEditValidator | 1 | 3 | STRING | NULLABLE | 未提供 | 最小 · self · 委托（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| cosmos_sdk_MsgFundCommunityPool | — | 0 | 22 | RECORD | NULLABLE | 未提供 | Cosmos · SDK · msg · fund · community · 资金池（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| cosmos_sdk_MsgFundCommunityPool.amount | cosmos_sdk_MsgFundCommunityPool | 1 | 2 | RECORD | NULLABLE | 未提供 | 金额 <br>INFERRED |
| cosmos_sdk_MsgFundCommunityPool.amount.amount | cosmos_sdk_MsgFundCommunityPool.amount | 2 | 1 | INTEGER | NULLABLE | 未提供 | 金额 <br>INFERRED |
| cosmos_sdk_MsgFundCommunityPool.amount.denom | cosmos_sdk_MsgFundCommunityPool.amount | 2 | 2 | STRING | NULLABLE | 未提供 | 币种或面额标识 <br>INFERRED |
| cosmos_sdk_MsgFundCommunityPool.depositor | cosmos_sdk_MsgFundCommunityPool | 1 | 1 | STRING | NULLABLE | 未提供 | `depositor` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| cosmos_sdk_MsgModifyWithdrawAddress | — | 0 | 23 | RECORD | NULLABLE | 未提供 | Cosmos · SDK · msg · modify · withdraw · 地址（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| cosmos_sdk_MsgModifyWithdrawAddress.delegator_address | cosmos_sdk_MsgModifyWithdrawAddress | 1 | 1 | STRING | NULLABLE | 未提供 | 委托者 · 地址 <br>INFERRED |
| cosmos_sdk_MsgModifyWithdrawAddress.withdraw_address | cosmos_sdk_MsgModifyWithdrawAddress | 1 | 2 | STRING | NULLABLE | 未提供 | withdraw · 地址（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| cosmos_sdk_MsgMultiSend | — | 0 | 16 | RECORD | NULLABLE | 未提供 | Cosmos · SDK · msg · multi · send（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| cosmos_sdk_MsgMultiSend.inputs | cosmos_sdk_MsgMultiSend | 1 | 2 | RECORD | REPEATED | 未提供 | 输入项 <br>INFERRED |
| cosmos_sdk_MsgMultiSend.inputs.address | cosmos_sdk_MsgMultiSend.inputs | 2 | 2 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| cosmos_sdk_MsgMultiSend.inputs.coins | cosmos_sdk_MsgMultiSend.inputs | 2 | 1 | RECORD | REPEATED | 未提供 | 币 <br>INFERRED |
| cosmos_sdk_MsgMultiSend.inputs.coins.amount | cosmos_sdk_MsgMultiSend.inputs.coins | 3 | 1 | INTEGER | NULLABLE | 未提供 | 金额 <br>INFERRED |
| cosmos_sdk_MsgMultiSend.inputs.coins.denom | cosmos_sdk_MsgMultiSend.inputs.coins | 3 | 2 | STRING | NULLABLE | 未提供 | 币种或面额标识 <br>INFERRED |
| cosmos_sdk_MsgMultiSend.outputs | cosmos_sdk_MsgMultiSend | 1 | 1 | RECORD | REPEATED | 未提供 | 输出项 <br>INFERRED |
| cosmos_sdk_MsgMultiSend.outputs.address | cosmos_sdk_MsgMultiSend.outputs | 2 | 2 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| cosmos_sdk_MsgMultiSend.outputs.coins | cosmos_sdk_MsgMultiSend.outputs | 2 | 1 | RECORD | REPEATED | 未提供 | 币 <br>INFERRED |
| cosmos_sdk_MsgMultiSend.outputs.coins.amount | cosmos_sdk_MsgMultiSend.outputs.coins | 3 | 1 | INTEGER | NULLABLE | 未提供 | 金额 <br>INFERRED |
| cosmos_sdk_MsgMultiSend.outputs.coins.denom | cosmos_sdk_MsgMultiSend.outputs.coins | 3 | 2 | STRING | NULLABLE | 未提供 | 币种或面额标识 <br>INFERRED |
| cosmos_sdk_MsgSend | — | 0 | 17 | RECORD | NULLABLE | 未提供 | Cosmos · SDK · msg · send（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| cosmos_sdk_MsgSend.amount | cosmos_sdk_MsgSend | 1 | 2 | RECORD | REPEATED | 未提供 | 金额 <br>INFERRED |
| cosmos_sdk_MsgSend.amount.amount | cosmos_sdk_MsgSend.amount | 2 | 1 | INTEGER | NULLABLE | 未提供 | 金额 <br>INFERRED |
| cosmos_sdk_MsgSend.amount.denom | cosmos_sdk_MsgSend.amount | 2 | 2 | STRING | NULLABLE | 未提供 | 币种或面额标识 <br>INFERRED |
| cosmos_sdk_MsgSend.from_address | cosmos_sdk_MsgSend | 1 | 3 | STRING | NULLABLE | 未提供 | 发送方地址 <br>INFERRED |
| cosmos_sdk_MsgSend.to_address | cosmos_sdk_MsgSend | 1 | 1 | STRING | NULLABLE | 未提供 | 接收方地址 <br>INFERRED |
| cosmos_sdk_MsgSubmitEvidence | — | 0 | 24 | RECORD | NULLABLE | 未提供 | Cosmos · SDK · msg · submit · evidence（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| cosmos_sdk_MsgSubmitEvidence.evidence | cosmos_sdk_MsgSubmitEvidence | 1 | 2 | STRING | NULLABLE | 未提供 | `evidence` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| cosmos_sdk_MsgSubmitEvidence.submitter | cosmos_sdk_MsgSubmitEvidence | 1 | 1 | STRING | NULLABLE | 未提供 | `submitter` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| cosmos_sdk_MsgSubmitProposal | — | 0 | 25 | RECORD | NULLABLE | 未提供 | Cosmos · SDK · msg · submit · proposal（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| cosmos_sdk_MsgSubmitProposal.content | cosmos_sdk_MsgSubmitProposal | 1 | 1 | STRING | NULLABLE | 未提供 | 内容 <br>INFERRED |
| cosmos_sdk_MsgSubmitProposal.initial_deposit | cosmos_sdk_MsgSubmitProposal | 1 | 3 | RECORD | NULLABLE | 未提供 | 初始 · 存入 <br>INFERRED |
| cosmos_sdk_MsgSubmitProposal.initial_deposit.amount | cosmos_sdk_MsgSubmitProposal.initial_deposit | 2 | 1 | INTEGER | NULLABLE | 未提供 | 金额 <br>INFERRED |
| cosmos_sdk_MsgSubmitProposal.initial_deposit.denom | cosmos_sdk_MsgSubmitProposal.initial_deposit | 2 | 2 | STRING | NULLABLE | 未提供 | 币种或面额标识 <br>INFERRED |
| cosmos_sdk_MsgSubmitProposal.proposer | cosmos_sdk_MsgSubmitProposal | 1 | 2 | STRING | NULLABLE | 未提供 | 提议者 <br>INFERRED |
| cosmos_sdk_MsgUndelegate | — | 0 | 26 | RECORD | NULLABLE | 未提供 | Cosmos · SDK · msg · undelegate（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| cosmos_sdk_MsgUndelegate.amount | cosmos_sdk_MsgUndelegate | 1 | 3 | RECORD | NULLABLE | 未提供 | 金额 <br>INFERRED |
| cosmos_sdk_MsgUndelegate.amount.amount | cosmos_sdk_MsgUndelegate.amount | 2 | 1 | INTEGER | NULLABLE | 未提供 | 金额 <br>INFERRED |
| cosmos_sdk_MsgUndelegate.amount.denom | cosmos_sdk_MsgUndelegate.amount | 2 | 2 | STRING | NULLABLE | 未提供 | 币种或面额标识 <br>INFERRED |
| cosmos_sdk_MsgUndelegate.delegator_address | cosmos_sdk_MsgUndelegate | 1 | 1 | STRING | NULLABLE | 未提供 | 委托者 · 地址 <br>INFERRED |
| cosmos_sdk_MsgUndelegate.validator_address | cosmos_sdk_MsgUndelegate | 1 | 2 | STRING | NULLABLE | 未提供 | 验证者 · 地址 <br>INFERRED |
| cosmos_sdk_MsgUnjail | — | 0 | 27 | RECORD | NULLABLE | 未提供 | Cosmos · SDK · msg · unjail（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| cosmos_sdk_MsgUnjail.address | cosmos_sdk_MsgUnjail | 1 | 1 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| cosmos_sdk_MsgVerifyInvariant | — | 0 | 28 | RECORD | NULLABLE | 未提供 | Cosmos · SDK · msg · verify · invariant（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| cosmos_sdk_MsgVerifyInvariant.invariant_module_name | cosmos_sdk_MsgVerifyInvariant | 1 | 2 | STRING | NULLABLE | 未提供 | invariant · 模块 · 名称（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| cosmos_sdk_MsgVerifyInvariant.invariant_route | cosmos_sdk_MsgVerifyInvariant | 1 | 3 | STRING | NULLABLE | 未提供 | `invariant_route` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| cosmos_sdk_MsgVerifyInvariant.sender | cosmos_sdk_MsgVerifyInvariant | 1 | 1 | STRING | NULLABLE | 未提供 | 发送方 <br>INFERRED |
| cosmos_sdk_MsgVote | — | 0 | 29 | RECORD | NULLABLE | 未提供 | Cosmos · SDK · msg · vote（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| cosmos_sdk_MsgVote.option | cosmos_sdk_MsgVote | 1 | 3 | INTEGER | NULLABLE | 未提供 | `option` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| cosmos_sdk_MsgVote.proposal_id | cosmos_sdk_MsgVote | 1 | 1 | INTEGER | NULLABLE | 未提供 | proposal · 标识（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| cosmos_sdk_MsgVote.voter | cosmos_sdk_MsgVote | 1 | 2 | STRING | NULLABLE | 未提供 | `voter` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| cosmos_sdk_MsgWithdrawDelegationReward | — | 0 | 30 | RECORD | NULLABLE | 未提供 | Cosmos · SDK · msg · withdraw · 委托 · 奖励（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| cosmos_sdk_MsgWithdrawDelegationReward.delegator_address | cosmos_sdk_MsgWithdrawDelegationReward | 1 | 1 | STRING | NULLABLE | 未提供 | 委托者 · 地址 <br>INFERRED |
| cosmos_sdk_MsgWithdrawDelegationReward.validator_address | cosmos_sdk_MsgWithdrawDelegationReward | 1 | 2 | STRING | NULLABLE | 未提供 | 验证者 · 地址 <br>INFERRED |
| cosmos_sdk_MsgWithdrawValidatorCommission | — | 0 | 31 | RECORD | NULLABLE | 未提供 | Cosmos · SDK · msg · withdraw · 验证者 · 佣金（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| cosmos_sdk_MsgWithdrawValidatorCommission.validator_address | cosmos_sdk_MsgWithdrawValidatorCommission | 1 | 1 | STRING | NULLABLE | 未提供 | 验证者 · 地址 <br>INFERRED |
| message_type | — | 0 | 5 | STRING | REQUIRED | 未提供 | 消息 · 类型 <br>INFERRED |
| oracle_Activate | — | 0 | 6 | RECORD | NULLABLE | 未提供 | 预言机 · activate（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| oracle_Activate.validator | oracle_Activate | 1 | 1 | STRING | NULLABLE | 未提供 | 验证者 <br>INFERRED |
| oracle_AddReporter | — | 0 | 7 | RECORD | NULLABLE | 未提供 | 预言机 · add · 报告者（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| oracle_AddReporter.reporter | oracle_AddReporter | 1 | 1 | STRING | NULLABLE | 未提供 | 报告者 <br>INFERRED |
| oracle_AddReporter.validator | oracle_AddReporter | 1 | 2 | STRING | NULLABLE | 未提供 | 验证者 <br>INFERRED |
| oracle_CreateDataSource | — | 0 | 8 | RECORD | NULLABLE | 未提供 | 预言机 · create · 数据 · 来源（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| oracle_CreateDataSource.description | oracle_CreateDataSource | 1 | 2 | STRING | NULLABLE | 未提供 | 说明 <br>INFERRED |
| oracle_CreateDataSource.executable | oracle_CreateDataSource | 1 | 1 | BYTES | NULLABLE | 未提供 | 是否可执行 <br>INFERRED |
| oracle_CreateDataSource.name | oracle_CreateDataSource | 1 | 3 | STRING | NULLABLE | 未提供 | 名称 <br>INFERRED |
| oracle_CreateDataSource.owner | oracle_CreateDataSource | 1 | 5 | STRING | NULLABLE | 未提供 | 所有者 <br>INFERRED |
| oracle_CreateDataSource.sender | oracle_CreateDataSource | 1 | 4 | STRING | NULLABLE | 未提供 | 发送方 <br>INFERRED |
| oracle_CreateOracleScript | — | 0 | 9 | RECORD | NULLABLE | 未提供 | 预言机 · create · 预言机 · 脚本（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| oracle_CreateOracleScript.code | oracle_CreateOracleScript | 1 | 5 | BYTES | NULLABLE | 未提供 | 代码 <br>INFERRED |
| oracle_CreateOracleScript.description | oracle_CreateOracleScript | 1 | 3 | STRING | NULLABLE | 未提供 | 说明 <br>INFERRED |
| oracle_CreateOracleScript.name | oracle_CreateOracleScript | 1 | 4 | STRING | NULLABLE | 未提供 | 名称 <br>INFERRED |
| oracle_CreateOracleScript.owner | oracle_CreateOracleScript | 1 | 6 | STRING | NULLABLE | 未提供 | 所有者 <br>INFERRED |
| oracle_CreateOracleScript.schema | oracle_CreateOracleScript | 1 | 2 | STRING | NULLABLE | 未提供 | 结构定义 <br>INFERRED |
| oracle_CreateOracleScript.sender | oracle_CreateOracleScript | 1 | 1 | STRING | NULLABLE | 未提供 | 发送方 <br>INFERRED |
| oracle_EditDataSource | — | 0 | 10 | RECORD | NULLABLE | 未提供 | 预言机 · edit · 数据 · 来源（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| oracle_EditDataSource.data_source_id | oracle_EditDataSource | 1 | 6 | INTEGER | NULLABLE | 未提供 | 数据 · 来源 · 标识 <br>INFERRED |
| oracle_EditDataSource.description | oracle_EditDataSource | 1 | 3 | STRING | NULLABLE | 未提供 | 说明 <br>INFERRED |
| oracle_EditDataSource.executable | oracle_EditDataSource | 1 | 2 | STRING | NULLABLE | 未提供 | 是否可执行 <br>INFERRED |
| oracle_EditDataSource.name | oracle_EditDataSource | 1 | 4 | STRING | NULLABLE | 未提供 | 名称 <br>INFERRED |
| oracle_EditDataSource.owner | oracle_EditDataSource | 1 | 5 | STRING | NULLABLE | 未提供 | 所有者 <br>INFERRED |
| oracle_EditDataSource.sender | oracle_EditDataSource | 1 | 1 | STRING | NULLABLE | 未提供 | 发送方 <br>INFERRED |
| oracle_EditOracleScript | — | 0 | 11 | RECORD | NULLABLE | 未提供 | 预言机 · edit · 预言机 · 脚本（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| oracle_EditOracleScript.code | oracle_EditOracleScript | 1 | 6 | BYTES | NULLABLE | 未提供 | 代码 <br>INFERRED |
| oracle_EditOracleScript.description | oracle_EditOracleScript | 1 | 4 | STRING | NULLABLE | 未提供 | 说明 <br>INFERRED |
| oracle_EditOracleScript.name | oracle_EditOracleScript | 1 | 5 | STRING | NULLABLE | 未提供 | 名称 <br>INFERRED |
| oracle_EditOracleScript.oracle_script_id | oracle_EditOracleScript | 1 | 8 | INTEGER | NULLABLE | 未提供 | 预言机 · 脚本 · 标识 <br>INFERRED |
| oracle_EditOracleScript.owner | oracle_EditOracleScript | 1 | 7 | STRING | NULLABLE | 未提供 | 所有者 <br>INFERRED |
| oracle_EditOracleScript.schema | oracle_EditOracleScript | 1 | 3 | STRING | NULLABLE | 未提供 | 结构定义 <br>INFERRED |
| oracle_EditOracleScript.sender | oracle_EditOracleScript | 1 | 1 | STRING | NULLABLE | 未提供 | 发送方 <br>INFERRED |
| oracle_EditOracleScript.source_code_url | oracle_EditOracleScript | 1 | 2 | STRING | NULLABLE | 未提供 | 来源 · 代码 · url（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| oracle_RemoveReporter | — | 0 | 18 | RECORD | NULLABLE | 未提供 | 预言机 · remove · 报告者（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| oracle_RemoveReporter.reporter | oracle_RemoveReporter | 1 | 2 | STRING | NULLABLE | 未提供 | 报告者 <br>INFERRED |
| oracle_RemoveReporter.validator | oracle_RemoveReporter | 1 | 1 | STRING | NULLABLE | 未提供 | 验证者 <br>INFERRED |
| oracle_Report | — | 0 | 12 | RECORD | NULLABLE | 未提供 | 预言机 · report（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| oracle_Report.raw_reports | oracle_Report | 1 | 3 | RECORD | REPEATED | 未提供 | 原始 · reports（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| oracle_Report.raw_reports.data | oracle_Report.raw_reports | 2 | 2 | STRING | NULLABLE | 未提供 | 数据 <br>INFERRED |
| oracle_Report.raw_reports.exit_code | oracle_Report.raw_reports | 2 | 1 | INTEGER | NULLABLE | 未提供 | 退出 · 代码 <br>INFERRED |
| oracle_Report.raw_reports.external_id | oracle_Report.raw_reports | 2 | 3 | INTEGER | NULLABLE | 未提供 | 外部 · 标识 <br>INFERRED |
| oracle_Report.reporter | oracle_Report | 1 | 2 | STRING | NULLABLE | 未提供 | 报告者 <br>INFERRED |
| oracle_Report.request_id | oracle_Report | 1 | 4 | INTEGER | NULLABLE | 未提供 | 请求 · 标识 <br>INFERRED |
| oracle_Report.validator | oracle_Report | 1 | 1 | STRING | NULLABLE | 未提供 | 验证者 <br>INFERRED |
| oracle_Request | — | 0 | 13 | RECORD | NULLABLE | 未提供 | 预言机 · 请求 <br>INFERRED |
| oracle_Request.ask_count | oracle_Request | 1 | 2 | INTEGER | NULLABLE | 未提供 | ask · 数量（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| oracle_Request.calldata | oracle_Request | 1 | 3 | STRING | NULLABLE | 未提供 | 调用参数数据 <br>INFERRED |
| oracle_Request.min_count | oracle_Request | 1 | 4 | INTEGER | NULLABLE | 未提供 | 最小 · 数量 <br>INFERRED |
| oracle_Request.oracle_script_id | oracle_Request | 1 | 5 | INTEGER | NULLABLE | 未提供 | 预言机 · 脚本 · 标识 <br>INFERRED |
| oracle_Request.sender | oracle_Request | 1 | 1 | STRING | NULLABLE | 未提供 | 发送方 <br>INFERRED |
| txhash | — | 0 | 4 | STRING | REQUIRED | 未提供 | 交易哈希 <br>INFERRED |

#### oracle_requests

<!-- atlas-table "public-data-finance.crypto_band.oracle_requests" -->

`TABLE` · 粒度 包含 block_height 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / block_timestamp_truncated / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_height | — | 0 | 1 | INTEGER | NULLABLE | 未提供 | 区块 · 高度 <br>INFERRED |
| block_timestamp | — | 0 | 2 | STRING | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| block_timestamp_truncated | — | 0 | 3 | TIMESTAMP | NULLABLE | 未提供 | 截断到指定时间粒度的区块时间戳 <br>INFERRED |
| decoded_result | — | 0 | 8 | RECORD | NULLABLE | 未提供 | 已解码 · 结果 <br>INFERRED |
| decoded_result.calldata | decoded_result | 1 | 1 | STRING | NULLABLE | 未提供 | 调用参数数据 <br>INFERRED |
| decoded_result.result | decoded_result | 1 | 2 | STRING | NULLABLE | 未提供 | 结果 <br>INFERRED |
| oracle_request_id | — | 0 | 4 | INTEGER | NULLABLE | 未提供 | 预言机 · 请求 · 标识 <br>INFERRED |
| oracle_script | — | 0 | 9 | RECORD | NULLABLE | 未提供 | 预言机 · 脚本 <br>INFERRED |
| oracle_script.description | oracle_script | 1 | 3 | STRING | NULLABLE | 未提供 | 说明 <br>INFERRED |
| oracle_script.filename | oracle_script | 1 | 4 | STRING | NULLABLE | 未提供 | `filename` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| oracle_script.name | oracle_script | 1 | 2 | STRING | NULLABLE | 未提供 | 名称 <br>INFERRED |
| oracle_script.owner | oracle_script | 1 | 1 | STRING | NULLABLE | 未提供 | 所有者 <br>INFERRED |
| oracle_script.schema | oracle_script | 1 | 5 | STRING | NULLABLE | 未提供 | 结构定义 <br>INFERRED |
| oracle_script.source_code_url | oracle_script | 1 | 6 | STRING | NULLABLE | 未提供 | 来源 · 代码 · url（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| reports | — | 0 | 6 | RECORD | REPEATED | 未提供 | `reports` 字段（RECORD，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| reports.in_before_resolve | reports | 1 | 2 | BOOLEAN | NULLABLE | 未提供 | in · 早于 · resolve（BOOLEAN）；部分术语和业务口径待核验。 <br>INFERRED |
| reports.raw_reports | reports | 1 | 1 | RECORD | REPEATED | 未提供 | 原始 · reports（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| reports.raw_reports.data | reports.raw_reports | 2 | 2 | BYTES | NULLABLE | 未提供 | 数据 <br>INFERRED |
| reports.raw_reports.exit_code | reports.raw_reports | 2 | 1 | INTEGER | NULLABLE | 未提供 | 退出 · 代码 <br>INFERRED |
| reports.raw_reports.external_id | reports.raw_reports | 2 | 3 | INTEGER | NULLABLE | 未提供 | 外部 · 标识 <br>INFERRED |
| reports.validator | reports | 1 | 3 | STRING | NULLABLE | 未提供 | 验证者 <br>INFERRED |
| request | — | 0 | 5 | RECORD | NULLABLE | 未提供 | 请求 <br>INFERRED |
| request.calldata | request | 1 | 2 | STRING | NULLABLE | 未提供 | 调用参数数据 <br>INFERRED |
| request.min_count | request | 1 | 4 | INTEGER | NULLABLE | 未提供 | 最小 · 数量 <br>INFERRED |
| request.oracle_script_id | request | 1 | 1 | INTEGER | NULLABLE | 未提供 | 预言机 · 脚本 · 标识 <br>INFERRED |
| request.raw_requests | request | 1 | 7 | RECORD | REPEATED | 未提供 | 原始 · requests（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| request.raw_requests.calldata | request.raw_requests | 2 | 3 | STRING | NULLABLE | 未提供 | 调用参数数据 <br>INFERRED |
| request.raw_requests.data_source_id | request.raw_requests | 2 | 2 | INTEGER | NULLABLE | 未提供 | 数据 · 来源 · 标识 <br>INFERRED |
| request.raw_requests.external_id | request.raw_requests | 2 | 1 | INTEGER | NULLABLE | 未提供 | 外部 · 标识 <br>INFERRED |
| request.request_height | request | 1 | 5 | INTEGER | NULLABLE | 未提供 | 请求 · 高度 <br>INFERRED |
| request.request_time | request | 1 | 6 | TIMESTAMP | NULLABLE | 未提供 | 请求 · 时间 <br>INFERRED |
| request.requested_validators | request | 1 | 3 | STRING | REPEATED | 未提供 | `requested_validators` 字段（STRING，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| result | — | 0 | 7 | RECORD | NULLABLE | 未提供 | 结果 <br>INFERRED |
| result.request_packet_data | result | 1 | 1 | RECORD | NULLABLE | 未提供 | 请求 · packet · 数据（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| result.request_packet_data.ask_count | result.request_packet_data | 2 | 3 | INTEGER | NULLABLE | 未提供 | ask · 数量（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| result.request_packet_data.calldata | result.request_packet_data | 2 | 2 | STRING | NULLABLE | 未提供 | 调用参数数据 <br>INFERRED |
| result.request_packet_data.min_count | result.request_packet_data | 2 | 4 | INTEGER | NULLABLE | 未提供 | 最小 · 数量 <br>INFERRED |
| result.request_packet_data.oracle_script_id | result.request_packet_data | 2 | 1 | INTEGER | NULLABLE | 未提供 | 预言机 · 脚本 · 标识 <br>INFERRED |
| result.response_packet_data | result | 1 | 2 | RECORD | NULLABLE | 未提供 | response · packet · 数据（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| result.response_packet_data.ans_count | result.response_packet_data | 2 | 2 | INTEGER | NULLABLE | 未提供 | ans · 数量（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| result.response_packet_data.request_id | result.response_packet_data | 2 | 1 | INTEGER | NULLABLE | 未提供 | 请求 · 标识 <br>INFERRED |
| result.response_packet_data.request_time | result.response_packet_data | 2 | 3 | INTEGER | NULLABLE | 未提供 | 请求 · 时间 <br>INFERRED |
| result.response_packet_data.resolve_status | result.response_packet_data | 2 | 5 | INTEGER | NULLABLE | 未提供 | resolve · 状态码（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| result.response_packet_data.resolve_time | result.response_packet_data | 2 | 4 | INTEGER | NULLABLE | 未提供 | resolve · 时间（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| result.response_packet_data.result | result.response_packet_data | 2 | 6 | STRING | NULLABLE | 未提供 | 结果 <br>INFERRED |

#### transactions

<!-- atlas-table "public-data-finance.crypto_band.transactions" -->

`TABLE` · 粒度 交易（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / block_timestamp_truncated / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_height | — | 0 | 1 | INTEGER | REQUIRED | 未提供 | 区块 · 高度 <br>INFERRED |
| block_timestamp | — | 0 | 2 | STRING | REQUIRED | 未提供 | 区块时间戳 <br>INFERRED |
| block_timestamp_truncated | — | 0 | 3 | TIMESTAMP | REQUIRED | 未提供 | 截断到指定时间粒度的区块时间戳 <br>INFERRED |
| fee | — | 0 | 9 | RECORD | NULLABLE | 未提供 | 手续费 <br>INFERRED |
| fee.amount | fee | 1 | 1 | RECORD | REPEATED | 未提供 | 金额 <br>INFERRED |
| fee.amount.amount | fee.amount | 2 | 1 | INTEGER | NULLABLE | 未提供 | 金额 <br>INFERRED |
| fee.amount.denom | fee.amount | 2 | 2 | STRING | NULLABLE | 未提供 | 币种或面额标识 <br>INFERRED |
| fee.gas | fee | 1 | 2 | INTEGER | NULLABLE | 未提供 | Gas <br>INFERRED |
| gas_used | — | 0 | 7 | NUMERIC | NULLABLE | 未提供 | 已消耗的 Gas <br>INFERRED |
| gas_wanted | — | 0 | 6 | NUMERIC | NULLABLE | 未提供 | Gas · wanted（NUMERIC）；部分术语和业务口径待核验。 <br>INFERRED |
| memo | — | 0 | 10 | STRING | NULLABLE | 未提供 | 附言 <br>INFERRED |
| sender | — | 0 | 8 | STRING | NULLABLE | 未提供 | 发送方 <br>INFERRED |
| transaction_type | — | 0 | 5 | STRING | NULLABLE | 未提供 | 交易 · 类型 <br>INFERRED |
| txhash | — | 0 | 4 | STRING | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |

## 同链版本与跨链对照

- **bigquery-public-data.crypto_band** ↔ **public-data-finance.crypto_band**。仅左 —，仅右 —，同名结构有变 —，物理设计有变 —。

## 已知限制

中文说明为 Atlas 术语解释。业务含义待核验的字段保留 API 类型与模式。同名字段可能具有不同业务语义。逻辑关联未用链上数据验证唯一性、引用完整性或基数。
