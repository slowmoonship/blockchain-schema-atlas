# Sui · BigQuery 数据字典

快照 UTC **2026-11-26-review**。

架构标签 Move-based、Object-based。Atlas 研究分类；支持重叠；所覆盖网络与数据范围见 dwd_datasets。

[返回全局目录](../index.md) · [分析口径](../data_dictionary.md)

## 数据集与表

### bigquery-public-data.crypto_sui_mainnet_us

<!-- atlas-dataset bigquery-public-data.crypto_sui_mainnet_us 19 333 333 -->

**Mainnet / mainnet** · THIRD_PARTY_GOOGLE_HOSTED · UNKNOWN · ACCESSIBLE

采集于 2026-11-26T11:46:52+00:00。位置 US。覆盖范围 —。

用途与来源说明 A community Analytics Hub exchange for the Sui blockchain. Powered by Google Cloud BigQuery.<br><br>Source listing: &#91;Sui Cryptocurrency - Community Preview&#93;(/bigquery;cameo=analyticshub;pageName=listing-detail;pageResource=818648048405.us.sui_cryptocurrency_community_preview_18f0dcea23f.sui_cryptocurrency_community_preview_18f0dd9058c)。 [发现来源](https://cloud.google.com/application/web3/discover/realtime-blockchain-events-with-pubsub)

分类依据 数据集标识与链名称映射；Atlas 架构分类；侧链或执行子网按已采集范围标注；仅据 API 可访问性、结构与修订时间，生命周期待确认；公开目录上下文与数据集命名；未单列网络的链历史数据默认主网；BigQuery 原始说明中的社区或生产者署名。

[逻辑 ER 图源](../../diagrams/er/bigquery-public-data.crypto_sui_mainnet_us.mmd) · 已采集 19 表、333 字段路径。

#### 逻辑关联

| 起始表和字段 | 目标表和字段 | 证据 | 说明 |
| --- | --- | --- | --- |
| bigquery-public-data.crypto_sui_mainnet_us.transaction_values_view transaction_digest | bigquery-public-data.crypto_sui_mainnet_us.TRANSACTION transaction_digest | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_sui_mainnet_us.MOVE_CALL transaction_digest | bigquery-public-data.crypto_sui_mainnet_us.TRANSACTION transaction_digest | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_sui_mainnet_us.MOVE_CALL_OLD transaction_digest | bigquery-public-data.crypto_sui_mainnet_us.TRANSACTION transaction_digest | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_sui_mainnet_us.EVENT transaction_digest | bigquery-public-data.crypto_sui_mainnet_us.TRANSACTION transaction_digest | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_sui_mainnet_us.TRANSACTION_OBJECT transaction_digest | bigquery-public-data.crypto_sui_mainnet_us.TRANSACTION transaction_digest | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_sui_mainnet_us.MOVE_PACKAGE transaction_digest | bigquery-public-data.crypto_sui_mainnet_us.TRANSACTION transaction_digest | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |

#### CHECKPOINT

<!-- atlas-table "bigquery-public-data.crypto_sui_mainnet_us.CHECKPOINT" -->

`TABLE` · 粒度 检查点（按表名语义推定，未验证唯一键）。

原始表说明 Partitioned by Integer range. Clustered by epoch &amp; sequence_number.。

分区 INTEGER_RANGE / epoch / —。 分区过滤 —。 聚簇 epoch, sequence_number。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| checkpoint_digest | — | 0 | 1 | STRING | REQUIRED | 未提供 | 检查点 · 摘要 <br>INFERRED |
| computation_cost | — | 0 | 8 | NUMERIC | REQUIRED | 未提供 | `computation_cost` 字段（NUMERIC，单值）；中文业务含义待核验。 <br>UNKNOWN |
| end_of_epoch | — | 0 | 6 | BOOLEAN | REQUIRED | 未提供 | end · 的 · 纪元（BOOLEAN）；部分术语和业务口径待核验。 <br>INFERRED |
| epoch | — | 0 | 3 | INTEGER | REQUIRED | 未提供 | 纪元 <br>INFERRED |
| network_total_transaction | — | 0 | 16 | NUMERIC | REQUIRED | 未提供 | 网络 · 总计 · 交易 <br>INFERRED |
| non_refundable_storage_fee | — | 0 | 11 | NUMERIC | REQUIRED | 未提供 | non · refundable · 存储 · 手续费（NUMERIC）；部分术语和业务口径待核验。 <br>INFERRED |
| previous_checkpoint_digest | — | 0 | 5 | STRING | NULLABLE | 未提供 | 前一项 · 检查点 · 摘要 <br>INFERRED |
| sequence_number | — | 0 | 2 | INTEGER | REQUIRED | 未提供 | 序列编号 <br>INFERRED |
| storage_cost | — | 0 | 9 | NUMERIC | REQUIRED | 未提供 | 存储 · cost（NUMERIC）；部分术语和业务口径待核验。 <br>INFERRED |
| storage_rebate | — | 0 | 10 | NUMERIC | REQUIRED | 未提供 | 存储 · 返还 <br>INFERRED |
| timestamp_ms | — | 0 | 4 | INTEGER | REQUIRED | 未提供 | 毫秒级时间戳 <br>INFERRED |
| total_gas_cost | — | 0 | 7 | NUMERIC | REQUIRED | 未提供 | 总计 · Gas · cost（NUMERIC）；部分术语和业务口径待核验。 <br>INFERRED |
| total_successful_transaction_blocks | — | 0 | 14 | NUMERIC | REQUIRED | 未提供 | 总计 · successful · 交易 · 区块（NUMERIC）；部分术语和业务口径待核验。 <br>INFERRED |
| total_successful_transactions | — | 0 | 15 | NUMERIC | REQUIRED | 未提供 | 总计 · successful · 交易（NUMERIC）；部分术语和业务口径待核验。 <br>INFERRED |
| total_transaction_blocks | — | 0 | 12 | NUMERIC | REQUIRED | 未提供 | 总计 · 交易 · 区块 <br>INFERRED |
| total_transactions | — | 0 | 13 | NUMERIC | REQUIRED | 未提供 | 总计 · 交易 <br>INFERRED |
| validator_signature | — | 0 | 17 | STRING | REQUIRED | 未提供 | 验证者 · 签名 <br>INFERRED |

#### EVENT

<!-- atlas-table "bigquery-public-data.crypto_sui_mainnet_us.EVENT" -->

