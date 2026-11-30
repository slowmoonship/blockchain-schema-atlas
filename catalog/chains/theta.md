# Theta · BigQuery 数据字典

快照 UTC **2026-11-26-review**。

架构标签 EVM、Account-based。Atlas 研究分类；支持重叠；所覆盖网络与数据范围见 dwd_datasets。

[返回全局目录](../index.md) · [分析口径](../data_dictionary.md)

## 数据集与表

### bigquery-public-data.crypto_theta

<!-- atlas-dataset bigquery-public-data.crypto_theta 2 21 142 -->

**Mainnet / mainnet** · GOOGLE_CATALOG · STALE_METADATA_365D · ACCESSIBLE

采集于 2026-11-26T11:46:53+00:00。位置 US。覆盖范围 —。

用途与来源说明 Data Updated On : 2022-11-18<br>。 [发现来源](https://bigquery.googleapis.com/bigquery/v2/projects/bigquery-public-data/datasets/crypto_theta)

分类依据 数据集标识与链名称映射；Atlas 架构分类；侧链或执行子网按已采集范围标注；最近一张表的 API 最后修改时间超过 365 天；仅为元数据静默信号；公开目录上下文与数据集命名；未单列网络的链历史数据默认主网；Google 公共目录所有者；维护方未独立确认。

[逻辑 ER 图源](../../diagrams/er/bigquery-public-data.crypto_theta.mmd) · 已采集 2 表、142 字段路径。

#### blocks_and_transactions

<!-- atlas-table "bigquery-public-data.crypto_theta.blocks_and_transactions" -->

`TABLE` · 粒度 包含 epoch 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| chain_id | — | 0 | 2 | STRING | REQUIRED | chain id | 链 · 标识 <br>PUBLISHER_METADATA |
| children | — | 0 | 12 | STRING | REPEATED | block children block hashes | `children` 字段（STRING，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| epoch | — | 0 | 3 | STRING | REQUIRED | block epoch | 纪元 <br>PUBLISHER_METADATA |
| guardian_votes | — | 0 | 11 | RECORD | REPEATED | block guardian votes | guardian · 投票（RECORD）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| guardian_votes.Block | guardian_votes | 1 | 2 | STRING | REQUIRED | guardian vote block hash | 区块 <br>PUBLISHER_METADATA |
| guardian_votes.Gcp | guardian_votes | 1 | 3 | STRING | REQUIRED | guardian vote Gcp | `Gcp` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| guardian_votes.Multiplies | guardian_votes | 1 | 5 | NUMERIC | REPEATED | guardian vote Multiplies | `Multiplies` 字段（NUMERIC，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| guardian_votes.Signature | guardian_votes | 1 | 4 | RECORD | REQUIRED | guardian vote Signature | 签名 <br>PUBLISHER_METADATA |
| guardian_votes.Signature.s | guardian_votes.Signature | 2 | 1 | STRING | NULLABLE | message signature | 签名的 s 分量或协议专用字段，见原文 <br>PUBLISHER_METADATA |
| guardian_votes.type | guardian_votes | 1 | 1 | STRING | REQUIRED | object type | 类型 <br>PUBLISHER_METADATA |
| hash | — | 0 | 14 | STRING | REQUIRED | block hash | 哈希值 <br>PUBLISHER_METADATA |
| hcc | — | 0 | 10 | RECORD | NULLABLE | block hcc | `hcc` 字段（RECORD，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| hcc.BlockHash | hcc | 1 | 2 | STRING | REQUIRED | hcc blockhash | 区块哈希 <br>PUBLISHER_METADATA |
| hcc.Votes | hcc | 1 | 3 | RECORD | REPEATED | hcc votes | 投票 <br>PUBLISHER_METADATA |
| hcc.Votes.Block | hcc.Votes | 2 | 2 | STRING | REQUIRED | Hash of the tip as seen by the voter | 区块 <br>PUBLISHER_METADATA |
| hcc.Votes.Epoch | hcc.Votes | 2 | 4 | NUMERIC | REQUIRED | Voter's current epoch | 纪元 <br>PUBLISHER_METADATA |
| hcc.Votes.Height | hcc.Votes | 2 | 3 | NUMERIC | REQUIRED | Height of the tip | 高度 <br>PUBLISHER_METADATA |
| hcc.Votes.ID | hcc.Votes | 2 | 5 | STRING | REQUIRED | Voter's address | 标识 <br>PUBLISHER_METADATA |
| hcc.Votes.Signature | hcc.Votes | 2 | 6 | STRING | REQUIRED | Voter's signature | 签名 <br>PUBLISHER_METADATA |
| hcc.Votes.type | hcc.Votes | 2 | 1 | STRING | REQUIRED | object type | 类型 <br>PUBLISHER_METADATA |
| hcc.type | hcc | 1 | 1 | STRING | REQUIRED | object type | 类型 <br>PUBLISHER_METADATA |
| height | — | 0 | 4 | STRING | REQUIRED | block height | 高度 <br>PUBLISHER_METADATA |
| parent | — | 0 | 5 | STRING | REQUIRED | block parent hash | 父级 <br>PUBLISHER_METADATA |
| proposer | — | 0 | 9 | STRING | REQUIRED | block proposer | 提议者 <br>PUBLISHER_METADATA |
| state_hash | — | 0 | 7 | STRING | NULLABLE | block transactions hash | 状态 · 哈希值 <br>PUBLISHER_METADATA |
| status | — | 0 | 13 | NUMERIC | REQUIRED | block status | 状态码 <br>PUBLISHER_METADATA |
| timestamp | — | 0 | 8 | TIMESTAMP | REQUIRED | block timestamp | 时间戳 <br>PUBLISHER_METADATA |
| transactions | — | 0 | 15 | RECORD | REPEATED | block transactions | 交易 <br>PUBLISHER_METADATA |
| transactions.hash | transactions | 1 | 3 | STRING | REQUIRED | transaction hash | 哈希值 <br>PUBLISHER_METADATA |
| transactions.raw | transactions | 1 | 4 | RECORD | REQUIRED | raw transaction | 原始 <br>PUBLISHER_METADATA |
| transactions.raw.Purpose | transactions.raw | 2 | 25 | NUMERIC | NULLABLE | transaction Purpose | `Purpose` 字段（NUMERIC，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| transactions.raw.block_height | transactions.raw | 2 | 2 | STRING | NULLABLE | transaction block height | 区块 · 高度 <br>PUBLISHER_METADATA |
| transactions.raw.collateral | transactions.raw | 2 | 16 | RECORD | NULLABLE | transaction collateral | `collateral` 字段（RECORD，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| transactions.raw.collateral.tfuelwei | transactions.raw.collateral | 3 | 3 | STRING | REQUIRED | transaction collateral tfuelwei | TFUEL 最小计量单位的值 <br>PUBLISHER_METADATA |
| transactions.raw.collateral.thetawei | transactions.raw.collateral | 3 | 2 | STRING | REQUIRED | transaction collateral thetawei | THETA 最小计量单位的值 <br>PUBLISHER_METADATA |
| transactions.raw.collateral.type | transactions.raw.collateral | 3 | 1 | STRING | REQUIRED | object type | 类型 <br>PUBLISHER_METADATA |
| transactions.raw.data | transactions.raw | 2 | 21 | BYTES | NULLABLE | transaction data | 数据 <br>PUBLISHER_METADATA |
| transactions.raw.duration | transactions.raw | 2 | 13 | STRING | NULLABLE | transaction duration | 持续时长 <br>PUBLISHER_METADATA |
| transactions.raw.fee | transactions.raw | 2 | 4 | RECORD | NULLABLE | transaction fee | 手续费 <br>PUBLISHER_METADATA |
| transactions.raw.fee.tfuelwei | transactions.raw.fee | 3 | 3 | STRING | REQUIRED | transaction fee tfuelwei | TFUEL 最小计量单位的值 <br>PUBLISHER_METADATA |
| transactions.raw.fee.thetawei | transactions.raw.fee | 3 | 2 | STRING | REQUIRED | transaction fee thetawei | THETA 最小计量单位的值 <br>PUBLISHER_METADATA |
| transactions.raw.fee.type | transactions.raw.fee | 3 | 1 | STRING | REQUIRED | object type | 类型 <br>PUBLISHER_METADATA |
| transactions.raw.from | transactions.raw | 2 | 22 | RECORD | NULLABLE | transaction from | 发出方 <br>PUBLISHER_METADATA |
| transactions.raw.from.address | transactions.raw.from | 3 | 2 | STRING | REQUIRED | transaction from address | 地址 <br>PUBLISHER_METADATA |
| transactions.raw.from.coins | transactions.raw.from | 3 | 5 | RECORD | REQUIRED | transaction from coins | 币 <br>PUBLISHER_METADATA |
| transactions.raw.from.coins.tfuelwei | transactions.raw.from.coins | 4 | 3 | STRING | REQUIRED | transaction from coins tfuelwei | TFUEL 最小计量单位的值 <br>PUBLISHER_METADATA |
| transactions.raw.from.coins.thetawei | transactions.raw.from.coins | 4 | 2 | STRING | REQUIRED | transaction from coins thetawei | THETA 最小计量单位的值 <br>PUBLISHER_METADATA |
| transactions.raw.from.coins.type | transactions.raw.from.coins | 4 | 1 | STRING | REQUIRED | object type | 类型 <br>PUBLISHER_METADATA |
| transactions.raw.from.sequence | transactions.raw.from | 3 | 3 | STRING | REQUIRED | transaction from sequence | 序号 <br>PUBLISHER_METADATA |
| transactions.raw.from.signature | transactions.raw.from | 3 | 4 | STRING | REQUIRED | transaction from signature | 签名 <br>PUBLISHER_METADATA |
| transactions.raw.from.type | transactions.raw.from | 3 | 1 | STRING | REQUIRED | object type | 类型 <br>PUBLISHER_METADATA |
| transactions.raw.gas_limit | transactions.raw | 2 | 19 | STRING | NULLABLE | transaction gas_limit | Gas · 上限 <br>PUBLISHER_METADATA |
| transactions.raw.gas_price | transactions.raw | 2 | 20 | STRING | NULLABLE | transaction gas_price | Gas 单价 <br>PUBLISHER_METADATA |
| transactions.raw.holder | transactions.raw | 2 | 24 | RECORD | NULLABLE | transaction holder | `holder` 字段（RECORD，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| transactions.raw.holder.address | transactions.raw.holder | 3 | 2 | STRING | REQUIRED | transaction holder address | 地址 <br>PUBLISHER_METADATA |
| transactions.raw.holder.coins | transactions.raw.holder | 3 | 3 | RECORD | REQUIRED | transaction holder coins | 币 <br>PUBLISHER_METADATA |
| transactions.raw.holder.coins.tfuelwei | transactions.raw.holder.coins | 4 | 3 | STRING | REQUIRED | transaction holder coins tfuelwei | TFUEL 最小计量单位的值 <br>PUBLISHER_METADATA |
| transactions.raw.holder.coins.thetawei | transactions.raw.holder.coins | 4 | 2 | STRING | REQUIRED | transaction holder coins thetawei | THETA 最小计量单位的值 <br>PUBLISHER_METADATA |
| transactions.raw.holder.coins.type | transactions.raw.holder.coins | 4 | 1 | STRING | REQUIRED | object type | 类型 <br>PUBLISHER_METADATA |
| transactions.raw.holder.type | transactions.raw.holder | 3 | 1 | STRING | REQUIRED | object type | 类型 <br>PUBLISHER_METADATA |
| transactions.raw.initiator | transactions.raw | 2 | 18 | RECORD | NULLABLE | transaction initiator | `initiator` 字段（RECORD，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| transactions.raw.initiator.address | transactions.raw.initiator | 3 | 2 | STRING | REQUIRED | transaction initiator address | 地址 <br>PUBLISHER_METADATA |
| transactions.raw.initiator.coins | transactions.raw.initiator | 3 | 5 | RECORD | REQUIRED | transaction initiator coins | 币 <br>PUBLISHER_METADATA |
| transactions.raw.initiator.coins.tfuelwei | transactions.raw.initiator.coins | 4 | 3 | STRING | REQUIRED | transaction initiator coins tfuelwei | TFUEL 最小计量单位的值 <br>PUBLISHER_METADATA |
| transactions.raw.initiator.coins.thetawei | transactions.raw.initiator.coins | 4 | 2 | STRING | REQUIRED | transaction initiator coins thetawei | THETA 最小计量单位的值 <br>PUBLISHER_METADATA |
| transactions.raw.initiator.coins.type | transactions.raw.initiator.coins | 4 | 1 | STRING | REQUIRED | object type | 类型 <br>PUBLISHER_METADATA |
| transactions.raw.initiator.sequence | transactions.raw.initiator | 3 | 3 | STRING | REQUIRED | transaction initiator sequence | 序号 <br>PUBLISHER_METADATA |
| transactions.raw.initiator.signature | transactions.raw.initiator | 3 | 4 | STRING | REQUIRED | transaction initiator signature | 签名 <br>PUBLISHER_METADATA |
| transactions.raw.initiator.type | transactions.raw.initiator | 3 | 1 | STRING | REQUIRED | object type | 类型 <br>PUBLISHER_METADATA |
| transactions.raw.inputs | transactions.raw | 2 | 5 | RECORD | REPEATED | transaction inputs | 输入项 <br>PUBLISHER_METADATA |
| transactions.raw.inputs.address | transactions.raw.inputs | 3 | 2 | STRING | REQUIRED | transaction input address | 地址 <br>PUBLISHER_METADATA |
| transactions.raw.inputs.coins | transactions.raw.inputs | 3 | 5 | RECORD | REQUIRED | transaction input coins | 币 <br>PUBLISHER_METADATA |
| transactions.raw.inputs.coins.tfuelwei | transactions.raw.inputs.coins | 4 | 3 | STRING | REQUIRED | transaction input coins tfuelwei | TFUEL 最小计量单位的值 <br>PUBLISHER_METADATA |
| transactions.raw.inputs.coins.thetawei | transactions.raw.inputs.coins | 4 | 2 | STRING | REQUIRED | transaction input coins thetawei | THETA 最小计量单位的值 <br>PUBLISHER_METADATA |
| transactions.raw.inputs.coins.type | transactions.raw.inputs.coins | 4 | 1 | STRING | REQUIRED | object type | 类型 <br>PUBLISHER_METADATA |
| transactions.raw.inputs.sequence | transactions.raw.inputs | 3 | 3 | STRING | REQUIRED | transaction input sequence | 序号 <br>PUBLISHER_METADATA |
| transactions.raw.inputs.signature | transactions.raw.inputs | 3 | 4 | STRING | REQUIRED | transaction input signature | 签名 <br>PUBLISHER_METADATA |
| transactions.raw.inputs.type | transactions.raw.inputs | 3 | 1 | STRING | REQUIRED | object type | 类型 <br>PUBLISHER_METADATA |
| transactions.raw.outputs | transactions.raw | 2 | 6 | RECORD | REPEATED | transaction outputs | 输出项 <br>PUBLISHER_METADATA |
| transactions.raw.outputs.address | transactions.raw.outputs | 3 | 2 | STRING | REQUIRED | transaction output address | 地址 <br>PUBLISHER_METADATA |
| transactions.raw.outputs.coins | transactions.raw.outputs | 3 | 3 | RECORD | REQUIRED | transaction output coins | 币 <br>PUBLISHER_METADATA |
| transactions.raw.outputs.coins.tfuelwei | transactions.raw.outputs.coins | 4 | 3 | STRING | REQUIRED | transaction output coins tfuelwei | TFUEL 最小计量单位的值 <br>PUBLISHER_METADATA |
| transactions.raw.outputs.coins.thetawei | transactions.raw.outputs.coins | 4 | 2 | STRING | REQUIRED | transaction output coins thetawei | THETA 最小计量单位的值 <br>PUBLISHER_METADATA |
| transactions.raw.outputs.coins.type | transactions.raw.outputs.coins | 4 | 1 | STRING | REQUIRED | object type | 类型 <br>PUBLISHER_METADATA |
| transactions.raw.outputs.type | transactions.raw.outputs | 3 | 1 | STRING | REQUIRED | object type | 类型 <br>PUBLISHER_METADATA |
| transactions.raw.payment_sequence | transactions.raw | 2 | 8 | STRING | NULLABLE | transaction payment sequence | payment · 序号（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| transactions.raw.proposer | transactions.raw | 2 | 3 | RECORD | NULLABLE | transaction proposer | 提议者 <br>PUBLISHER_METADATA |
| transactions.raw.proposer.address | transactions.raw.proposer | 3 | 2 | STRING | REQUIRED | transaction proposer address | 地址 <br>PUBLISHER_METADATA |
| transactions.raw.proposer.coins | transactions.raw.proposer | 3 | 5 | RECORD | REQUIRED | transaction proposer coins | 币 <br>PUBLISHER_METADATA |
| transactions.raw.proposer.coins.tfuelwei | transactions.raw.proposer.coins | 4 | 3 | STRING | REQUIRED | transaction proposer coins tfuelwei | TFUEL 最小计量单位的值 <br>PUBLISHER_METADATA |
| transactions.raw.proposer.coins.thetawei | transactions.raw.proposer.coins | 4 | 2 | STRING | REQUIRED | transaction proposer coins thetawei | THETA 最小计量单位的值 <br>PUBLISHER_METADATA |
| transactions.raw.proposer.coins.type | transactions.raw.proposer.coins | 4 | 1 | STRING | REQUIRED | object type | 类型 <br>PUBLISHER_METADATA |
| transactions.raw.proposer.sequence | transactions.raw.proposer | 3 | 3 | STRING | REQUIRED | transaction proposer sequence | 序号 <br>PUBLISHER_METADATA |
| transactions.raw.proposer.signature | transactions.raw.proposer | 3 | 4 | STRING | REQUIRED | transaction proposer signature | 签名 <br>PUBLISHER_METADATA |
| transactions.raw.proposer.type | transactions.raw.proposer | 3 | 1 | STRING | REQUIRED | object type | 类型 <br>PUBLISHER_METADATA |
| transactions.raw.reserve_sequence | transactions.raw | 2 | 9 | STRING | NULLABLE | transaction reserve sequence | reserve · 序号（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| transactions.raw.resource_id | transactions.raw | 2 | 11 | STRING | NULLABLE | transaction resource id | 资源 · 标识 <br>PUBLISHER_METADATA |
| transactions.raw.resource_ids | transactions.raw | 2 | 12 | STRING | REPEATED | transaction resource ids | 资源 · ids（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| transactions.raw.slash_proof | transactions.raw | 2 | 10 | STRING | NULLABLE | transaction slash proof | slash · 证明（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| transactions.raw.slashed_address | transactions.raw | 2 | 7 | STRING | NULLABLE | transaction slashed address | slashed · 地址（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| transactions.raw.source | transactions.raw | 2 | 14 | RECORD | NULLABLE | transaction source | 来源 <br>PUBLISHER_METADATA |
| transactions.raw.source.address | transactions.raw.source | 3 | 2 | STRING | REQUIRED | transaction source address | 地址 <br>PUBLISHER_METADATA |
| transactions.raw.source.coins | transactions.raw.source | 3 | 5 | RECORD | REQUIRED | transaction source coins | 币 <br>PUBLISHER_METADATA |
| transactions.raw.source.coins.tfuelwei | transactions.raw.source.coins | 4 | 3 | STRING | REQUIRED | transaction source coins tfuelwei | TFUEL 最小计量单位的值 <br>PUBLISHER_METADATA |
| transactions.raw.source.coins.thetawei | transactions.raw.source.coins | 4 | 2 | STRING | REQUIRED | transaction source coins thetawei | THETA 最小计量单位的值 <br>PUBLISHER_METADATA |
| transactions.raw.source.coins.type | transactions.raw.source.coins | 4 | 1 | STRING | REQUIRED | object type | 类型 <br>PUBLISHER_METADATA |
| transactions.raw.source.sequence | transactions.raw.source | 3 | 3 | STRING | REQUIRED | transaction source sequence | 序号 <br>PUBLISHER_METADATA |
| transactions.raw.source.signature | transactions.raw.source | 3 | 4 | STRING | REQUIRED | transaction source signature | 签名 <br>PUBLISHER_METADATA |
| transactions.raw.source.type | transactions.raw.source | 3 | 1 | STRING | REQUIRED | object type | 类型 <br>PUBLISHER_METADATA |
| transactions.raw.splits | transactions.raw | 2 | 17 | RECORD | REPEATED | transaction splits | `splits` 字段（RECORD，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| transactions.raw.splits.Address | transactions.raw.splits | 3 | 2 | STRING | REQUIRED | transaction split address | 地址 <br>PUBLISHER_METADATA |
| transactions.raw.splits.Percentage | transactions.raw.splits | 3 | 3 | NUMERIC | REQUIRED | transaction split percentage | `Percentage` 字段（NUMERIC，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| transactions.raw.splits.type | transactions.raw.splits | 3 | 1 | STRING | REQUIRED | object type | 类型 <br>PUBLISHER_METADATA |
| transactions.raw.target | transactions.raw | 2 | 15 | RECORD | NULLABLE | transaction target | 目标 <br>PUBLISHER_METADATA |
| transactions.raw.target.address | transactions.raw.target | 3 | 2 | STRING | REQUIRED | transaction target address | 地址 <br>PUBLISHER_METADATA |
| transactions.raw.target.coins | transactions.raw.target | 3 | 5 | RECORD | REQUIRED | transaction target coins | 币 <br>PUBLISHER_METADATA |
| transactions.raw.target.coins.tfuelwei | transactions.raw.target.coins | 4 | 3 | STRING | REQUIRED | transaction target coins tfuelwei | TFUEL 最小计量单位的值 <br>PUBLISHER_METADATA |
| transactions.raw.target.coins.thetawei | transactions.raw.target.coins | 4 | 2 | STRING | REQUIRED | transaction target coins thetawei | THETA 最小计量单位的值 <br>PUBLISHER_METADATA |
| transactions.raw.target.coins.type | transactions.raw.target.coins | 4 | 1 | STRING | REQUIRED | object type | 类型 <br>PUBLISHER_METADATA |
| transactions.raw.target.sequence | transactions.raw.target | 3 | 3 | STRING | REQUIRED | transaction target sequence | 序号 <br>PUBLISHER_METADATA |
| transactions.raw.target.signature | transactions.raw.target | 3 | 4 | STRING | REQUIRED | transaction target signature | 签名 <br>PUBLISHER_METADATA |
| transactions.raw.target.type | transactions.raw.target | 3 | 1 | STRING | REQUIRED | object type | 类型 <br>PUBLISHER_METADATA |
| transactions.raw.to | transactions.raw | 2 | 23 | RECORD | NULLABLE | transaction to | 接收方 <br>PUBLISHER_METADATA |
| transactions.raw.to.address | transactions.raw.to | 3 | 2 | STRING | REQUIRED | transaction to address | 地址 <br>PUBLISHER_METADATA |
| transactions.raw.to.coins | transactions.raw.to | 3 | 3 | RECORD | REQUIRED | transaction to coins | 币 <br>PUBLISHER_METADATA |
| transactions.raw.to.coins.tfuelwei | transactions.raw.to.coins | 4 | 3 | STRING | REQUIRED | transaction to coins tfuelwei | TFUEL 最小计量单位的值 <br>PUBLISHER_METADATA |
| transactions.raw.to.coins.thetawei | transactions.raw.to.coins | 4 | 2 | STRING | REQUIRED | transaction to coins thetawei | THETA 最小计量单位的值 <br>PUBLISHER_METADATA |
| transactions.raw.to.coins.type | transactions.raw.to.coins | 4 | 1 | STRING | REQUIRED | object type | 类型 <br>PUBLISHER_METADATA |
| transactions.raw.to.type | transactions.raw.to | 3 | 1 | STRING | REQUIRED | object type | 类型 <br>PUBLISHER_METADATA |
| transactions.raw.type | transactions.raw | 2 | 1 | STRING | REQUIRED | object type | 类型 <br>PUBLISHER_METADATA |
| transactions.tx_type | transactions | 1 | 2 | NUMERIC | REQUIRED | transaction type | 交易 · 类型 <br>PUBLISHER_METADATA |
| transactions.type | transactions | 1 | 1 | STRING | REQUIRED | object type | 类型 <br>PUBLISHER_METADATA |
| transactions_hash | — | 0 | 6 | STRING | REQUIRED | block transactions hash | 交易 · 哈希值 <br>PUBLISHER_METADATA |
| type | — | 0 | 1 | STRING | REQUIRED | object type | 类型 <br>PUBLISHER_METADATA |

#### blocks_and_transactions_error_records

<!-- atlas-table "bigquery-public-data.crypto_theta.blocks_and_transactions_error_records" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| attributes | — | 0 | 4 | RECORD | REPEATED | 未提供 | 属性 <br>INFERRED |
| attributes.key | attributes | 1 | 1 | STRING | NULLABLE | 未提供 | 键 <br>INFERRED |
| attributes.value | attributes | 1 | 2 | STRING | NULLABLE | 未提供 | 值 <br>INFERRED |
| errorMessage | — | 0 | 5 | STRING | NULLABLE | 未提供 | 错误 · 消息 <br>INFERRED |
| payloadBytes | — | 0 | 3 | BYTES | REQUIRED | 未提供 | 载荷 · 字节 <br>INFERRED |
| payloadString | — | 0 | 2 | STRING | REQUIRED | 未提供 | 载荷 · 字符串 <br>INFERRED |
| stacktrace | — | 0 | 6 | STRING | NULLABLE | 未提供 | `stacktrace` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| timestamp | — | 0 | 1 | TIMESTAMP | REQUIRED | 未提供 | 时间戳 <br>INFERRED |

### public-data-finance.crypto_theta

<!-- atlas-dataset public-data-finance.crypto_theta 2 21 142 -->

**Mainnet / mainnet** · THIRD_PARTY · STALE_METADATA_365D · ACCESSIBLE

采集于 2026-11-26T11:46:59+00:00。位置 US。覆盖范围 —。

用途与来源说明 —。 [发现来源](https://raw.githubusercontent.com/blockchain-etl/public-datasets/master/README.md)

分类依据 数据集标识与链名称映射；Atlas 架构分类；侧链或执行子网按已采集范围标注；最近一张表的 API 最后修改时间超过 365 天；仅为元数据静默信号；公开目录上下文与数据集命名；未单列网络的链历史数据默认主网；项目所有者与发现来源。

[逻辑 ER 图源](../../diagrams/er/public-data-finance.crypto_theta.mmd) · 已采集 2 表、142 字段路径。

#### blocks_and_transactions

<!-- atlas-table "public-data-finance.crypto_theta.blocks_and_transactions" -->

`TABLE` · 粒度 包含 epoch 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| chain_id | — | 0 | 2 | STRING | REQUIRED | chain id | 链 · 标识 <br>PUBLISHER_METADATA |
| children | — | 0 | 12 | STRING | REPEATED | block children block hashes | `children` 字段（STRING，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| epoch | — | 0 | 3 | STRING | REQUIRED | block epoch | 纪元 <br>PUBLISHER_METADATA |
| guardian_votes | — | 0 | 11 | RECORD | REPEATED | block guardian votes | guardian · 投票（RECORD）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| guardian_votes.Block | guardian_votes | 1 | 2 | STRING | REQUIRED | guardian vote block hash | 区块 <br>PUBLISHER_METADATA |
| guardian_votes.Gcp | guardian_votes | 1 | 3 | STRING | REQUIRED | guardian vote Gcp | `Gcp` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| guardian_votes.Multiplies | guardian_votes | 1 | 5 | NUMERIC | REPEATED | guardian vote Multiplies | `Multiplies` 字段（NUMERIC，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| guardian_votes.Signature | guardian_votes | 1 | 4 | RECORD | REQUIRED | guardian vote Signature | 签名 <br>PUBLISHER_METADATA |
| guardian_votes.Signature.s | guardian_votes.Signature | 2 | 1 | STRING | NULLABLE | message signature | 签名的 s 分量或协议专用字段，见原文 <br>PUBLISHER_METADATA |
| guardian_votes.type | guardian_votes | 1 | 1 | STRING | REQUIRED | object type | 类型 <br>PUBLISHER_METADATA |
| hash | — | 0 | 14 | STRING | REQUIRED | block hash | 哈希值 <br>PUBLISHER_METADATA |
| hcc | — | 0 | 10 | RECORD | NULLABLE | block hcc | `hcc` 字段（RECORD，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| hcc.BlockHash | hcc | 1 | 2 | STRING | REQUIRED | hcc blockhash | 区块哈希 <br>PUBLISHER_METADATA |
| hcc.Votes | hcc | 1 | 3 | RECORD | REPEATED | hcc votes | 投票 <br>PUBLISHER_METADATA |
| hcc.Votes.Block | hcc.Votes | 2 | 2 | STRING | REQUIRED | Hash of the tip as seen by the voter | 区块 <br>PUBLISHER_METADATA |
| hcc.Votes.Epoch | hcc.Votes | 2 | 4 | NUMERIC | REQUIRED | Voter's current epoch | 纪元 <br>PUBLISHER_METADATA |
| hcc.Votes.Height | hcc.Votes | 2 | 3 | NUMERIC | REQUIRED | Height of the tip | 高度 <br>PUBLISHER_METADATA |
| hcc.Votes.ID | hcc.Votes | 2 | 5 | STRING | REQUIRED | Voter's address | 标识 <br>PUBLISHER_METADATA |
| hcc.Votes.Signature | hcc.Votes | 2 | 6 | STRING | REQUIRED | Voter's signature | 签名 <br>PUBLISHER_METADATA |
| hcc.Votes.type | hcc.Votes | 2 | 1 | STRING | REQUIRED | object type | 类型 <br>PUBLISHER_METADATA |
| hcc.type | hcc | 1 | 1 | STRING | REQUIRED | object type | 类型 <br>PUBLISHER_METADATA |
| height | — | 0 | 4 | STRING | REQUIRED | block height | 高度 <br>PUBLISHER_METADATA |
| parent | — | 0 | 5 | STRING | REQUIRED | block parent hash | 父级 <br>PUBLISHER_METADATA |
| proposer | — | 0 | 9 | STRING | REQUIRED | block proposer | 提议者 <br>PUBLISHER_METADATA |
| state_hash | — | 0 | 7 | STRING | NULLABLE | block transactions hash | 状态 · 哈希值 <br>PUBLISHER_METADATA |
| status | — | 0 | 13 | NUMERIC | REQUIRED | block status | 状态码 <br>PUBLISHER_METADATA |
| timestamp | — | 0 | 8 | TIMESTAMP | REQUIRED | block timestamp | 时间戳 <br>PUBLISHER_METADATA |
| transactions | — | 0 | 15 | RECORD | REPEATED | block transactions | 交易 <br>PUBLISHER_METADATA |
| transactions.hash | transactions | 1 | 3 | STRING | REQUIRED | transaction hash | 哈希值 <br>PUBLISHER_METADATA |
| transactions.raw | transactions | 1 | 4 | RECORD | REQUIRED | raw transaction | 原始 <br>PUBLISHER_METADATA |
| transactions.raw.Purpose | transactions.raw | 2 | 25 | NUMERIC | NULLABLE | transaction Purpose | `Purpose` 字段（NUMERIC，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| transactions.raw.block_height | transactions.raw | 2 | 2 | STRING | NULLABLE | transaction block height | 区块 · 高度 <br>PUBLISHER_METADATA |
| transactions.raw.collateral | transactions.raw | 2 | 16 | RECORD | NULLABLE | transaction collateral | `collateral` 字段（RECORD，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| transactions.raw.collateral.tfuelwei | transactions.raw.collateral | 3 | 3 | STRING | REQUIRED | transaction collateral tfuelwei | TFUEL 最小计量单位的值 <br>PUBLISHER_METADATA |
| transactions.raw.collateral.thetawei | transactions.raw.collateral | 3 | 2 | STRING | REQUIRED | transaction collateral thetawei | THETA 最小计量单位的值 <br>PUBLISHER_METADATA |
| transactions.raw.collateral.type | transactions.raw.collateral | 3 | 1 | STRING | REQUIRED | object type | 类型 <br>PUBLISHER_METADATA |
| transactions.raw.data | transactions.raw | 2 | 21 | BYTES | NULLABLE | transaction data | 数据 <br>PUBLISHER_METADATA |
| transactions.raw.duration | transactions.raw | 2 | 13 | STRING | NULLABLE | transaction duration | 持续时长 <br>PUBLISHER_METADATA |
| transactions.raw.fee | transactions.raw | 2 | 4 | RECORD | NULLABLE | transaction fee | 手续费 <br>PUBLISHER_METADATA |
| transactions.raw.fee.tfuelwei | transactions.raw.fee | 3 | 3 | STRING | REQUIRED | transaction fee tfuelwei | TFUEL 最小计量单位的值 <br>PUBLISHER_METADATA |
| transactions.raw.fee.thetawei | transactions.raw.fee | 3 | 2 | STRING | REQUIRED | transaction fee thetawei | THETA 最小计量单位的值 <br>PUBLISHER_METADATA |
| transactions.raw.fee.type | transactions.raw.fee | 3 | 1 | STRING | REQUIRED | object type | 类型 <br>PUBLISHER_METADATA |
| transactions.raw.from | transactions.raw | 2 | 22 | RECORD | NULLABLE | transaction from | 发出方 <br>PUBLISHER_METADATA |
| transactions.raw.from.address | transactions.raw.from | 3 | 2 | STRING | REQUIRED | transaction from address | 地址 <br>PUBLISHER_METADATA |
| transactions.raw.from.coins | transactions.raw.from | 3 | 5 | RECORD | REQUIRED | transaction from coins | 币 <br>PUBLISHER_METADATA |
| transactions.raw.from.coins.tfuelwei | transactions.raw.from.coins | 4 | 3 | STRING | REQUIRED | transaction from coins tfuelwei | TFUEL 最小计量单位的值 <br>PUBLISHER_METADATA |
| transactions.raw.from.coins.thetawei | transactions.raw.from.coins | 4 | 2 | STRING | REQUIRED | transaction from coins thetawei | THETA 最小计量单位的值 <br>PUBLISHER_METADATA |
| transactions.raw.from.coins.type | transactions.raw.from.coins | 4 | 1 | STRING | REQUIRED | object type | 类型 <br>PUBLISHER_METADATA |
| transactions.raw.from.sequence | transactions.raw.from | 3 | 3 | STRING | REQUIRED | transaction from sequence | 序号 <br>PUBLISHER_METADATA |
| transactions.raw.from.signature | transactions.raw.from | 3 | 4 | STRING | REQUIRED | transaction from signature | 签名 <br>PUBLISHER_METADATA |
| transactions.raw.from.type | transactions.raw.from | 3 | 1 | STRING | REQUIRED | object type | 类型 <br>PUBLISHER_METADATA |
| transactions.raw.gas_limit | transactions.raw | 2 | 19 | STRING | NULLABLE | transaction gas_limit | Gas · 上限 <br>PUBLISHER_METADATA |
| transactions.raw.gas_price | transactions.raw | 2 | 20 | STRING | NULLABLE | transaction gas_price | Gas 单价 <br>PUBLISHER_METADATA |
| transactions.raw.holder | transactions.raw | 2 | 24 | RECORD | NULLABLE | transaction holder | `holder` 字段（RECORD，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| transactions.raw.holder.address | transactions.raw.holder | 3 | 2 | STRING | REQUIRED | transaction holder address | 地址 <br>PUBLISHER_METADATA |
| transactions.raw.holder.coins | transactions.raw.holder | 3 | 3 | RECORD | REQUIRED | transaction holder coins | 币 <br>PUBLISHER_METADATA |
| transactions.raw.holder.coins.tfuelwei | transactions.raw.holder.coins | 4 | 3 | STRING | REQUIRED | transaction holder coins tfuelwei | TFUEL 最小计量单位的值 <br>PUBLISHER_METADATA |
| transactions.raw.holder.coins.thetawei | transactions.raw.holder.coins | 4 | 2 | STRING | REQUIRED | transaction holder coins thetawei | THETA 最小计量单位的值 <br>PUBLISHER_METADATA |
| transactions.raw.holder.coins.type | transactions.raw.holder.coins | 4 | 1 | STRING | REQUIRED | object type | 类型 <br>PUBLISHER_METADATA |
| transactions.raw.holder.type | transactions.raw.holder | 3 | 1 | STRING | REQUIRED | object type | 类型 <br>PUBLISHER_METADATA |
| transactions.raw.initiator | transactions.raw | 2 | 18 | RECORD | NULLABLE | transaction initiator | `initiator` 字段（RECORD，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| transactions.raw.initiator.address | transactions.raw.initiator | 3 | 2 | STRING | REQUIRED | transaction initiator address | 地址 <br>PUBLISHER_METADATA |
| transactions.raw.initiator.coins | transactions.raw.initiator | 3 | 5 | RECORD | REQUIRED | transaction initiator coins | 币 <br>PUBLISHER_METADATA |
| transactions.raw.initiator.coins.tfuelwei | transactions.raw.initiator.coins | 4 | 3 | STRING | REQUIRED | transaction initiator coins tfuelwei | TFUEL 最小计量单位的值 <br>PUBLISHER_METADATA |
| transactions.raw.initiator.coins.thetawei | transactions.raw.initiator.coins | 4 | 2 | STRING | REQUIRED | transaction initiator coins thetawei | THETA 最小计量单位的值 <br>PUBLISHER_METADATA |
| transactions.raw.initiator.coins.type | transactions.raw.initiator.coins | 4 | 1 | STRING | REQUIRED | object type | 类型 <br>PUBLISHER_METADATA |
| transactions.raw.initiator.sequence | transactions.raw.initiator | 3 | 3 | STRING | REQUIRED | transaction initiator sequence | 序号 <br>PUBLISHER_METADATA |
| transactions.raw.initiator.signature | transactions.raw.initiator | 3 | 4 | STRING | REQUIRED | transaction initiator signature | 签名 <br>PUBLISHER_METADATA |
| transactions.raw.initiator.type | transactions.raw.initiator | 3 | 1 | STRING | REQUIRED | object type | 类型 <br>PUBLISHER_METADATA |
| transactions.raw.inputs | transactions.raw | 2 | 5 | RECORD | REPEATED | transaction inputs | 输入项 <br>PUBLISHER_METADATA |
| transactions.raw.inputs.address | transactions.raw.inputs | 3 | 2 | STRING | REQUIRED | transaction input address | 地址 <br>PUBLISHER_METADATA |
| transactions.raw.inputs.coins | transactions.raw.inputs | 3 | 5 | RECORD | REQUIRED | transaction input coins | 币 <br>PUBLISHER_METADATA |
| transactions.raw.inputs.coins.tfuelwei | transactions.raw.inputs.coins | 4 | 3 | STRING | REQUIRED | transaction input coins tfuelwei | TFUEL 最小计量单位的值 <br>PUBLISHER_METADATA |
| transactions.raw.inputs.coins.thetawei | transactions.raw.inputs.coins | 4 | 2 | STRING | REQUIRED | transaction input coins thetawei | THETA 最小计量单位的值 <br>PUBLISHER_METADATA |
| transactions.raw.inputs.coins.type | transactions.raw.inputs.coins | 4 | 1 | STRING | REQUIRED | object type | 类型 <br>PUBLISHER_METADATA |
| transactions.raw.inputs.sequence | transactions.raw.inputs | 3 | 3 | STRING | REQUIRED | transaction input sequence | 序号 <br>PUBLISHER_METADATA |
| transactions.raw.inputs.signature | transactions.raw.inputs | 3 | 4 | STRING | REQUIRED | transaction input signature | 签名 <br>PUBLISHER_METADATA |
| transactions.raw.inputs.type | transactions.raw.inputs | 3 | 1 | STRING | REQUIRED | object type | 类型 <br>PUBLISHER_METADATA |
| transactions.raw.outputs | transactions.raw | 2 | 6 | RECORD | REPEATED | transaction outputs | 输出项 <br>PUBLISHER_METADATA |
| transactions.raw.outputs.address | transactions.raw.outputs | 3 | 2 | STRING | REQUIRED | transaction output address | 地址 <br>PUBLISHER_METADATA |
| transactions.raw.outputs.coins | transactions.raw.outputs | 3 | 3 | RECORD | REQUIRED | transaction output coins | 币 <br>PUBLISHER_METADATA |
| transactions.raw.outputs.coins.tfuelwei | transactions.raw.outputs.coins | 4 | 3 | STRING | REQUIRED | transaction output coins tfuelwei | TFUEL 最小计量单位的值 <br>PUBLISHER_METADATA |
| transactions.raw.outputs.coins.thetawei | transactions.raw.outputs.coins | 4 | 2 | STRING | REQUIRED | transaction output coins thetawei | THETA 最小计量单位的值 <br>PUBLISHER_METADATA |
| transactions.raw.outputs.coins.type | transactions.raw.outputs.coins | 4 | 1 | STRING | REQUIRED | object type | 类型 <br>PUBLISHER_METADATA |
| transactions.raw.outputs.type | transactions.raw.outputs | 3 | 1 | STRING | REQUIRED | object type | 类型 <br>PUBLISHER_METADATA |
| transactions.raw.payment_sequence | transactions.raw | 2 | 8 | STRING | NULLABLE | transaction payment sequence | payment · 序号（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| transactions.raw.proposer | transactions.raw | 2 | 3 | RECORD | NULLABLE | transaction proposer | 提议者 <br>PUBLISHER_METADATA |
| transactions.raw.proposer.address | transactions.raw.proposer | 3 | 2 | STRING | REQUIRED | transaction proposer address | 地址 <br>PUBLISHER_METADATA |
| transactions.raw.proposer.coins | transactions.raw.proposer | 3 | 5 | RECORD | REQUIRED | transaction proposer coins | 币 <br>PUBLISHER_METADATA |
| transactions.raw.proposer.coins.tfuelwei | transactions.raw.proposer.coins | 4 | 3 | STRING | REQUIRED | transaction proposer coins tfuelwei | TFUEL 最小计量单位的值 <br>PUBLISHER_METADATA |
| transactions.raw.proposer.coins.thetawei | transactions.raw.proposer.coins | 4 | 2 | STRING | REQUIRED | transaction proposer coins thetawei | THETA 最小计量单位的值 <br>PUBLISHER_METADATA |
| transactions.raw.proposer.coins.type | transactions.raw.proposer.coins | 4 | 1 | STRING | REQUIRED | object type | 类型 <br>PUBLISHER_METADATA |
| transactions.raw.proposer.sequence | transactions.raw.proposer | 3 | 3 | STRING | REQUIRED | transaction proposer sequence | 序号 <br>PUBLISHER_METADATA |
| transactions.raw.proposer.signature | transactions.raw.proposer | 3 | 4 | STRING | REQUIRED | transaction proposer signature | 签名 <br>PUBLISHER_METADATA |
| transactions.raw.proposer.type | transactions.raw.proposer | 3 | 1 | STRING | REQUIRED | object type | 类型 <br>PUBLISHER_METADATA |
| transactions.raw.reserve_sequence | transactions.raw | 2 | 9 | STRING | NULLABLE | transaction reserve sequence | reserve · 序号（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| transactions.raw.resource_id | transactions.raw | 2 | 11 | STRING | NULLABLE | transaction resource id | 资源 · 标识 <br>PUBLISHER_METADATA |
| transactions.raw.resource_ids | transactions.raw | 2 | 12 | STRING | REPEATED | transaction resource ids | 资源 · ids（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| transactions.raw.slash_proof | transactions.raw | 2 | 10 | STRING | NULLABLE | transaction slash proof | slash · 证明（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| transactions.raw.slashed_address | transactions.raw | 2 | 7 | STRING | NULLABLE | transaction slashed address | slashed · 地址（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| transactions.raw.source | transactions.raw | 2 | 14 | RECORD | NULLABLE | transaction source | 来源 <br>PUBLISHER_METADATA |
| transactions.raw.source.address | transactions.raw.source | 3 | 2 | STRING | REQUIRED | transaction source address | 地址 <br>PUBLISHER_METADATA |
| transactions.raw.source.coins | transactions.raw.source | 3 | 5 | RECORD | REQUIRED | transaction source coins | 币 <br>PUBLISHER_METADATA |
| transactions.raw.source.coins.tfuelwei | transactions.raw.source.coins | 4 | 3 | STRING | REQUIRED | transaction source coins tfuelwei | TFUEL 最小计量单位的值 <br>PUBLISHER_METADATA |
| transactions.raw.source.coins.thetawei | transactions.raw.source.coins | 4 | 2 | STRING | REQUIRED | transaction source coins thetawei | THETA 最小计量单位的值 <br>PUBLISHER_METADATA |
| transactions.raw.source.coins.type | transactions.raw.source.coins | 4 | 1 | STRING | REQUIRED | object type | 类型 <br>PUBLISHER_METADATA |
| transactions.raw.source.sequence | transactions.raw.source | 3 | 3 | STRING | REQUIRED | transaction source sequence | 序号 <br>PUBLISHER_METADATA |
| transactions.raw.source.signature | transactions.raw.source | 3 | 4 | STRING | REQUIRED | transaction source signature | 签名 <br>PUBLISHER_METADATA |
| transactions.raw.source.type | transactions.raw.source | 3 | 1 | STRING | REQUIRED | object type | 类型 <br>PUBLISHER_METADATA |
| transactions.raw.splits | transactions.raw | 2 | 17 | RECORD | REPEATED | transaction splits | `splits` 字段（RECORD，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| transactions.raw.splits.Address | transactions.raw.splits | 3 | 2 | STRING | REQUIRED | transaction split address | 地址 <br>PUBLISHER_METADATA |
| transactions.raw.splits.Percentage | transactions.raw.splits | 3 | 3 | NUMERIC | REQUIRED | transaction split percentage | `Percentage` 字段（NUMERIC，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| transactions.raw.splits.type | transactions.raw.splits | 3 | 1 | STRING | REQUIRED | object type | 类型 <br>PUBLISHER_METADATA |
| transactions.raw.target | transactions.raw | 2 | 15 | RECORD | NULLABLE | transaction target | 目标 <br>PUBLISHER_METADATA |
| transactions.raw.target.address | transactions.raw.target | 3 | 2 | STRING | REQUIRED | transaction target address | 地址 <br>PUBLISHER_METADATA |
| transactions.raw.target.coins | transactions.raw.target | 3 | 5 | RECORD | REQUIRED | transaction target coins | 币 <br>PUBLISHER_METADATA |
| transactions.raw.target.coins.tfuelwei | transactions.raw.target.coins | 4 | 3 | STRING | REQUIRED | transaction target coins tfuelwei | TFUEL 最小计量单位的值 <br>PUBLISHER_METADATA |
| transactions.raw.target.coins.thetawei | transactions.raw.target.coins | 4 | 2 | STRING | REQUIRED | transaction target coins thetawei | THETA 最小计量单位的值 <br>PUBLISHER_METADATA |
| transactions.raw.target.coins.type | transactions.raw.target.coins | 4 | 1 | STRING | REQUIRED | object type | 类型 <br>PUBLISHER_METADATA |
| transactions.raw.target.sequence | transactions.raw.target | 3 | 3 | STRING | REQUIRED | transaction target sequence | 序号 <br>PUBLISHER_METADATA |
| transactions.raw.target.signature | transactions.raw.target | 3 | 4 | STRING | REQUIRED | transaction target signature | 签名 <br>PUBLISHER_METADATA |
| transactions.raw.target.type | transactions.raw.target | 3 | 1 | STRING | REQUIRED | object type | 类型 <br>PUBLISHER_METADATA |
| transactions.raw.to | transactions.raw | 2 | 23 | RECORD | NULLABLE | transaction to | 接收方 <br>PUBLISHER_METADATA |
| transactions.raw.to.address | transactions.raw.to | 3 | 2 | STRING | REQUIRED | transaction to address | 地址 <br>PUBLISHER_METADATA |
| transactions.raw.to.coins | transactions.raw.to | 3 | 3 | RECORD | REQUIRED | transaction to coins | 币 <br>PUBLISHER_METADATA |
| transactions.raw.to.coins.tfuelwei | transactions.raw.to.coins | 4 | 3 | STRING | REQUIRED | transaction to coins tfuelwei | TFUEL 最小计量单位的值 <br>PUBLISHER_METADATA |
| transactions.raw.to.coins.thetawei | transactions.raw.to.coins | 4 | 2 | STRING | REQUIRED | transaction to coins thetawei | THETA 最小计量单位的值 <br>PUBLISHER_METADATA |
| transactions.raw.to.coins.type | transactions.raw.to.coins | 4 | 1 | STRING | REQUIRED | object type | 类型 <br>PUBLISHER_METADATA |
| transactions.raw.to.type | transactions.raw.to | 3 | 1 | STRING | REQUIRED | object type | 类型 <br>PUBLISHER_METADATA |
| transactions.raw.type | transactions.raw | 2 | 1 | STRING | REQUIRED | object type | 类型 <br>PUBLISHER_METADATA |
| transactions.tx_type | transactions | 1 | 2 | NUMERIC | REQUIRED | transaction type | 交易 · 类型 <br>PUBLISHER_METADATA |
| transactions.type | transactions | 1 | 1 | STRING | REQUIRED | object type | 类型 <br>PUBLISHER_METADATA |
| transactions_hash | — | 0 | 6 | STRING | REQUIRED | block transactions hash | 交易 · 哈希值 <br>PUBLISHER_METADATA |
| type | — | 0 | 1 | STRING | REQUIRED | object type | 类型 <br>PUBLISHER_METADATA |

#### blocks_and_transactions_error_records

<!-- atlas-table "public-data-finance.crypto_theta.blocks_and_transactions_error_records" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| attributes | — | 0 | 4 | RECORD | REPEATED | 未提供 | 属性 <br>INFERRED |
| attributes.key | attributes | 1 | 1 | STRING | NULLABLE | 未提供 | 键 <br>INFERRED |
| attributes.value | attributes | 1 | 2 | STRING | NULLABLE | 未提供 | 值 <br>INFERRED |
| errorMessage | — | 0 | 5 | STRING | NULLABLE | 未提供 | 错误 · 消息 <br>INFERRED |
| payloadBytes | — | 0 | 3 | BYTES | REQUIRED | 未提供 | 载荷 · 字节 <br>INFERRED |
| payloadString | — | 0 | 2 | STRING | REQUIRED | 未提供 | 载荷 · 字符串 <br>INFERRED |
| stacktrace | — | 0 | 6 | STRING | NULLABLE | 未提供 | `stacktrace` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| timestamp | — | 0 | 1 | TIMESTAMP | REQUIRED | 未提供 | 时间戳 <br>INFERRED |

## 同链版本与跨链对照

- **bigquery-public-data.crypto_theta** ↔ **public-data-finance.crypto_theta**。仅左 —，仅右 —，同名结构有变 —，物理设计有变 —。

## 已知限制

中文说明为 Atlas 术语解释。业务含义待核验的字段保留 API 类型与模式。同名字段可能具有不同业务语义。逻辑关联未用链上数据验证唯一性、引用完整性或基数。
