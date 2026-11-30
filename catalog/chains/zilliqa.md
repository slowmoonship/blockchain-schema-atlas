# Zilliqa · BigQuery 数据字典

快照 UTC **2026-11-26-review**。

架构标签 Account-based。Atlas 研究分类；支持重叠；所覆盖网络与数据范围见 dwd_datasets。

[返回全局目录](../index.md) · [分析口径](../data_dictionary.md)

## 数据集与表

### bigquery-public-data.crypto_zilliqa

<!-- atlas-dataset bigquery-public-data.crypto_zilliqa 6 67 67 -->

**Mainnet / mainnet** · GOOGLE_CATALOG · STALE_METADATA_365D · ACCESSIBLE

采集于 2026-11-26T11:46:53+00:00。位置 US。覆盖范围 —。

用途与来源说明 Data Updated On : 2022-09-08<br>。 [发现来源](https://bigquery.googleapis.com/bigquery/v2/projects/bigquery-public-data/datasets/crypto_zilliqa)

分类依据 数据集标识与链名称映射；Atlas 架构分类；侧链或执行子网按已采集范围标注；最近一张表的 API 最后修改时间超过 365 天；仅为元数据静默信号；公开目录上下文与数据集命名；未单列网络的链历史数据默认主网；Google 公共目录所有者；维护方未独立确认。

[逻辑 ER 图源](../../diagrams/er/bigquery-public-data.crypto_zilliqa.mmd) · 已采集 6 表、67 字段路径。

#### ds_blocks

<!-- atlas-table "bigquery-public-data.crypto_zilliqa.ds_blocks" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| difficulty | — | 0 | 3 | INTEGER | REQUIRED | 未提供 | 难度 <br>INFERRED |
| difficulty_ds | — | 0 | 4 | INTEGER | REQUIRED | 未提供 | 难度 · ds（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| ds_leader_address | — | 0 | 7 | STRING | REQUIRED | 未提供 | ds · 领导节点 · 地址（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| ds_leader_pub_key | — | 0 | 6 | STRING | REQUIRED | 未提供 | ds · 领导节点 · pub · 键（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| gas_price | — | 0 | 5 | INTEGER | REQUIRED | 未提供 | Gas 单价 <br>INFERRED |
| number | — | 0 | 1 | INTEGER | REQUIRED | 未提供 | 编号 <br>INFERRED |
| prev_hash | — | 0 | 8 | STRING | REQUIRED | 未提供 | 前一项 · 哈希值 <br>INFERRED |
| signature | — | 0 | 9 | BYTES | REQUIRED | 未提供 | 签名 <br>INFERRED |
| timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | 未提供 | 时间戳 <br>INFERRED |

#### event_logs

<!-- atlas-table "bigquery-public-data.crypto_zilliqa.event_logs" -->

`TABLE` · 粒度 包含 block_number、address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / block_timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 5 | STRING | REQUIRED | 未提供 | 地址 <br>INFERRED |
| block_number | — | 0 | 1 | INTEGER | REQUIRED | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | 未提供 | 区块时间戳 <br>INFERRED |
| event_name | — | 0 | 6 | STRING | REQUIRED | 未提供 | 事件 · 名称 <br>INFERRED |
| index | — | 0 | 4 | INTEGER | REQUIRED | 未提供 | 索引 <br>INFERRED |
| params | — | 0 | 7 | STRING | REPEATED | 未提供 | 参数 <br>INFERRED |
| transaction_id | — | 0 | 3 | STRING | REQUIRED | 未提供 | 交易 · 标识 <br>INFERRED |

#### exceptions

<!-- atlas-table "bigquery-public-data.crypto_zilliqa.exceptions" -->

`TABLE` · 粒度 处理异常条目（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / block_timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_number | — | 0 | 1 | INTEGER | REQUIRED | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | 未提供 | 区块时间戳 <br>INFERRED |
| index | — | 0 | 4 | INTEGER | REQUIRED | 未提供 | 索引 <br>INFERRED |
| line | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | `line` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| message | — | 0 | 6 | STRING | REQUIRED | 未提供 | 消息 <br>INFERRED |
| transaction_id | — | 0 | 3 | STRING | REQUIRED | 未提供 | 交易 · 标识 <br>INFERRED |

#### transactions

<!-- atlas-table "bigquery-public-data.crypto_zilliqa.transactions" -->

`TABLE` · 粒度 交易（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / block_timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| accepted | — | 0 | 14 | BOOLEAN | NULLABLE | 未提供 | `accepted` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>UNKNOWN |
| amount | — | 0 | 4 | NUMERIC | REQUIRED | 未提供 | 金额 <br>INFERRED |
| block_number | — | 0 | 2 | INTEGER | REQUIRED | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 3 | TIMESTAMP | REQUIRED | 未提供 | 区块时间戳 <br>INFERRED |
| code | — | 0 | 5 | STRING | NULLABLE | 未提供 | 代码 <br>INFERRED |
| cumulative_gas | — | 0 | 16 | INTEGER | NULLABLE | 未提供 | cumulative · Gas（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| data | — | 0 | 6 | STRING | NULLABLE | 未提供 | 数据 <br>INFERRED |
| epoch_num | — | 0 | 17 | INTEGER | NULLABLE | 未提供 | 纪元 · 数量或编号 <br>INFERRED |
| gas_limit | — | 0 | 7 | INTEGER | REQUIRED | 未提供 | Gas · 上限 <br>INFERRED |
| gas_price | — | 0 | 8 | INTEGER | REQUIRED | 未提供 | Gas 单价 <br>INFERRED |
| id | — | 0 | 1 | STRING | REQUIRED | 未提供 | 标识 <br>INFERRED |
| sender | — | 0 | 10 | STRING | REQUIRED | 未提供 | 发送方 <br>INFERRED |
| sender_pub_key | — | 0 | 9 | STRING | REQUIRED | 未提供 | 发送方 · pub · 键（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| signature | — | 0 | 11 | BYTES | REQUIRED | 未提供 | 签名 <br>INFERRED |
| success | — | 0 | 15 | BOOLEAN | NULLABLE | 未提供 | 成功 <br>INFERRED |
| to_addr | — | 0 | 12 | STRING | REQUIRED | 未提供 | 接收方 · 地址 <br>INFERRED |
| version | — | 0 | 13 | INTEGER | REQUIRED | 未提供 | 版本 <br>INFERRED |

#### transitions

<!-- atlas-table "bigquery-public-data.crypto_zilliqa.transitions" -->

`TABLE` · 粒度 包含 block_number 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / block_timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| accepted | — | 0 | 5 | BOOLEAN | NULLABLE | 未提供 | `accepted` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>UNKNOWN |
| addr | — | 0 | 6 | STRING | REQUIRED | 未提供 | 地址 <br>INFERRED |
| amount | — | 0 | 8 | NUMERIC | NULLABLE | 未提供 | 金额 <br>INFERRED |
| block_number | — | 0 | 1 | INTEGER | REQUIRED | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | 未提供 | 区块时间戳 <br>INFERRED |
| depth | — | 0 | 7 | INTEGER | REQUIRED | 未提供 | `depth` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| index | — | 0 | 4 | INTEGER | NULLABLE | 未提供 | 索引 <br>INFERRED |
| params | — | 0 | 11 | STRING | REPEATED | 未提供 | 参数 <br>INFERRED |
| recipient | — | 0 | 9 | STRING | REQUIRED | 未提供 | 接收方 <br>INFERRED |
| tag | — | 0 | 10 | STRING | REQUIRED | 未提供 | 标签 <br>INFERRED |
| transaction_id | — | 0 | 3 | STRING | REQUIRED | 未提供 | 交易 · 标识 <br>INFERRED |

#### tx_blocks

<!-- atlas-table "bigquery-public-data.crypto_zilliqa.tx_blocks" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ds_block_number | — | 0 | 2 | INTEGER | REQUIRED | 未提供 | ds · 区块 · 编号（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| gas_limit | — | 0 | 5 | INTEGER | REQUIRED | 未提供 | Gas · 上限 <br>INFERRED |
| gas_used | — | 0 | 6 | INTEGER | REQUIRED | 未提供 | 已消耗的 Gas <br>INFERRED |
| header_signature | — | 0 | 17 | BYTES | REQUIRED | 未提供 | header · 签名（BYTES）；部分术语和业务口径待核验。 <br>INFERRED |
| mb_info_hash | — | 0 | 7 | STRING | REQUIRED | 未提供 | mb · info · 哈希值（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| num_micro_blocks | — | 0 | 10 | INTEGER | REQUIRED | 未提供 | 数量或编号 · micro · 区块（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| num_present_transactions | — | 0 | 12 | INTEGER | REQUIRED | 未提供 | 数量或编号 · present · 交易（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| num_transactions | — | 0 | 11 | INTEGER | REQUIRED | 未提供 | 数量或编号 · 交易 <br>INFERRED |
| number | — | 0 | 1 | INTEGER | REQUIRED | 未提供 | 编号 <br>INFERRED |
| prev_block_hash | — | 0 | 13 | STRING | REQUIRED | 未提供 | 前一项 · 区块 · 哈希值 <br>INFERRED |
| rewards | — | 0 | 14 | INTEGER | REQUIRED | 未提供 | 奖励 <br>INFERRED |
| state_delta_hash | — | 0 | 15 | STRING | REQUIRED | 未提供 | 状态 · delta · 哈希值（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| state_root_hash | — | 0 | 16 | STRING | REQUIRED | 未提供 | 状态 · 根 · 哈希值 <br>INFERRED |
| timestamp | — | 0 | 3 | TIMESTAMP | REQUIRED | 未提供 | 时间戳 <br>INFERRED |
| tx_leader_address | — | 0 | 9 | STRING | REQUIRED | 未提供 | 交易 · 领导节点 · 地址 <br>INFERRED |
| tx_leader_pub_key | — | 0 | 8 | STRING | REQUIRED | 未提供 | 交易 · 领导节点 · pub · 键（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| version | — | 0 | 4 | INTEGER | REQUIRED | 未提供 | 版本 <br>INFERRED |

### public-data-finance.crypto_zilliqa

<!-- atlas-dataset public-data-finance.crypto_zilliqa 6 67 67 -->

**Mainnet / mainnet** · THIRD_PARTY · STALE_METADATA_365D · ACCESSIBLE

采集于 2026-11-26T11:46:59+00:00。位置 US。覆盖范围 —。

用途与来源说明 —。 [发现来源](https://raw.githubusercontent.com/blockchain-etl/public-datasets/master/README.md)

分类依据 数据集标识与链名称映射；Atlas 架构分类；侧链或执行子网按已采集范围标注；最近一张表的 API 最后修改时间超过 365 天；仅为元数据静默信号；公开目录上下文与数据集命名；未单列网络的链历史数据默认主网；项目所有者与发现来源。

[逻辑 ER 图源](../../diagrams/er/public-data-finance.crypto_zilliqa.mmd) · 已采集 6 表、67 字段路径。

#### ds_blocks

<!-- atlas-table "public-data-finance.crypto_zilliqa.ds_blocks" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| difficulty | — | 0 | 3 | INTEGER | REQUIRED | 未提供 | 难度 <br>INFERRED |
| difficulty_ds | — | 0 | 4 | INTEGER | REQUIRED | 未提供 | 难度 · ds（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| ds_leader_address | — | 0 | 7 | STRING | REQUIRED | 未提供 | ds · 领导节点 · 地址（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| ds_leader_pub_key | — | 0 | 6 | STRING | REQUIRED | 未提供 | ds · 领导节点 · pub · 键（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| gas_price | — | 0 | 5 | INTEGER | REQUIRED | 未提供 | Gas 单价 <br>INFERRED |
| number | — | 0 | 1 | INTEGER | REQUIRED | 未提供 | 编号 <br>INFERRED |
| prev_hash | — | 0 | 8 | STRING | REQUIRED | 未提供 | 前一项 · 哈希值 <br>INFERRED |
| signature | — | 0 | 9 | BYTES | REQUIRED | 未提供 | 签名 <br>INFERRED |
| timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | 未提供 | 时间戳 <br>INFERRED |

#### event_logs

<!-- atlas-table "public-data-finance.crypto_zilliqa.event_logs" -->

`TABLE` · 粒度 包含 block_number、address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / block_timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 5 | STRING | REQUIRED | 未提供 | 地址 <br>INFERRED |
| block_number | — | 0 | 1 | INTEGER | REQUIRED | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | 未提供 | 区块时间戳 <br>INFERRED |
| event_name | — | 0 | 6 | STRING | REQUIRED | 未提供 | 事件 · 名称 <br>INFERRED |
| index | — | 0 | 4 | INTEGER | REQUIRED | 未提供 | 索引 <br>INFERRED |
| params | — | 0 | 7 | STRING | REPEATED | 未提供 | 参数 <br>INFERRED |
| transaction_id | — | 0 | 3 | STRING | REQUIRED | 未提供 | 交易 · 标识 <br>INFERRED |

#### exceptions

<!-- atlas-table "public-data-finance.crypto_zilliqa.exceptions" -->

`TABLE` · 粒度 处理异常条目（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / block_timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_number | — | 0 | 1 | INTEGER | REQUIRED | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | 未提供 | 区块时间戳 <br>INFERRED |
| index | — | 0 | 4 | INTEGER | REQUIRED | 未提供 | 索引 <br>INFERRED |
| line | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | `line` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| message | — | 0 | 6 | STRING | REQUIRED | 未提供 | 消息 <br>INFERRED |
| transaction_id | — | 0 | 3 | STRING | REQUIRED | 未提供 | 交易 · 标识 <br>INFERRED |

#### transactions

<!-- atlas-table "public-data-finance.crypto_zilliqa.transactions" -->

`TABLE` · 粒度 交易（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / block_timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| accepted | — | 0 | 14 | BOOLEAN | NULLABLE | 未提供 | `accepted` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>UNKNOWN |
| amount | — | 0 | 4 | NUMERIC | REQUIRED | 未提供 | 金额 <br>INFERRED |
| block_number | — | 0 | 2 | INTEGER | REQUIRED | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 3 | TIMESTAMP | REQUIRED | 未提供 | 区块时间戳 <br>INFERRED |
| code | — | 0 | 5 | STRING | NULLABLE | 未提供 | 代码 <br>INFERRED |
| cumulative_gas | — | 0 | 16 | INTEGER | NULLABLE | 未提供 | cumulative · Gas（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| data | — | 0 | 6 | STRING | NULLABLE | 未提供 | 数据 <br>INFERRED |
| epoch_num | — | 0 | 17 | INTEGER | NULLABLE | 未提供 | 纪元 · 数量或编号 <br>INFERRED |
| gas_limit | — | 0 | 7 | INTEGER | REQUIRED | 未提供 | Gas · 上限 <br>INFERRED |
| gas_price | — | 0 | 8 | INTEGER | REQUIRED | 未提供 | Gas 单价 <br>INFERRED |
| id | — | 0 | 1 | STRING | REQUIRED | 未提供 | 标识 <br>INFERRED |
| sender | — | 0 | 10 | STRING | REQUIRED | 未提供 | 发送方 <br>INFERRED |
| sender_pub_key | — | 0 | 9 | STRING | REQUIRED | 未提供 | 发送方 · pub · 键（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| signature | — | 0 | 11 | BYTES | REQUIRED | 未提供 | 签名 <br>INFERRED |
| success | — | 0 | 15 | BOOLEAN | NULLABLE | 未提供 | 成功 <br>INFERRED |
| to_addr | — | 0 | 12 | STRING | REQUIRED | 未提供 | 接收方 · 地址 <br>INFERRED |
| version | — | 0 | 13 | INTEGER | REQUIRED | 未提供 | 版本 <br>INFERRED |

#### transitions

<!-- atlas-table "public-data-finance.crypto_zilliqa.transitions" -->

`TABLE` · 粒度 包含 block_number 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / block_timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| accepted | — | 0 | 5 | BOOLEAN | NULLABLE | 未提供 | `accepted` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>UNKNOWN |
| addr | — | 0 | 6 | STRING | REQUIRED | 未提供 | 地址 <br>INFERRED |
| amount | — | 0 | 8 | NUMERIC | NULLABLE | 未提供 | 金额 <br>INFERRED |
| block_number | — | 0 | 1 | INTEGER | REQUIRED | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | 未提供 | 区块时间戳 <br>INFERRED |
| depth | — | 0 | 7 | INTEGER | REQUIRED | 未提供 | `depth` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| index | — | 0 | 4 | INTEGER | NULLABLE | 未提供 | 索引 <br>INFERRED |
| params | — | 0 | 11 | STRING | REPEATED | 未提供 | 参数 <br>INFERRED |
| recipient | — | 0 | 9 | STRING | REQUIRED | 未提供 | 接收方 <br>INFERRED |
| tag | — | 0 | 10 | STRING | REQUIRED | 未提供 | 标签 <br>INFERRED |
| transaction_id | — | 0 | 3 | STRING | REQUIRED | 未提供 | 交易 · 标识 <br>INFERRED |

#### tx_blocks

<!-- atlas-table "public-data-finance.crypto_zilliqa.tx_blocks" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ds_block_number | — | 0 | 2 | INTEGER | REQUIRED | 未提供 | ds · 区块 · 编号（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| gas_limit | — | 0 | 5 | INTEGER | REQUIRED | 未提供 | Gas · 上限 <br>INFERRED |
| gas_used | — | 0 | 6 | INTEGER | REQUIRED | 未提供 | 已消耗的 Gas <br>INFERRED |
| header_signature | — | 0 | 17 | BYTES | REQUIRED | 未提供 | header · 签名（BYTES）；部分术语和业务口径待核验。 <br>INFERRED |
| mb_info_hash | — | 0 | 7 | STRING | REQUIRED | 未提供 | mb · info · 哈希值（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| num_micro_blocks | — | 0 | 10 | INTEGER | REQUIRED | 未提供 | 数量或编号 · micro · 区块（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| num_present_transactions | — | 0 | 12 | INTEGER | REQUIRED | 未提供 | 数量或编号 · present · 交易（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| num_transactions | — | 0 | 11 | INTEGER | REQUIRED | 未提供 | 数量或编号 · 交易 <br>INFERRED |
| number | — | 0 | 1 | INTEGER | REQUIRED | 未提供 | 编号 <br>INFERRED |
| prev_block_hash | — | 0 | 13 | STRING | REQUIRED | 未提供 | 前一项 · 区块 · 哈希值 <br>INFERRED |
| rewards | — | 0 | 14 | INTEGER | REQUIRED | 未提供 | 奖励 <br>INFERRED |
| state_delta_hash | — | 0 | 15 | STRING | REQUIRED | 未提供 | 状态 · delta · 哈希值（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| state_root_hash | — | 0 | 16 | STRING | REQUIRED | 未提供 | 状态 · 根 · 哈希值 <br>INFERRED |
| timestamp | — | 0 | 3 | TIMESTAMP | REQUIRED | 未提供 | 时间戳 <br>INFERRED |
| tx_leader_address | — | 0 | 9 | STRING | REQUIRED | 未提供 | 交易 · 领导节点 · 地址 <br>INFERRED |
| tx_leader_pub_key | — | 0 | 8 | STRING | REQUIRED | 未提供 | 交易 · 领导节点 · pub · 键（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| version | — | 0 | 4 | INTEGER | REQUIRED | 未提供 | 版本 <br>INFERRED |

## 同链版本与跨链对照

- **bigquery-public-data.crypto_zilliqa** ↔ **public-data-finance.crypto_zilliqa**。仅左 —，仅右 —，同名结构有变 —，物理设计有变 —。

## 已知限制

中文说明为 Atlas 术语解释。业务含义待核验的字段保留 API 类型与模式。同名字段可能具有不同业务语义。逻辑关联未用链上数据验证唯一性、引用完整性或基数。