`TABLE` · 粒度 事件（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 INTEGER_RANGE / epoch / —。 分区过滤 —。 聚簇 transaction_digest, event_index。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bcs | — | 0 | 10 | STRING | NULLABLE | 未提供 | 二进制规范序列化 <br>INFERRED |
| bcs_length | — | 0 | 12 | INTEGER | NULLABLE | 未提供 | 二进制规范序列化 · 长度 <br>INFERRED |
| checkpoint | — | 0 | 3 | INTEGER | REQUIRED | 未提供 | 检查点 <br>INFERRED |
| epoch | — | 0 | 4 | INTEGER | REQUIRED | 未提供 | 纪元 <br>INFERRED |
| event_index | — | 0 | 2 | INTEGER | REQUIRED | 未提供 | 事件 · 索引 <br>INFERRED |
| event_json | — | 0 | 11 | STRING | NULLABLE | 未提供 | 事件 · JSON <br>INFERRED |
| event_type | — | 0 | 9 | STRING | REQUIRED | 未提供 | 事件 · 类型 <br>INFERRED |
| module | — | 0 | 8 | STRING | REQUIRED | 未提供 | 模块 <br>INFERRED |
| package | — | 0 | 7 | STRING | REQUIRED | 未提供 | `package` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| sender | — | 0 | 6 | STRING | REQUIRED | 未提供 | 发送方 <br>INFERRED |
| timestamp_ms | — | 0 | 5 | INTEGER | REQUIRED | 未提供 | 毫秒级时间戳 <br>INFERRED |
| transaction_digest | — | 0 | 1 | STRING | REQUIRED | 未提供 | 交易 · 摘要 <br>INFERRED |

#### MOVE_CALL

<!-- atlas-table "bigquery-public-data.crypto_sui_mainnet_us.MOVE_CALL" -->

`CLONE` · 粒度 Move 调用（按表名语义推定，未验证唯一键）。

原始表说明 Partitioned by Integer range. Clustered by transaction_digest.。

分区 INTEGER_RANGE / epoch / —。 分区过滤 —。 聚簇 transaction_digest。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| checkpoint | — | 0 | 3 | INTEGER | REQUIRED | 未提供 | 检查点 <br>INFERRED |
| cmd_idx | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | `cmd_idx` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| epoch | — | 0 | 4 | INTEGER | REQUIRED | 未提供 | 纪元 <br>INFERRED |
| function_ | — | 0 | 8 | STRING | REQUIRED | 未提供 | 函数 <br>INFERRED |
| module | — | 0 | 7 | STRING | REQUIRED | 未提供 | 模块 <br>INFERRED |
| package | — | 0 | 6 | STRING | REQUIRED | 未提供 | `package` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| timestamp_ms | — | 0 | 5 | INTEGER | REQUIRED | 未提供 | 毫秒级时间戳 <br>INFERRED |
| transaction_digest | — | 0 | 1 | STRING | REQUIRED | 未提供 | 交易 · 摘要 <br>INFERRED |

#### MOVE_CALL_OLD

<!-- atlas-table "bigquery-public-data.crypto_sui_mainnet_us.MOVE_CALL_OLD" -->

`TABLE` · 粒度 包含 transaction_digest、epoch 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 Partitioned by Integer range. Clustered by transaction_digest.。

分区 INTEGER_RANGE / epoch / —。 分区过滤 —。 聚簇 transaction_digest。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| checkpoint | — | 0 | 2 | INTEGER | REQUIRED | 未提供 | 检查点 <br>INFERRED |
| epoch | — | 0 | 3 | INTEGER | REQUIRED | 未提供 | 纪元 <br>INFERRED |
| function_ | — | 0 | 7 | STRING | REQUIRED | 未提供 | 函数 <br>INFERRED |
| module | — | 0 | 6 | STRING | REQUIRED | 未提供 | 模块 <br>INFERRED |
| package | — | 0 | 5 | STRING | REQUIRED | 未提供 | `package` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| timestamp_ms | — | 0 | 4 | INTEGER | REQUIRED | 未提供 | 毫秒级时间戳 <br>INFERRED |
| transaction_digest | — | 0 | 1 | STRING | REQUIRED | 未提供 | 交易 · 摘要 <br>INFERRED |

#### MOVE_PACKAGE

<!-- atlas-table "bigquery-public-data.crypto_sui_mainnet_us.MOVE_PACKAGE" -->

`TABLE` · 粒度 Move 包或版本（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 INTEGER_RANGE / epoch / —。 分区过滤 —。 聚簇 package_id。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bcs | — | 0 | 5 | STRING | NULLABLE | 未提供 | 二进制规范序列化 <br>INFERRED |
| bcs_length | — | 0 | 9 | INTEGER | NULLABLE | 未提供 | 二进制规范序列化 · 长度 <br>INFERRED |
| checkpoint | — | 0 | 2 | INTEGER | REQUIRED | 未提供 | 检查点 <br>INFERRED |
| epoch | — | 0 | 3 | INTEGER | REQUIRED | 未提供 | 纪元 <br>INFERRED |
| original_package_id | — | 0 | 8 | STRING | NULLABLE | 未提供 | original · package · 标识（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| package_id | — | 0 | 1 | STRING | REQUIRED | 未提供 | package · 标识（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| package_version | — | 0 | 7 | INTEGER | NULLABLE | 未提供 | package · 版本（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| timestamp_ms | — | 0 | 4 | INTEGER | REQUIRED | 未提供 | 毫秒级时间戳 <br>INFERRED |
| transaction_digest | — | 0 | 6 | STRING | NULLABLE | 未提供 | 交易 · 摘要 <br>INFERRED |

#### OBJECT

<!-- atlas-table "bigquery-public-data.crypto_sui_mainnet_us.OBJECT" -->

