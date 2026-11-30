# Hedera · BigQuery 数据字典

快照 UTC **2026-11-26-review**。

架构标签 Account-based。Atlas 研究分类；支持重叠；所覆盖网络与数据范围见 dwd_datasets。

[返回全局目录](../index.md) · [分析口径](../data_dictionary.md)

## 数据集与表

### hedera-etl.mainnet

<!-- atlas-dataset hedera-etl.mainnet 4 14 91 -->

**Mainnet / mainnet** · THIRD_PARTY · STALE_METADATA_365D · ACCESSIBLE

采集于 2026-11-26T11:46:57+00:00。位置 US。覆盖范围 —。

用途与来源说明 —。 [发现来源](https://raw.githubusercontent.com/blockchain-etl/public-datasets/master/README.md)

分类依据 发布方目录或项目标识；Atlas 架构分类；侧链或执行子网按已采集范围标注；最近一张表的 API 最后修改时间超过 365 天；仅为元数据静默信号；公开目录上下文与数据集命名；未单列网络的链历史数据默认主网；项目所有者与发现来源。

[逻辑 ER 图源](../../diagrams/er/hedera-etl.mainnet.mmd) · 已采集 4 表、91 字段路径。

#### dedupe_state

<!-- atlas-table "hedera-etl.mainnet.dedupe_state" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 BigQuery deduplication job state。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| name | — | 0 | 1 | STRING | REQUIRED | Name of the state variable | 名称 <br>PUBLISHER_METADATA |
| value | — | 0 | 2 | STRING | NULLABLE | Value of the state variable | 值 <br>PUBLISHER_METADATA |

#### errors

<!-- atlas-table "hedera-etl.mainnet.errors" -->

`TABLE` · 粒度 处理异常条目（按表名语义推定，未验证唯一键）。

原始表说明 Hedera ETL Errors。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| errors | — | 0 | 2 | STRING | NULLABLE | Insert errors serialized to json string | `errors` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| tableRow | — | 0 | 1 | STRING | NULLABLE | Failed TableRow serialized to json string | `tableRow` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |

#### transaction_types

<!-- atlas-table "hedera-etl.mainnet.transaction_types" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 Transaction Types。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| id | — | 0 | 1 | INTEGER | NULLABLE | transactionType id | 标识 <br>PUBLISHER_METADATA |
| name | — | 0 | 2 | STRING | NULLABLE | transactionType name | 名称 <br>PUBLISHER_METADATA |

#### transactions

<!-- atlas-table "hedera-etl.mainnet.transactions" -->

`TABLE` · 粒度 交易（按表名语义推定，未验证唯一键）。

原始表说明 Hedera network transactions。

分区 TIME_UNIT_COLUMN / consensusTimestampTruncated / DAY。 分区过滤 —。 聚簇 transactionType。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| consensusTimestamp | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 共识 · 时间戳 <br>INFERRED |
| consensusTimestampTruncated | — | 0 | 1 | TIMESTAMP | NULLABLE | consensusTimestamp truncated to microseconds. Used for partitioning. | 共识 · 时间戳 · 截断 <br>PUBLISHER_METADATA |
| dedupe | — | 0 | 8 | INTEGER | NULLABLE | Used internally for deduplication of rows. | `dedupe` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| entity | — | 0 | 4 | RECORD | NULLABLE | 未提供 | `entity` 字段（RECORD，单值）；中文业务含义待核验。 <br>UNKNOWN |
| entity.entityNum | entity | 1 | 3 | INTEGER | NULLABLE | 未提供 | entity · 数量或编号（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| entity.realmNum | entity | 1 | 2 | INTEGER | NULLABLE | 未提供 | 域 · 数量或编号 <br>INFERRED |
| entity.shardNum | entity | 1 | 1 | INTEGER | NULLABLE | 未提供 | 分片 · 数量或编号 <br>INFERRED |
| entity.type | entity | 1 | 4 | INTEGER | NULLABLE | 未提供 | 类型 <br>INFERRED |
| nonFeeTransfers | — | 0 | 7 | RECORD | REPEATED | 未提供 | non · 手续费 · 转账（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| nonFeeTransfers.accountID | nonFeeTransfers | 1 | 1 | RECORD | NULLABLE | 未提供 | 账户 · 标识 <br>INFERRED |
| nonFeeTransfers.accountID.accountNum | nonFeeTransfers.accountID | 2 | 3 | INTEGER | NULLABLE | 未提供 | 账户 · 数量或编号 <br>INFERRED |
| nonFeeTransfers.accountID.realmNum | nonFeeTransfers.accountID | 2 | 2 | INTEGER | NULLABLE | 未提供 | 域 · 数量或编号 <br>INFERRED |
| nonFeeTransfers.accountID.shardNum | nonFeeTransfers.accountID | 2 | 1 | INTEGER | NULLABLE | 未提供 | 分片 · 数量或编号 <br>INFERRED |
| nonFeeTransfers.amount | nonFeeTransfers | 1 | 2 | INTEGER | NULLABLE | 未提供 | 金额 <br>INFERRED |
| transaction | — | 0 | 5 | RECORD | NULLABLE | 未提供 | 交易 <br>INFERRED |
| transaction.body | transaction | 1 | 1 | RECORD | NULLABLE | 未提供 | 主体 <br>INFERRED |
| transaction.body.consensusSubmitMessage | transaction.body | 2 | 10 | RECORD | NULLABLE | 未提供 | 共识 · submit · 消息（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| transaction.body.consensusSubmitMessage.message | transaction.body.consensusSubmitMessage | 3 | 1 | BYTES | NULLABLE | 未提供 | 消息 <br>INFERRED |
| transaction.body.contractCall | transaction.body | 2 | 7 | RECORD | NULLABLE | 未提供 | 合约 · 调用 <br>INFERRED |
| transaction.body.contractCall.amount | transaction.body.contractCall | 3 | 2 | INTEGER | NULLABLE | 未提供 | 金额 <br>INFERRED |
| transaction.body.contractCall.functionParameters | transaction.body.contractCall | 3 | 3 | BYTES | NULLABLE | 未提供 | 函数 · parameters（BYTES）；部分术语和业务口径待核验。 <br>INFERRED |
| transaction.body.contractCall.gas | transaction.body.contractCall | 3 | 1 | INTEGER | NULLABLE | 未提供 | Gas <br>INFERRED |
| transaction.body.contractCreateInstance | transaction.body | 2 | 8 | RECORD | NULLABLE | 未提供 | 合约 · create · instance（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| transaction.body.contractCreateInstance.constructorParameters | transaction.body.contractCreateInstance | 3 | 4 | BYTES | NULLABLE | 未提供 | `constructorParameters` 字段（BYTES，单值）；中文业务含义待核验。 <br>UNKNOWN |
| transaction.body.contractCreateInstance.gas | transaction.body.contractCreateInstance | 3 | 1 | INTEGER | NULLABLE | 未提供 | Gas <br>INFERRED |
| transaction.body.contractCreateInstance.initialBalance | transaction.body.contractCreateInstance | 3 | 2 | INTEGER | NULLABLE | 未提供 | 初始 · 余额 <br>INFERRED |
| transaction.body.contractCreateInstance.memo | transaction.body.contractCreateInstance | 3 | 5 | STRING | NULLABLE | 未提供 | 附言 <br>INFERRED |
| transaction.body.contractCreateInstance.proxyAccountID | transaction.body.contractCreateInstance | 3 | 3 | RECORD | NULLABLE | 未提供 | proxy · 账户 · 标识（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| transaction.body.contractCreateInstance.proxyAccountID.accountNum | transaction.body.contractCreateInstance.proxyAccountID | 4 | 3 | INTEGER | NULLABLE | 未提供 | 账户 · 数量或编号 <br>INFERRED |
| transaction.body.contractCreateInstance.proxyAccountID.realmNum | transaction.body.contractCreateInstance.proxyAccountID | 4 | 2 | INTEGER | NULLABLE | 未提供 | 域 · 数量或编号 <br>INFERRED |
| transaction.body.contractCreateInstance.proxyAccountID.shardNum | transaction.body.contractCreateInstance.proxyAccountID | 4 | 1 | INTEGER | NULLABLE | 未提供 | 分片 · 数量或编号 <br>INFERRED |
| transaction.body.cryptoAddClaim | transaction.body | 2 | 9 | RECORD | NULLABLE | 未提供 | crypto · add · 申领（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| transaction.body.cryptoAddClaim.claim | transaction.body.cryptoAddClaim | 3 | 1 | RECORD | NULLABLE | 未提供 | 申领 <br>INFERRED |
| transaction.body.cryptoAddClaim.claim.hash | transaction.body.cryptoAddClaim.claim | 4 | 1 | BYTES | NULLABLE | 未提供 | 哈希值 <br>INFERRED |
| transaction.body.cryptoCreateAccount | transaction.body | 2 | 6 | RECORD | NULLABLE | 未提供 | crypto · create · 账户（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| transaction.body.cryptoCreateAccount.initialBalance | transaction.body.cryptoCreateAccount | 3 | 1 | INTEGER | NULLABLE | 未提供 | 初始 · 余额 <br>INFERRED |
| transaction.body.cryptoCreateAccount.proxyAccountID | transaction.body.cryptoCreateAccount | 3 | 2 | RECORD | NULLABLE | 未提供 | proxy · 账户 · 标识（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| transaction.body.cryptoCreateAccount.proxyAccountID.accountNum | transaction.body.cryptoCreateAccount.proxyAccountID | 4 | 3 | INTEGER | NULLABLE | 未提供 | 账户 · 数量或编号 <br>INFERRED |
| transaction.body.cryptoCreateAccount.proxyAccountID.realmNum | transaction.body.cryptoCreateAccount.proxyAccountID | 4 | 2 | INTEGER | NULLABLE | 未提供 | 域 · 数量或编号 <br>INFERRED |
| transaction.body.cryptoCreateAccount.proxyAccountID.shardNum | transaction.body.cryptoCreateAccount.proxyAccountID | 4 | 1 | INTEGER | NULLABLE | 未提供 | 分片 · 数量或编号 <br>INFERRED |
| transaction.body.fileAppend | transaction.body | 2 | 12 | RECORD | NULLABLE | 未提供 | `fileAppend` 字段（RECORD，单值）；中文业务含义待核验。 <br>UNKNOWN |
| transaction.body.fileAppend.contents | transaction.body.fileAppend | 3 | 1 | BYTES | NULLABLE | 未提供 | `contents` 字段（BYTES，单值）；中文业务含义待核验。 <br>UNKNOWN |
| transaction.body.fileCreate | transaction.body | 2 | 11 | RECORD | NULLABLE | 未提供 | `fileCreate` 字段（RECORD，单值）；中文业务含义待核验。 <br>UNKNOWN |
| transaction.body.fileCreate.contents | transaction.body.fileCreate | 3 | 1 | BYTES | NULLABLE | 未提供 | `contents` 字段（BYTES，单值）；中文业务含义待核验。 <br>UNKNOWN |
| transaction.body.fileUpdate | transaction.body | 2 | 13 | RECORD | NULLABLE | 未提供 | `fileUpdate` 字段（RECORD，单值）；中文业务含义待核验。 <br>UNKNOWN |
| transaction.body.fileUpdate.contents | transaction.body.fileUpdate | 3 | 1 | BYTES | NULLABLE | 未提供 | `contents` 字段（BYTES，单值）；中文业务含义待核验。 <br>UNKNOWN |
| transaction.body.memo | transaction.body | 2 | 5 | STRING | NULLABLE | 未提供 | 附言 <br>INFERRED |
| transaction.body.nodeAccountID | transaction.body | 2 | 2 | RECORD | NULLABLE | 未提供 | node · 账户 · 标识（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| transaction.body.nodeAccountID.accountNum | transaction.body.nodeAccountID | 3 | 3 | INTEGER | NULLABLE | 未提供 | 账户 · 数量或编号 <br>INFERRED |
| transaction.body.nodeAccountID.realmNum | transaction.body.nodeAccountID | 3 | 2 | INTEGER | NULLABLE | 未提供 | 域 · 数量或编号 <br>INFERRED |
| transaction.body.nodeAccountID.shardNum | transaction.body.nodeAccountID | 3 | 1 | INTEGER | NULLABLE | 未提供 | 分片 · 数量或编号 <br>INFERRED |
| transaction.body.transactionFee | transaction.body | 2 | 3 | INTEGER | NULLABLE | 未提供 | 交易 · 手续费 <br>INFERRED |
| transaction.body.transactionID | transaction.body | 2 | 1 | RECORD | NULLABLE | 未提供 | 交易 · 标识 <br>INFERRED |
| transaction.body.transactionID.accountID | transaction.body.transactionID | 3 | 2 | RECORD | NULLABLE | 未提供 | 账户 · 标识 <br>INFERRED |
| transaction.body.transactionID.accountID.accountNum | transaction.body.transactionID.accountID | 4 | 3 | INTEGER | NULLABLE | 未提供 | 账户 · 数量或编号 <br>INFERRED |
| transaction.body.transactionID.accountID.realmNum | transaction.body.transactionID.accountID | 4 | 2 | INTEGER | NULLABLE | 未提供 | 域 · 数量或编号 <br>INFERRED |
| transaction.body.transactionID.accountID.shardNum | transaction.body.transactionID.accountID | 4 | 1 | INTEGER | NULLABLE | 未提供 | 分片 · 数量或编号 <br>INFERRED |
| transaction.body.transactionID.transactionValidStart | transaction.body.transactionID | 3 | 1 | RECORD | NULLABLE | 未提供 | 交易 · valid · start（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| transaction.body.transactionID.transactionValidStart.nanos | transaction.body.transactionID.transactionValidStart | 4 | 2 | INTEGER | NULLABLE | 未提供 | 纳秒 <br>INFERRED |
| transaction.body.transactionID.transactionValidStart.seconds | transaction.body.transactionID.transactionValidStart | 4 | 1 | INTEGER | NULLABLE | 未提供 | 秒 <br>INFERRED |
| transaction.body.transactionValidDuration | transaction.body | 2 | 4 | RECORD | NULLABLE | 未提供 | 交易 · valid · 持续时长（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| transaction.body.transactionValidDuration.seconds | transaction.body.transactionValidDuration | 3 | 1 | INTEGER | NULLABLE | 未提供 | 秒 <br>INFERRED |
| transactionRecord | — | 0 | 6 | RECORD | NULLABLE | 未提供 | 交易 · record（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| transactionRecord.contractCallResult | transactionRecord | 1 | 4 | RECORD | NULLABLE | 未提供 | 合约 · 调用 · 结果 <br>INFERRED |
| transactionRecord.contractCallResult.contractCallResult | transactionRecord.contractCallResult | 2 | 1 | BYTES | NULLABLE | 未提供 | 合约 · 调用 · 结果 <br>INFERRED |
| transactionRecord.contractCallResult.errorMessage | transactionRecord.contractCallResult | 2 | 2 | STRING | NULLABLE | 未提供 | 错误 · 消息 <br>INFERRED |
| transactionRecord.contractCallResult.gasUsed | transactionRecord.contractCallResult | 2 | 3 | INTEGER | NULLABLE | 未提供 | 已消耗的 Gas <br>INFERRED |
| transactionRecord.contractCreateResult | transactionRecord | 1 | 5 | RECORD | NULLABLE | 未提供 | 合约 · create · 结果（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| transactionRecord.contractCreateResult.contractCallResult | transactionRecord.contractCreateResult | 2 | 1 | BYTES | NULLABLE | 未提供 | 合约 · 调用 · 结果 <br>INFERRED |
| transactionRecord.contractCreateResult.errorMessage | transactionRecord.contractCreateResult | 2 | 2 | STRING | NULLABLE | 未提供 | 错误 · 消息 <br>INFERRED |
| transactionRecord.contractCreateResult.gasUsed | transactionRecord.contractCreateResult | 2 | 3 | INTEGER | NULLABLE | 未提供 | 已消耗的 Gas <br>INFERRED |
| transactionRecord.receipt | transactionRecord | 1 | 1 | RECORD | NULLABLE | 未提供 | 回执 <br>INFERRED |
| transactionRecord.receipt.status | transactionRecord.receipt | 2 | 1 | STRING | NULLABLE | 未提供 | 状态码 <br>INFERRED |
| transactionRecord.receipt.topicRunningHash | transactionRecord.receipt | 2 | 3 | BYTES | NULLABLE | 未提供 | 主题 · running · 哈希值（BYTES）；部分术语和业务口径待核验。 <br>INFERRED |
| transactionRecord.receipt.topicSequenceNumber | transactionRecord.receipt | 2 | 2 | INTEGER | NULLABLE | 未提供 | 主题 · 序号 · 编号 <br>INFERRED |
| transactionRecord.transactionFee | transactionRecord | 1 | 3 | INTEGER | NULLABLE | 未提供 | 交易 · 手续费 <br>INFERRED |
| transactionRecord.transactionHash | transactionRecord | 1 | 2 | BYTES | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |
| transactionRecord.transferList | transactionRecord | 1 | 6 | RECORD | NULLABLE | 未提供 | 转账 · 列表 <br>INFERRED |
| transactionRecord.transferList.accountAmounts | transactionRecord.transferList | 2 | 1 | RECORD | REPEATED | 未提供 | 账户 · amounts（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| transactionRecord.transferList.accountAmounts.accountID | transactionRecord.transferList.accountAmounts | 3 | 1 | RECORD | NULLABLE | 未提供 | 账户 · 标识 <br>INFERRED |
| transactionRecord.transferList.accountAmounts.accountID.accountNum | transactionRecord.transferList.accountAmounts.accountID | 4 | 3 | INTEGER | NULLABLE | 未提供 | 账户 · 数量或编号 <br>INFERRED |
| transactionRecord.transferList.accountAmounts.accountID.realmNum | transactionRecord.transferList.accountAmounts.accountID | 4 | 2 | INTEGER | NULLABLE | 未提供 | 域 · 数量或编号 <br>INFERRED |
| transactionRecord.transferList.accountAmounts.accountID.shardNum | transactionRecord.transferList.accountAmounts.accountID | 4 | 1 | INTEGER | NULLABLE | 未提供 | 分片 · 数量或编号 <br>INFERRED |
| transactionRecord.transferList.accountAmounts.amount | transactionRecord.transferList.accountAmounts | 3 | 2 | INTEGER | NULLABLE | 未提供 | 金额 <br>INFERRED |
| transactionType | — | 0 | 3 | INTEGER | NULLABLE | 未提供 | 交易 · 类型 <br>INFERRED |

## 同链版本与跨链对照


当前同链版本或跨链数据集未达到比较条件。

## 已知限制

中文说明为 Atlas 术语解释。业务含义待核验的字段保留 API 类型与模式。同名字段可能具有不同业务语义。逻辑关联未用链上数据验证唯一性、引用完整性或基数。
