# XRP Ledger · BigQuery 数据字典

快照 UTC **2026-11-26-review**。

架构标签 Account-based。Atlas 研究分类；支持重叠；所覆盖网络与数据范围见 dwd_datasets。

[返回全局目录](../index.md) · [分析口径](../data_dictionary.md)

## 数据集与表

### xrpledgerdata.fullhistory

<!-- atlas-dataset xrpledgerdata.fullhistory 2 71 103 -->

**Mainnet / mainnet** · THIRD_PARTY · STALE_METADATA_365D · ACCESSIBLE

采集于 2026-11-26T11:46:59+00:00。位置 US。覆盖范围 —。

用途与来源说明 —。 [发现来源](https://raw.githubusercontent.com/blockchain-etl/public-datasets/master/README.md)

分类依据 发布方目录或项目标识；Atlas 架构分类；侧链或执行子网按已采集范围标注；最近一张表的 API 最后修改时间超过 365 天；仅为元数据静默信号；公开目录上下文与数据集命名；未单列网络的链历史数据默认主网；项目所有者与发现来源。

[逻辑 ER 图源](../../diagrams/er/xrpledgerdata.fullhistory.mmd) · 已采集 2 表、103 字段路径。

#### ledgers

<!-- atlas-table "xrpledgerdata.fullhistory.ledgers" -->

`TABLE` · 粒度 账本版本（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| AccountHash | — | 0 | 8 | STRING | NULLABLE | 未提供 | 账户 · 哈希值 <br>INFERRED |
| CloseTime | — | 0 | 3 | DATETIME | NULLABLE | 未提供 | 关闭时间 <br>INFERRED |
| CloseTimeHuman | — | 0 | 5 | STRING | NULLABLE | 未提供 | 关闭 · 时间 · human（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| CloseTimeTimestamp | — | 0 | 4 | INTEGER | NULLABLE | 未提供 | 关闭 · 时间 · 时间戳 <br>INFERRED |
| LedgerIndex | — | 0 | 1 | INTEGER | NULLABLE | 未提供 | 账本 · 索引 <br>INFERRED |
| ParentHash | — | 0 | 7 | STRING | NULLABLE | 未提供 | 父级哈希 <br>INFERRED |
| TotalCoins | — | 0 | 6 | INTEGER | NULLABLE | 未提供 | 币总量 <br>INFERRED |
| TransactionHash | — | 0 | 9 | STRING | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |
| hash | — | 0 | 2 | STRING | NULLABLE | 未提供 | 哈希值 <br>INFERRED |

#### transactions

<!-- atlas-table "xrpledgerdata.fullhistory.transactions" -->

`TABLE` · 粒度 交易（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Account | — | 0 | 9 | STRING | NULLABLE | Account | 账户 <br>PUBLISHER_METADATA |
| AccountTxnID | — | 0 | 27 | STRING | NULLABLE | AccountTxnID | 账户 · txn · 标识（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| Amendment | — | 0 | 50 | STRING | NULLABLE | Amendment | `Amendment` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| AmountDEX | — | 0 | 56 | RECORD | NULLABLE | Amount | 金额 · dex（RECORD）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| AmountDEX.currency | AmountDEX | 1 | 1 | STRING | NULLABLE | LimitAmount.currency | 币种 <br>PUBLISHER_METADATA |
| AmountDEX.issuer | AmountDEX | 1 | 2 | STRING | NULLABLE | LimitAmount.issuer | 发行者 <br>PUBLISHER_METADATA |
| AmountDEX.value | AmountDEX | 1 | 3 | FLOAT | NULLABLE | LimitAmount.value | 值 <br>PUBLISHER_METADATA |
| AmountXRP | — | 0 | 17 | INTEGER | NULLABLE | Amount | 金额 · xrp（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| Authorize | — | 0 | 38 | STRING | NULLABLE | Authorize | `Authorize` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| BaseFee | — | 0 | 52 | INTEGER | NULLABLE | BaseFee | 基础 · 手续费 <br>PUBLISHER_METADATA |
| CancelAfter | — | 0 | 43 | INTEGER | NULLABLE | CancelAfter | `CancelAfter` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| CheckID | — | 0 | 36 | STRING | NULLABLE | CheckID | check · 标识（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| ClearFlag | — | 0 | 29 | INTEGER | NULLABLE | ClearFlag | `ClearFlag` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| Condition | — | 0 | 41 | STRING | NULLABLE | Condition | `Condition` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| DeliverMinDEX | — | 0 | 62 | RECORD | NULLABLE | DeliverMin | deliver · 最小 · dex（RECORD）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| DeliverMinDEX.currency | DeliverMinDEX | 1 | 1 | STRING | NULLABLE | LimitAmount.currency | 币种 <br>PUBLISHER_METADATA |
| DeliverMinDEX.issuer | DeliverMinDEX | 1 | 2 | STRING | NULLABLE | LimitAmount.issuer | 发行者 <br>PUBLISHER_METADATA |
| DeliverMinDEX.value | DeliverMinDEX | 1 | 3 | FLOAT | NULLABLE | LimitAmount.value | 值 <br>PUBLISHER_METADATA |
| DeliverMinXRP | — | 0 | 11 | INTEGER | NULLABLE | DeliverMin | deliver · 最小 · xrp（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| DeliveredAmount | — | 0 | 21 | INTEGER | NULLABLE | metaData.DeliveredAmount | delivered · 金额（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| Destination | — | 0 | 7 | STRING | NULLABLE | Destination | 目标 <br>PUBLISHER_METADATA |
| DestinationTag | — | 0 | 4 | INTEGER | NULLABLE | DestinationTag | 目标 · 标签 <br>PUBLISHER_METADATA |
| Domain | — | 0 | 30 | STRING | NULLABLE | Domain | `Domain` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| EmailHash | — | 0 | 31 | STRING | NULLABLE | EmailHash | email · 哈希值（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| Expiration | — | 0 | 37 | INTEGER | NULLABLE | Expiration | 过期 <br>PUBLISHER_METADATA |
| Fee | — | 0 | 6 | INTEGER | NULLABLE | Fee | 手续费 <br>PUBLISHER_METADATA |
| FinishAfter | — | 0 | 42 | INTEGER | NULLABLE | FinishAfter | `FinishAfter` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| Flags | — | 0 | 5 | INTEGER | NULLABLE | Flags | 标志位 <br>PUBLISHER_METADATA |
| Fulfillment | — | 0 | 44 | STRING | NULLABLE | Fulfillment | `Fulfillment` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| InvoiceID | — | 0 | 2 | STRING | NULLABLE | InvoiceID | invoice · 标识（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| LastLedgerSequence | — | 0 | 45 | INTEGER | NULLABLE | LastLedgerSequence | 最近一次 · 账本 · 序号 <br>PUBLISHER_METADATA |
| LedgerIndex | — | 0 | 18 | INTEGER | NULLABLE | 未提供 | 账本 · 索引 <br>INFERRED |
| LedgerSequence | — | 0 | 51 | INTEGER | NULLABLE | LedgerSequence | 账本序列号 <br>PUBLISHER_METADATA |
| LimitAmountDEX | — | 0 | 60 | RECORD | NULLABLE | LimitAmount | 上限 · 金额 · dex（RECORD）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| LimitAmountDEX.currency | LimitAmountDEX | 1 | 1 | STRING | NULLABLE | LimitAmount.currency | 币种 <br>PUBLISHER_METADATA |
| LimitAmountDEX.issuer | LimitAmountDEX | 1 | 2 | STRING | NULLABLE | LimitAmount.issuer | 发行者 <br>PUBLISHER_METADATA |
| LimitAmountDEX.value | LimitAmountDEX | 1 | 3 | FLOAT | NULLABLE | LimitAmount.value | 值 <br>PUBLISHER_METADATA |
| LimitAmountXRP | — | 0 | 13 | INTEGER | NULLABLE | LimitAmount | 上限 · 金额 · xrp（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| Memos | — | 0 | 22 | RECORD | REPEATED | Memos | `Memos` 字段（RECORD，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| Memos.Memo | Memos | 1 | 1 | RECORD | NULLABLE | Memos&#91;&#93;.Memo | 附言 <br>PUBLISHER_METADATA |
| Memos.Memo.MemoData | Memos.Memo | 2 | 1 | STRING | NULLABLE | Memos&#91;&#93;.Memo.MemoData | 附言 · 数据 <br>PUBLISHER_METADATA |
| Memos.Memo.MemoFormat | Memos.Memo | 2 | 2 | STRING | NULLABLE | Memos&#91;&#93;.Memo.MemoFormat | 附言 · format（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| Memos.Memo.MemoType | Memos.Memo | 2 | 3 | STRING | NULLABLE | Memos&#91;&#93;.Memo.MemoType | 附言 · 类型 <br>PUBLISHER_METADATA |
| MessageKey | — | 0 | 32 | STRING | NULLABLE | MessageKey | 消息 · 键 <br>PUBLISHER_METADATA |
| OfferSequence | — | 0 | 40 | INTEGER | NULLABLE | OfferSequence | 委托单 · 序号 <br>PUBLISHER_METADATA |
| Owner | — | 0 | 39 | STRING | NULLABLE | Owner | 所有者 <br>PUBLISHER_METADATA |
| QualityIn | — | 0 | 48 | INTEGER | NULLABLE | QualityIn | `QualityIn` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| QualityOut | — | 0 | 49 | INTEGER | NULLABLE | QualityOut | `QualityOut` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| ReferenceFeeUnits | — | 0 | 53 | INTEGER | NULLABLE | ReferenceFeeUnits | reference · 手续费 · units（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| RegularKey | — | 0 | 47 | STRING | NULLABLE | RegularKey | regular · 键（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| ReserveBase | — | 0 | 54 | INTEGER | NULLABLE | ReserveBase | reserve · 基础（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| ReserveIncrement | — | 0 | 55 | INTEGER | NULLABLE | ReserveIncrement | `ReserveIncrement` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| SendMaxDEX | — | 0 | 59 | RECORD | NULLABLE | SendMax | send · 最大 · dex（RECORD）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| SendMaxDEX.currency | SendMaxDEX | 1 | 1 | STRING | NULLABLE | LimitAmount.currency | 币种 <br>PUBLISHER_METADATA |
| SendMaxDEX.issuer | SendMaxDEX | 1 | 2 | STRING | NULLABLE | LimitAmount.issuer | 发行者 <br>PUBLISHER_METADATA |
| SendMaxDEX.value | SendMaxDEX | 1 | 3 | FLOAT | NULLABLE | LimitAmount.value | 值 <br>PUBLISHER_METADATA |
| SendMaxXRP | — | 0 | 14 | INTEGER | NULLABLE | SendMax | send · 最大 · xrp（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| SendMinDEX | — | 0 | 61 | RECORD | NULLABLE | SendMin | send · 最小 · dex（RECORD）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| SendMinDEX.currency | SendMinDEX | 1 | 1 | STRING | NULLABLE | LimitAmount.currency | 币种 <br>PUBLISHER_METADATA |
| SendMinDEX.issuer | SendMinDEX | 1 | 2 | STRING | NULLABLE | LimitAmount.issuer | 发行者 <br>PUBLISHER_METADATA |
| SendMinDEX.value | SendMinDEX | 1 | 3 | FLOAT | NULLABLE | LimitAmount.value | 值 <br>PUBLISHER_METADATA |
| SendMinXRP | — | 0 | 12 | INTEGER | NULLABLE | SendMin | send · 最小 · xrp（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| Sequence | — | 0 | 1 | INTEGER | NULLABLE | Sequence | 序号 <br>PUBLISHER_METADATA |
| SetFlag | — | 0 | 33 | INTEGER | NULLABLE | SetFlag | `SetFlag` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| SettleDelay | — | 0 | 46 | INTEGER | NULLABLE | SettleDelay | `SettleDelay` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| SignerEntries | — | 0 | 23 | RECORD | REPEATED | SignerEntries | 签名方 · entries（RECORD）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| SignerEntries.SignerEntry | SignerEntries | 1 | 1 | RECORD | NULLABLE | SignerEntries&#91;&#93;.SignerEntry | 签名方 · 条目 <br>PUBLISHER_METADATA |
| SignerEntries.SignerEntry.Account | SignerEntries.SignerEntry | 2 | 1 | STRING | NULLABLE | SignerEntries&#91;&#93;.SignerEntry.Account | 账户 <br>PUBLISHER_METADATA |
| SignerEntries.SignerEntry.SignerWeight | SignerEntries.SignerEntry | 2 | 2 | INTEGER | NULLABLE | SignerEntries&#91;&#93;.SignerEntry.SignerWeight | 签名方 · 权重 <br>PUBLISHER_METADATA |
| SignerQuorum | — | 0 | 28 | INTEGER | NULLABLE | SignerQuorum | 签名方 · quorum（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| Signers | — | 0 | 24 | RECORD | REPEATED | Signers | `Signers` 字段（RECORD，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| Signers.SignerEntry | Signers | 1 | 1 | RECORD | NULLABLE | Signers&#91;&#93;.Signer | 签名方 · 条目 <br>PUBLISHER_METADATA |
| Signers.SignerEntry.Account | Signers.SignerEntry | 2 | 1 | STRING | NULLABLE | Signers&#91;&#93;.Signer.Account | 账户 <br>PUBLISHER_METADATA |
| Signers.SignerEntry.SigningPubKey | Signers.SignerEntry | 2 | 2 | STRING | NULLABLE | Signers&#91;&#93;.Signer.SigningPubKey | signing · pub · 键（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| Signers.SignerEntry.TxnSignature | Signers.SignerEntry | 2 | 3 | STRING | NULLABLE | Signers&#91;&#93;.Signer.TxnSignature | txn · 签名（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| SigningPubKey | — | 0 | 25 | STRING | NULLABLE | SigningPubKey | signing · pub · 键（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| SourceTag | — | 0 | 3 | INTEGER | NULLABLE | SourceTag | 来源 · 标签 <br>PUBLISHER_METADATA |
| TakerGetsDEX | — | 0 | 57 | RECORD | NULLABLE | TakerGets | `TakerGetsDEX` 字段（RECORD，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| TakerGetsDEX.currency | TakerGetsDEX | 1 | 1 | STRING | NULLABLE | LimitAmount.currency | 币种 <br>PUBLISHER_METADATA |
| TakerGetsDEX.issuer | TakerGetsDEX | 1 | 2 | STRING | NULLABLE | LimitAmount.issuer | 发行者 <br>PUBLISHER_METADATA |
| TakerGetsDEX.value | TakerGetsDEX | 1 | 3 | FLOAT | NULLABLE | LimitAmount.value | 值 <br>PUBLISHER_METADATA |
| TakerGetsXRP | — | 0 | 16 | INTEGER | NULLABLE | TakerGets | `TakerGetsXRP` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| TakerPaysDEX | — | 0 | 58 | RECORD | NULLABLE | TakerPays | `TakerPaysDEX` 字段（RECORD，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| TakerPaysDEX.currency | TakerPaysDEX | 1 | 1 | STRING | NULLABLE | LimitAmount.currency | 币种 <br>PUBLISHER_METADATA |
| TakerPaysDEX.issuer | TakerPaysDEX | 1 | 2 | STRING | NULLABLE | LimitAmount.issuer | 发行者 <br>PUBLISHER_METADATA |
| TakerPaysDEX.value | TakerPaysDEX | 1 | 3 | FLOAT | NULLABLE | LimitAmount.value | 值 <br>PUBLISHER_METADATA |
| TakerPaysXRP | — | 0 | 15 | INTEGER | NULLABLE | TakerPays | `TakerPaysXRP` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| TickSize | — | 0 | 35 | INTEGER | NULLABLE | TickSize | tick · 大小（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| TransactionIndex | — | 0 | 20 | INTEGER | NULLABLE | metaData.TransactionIndex | 交易在区块中的索引 <br>PUBLISHER_METADATA |
| TransactionResult | — | 0 | 19 | STRING | NULLABLE | metaData.TransactionResult | 交易 · 结果 <br>PUBLISHER_METADATA |
| TransactionType | — | 0 | 10 | STRING | NULLABLE | TransactionType | 交易 · 类型 <br>PUBLISHER_METADATA |
| TransferRate | — | 0 | 34 | INTEGER | NULLABLE | TransferRate | 转账 · rate（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| TxnSignature | — | 0 | 26 | STRING | NULLABLE | TxnSignature | txn · 签名（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| hash | — | 0 | 8 | STRING | NULLABLE | hash | 哈希值 <br>PUBLISHER_METADATA |

## 同链版本与跨链对照


当前同链版本或跨链数据集未达到比较条件。

## 已知限制

中文说明为 Atlas 术语解释。业务含义待核验的字段保留 API 类型与模式。同名字段可能具有不同业务语义。逻辑关联未用链上数据验证唯一性、引用完整性或基数。