`TABLE` · 粒度 对象或对象版本（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 INTEGER_RANGE / epoch / —。 分区过滤 —。 聚簇 object_id, version。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bcs | — | 0 | 16 | STRING | NULLABLE | 未提供 | 二进制规范序列化 <br>INFERRED |
| bcs_length | — | 0 | 21 | INTEGER | NULLABLE | 未提供 | 二进制规范序列化 · 长度 <br>INFERRED |
| checkpoint | — | 0 | 5 | INTEGER | REQUIRED | 未提供 | 检查点 <br>INFERRED |
| coin_balance | — | 0 | 18 | NUMERIC | NULLABLE | 未提供 | 币 · 余额 <br>INFERRED |
| coin_type | — | 0 | 17 | STRING | NULLABLE | 未提供 | 币 · 类型 <br>INFERRED |
| digest | — | 0 | 3 | STRING | REQUIRED | 未提供 | 摘要 <br>INFERRED |
| epoch | — | 0 | 6 | INTEGER | REQUIRED | 未提供 | 纪元 <br>INFERRED |
| has_public_transfer | — | 0 | 13 | BOOLEAN | REQUIRED | 未提供 | 是否具有 · 公开 · 转账 <br>INFERRED |
| initial_shared_version | — | 0 | 11 | INTEGER | NULLABLE | 未提供 | 初始 · 共享 · 版本 <br>INFERRED |
| is_consensus | — | 0 | 14 | BOOLEAN | NULLABLE | 未提供 | 是否 · 共识 <br>INFERRED |
| object_id | — | 0 | 1 | STRING | REQUIRED | 未提供 | 对象 · 标识 <br>INFERRED |
| object_json | — | 0 | 20 | STRING | NULLABLE | 未提供 | 对象 · JSON <br>INFERRED |
| object_status | — | 0 | 10 | STRING | REQUIRED | 未提供 | 对象 · 状态码 <br>INFERRED |
| owner_address | — | 0 | 9 | STRING | NULLABLE | 未提供 | 所有者地址 <br>INFERRED |
| owner_type | — | 0 | 8 | STRING | NULLABLE | 未提供 | 所有者 · 类型 <br>INFERRED |
| previous_transaction | — | 0 | 12 | STRING | REQUIRED | 未提供 | 前一项 · 交易 <br>INFERRED |
| storage_rebate | — | 0 | 15 | NUMERIC | NULLABLE | 未提供 | 存储 · 返还 <br>INFERRED |
| struct_tag | — | 0 | 19 | STRING | NULLABLE | 未提供 | 结构 · 标签 <br>INFERRED |
| timestamp_ms | — | 0 | 7 | INTEGER | REQUIRED | 未提供 | 毫秒级时间戳 <br>INFERRED |
| type_ | — | 0 | 4 | STRING | NULLABLE | 未提供 | 类型 <br>INFERRED |
| version | — | 0 | 2 | INTEGER | REQUIRED | 未提供 | 版本 <br>INFERRED |

#### TRANSACTION

<!-- atlas-table "bigquery-public-data.crypto_sui_mainnet_us.TRANSACTION" -->

`TABLE` · 粒度 交易（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 INTEGER_RANGE / epoch / —。 分区过滤 —。 聚簇 transaction_digest。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| checkpoint | — | 0 | 2 | INTEGER | REQUIRED | 未提供 | 检查点 <br>INFERRED |
| computation_cost | — | 0 | 31 | NUMERIC | REQUIRED | 未提供 | `computation_cost` 字段（NUMERIC，单值）；中文业务含义待核验。 <br>UNKNOWN |
| created | — | 0 | 14 | INTEGER | REQUIRED | 未提供 | 创建 <br>INFERRED |
| deleted | — | 0 | 16 | INTEGER | REQUIRED | 未提供 | `deleted` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| effects_bcs_length | — | 0 | 44 | INTEGER | NULLABLE | 未提供 | 操作效果 · 二进制规范序列化 · 长度 <br>INFERRED |
| effects_json | — | 0 | 40 | JSON | NULLABLE | 未提供 | 操作效果 · JSON <br>INFERRED |
| epoch | — | 0 | 3 | INTEGER | REQUIRED | 未提供 | 纪元 <br>INFERRED |
| events_bcs_length | — | 0 | 45 | INTEGER | NULLABLE | 未提供 | 事件 · 二进制规范序列化 · 长度 <br>INFERRED |
| events_digest | — | 0 | 42 | STRING | NULLABLE | 未提供 | 事件 · 摘要 <br>INFERRED |
| execution_success | — | 0 | 10 | BOOLEAN | REQUIRED | 未提供 | 执行 · 成功 <br>INFERRED |
| gas_budget | — | 0 | 29 | NUMERIC | REQUIRED | 未提供 | Gas · budget（NUMERIC）；部分术语和业务口径待核验。 <br>INFERRED |
| gas_coins | — | 0 | 13 | INTEGER | REQUIRED | 未提供 | Gas · 币 <br>INFERRED |
| gas_object_digest | — | 0 | 28 | STRING | REQUIRED | 未提供 | Gas · 对象 · 摘要 <br>INFERRED |
| gas_object_id | — | 0 | 26 | STRING | REQUIRED | 未提供 | Gas · 对象 · 标识 <br>INFERRED |
| gas_object_sequence | — | 0 | 27 | INTEGER | REQUIRED | 未提供 | Gas · 对象 · 序号 <br>INFERRED |
| gas_owner | — | 0 | 25 | STRING | REQUIRED | 未提供 | Gas · 所有者 <br>INFERRED |
| gas_price | — | 0 | 35 | NUMERIC | REQUIRED | 未提供 | Gas 单价 <br>INFERRED |
| has_upgraded_multisig | — | 0 | 38 | BOOLEAN | NULLABLE | 未提供 | 是否具有 · upgraded · multisig（BOOLEAN）；部分术语和业务口径待核验。 <br>INFERRED |
| has_zklogin_sig | — | 0 | 37 | BOOLEAN | NULLABLE | 未提供 | 是否具有 · zklogin · 签名（BOOLEAN）；部分术语和业务口径待核验。 <br>INFERRED |
| input | — | 0 | 11 | INTEGER | REQUIRED | 未提供 | 输入 <br>INFERRED |
| is_sponsored_tx | — | 0 | 8 | BOOLEAN | REQUIRED | 未提供 | 是否 · 受赞助 · 交易 <br>INFERRED |
| is_system_txn | — | 0 | 7 | BOOLEAN | REQUIRED | 未提供 | 是否 · system · txn（BOOLEAN）；部分术语和业务口径待核验。 <br>INFERRED |
| merge_coins | — | 0 | 19 | INTEGER | REQUIRED | 未提供 | merge · 币（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| move_calls | — | 0 | 23 | INTEGER | REQUIRED | 未提供 | `move_calls` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| mutated | — | 0 | 15 | INTEGER | REQUIRED | 未提供 | `mutated` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| non_refundable_storage_fee | — | 0 | 34 | NUMERIC | REQUIRED | 未提供 | non · refundable · 存储 · 手续费（NUMERIC）；部分术语和业务口径待核验。 <br>INFERRED |
| others | — | 0 | 22 | INTEGER | REQUIRED | 未提供 | `others` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| packages | — | 0 | 24 | STRING | NULLABLE | 未提供 | `packages` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| publish | — | 0 | 20 | INTEGER | REQUIRED | 未提供 | `publish` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| raw_transaction | — | 0 | 36 | STRING | NULLABLE | 未提供 | 原始 · 交易 <br>INFERRED |
| sender | — | 0 | 5 | STRING | REQUIRED | 未提供 | 发送方 <br>INFERRED |
| shared_input | — | 0 | 12 | INTEGER | REQUIRED | 未提供 | 共享 · 输入 <br>INFERRED |
| signatures_bcs_length | — | 0 | 46 | INTEGER | NULLABLE | 未提供 | 签名 · 二进制规范序列化 · 长度 <br>INFERRED |
| split_coins | — | 0 | 18 | INTEGER | REQUIRED | 未提供 | split · 币（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| storage_cost | — | 0 | 32 | NUMERIC | REQUIRED | 未提供 | 存储 · cost（NUMERIC）；部分术语和业务口径待核验。 <br>INFERRED |
| storage_rebate | — | 0 | 33 | NUMERIC | REQUIRED | 未提供 | 存储 · 返还 <br>INFERRED |
| timestamp_ms | — | 0 | 4 | INTEGER | REQUIRED | 未提供 | 毫秒级时间戳 <br>INFERRED |
| total_gas_cost | — | 0 | 30 | NUMERIC | REQUIRED | 未提供 | 总计 · Gas · cost（NUMERIC）；部分术语和业务口径待核验。 <br>INFERRED |
| transaction_count | — | 0 | 9 | INTEGER | REQUIRED | 未提供 | 交易 · 数量 <br>INFERRED |
| transaction_data_bcs_length | — | 0 | 43 | INTEGER | NULLABLE | 未提供 | 交易 · 数据 · 二进制规范序列化 · 长度 <br>INFERRED |
| transaction_digest | — | 0 | 1 | STRING | REQUIRED | 未提供 | 交易 · 摘要 <br>INFERRED |
| transaction_json | — | 0 | 39 | JSON | NULLABLE | 未提供 | 交易 · JSON <br>INFERRED |
| transaction_kind | — | 0 | 6 | STRING | REQUIRED | 未提供 | 交易 · 种类 <br>INFERRED |
| transaction_position | — | 0 | 41 | INTEGER | NULLABLE | 未提供 | 交易 · 位置 <br>INFERRED |
| transfers | — | 0 | 17 | INTEGER | REQUIRED | 未提供 | 转账 <br>INFERRED |
| upgrade | — | 0 | 21 | INTEGER | REQUIRED | 未提供 | `upgrade` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |

#### TRANSACTION_OBJECT

<!-- atlas-table "bigquery-public-data.crypto_sui_mainnet_us.TRANSACTION_OBJECT" -->

`TABLE` · 粒度 交易与对象关联条目（按表名语义推定，未验证唯一键）。

原始表说明 Partitioned by Integer range. Clustered by transaction_digest, object_id, and version.。

分区 INTEGER_RANGE / epoch / —。 分区过滤 —。 聚簇 transaction_digest, object_id, version。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| checkpoint | — | 0 | 4 | INTEGER | REQUIRED | 未提供 | 检查点 <br>INFERRED |
| epoch | — | 0 | 5 | INTEGER | REQUIRED | 未提供 | 纪元 <br>INFERRED |
| input_kind | — | 0 | 7 | STRING | NULLABLE | 未提供 | 输入 · 种类 <br>INFERRED |
| object_id | — | 0 | 1 | STRING | REQUIRED | 未提供 | 对象 · 标识 <br>INFERRED |
| object_status | — | 0 | 8 | STRING | NULLABLE | 未提供 | 对象 · 状态码 <br>INFERRED |
| timestamp_ms | — | 0 | 6 | INTEGER | REQUIRED | 未提供 | 毫秒级时间戳 <br>INFERRED |
| transaction_digest | — | 0 | 3 | STRING | REQUIRED | 未提供 | 交易 · 摘要 <br>INFERRED |
| version | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 版本 <br>INFERRED |

#### ausd_token_objects

<!-- atlas-table "bigquery-public-data.crypto_sui_mainnet_us.ausd_token_objects" -->

`MATERIALIZED_VIEW` · 粒度 包含 object_id、epoch 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bcs | — | 0 | 16 | STRING | NULLABLE | 未提供 | 二进制规范序列化 <br>INFERRED |
| bcs_length | — | 0 | 21 | INTEGER | NULLABLE | 未提供 | 二进制规范序列化 · 长度 <br>INFERRED |
| checkpoint | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 检查点 <br>INFERRED |
| coin_balance | — | 0 | 18 | NUMERIC | NULLABLE | 未提供 | 币 · 余额 <br>INFERRED |
| coin_type | — | 0 | 17 | STRING | NULLABLE | 未提供 | 币 · 类型 <br>INFERRED |
| digest | — | 0 | 3 | STRING | NULLABLE | 未提供 | 摘要 <br>INFERRED |
| epoch | — | 0 | 6 | INTEGER | NULLABLE | 未提供 | 纪元 <br>INFERRED |
| has_public_transfer | — | 0 | 13 | BOOLEAN | NULLABLE | 未提供 | 是否具有 · 公开 · 转账 <br>INFERRED |
| initial_shared_version | — | 0 | 11 | INTEGER | NULLABLE | 未提供 | 初始 · 共享 · 版本 <br>INFERRED |
| is_consensus | — | 0 | 14 | BOOLEAN | NULLABLE | 未提供 | 是否 · 共识 <br>INFERRED |
| object_id | — | 0 | 1 | STRING | NULLABLE | 未提供 | 对象 · 标识 <br>INFERRED |
| object_json | — | 0 | 20 | STRING | NULLABLE | 未提供 | 对象 · JSON <br>INFERRED |
| object_status | — | 0 | 10 | STRING | NULLABLE | 未提供 | 对象 · 状态码 <br>INFERRED |
| owner_address | — | 0 | 9 | STRING | NULLABLE | 未提供 | 所有者地址 <br>INFERRED |
| owner_type | — | 0 | 8 | STRING | NULLABLE | 未提供 | 所有者 · 类型 <br>INFERRED |
| previous_transaction | — | 0 | 12 | STRING | NULLABLE | 未提供 | 前一项 · 交易 <br>INFERRED |
| storage_rebate | — | 0 | 15 | NUMERIC | NULLABLE | 未提供 | 存储 · 返还 <br>INFERRED |
| struct_tag | — | 0 | 19 | STRING | NULLABLE | 未提供 | 结构 · 标签 <br>INFERRED |
| timestamp_ms | — | 0 | 7 | INTEGER | NULLABLE | 未提供 | 毫秒级时间戳 <br>INFERRED |
| type_ | — | 0 | 4 | STRING | NULLABLE | 未提供 | 类型 <br>INFERRED |
| version | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 版本 <br>INFERRED |

#### fdusd_token_objects

<!-- atlas-table "bigquery-public-data.crypto_sui_mainnet_us.fdusd_token_objects" -->

`MATERIALIZED_VIEW` · 粒度 包含 object_id、epoch 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bcs | — | 0 | 16 | STRING | NULLABLE | 未提供 | 二进制规范序列化 <br>INFERRED |
| bcs_length | — | 0 | 21 | INTEGER | NULLABLE | 未提供 | 二进制规范序列化 · 长度 <br>INFERRED |
| checkpoint | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 检查点 <br>INFERRED |
| coin_balance | — | 0 | 18 | NUMERIC | NULLABLE | 未提供 | 币 · 余额 <br>INFERRED |
| coin_type | — | 0 | 17 | STRING | NULLABLE | 未提供 | 币 · 类型 <br>INFERRED |
| digest | — | 0 | 3 | STRING | NULLABLE | 未提供 | 摘要 <br>INFERRED |
| epoch | — | 0 | 6 | INTEGER | NULLABLE | 未提供 | 纪元 <br>INFERRED |
| has_public_transfer | — | 0 | 13 | BOOLEAN | NULLABLE | 未提供 | 是否具有 · 公开 · 转账 <br>INFERRED |
| initial_shared_version | — | 0 | 11 | INTEGER | NULLABLE | 未提供 | 初始 · 共享 · 版本 <br>INFERRED |
| is_consensus | — | 0 | 14 | BOOLEAN | NULLABLE | 未提供 | 是否 · 共识 <br>INFERRED |
| object_id | — | 0 | 1 | STRING | NULLABLE | 未提供 | 对象 · 标识 <br>INFERRED |
| object_json | — | 0 | 20 | STRING | NULLABLE | 未提供 | 对象 · JSON <br>INFERRED |
| object_status | — | 0 | 10 | STRING | NULLABLE | 未提供 | 对象 · 状态码 <br>INFERRED |
| owner_address | — | 0 | 9 | STRING | NULLABLE | 未提供 | 所有者地址 <br>INFERRED |
| owner_type | — | 0 | 8 | STRING | NULLABLE | 未提供 | 所有者 · 类型 <br>INFERRED |
| previous_transaction | — | 0 | 12 | STRING | NULLABLE | 未提供 | 前一项 · 交易 <br>INFERRED |
| storage_rebate | — | 0 | 15 | NUMERIC | NULLABLE | 未提供 | 存储 · 返还 <br>INFERRED |
| struct_tag | — | 0 | 19 | STRING | NULLABLE | 未提供 | 结构 · 标签 <br>INFERRED |
| timestamp_ms | — | 0 | 7 | INTEGER | NULLABLE | 未提供 | 毫秒级时间戳 <br>INFERRED |
| type_ | — | 0 | 4 | STRING | NULLABLE | 未提供 | 类型 <br>INFERRED |
| version | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 版本 <br>INFERRED |

#### pool_objects

<!-- atlas-table "bigquery-public-data.crypto_sui_mainnet_us.pool_objects" -->

`MATERIALIZED_VIEW` · 粒度 包含 object_id、epoch 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bcs | — | 0 | 16 | STRING | NULLABLE | 未提供 | 二进制规范序列化 <br>INFERRED |
| bcs_length | — | 0 | 20 | INTEGER | NULLABLE | 未提供 | 二进制规范序列化 · 长度 <br>INFERRED |
| checkpoint | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 检查点 <br>INFERRED |
| coin_balance | — | 0 | 18 | NUMERIC | NULLABLE | 未提供 | 币 · 余额 <br>INFERRED |
| coin_type | — | 0 | 17 | STRING | NULLABLE | 未提供 | 币 · 类型 <br>INFERRED |
| digest | — | 0 | 3 | STRING | NULLABLE | 未提供 | 摘要 <br>INFERRED |
| epoch | — | 0 | 6 | INTEGER | NULLABLE | 未提供 | 纪元 <br>INFERRED |
| has_public_transfer | — | 0 | 13 | BOOLEAN | NULLABLE | 未提供 | 是否具有 · 公开 · 转账 <br>INFERRED |
| initial_shared_version | — | 0 | 11 | INTEGER | NULLABLE | 未提供 | 初始 · 共享 · 版本 <br>INFERRED |
| is_consensus | — | 0 | 14 | BOOLEAN | NULLABLE | 未提供 | 是否 · 共识 <br>INFERRED |
| object_id | — | 0 | 1 | STRING | NULLABLE | 未提供 | 对象 · 标识 <br>INFERRED |
| object_json | — | 0 | 21 | JSON | NULLABLE | 未提供 | 对象 · JSON <br>INFERRED |
| object_status | — | 0 | 10 | STRING | NULLABLE | 未提供 | 对象 · 状态码 <br>INFERRED |
| owner_address | — | 0 | 9 | STRING | NULLABLE | 未提供 | 所有者地址 <br>INFERRED |
| owner_type | — | 0 | 8 | STRING | NULLABLE | 未提供 | 所有者 · 类型 <br>INFERRED |
| previous_transaction | — | 0 | 12 | STRING | NULLABLE | 未提供 | 前一项 · 交易 <br>INFERRED |
| storage_rebate | — | 0 | 15 | NUMERIC | NULLABLE | 未提供 | 存储 · 返还 <br>INFERRED |
| struct_tag | — | 0 | 19 | STRING | NULLABLE | 未提供 | 结构 · 标签 <br>INFERRED |
| timestamp_ms | — | 0 | 7 | INTEGER | NULLABLE | 未提供 | 毫秒级时间戳 <br>INFERRED |
| type_ | — | 0 | 4 | STRING | NULLABLE | 未提供 | 类型 <br>INFERRED |
| version | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 版本 <br>INFERRED |

#### sui_token_objects

<!-- atlas-table "bigquery-public-data.crypto_sui_mainnet_us.sui_token_objects" -->

`MATERIALIZED_VIEW` · 粒度 包含 object_id、epoch 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| checkpoint | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 检查点 <br>INFERRED |
| coin_balance | — | 0 | 12 | NUMERIC | NULLABLE | 未提供 | 币 · 余额 <br>INFERRED |
| coin_type | — | 0 | 13 | STRING | NULLABLE | 未提供 | 币 · 类型 <br>INFERRED |
| digest | — | 0 | 3 | STRING | NULLABLE | 未提供 | 摘要 <br>INFERRED |
| epoch | — | 0 | 6 | INTEGER | NULLABLE | 未提供 | 纪元 <br>INFERRED |
| object_id | — | 0 | 1 | STRING | NULLABLE | 未提供 | 对象 · 标识 <br>INFERRED |
| object_status | — | 0 | 10 | STRING | NULLABLE | 未提供 | 对象 · 状态码 <br>INFERRED |
| owner_address | — | 0 | 9 | STRING | NULLABLE | 未提供 | 所有者地址 <br>INFERRED |
| owner_type | — | 0 | 8 | STRING | NULLABLE | 未提供 | 所有者 · 类型 <br>INFERRED |
| previous_transaction | — | 0 | 11 | STRING | NULLABLE | 未提供 | 前一项 · 交易 <br>INFERRED |
| timestamp_ms | — | 0 | 7 | INTEGER | NULLABLE | 未提供 | 毫秒级时间戳 <br>INFERRED |
| type_ | — | 0 | 4 | STRING | NULLABLE | 未提供 | 类型 <br>INFERRED |
| version | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 版本 <br>INFERRED |

#### sui_token_objects_prev

<!-- atlas-table "bigquery-public-data.crypto_sui_mainnet_us.sui_token_objects_prev" -->

`MATERIALIZED_VIEW` · 粒度 包含 object_id、epoch 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bcs | — | 0 | 16 | STRING | NULLABLE | 未提供 | 二进制规范序列化 <br>INFERRED |
| bcs_length | — | 0 | 21 | INTEGER | NULLABLE | 未提供 | 二进制规范序列化 · 长度 <br>INFERRED |
| checkpoint | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 检查点 <br>INFERRED |
| coin_balance | — | 0 | 18 | NUMERIC | NULLABLE | 未提供 | 币 · 余额 <br>INFERRED |
| coin_type | — | 0 | 17 | STRING | NULLABLE | 未提供 | 币 · 类型 <br>INFERRED |
| digest | — | 0 | 3 | STRING | NULLABLE | 未提供 | 摘要 <br>INFERRED |
| epoch | — | 0 | 6 | INTEGER | NULLABLE | 未提供 | 纪元 <br>INFERRED |
| has_public_transfer | — | 0 | 13 | BOOLEAN | NULLABLE | 未提供 | 是否具有 · 公开 · 转账 <br>INFERRED |
| initial_shared_version | — | 0 | 11 | INTEGER | NULLABLE | 未提供 | 初始 · 共享 · 版本 <br>INFERRED |
| is_consensus | — | 0 | 14 | BOOLEAN | NULLABLE | 未提供 | 是否 · 共识 <br>INFERRED |
| object_id | — | 0 | 1 | STRING | NULLABLE | 未提供 | 对象 · 标识 <br>INFERRED |
| object_json | — | 0 | 20 | STRING | NULLABLE | 未提供 | 对象 · JSON <br>INFERRED |
| object_status | — | 0 | 10 | STRING | NULLABLE | 未提供 | 对象 · 状态码 <br>INFERRED |
| owner_address | — | 0 | 9 | STRING | NULLABLE | 未提供 | 所有者地址 <br>INFERRED |
| owner_type | — | 0 | 8 | STRING | NULLABLE | 未提供 | 所有者 · 类型 <br>INFERRED |
| previous_transaction | — | 0 | 12 | STRING | NULLABLE | 未提供 | 前一项 · 交易 <br>INFERRED |
| storage_rebate | — | 0 | 15 | NUMERIC | NULLABLE | 未提供 | 存储 · 返还 <br>INFERRED |
| struct_tag | — | 0 | 19 | STRING | NULLABLE | 未提供 | 结构 · 标签 <br>INFERRED |
| timestamp_ms | — | 0 | 7 | INTEGER | NULLABLE | 未提供 | 毫秒级时间戳 <br>INFERRED |
| type_ | — | 0 | 4 | STRING | NULLABLE | 未提供 | 类型 <br>INFERRED |
| version | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 版本 <br>INFERRED |

#### suilend_main_pool_objects

<!-- atlas-table "bigquery-public-data.crypto_sui_mainnet_us.suilend_main_pool_objects" -->

`MATERIALIZED_VIEW` · 粒度 包含 object_id、epoch 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bcs | — | 0 | 16 | STRING | NULLABLE | 未提供 | 二进制规范序列化 <br>INFERRED |
| bcs_length | — | 0 | 21 | INTEGER | NULLABLE | 未提供 | 二进制规范序列化 · 长度 <br>INFERRED |
| checkpoint | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 检查点 <br>INFERRED |
| coin_balance | — | 0 | 18 | NUMERIC | NULLABLE | 未提供 | 币 · 余额 <br>INFERRED |
| coin_type | — | 0 | 17 | STRING | NULLABLE | 未提供 | 币 · 类型 <br>INFERRED |
| digest | — | 0 | 3 | STRING | NULLABLE | 未提供 | 摘要 <br>INFERRED |
| epoch | — | 0 | 6 | INTEGER | NULLABLE | 未提供 | 纪元 <br>INFERRED |
| has_public_transfer | — | 0 | 13 | BOOLEAN | NULLABLE | 未提供 | 是否具有 · 公开 · 转账 <br>INFERRED |
| initial_shared_version | — | 0 | 11 | INTEGER | NULLABLE | 未提供 | 初始 · 共享 · 版本 <br>INFERRED |
| is_consensus | — | 0 | 14 | BOOLEAN | NULLABLE | 未提供 | 是否 · 共识 <br>INFERRED |
| object_id | — | 0 | 1 | STRING | NULLABLE | 未提供 | 对象 · 标识 <br>INFERRED |
| object_json | — | 0 | 20 | STRING | NULLABLE | 未提供 | 对象 · JSON <br>INFERRED |
| object_status | — | 0 | 10 | STRING | NULLABLE | 未提供 | 对象 · 状态码 <br>INFERRED |
| owner_address | — | 0 | 9 | STRING | NULLABLE | 未提供 | 所有者地址 <br>INFERRED |
| owner_type | — | 0 | 8 | STRING | NULLABLE | 未提供 | 所有者 · 类型 <br>INFERRED |
| previous_transaction | — | 0 | 12 | STRING | NULLABLE | 未提供 | 前一项 · 交易 <br>INFERRED |
| storage_rebate | — | 0 | 15 | NUMERIC | NULLABLE | 未提供 | 存储 · 返还 <br>INFERRED |
| struct_tag | — | 0 | 19 | STRING | NULLABLE | 未提供 | 结构 · 标签 <br>INFERRED |
| timestamp_ms | — | 0 | 7 | INTEGER | NULLABLE | 未提供 | 毫秒级时间戳 <br>INFERRED |
| type_ | — | 0 | 4 | STRING | NULLABLE | 未提供 | 类型 <br>INFERRED |
| version | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 版本 <br>INFERRED |

#### transaction_values_view

<!-- atlas-table "bigquery-public-data.crypto_sui_mainnet_us.transaction_values_view" -->

`MATERIALIZED_VIEW` · 粒度 包含 transaction_digest、epoch 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| epoch | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 纪元 <br>INFERRED |
| transaction_digest | — | 0 | 1 | STRING | NULLABLE | 未提供 | 交易 · 摘要 <br>INFERRED |
| value | — | 0 | 3 | NUMERIC | NULLABLE | 未提供 | 值 <br>INFERRED |

#### treasury_cap_objects

<!-- atlas-table "bigquery-public-data.crypto_sui_mainnet_us.treasury_cap_objects" -->

`MATERIALIZED_VIEW` · 粒度 包含 object_id、epoch 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bcs | — | 0 | 16 | STRING | NULLABLE | 未提供 | 二进制规范序列化 <br>INFERRED |
| bcs_length | — | 0 | 21 | INTEGER | NULLABLE | 未提供 | 二进制规范序列化 · 长度 <br>INFERRED |
| checkpoint | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 检查点 <br>INFERRED |
| coin_balance | — | 0 | 18 | NUMERIC | NULLABLE | 未提供 | 币 · 余额 <br>INFERRED |
| coin_type | — | 0 | 17 | STRING | NULLABLE | 未提供 | 币 · 类型 <br>INFERRED |
| digest | — | 0 | 3 | STRING | NULLABLE | 未提供 | 摘要 <br>INFERRED |
| epoch | — | 0 | 6 | INTEGER | NULLABLE | 未提供 | 纪元 <br>INFERRED |
| has_public_transfer | — | 0 | 13 | BOOLEAN | NULLABLE | 未提供 | 是否具有 · 公开 · 转账 <br>INFERRED |
| initial_shared_version | — | 0 | 11 | INTEGER | NULLABLE | 未提供 | 初始 · 共享 · 版本 <br>INFERRED |
| is_consensus | — | 0 | 14 | BOOLEAN | NULLABLE | 未提供 | 是否 · 共识 <br>INFERRED |
| object_id | — | 0 | 1 | STRING | NULLABLE | 未提供 | 对象 · 标识 <br>INFERRED |
| object_json | — | 0 | 20 | STRING | NULLABLE | 未提供 | 对象 · JSON <br>INFERRED |
| object_status | — | 0 | 10 | STRING | NULLABLE | 未提供 | 对象 · 状态码 <br>INFERRED |
| owner_address | — | 0 | 9 | STRING | NULLABLE | 未提供 | 所有者地址 <br>INFERRED |
| owner_type | — | 0 | 8 | STRING | NULLABLE | 未提供 | 所有者 · 类型 <br>INFERRED |
| previous_transaction | — | 0 | 12 | STRING | NULLABLE | 未提供 | 前一项 · 交易 <br>INFERRED |
| storage_rebate | — | 0 | 15 | NUMERIC | NULLABLE | 未提供 | 存储 · 返还 <br>INFERRED |
| struct_tag | — | 0 | 19 | STRING | NULLABLE | 未提供 | 结构 · 标签 <br>INFERRED |
| timestamp_ms | — | 0 | 7 | INTEGER | NULLABLE | 未提供 | 毫秒级时间戳 <br>INFERRED |
| type_ | — | 0 | 4 | STRING | NULLABLE | 未提供 | 类型 <br>INFERRED |
| version | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 版本 <br>INFERRED |

#### usdc_token_objects

<!-- atlas-table "bigquery-public-data.crypto_sui_mainnet_us.usdc_token_objects" -->

`MATERIALIZED_VIEW` · 粒度 包含 object_id、epoch 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bcs | — | 0 | 16 | STRING | NULLABLE | 未提供 | 二进制规范序列化 <br>INFERRED |
| bcs_length | — | 0 | 21 | INTEGER | NULLABLE | 未提供 | 二进制规范序列化 · 长度 <br>INFERRED |
| checkpoint | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 检查点 <br>INFERRED |
| coin_balance | — | 0 | 18 | NUMERIC | NULLABLE | 未提供 | 币 · 余额 <br>INFERRED |
| coin_type | — | 0 | 17 | STRING | NULLABLE | 未提供 | 币 · 类型 <br>INFERRED |
| digest | — | 0 | 3 | STRING | NULLABLE | 未提供 | 摘要 <br>INFERRED |
| epoch | — | 0 | 6 | INTEGER | NULLABLE | 未提供 | 纪元 <br>INFERRED |
| has_public_transfer | — | 0 | 13 | BOOLEAN | NULLABLE | 未提供 | 是否具有 · 公开 · 转账 <br>INFERRED |
| initial_shared_version | — | 0 | 11 | INTEGER | NULLABLE | 未提供 | 初始 · 共享 · 版本 <br>INFERRED |
| is_consensus | — | 0 | 14 | BOOLEAN | NULLABLE | 未提供 | 是否 · 共识 <br>INFERRED |
| object_id | — | 0 | 1 | STRING | NULLABLE | 未提供 | 对象 · 标识 <br>INFERRED |
| object_json | — | 0 | 20 | STRING | NULLABLE | 未提供 | 对象 · JSON <br>INFERRED |
| object_status | — | 0 | 10 | STRING | NULLABLE | 未提供 | 对象 · 状态码 <br>INFERRED |
| owner_address | — | 0 | 9 | STRING | NULLABLE | 未提供 | 所有者地址 <br>INFERRED |
| owner_type | — | 0 | 8 | STRING | NULLABLE | 未提供 | 所有者 · 类型 <br>INFERRED |
| previous_transaction | — | 0 | 12 | STRING | NULLABLE | 未提供 | 前一项 · 交易 <br>INFERRED |
| storage_rebate | — | 0 | 15 | NUMERIC | NULLABLE | 未提供 | 存储 · 返还 <br>INFERRED |
| struct_tag | — | 0 | 19 | STRING | NULLABLE | 未提供 | 结构 · 标签 <br>INFERRED |
| timestamp_ms | — | 0 | 7 | INTEGER | NULLABLE | 未提供 | 毫秒级时间戳 <br>INFERRED |
| type_ | — | 0 | 4 | STRING | NULLABLE | 未提供 | 类型 <br>INFERRED |
| version | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 版本 <br>INFERRED |

#### usdt_token_objects

<!-- atlas-table "bigquery-public-data.crypto_sui_mainnet_us.usdt_token_objects" -->

`MATERIALIZED_VIEW` · 粒度 包含 object_id、epoch 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bcs | — | 0 | 16 | STRING | NULLABLE | 未提供 | 二进制规范序列化 <br>INFERRED |
| bcs_length | — | 0 | 21 | INTEGER | NULLABLE | 未提供 | 二进制规范序列化 · 长度 <br>INFERRED |
| checkpoint | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 检查点 <br>INFERRED |
| coin_balance | — | 0 | 18 | NUMERIC | NULLABLE | 未提供 | 币 · 余额 <br>INFERRED |
| coin_type | — | 0 | 17 | STRING | NULLABLE | 未提供 | 币 · 类型 <br>INFERRED |
| digest | — | 0 | 3 | STRING | NULLABLE | 未提供 | 摘要 <br>INFERRED |
| epoch | — | 0 | 6 | INTEGER | NULLABLE | 未提供 | 纪元 <br>INFERRED |
| has_public_transfer | — | 0 | 13 | BOOLEAN | NULLABLE | 未提供 | 是否具有 · 公开 · 转账 <br>INFERRED |
| initial_shared_version | — | 0 | 11 | INTEGER | NULLABLE | 未提供 | 初始 · 共享 · 版本 <br>INFERRED |
| is_consensus | — | 0 | 14 | BOOLEAN | NULLABLE | 未提供 | 是否 · 共识 <br>INFERRED |
| object_id | — | 0 | 1 | STRING | NULLABLE | 未提供 | 对象 · 标识 <br>INFERRED |
| object_json | — | 0 | 20 | STRING | NULLABLE | 未提供 | 对象 · JSON <br>INFERRED |
| object_status | — | 0 | 10 | STRING | NULLABLE | 未提供 | 对象 · 状态码 <br>INFERRED |
| owner_address | — | 0 | 9 | STRING | NULLABLE | 未提供 | 所有者地址 <br>INFERRED |
| owner_type | — | 0 | 8 | STRING | NULLABLE | 未提供 | 所有者 · 类型 <br>INFERRED |
| previous_transaction | — | 0 | 12 | STRING | NULLABLE | 未提供 | 前一项 · 交易 <br>INFERRED |
| storage_rebate | — | 0 | 15 | NUMERIC | NULLABLE | 未提供 | 存储 · 返还 <br>INFERRED |
| struct_tag | — | 0 | 19 | STRING | NULLABLE | 未提供 | 结构 · 标签 <br>INFERRED |
| timestamp_ms | — | 0 | 7 | INTEGER | NULLABLE | 未提供 | 毫秒级时间戳 <br>INFERRED |
| type_ | — | 0 | 4 | STRING | NULLABLE | 未提供 | 类型 <br>INFERRED |
| version | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 版本 <br>INFERRED |

#### usdy_token_objects

<!-- atlas-table "bigquery-public-data.crypto_sui_mainnet_us.usdy_token_objects" -->

`MATERIALIZED_VIEW` · 粒度 包含 object_id、epoch 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bcs | — | 0 | 16 | STRING | NULLABLE | 未提供 | 二进制规范序列化 <br>INFERRED |
| bcs_length | — | 0 | 21 | INTEGER | NULLABLE | 未提供 | 二进制规范序列化 · 长度 <br>INFERRED |
| checkpoint | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 检查点 <br>INFERRED |
| coin_balance | — | 0 | 18 | NUMERIC | NULLABLE | 未提供 | 币 · 余额 <br>INFERRED |
| coin_type | — | 0 | 17 | STRING | NULLABLE | 未提供 | 币 · 类型 <br>INFERRED |
| digest | — | 0 | 3 | STRING | NULLABLE | 未提供 | 摘要 <br>INFERRED |
| epoch | — | 0 | 6 | INTEGER | NULLABLE | 未提供 | 纪元 <br>INFERRED |
| has_public_transfer | — | 0 | 13 | BOOLEAN | NULLABLE | 未提供 | 是否具有 · 公开 · 转账 <br>INFERRED |
| initial_shared_version | — | 0 | 11 | INTEGER | NULLABLE | 未提供 | 初始 · 共享 · 版本 <br>INFERRED |
| is_consensus | — | 0 | 14 | BOOLEAN | NULLABLE | 未提供 | 是否 · 共识 <br>INFERRED |
| object_id | — | 0 | 1 | STRING | NULLABLE | 未提供 | 对象 · 标识 <br>INFERRED |
| object_json | — | 0 | 20 | STRING | NULLABLE | 未提供 | 对象 · JSON <br>INFERRED |
| object_status | — | 0 | 10 | STRING | NULLABLE | 未提供 | 对象 · 状态码 <br>INFERRED |
| owner_address | — | 0 | 9 | STRING | NULLABLE | 未提供 | 所有者地址 <br>INFERRED |
| owner_type | — | 0 | 8 | STRING | NULLABLE | 未提供 | 所有者 · 类型 <br>INFERRED |
| previous_transaction | — | 0 | 12 | STRING | NULLABLE | 未提供 | 前一项 · 交易 <br>INFERRED |
| storage_rebate | — | 0 | 15 | NUMERIC | NULLABLE | 未提供 | 存储 · 返还 <br>INFERRED |
| struct_tag | — | 0 | 19 | STRING | NULLABLE | 未提供 | 结构 · 标签 <br>INFERRED |
| timestamp_ms | — | 0 | 7 | INTEGER | NULLABLE | 未提供 | 毫秒级时间戳 <br>INFERRED |
| type_ | — | 0 | 4 | STRING | NULLABLE | 未提供 | 类型 <br>INFERRED |
| version | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 版本 <br>INFERRED |

## 同链版本与跨链对照


当前同链版本或跨链数据集未达到比较条件。

## 已知限制

中文说明为 Atlas 术语解释。业务含义待核验的字段保留 API 类型与模式。同名字段可能具有不同业务语义。逻辑关联未用链上数据验证唯一性、引用完整性或基数。
