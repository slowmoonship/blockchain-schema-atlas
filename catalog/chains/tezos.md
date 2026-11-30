# Tezos · BigQuery 数据字典

快照 UTC **2026-11-26-review**。

架构标签 Account-based。Atlas 研究分类；支持重叠；所覆盖网络与数据范围见 dwd_datasets。

[返回全局目录](../index.md) · [分析口径](../data_dictionary.md)

## 数据集与表

### bigquery-public-data.crypto_tezos

<!-- atlas-dataset bigquery-public-data.crypto_tezos 19 316 316 -->

**Mainnet / mainnet** · GOOGLE_CATALOG · STALE_METADATA_365D · ACCESSIBLE

采集于 2026-11-26T11:46:53+00:00。位置 US。覆盖范围 —。

用途与来源说明 Data Updated On : 2023-08-23<br>。 [发现来源](https://bigquery.googleapis.com/bigquery/v2/projects/bigquery-public-data/datasets/crypto_tezos)

分类依据 数据集标识与链名称映射；Atlas 架构分类；侧链或执行子网按已采集范围标注；最近一张表的 API 最后修改时间超过 365 天；仅为元数据静默信号；公开目录上下文与数据集命名；未单列网络的链历史数据默认主网；Google 公共目录所有者；维护方未独立确认。

[逻辑 ER 图源](../../diagrams/er/bigquery-public-data.crypto_tezos.mmd) · 已采集 19 表、316 字段路径。

#### 逻辑关联

| 起始表和字段 | 目标表和字段 | 证据 | 说明 |
| --- | --- | --- | --- |
| bigquery-public-data.crypto_tezos.ballot_operations block_hash | bigquery-public-data.crypto_tezos.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_tezos.double_endorsement_evidence_operations block_hash | bigquery-public-data.crypto_tezos.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_tezos.set_deposits_limit_operations block_hash | bigquery-public-data.crypto_tezos.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_tezos.proposals_operations block_hash | bigquery-public-data.crypto_tezos.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_tezos.double_baking_evidence_operations block_hash | bigquery-public-data.crypto_tezos.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_tezos.balance_updates block_hash | bigquery-public-data.crypto_tezos.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_tezos.migrations block_hash | bigquery-public-data.crypto_tezos.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_tezos.transaction_operations block_hash | bigquery-public-data.crypto_tezos.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_tezos.preendorsement_operations block_hash | bigquery-public-data.crypto_tezos.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_tezos.reveal_operations block_hash | bigquery-public-data.crypto_tezos.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_tezos.origination_operations block_hash | bigquery-public-data.crypto_tezos.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_tezos.double_preendorsement_evidence_operations block_hash | bigquery-public-data.crypto_tezos.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_tezos.endorsement_operations block_hash | bigquery-public-data.crypto_tezos.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_tezos.endorsement_with_slot_operations block_hash | bigquery-public-data.crypto_tezos.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_tezos.seed_nonce_revelation_operations block_hash | bigquery-public-data.crypto_tezos.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_tezos.delegation_operations block_hash | bigquery-public-data.crypto_tezos.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_tezos.activate_account_operations block_hash | bigquery-public-data.crypto_tezos.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_tezos.register_global_constant_operations block_hash | bigquery-public-data.crypto_tezos.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |

#### activate_account_operations

<!-- atlas-table "bigquery-public-data.crypto_tezos.activate_account_operations" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_hash | — | 0 | 3 | STRING | REQUIRED | Block hash | 区块哈希 <br>PUBLISHER_METADATA |
| branch | — | 0 | 4 | STRING | NULLABLE | Branch | 分支 <br>PUBLISHER_METADATA |
| content_index | — | 0 | 9 | INTEGER | REQUIRED | Operation content index | 内容 · 索引 <br>PUBLISHER_METADATA |
| internal_operation_index | — | 0 | 10 | INTEGER | NULLABLE | If operation is found in internal operation results, this field contains internal operation index | 内部 · 操作 · 索引 <br>PUBLISHER_METADATA |
| level | — | 0 | 1 | INTEGER | REQUIRED | Block level | 层级 <br>PUBLISHER_METADATA |
| operation_group_index | — | 0 | 7 | INTEGER | REQUIRED | Operation group index | 操作 · 分组 · 索引 <br>PUBLISHER_METADATA |
| operation_hash | — | 0 | 6 | STRING | REQUIRED | Operation hash | 操作 · 哈希值 <br>PUBLISHER_METADATA |
| operation_index | — | 0 | 8 | INTEGER | REQUIRED | Operation index | 操作 · 索引 <br>PUBLISHER_METADATA |
| public_key_hash | — | 0 | 11 | STRING | NULLABLE | 未提供 | 公开 · 键 · 哈希值 <br>INFERRED |
| secret | — | 0 | 12 | STRING | NULLABLE | 未提供 | `secret` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| signature | — | 0 | 5 | STRING | NULLABLE | Operation signature | 签名 <br>PUBLISHER_METADATA |
| timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | Block timestamp | 时间戳 <br>PUBLISHER_METADATA |

#### balance_updates

<!-- atlas-table "bigquery-public-data.crypto_tezos.balance_updates" -->

`TABLE` · 粒度 余额变更记录（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| balance_update_index | — | 0 | 10 | INTEGER | NULLABLE | Balance update index | 余额 · update · 索引（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| block_hash | — | 0 | 3 | STRING | REQUIRED | Block hash where balance update is found | 区块哈希 <br>PUBLISHER_METADATA |
| category | — | 0 | 16 | STRING | NULLABLE | Balance update category if kind is freezer. One of: rewards, fees, deposits | `category` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| change | — | 0 | 15 | INTEGER | REQUIRED | Balance change | 变动 <br>PUBLISHER_METADATA |
| content_index | — | 0 | 8 | INTEGER | NULLABLE | If type is operation, this field contains content index of the operation where the balance update is found | 内容 · 索引 <br>PUBLISHER_METADATA |
| contract | — | 0 | 13 | STRING | NULLABLE | If kind is contract, this field contains contract address | 合约 <br>PUBLISHER_METADATA |
| delegate | — | 0 | 14 | STRING | NULLABLE | If kind is freezer, this field contains delegate address | 受托方 <br>PUBLISHER_METADATA |
| internal_operation_index | — | 0 | 9 | INTEGER | NULLABLE | If type is operation and balance update is found in an internal operation results, this field contains internal operation index of the operation where the balance update is found | 内部 · 操作 · 索引 <br>PUBLISHER_METADATA |
| kind | — | 0 | 12 | STRING | REQUIRED | The kind of balance update. One of: contract, freezer | 种类 <br>PUBLISHER_METADATA |
| level | — | 0 | 1 | INTEGER | REQUIRED | Block level where balance update is found | 层级 <br>PUBLISHER_METADATA |
| operation_group_index | — | 0 | 6 | INTEGER | NULLABLE | If type is operation, this field contains group index of the operation where the balance update is found | 操作 · 分组 · 索引 <br>PUBLISHER_METADATA |
| operation_hash | — | 0 | 5 | STRING | NULLABLE | If type is operation, this field contains hash of the operation where the balance update is found | 操作 · 哈希值 <br>PUBLISHER_METADATA |
| operation_index | — | 0 | 7 | INTEGER | NULLABLE | If type is operation, this field contains index of the operation where the balance update is found | 操作 · 索引 <br>PUBLISHER_METADATA |
| status | — | 0 | 11 | STRING | NULLABLE | Status of the operation if balance update is associated with an operation | 状态码 <br>PUBLISHER_METADATA |
| timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | Block timestamp where balance update is found | 时间戳 <br>PUBLISHER_METADATA |
| type | — | 0 | 4 | STRING | REQUIRED | The type of balance update: block if balance update is found in a block, operation_metadata if balance update is found in operation metadata, operation_result if balance update is found in operation results, internal_operation_result if balance update is found in internal operation result | 类型 <br>PUBLISHER_METADATA |

#### ballot_operations

<!-- atlas-table "bigquery-public-data.crypto_tezos.ballot_operations" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ballot | — | 0 | 14 | STRING | NULLABLE | 未提供 | `ballot` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| block_hash | — | 0 | 3 | STRING | REQUIRED | Block hash | 区块哈希 <br>PUBLISHER_METADATA |
| branch | — | 0 | 4 | STRING | NULLABLE | Branch | 分支 <br>PUBLISHER_METADATA |
| content_index | — | 0 | 9 | INTEGER | REQUIRED | Operation content index | 内容 · 索引 <br>PUBLISHER_METADATA |
| internal_operation_index | — | 0 | 10 | INTEGER | NULLABLE | If operation is found in internal operation results, this field contains internal operation index | 内部 · 操作 · 索引 <br>PUBLISHER_METADATA |
| level | — | 0 | 1 | INTEGER | REQUIRED | Block level | 层级 <br>PUBLISHER_METADATA |
| operation_group_index | — | 0 | 7 | INTEGER | REQUIRED | Operation group index | 操作 · 分组 · 索引 <br>PUBLISHER_METADATA |
| operation_hash | — | 0 | 6 | STRING | REQUIRED | Operation hash | 操作 · 哈希值 <br>PUBLISHER_METADATA |
| operation_index | — | 0 | 8 | INTEGER | REQUIRED | Operation index | 操作 · 索引 <br>PUBLISHER_METADATA |
| period | — | 0 | 11 | INTEGER | NULLABLE | 未提供 | 周期 <br>INFERRED |
| proposal | — | 0 | 13 | STRING | NULLABLE | 未提供 | `proposal` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| signature | — | 0 | 5 | STRING | NULLABLE | Operation signature | 签名 <br>PUBLISHER_METADATA |
| source | — | 0 | 12 | STRING | NULLABLE | 未提供 | 来源 <br>INFERRED |
| timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | Block timestamp | 时间戳 <br>PUBLISHER_METADATA |

#### blocks

<!-- atlas-table "bigquery-public-data.crypto_tezos.blocks" -->

`TABLE` · 粒度 区块（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baker | — | 0 | 14 | STRING | NULLABLE | Public key hash of block baker (Base58Check-encoded) | `baker` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| block_hash | — | 0 | 11 | STRING | REQUIRED | Block identifier (Base58Check-encoded) | 区块哈希 <br>PUBLISHER_METADATA |
| chain_id | — | 0 | 10 | STRING | REQUIRED | Network identifier (Base58Check-encoded) | 链 · 标识 <br>PUBLISHER_METADATA |
| consumed_gas | — | 0 | 13 | INTEGER | NULLABLE | Gas consumed in a block | 消耗 · Gas <br>PUBLISHER_METADATA |
| context | — | 0 | 8 | STRING | REQUIRED | Hash of context (Base58Check-encoded) | `context` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| cycle | — | 0 | 16 | INTEGER | NULLABLE | Block cycle | `cycle` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| cycle_position | — | 0 | 17 | INTEGER | NULLABLE | Cycle position | cycle · 位置（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| expected_commitment | — | 0 | 20 | BOOLEAN | NULLABLE | Expected commitment | `expected_commitment` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| fitness | — | 0 | 7 | STRING | REPEATED | A sequence of sequences of unsigned bytes, ordered by length and then lexicographically. It represents the claimed fitness of the chain ending in this block | `fitness` 字段（STRING，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| level | — | 0 | 1 | INTEGER | REQUIRED | The height of the block, from the genesis block | 层级 <br>PUBLISHER_METADATA |
| nonce_hash | — | 0 | 12 | STRING | NULLABLE | A commitment to a random number, used to generate entropy on the chain | 随机数或序号 · 哈希值 <br>PUBLISHER_METADATA |
| number_of_operation_groups | — | 0 | 21 | INTEGER | REQUIRED | The number of operation groups in a block | 编号 · 的 · 操作 · groups（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| number_of_operations | — | 0 | 22 | INTEGER | REQUIRED | The number of operations in a block | 编号 · 的 · 操作 <br>PUBLISHER_METADATA |
| operations_hash | — | 0 | 6 | STRING | REQUIRED | The hash of a list of root hashes of Merkle trees of operations. There is one list of operations per validation pass | 操作 · 哈希值 <br>PUBLISHER_METADATA |
| predecessor | — | 0 | 3 | STRING | REQUIRED | The hash of the preceding block | `predecessor` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| proto | — | 0 | 2 | INTEGER | REQUIRED | Number of protocol changes since genesis (mod 256) | `proto` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| protocol | — | 0 | 9 | STRING | REQUIRED | Protocol version | 协议 <br>PUBLISHER_METADATA |
| timestamp | — | 0 | 4 | TIMESTAMP | REQUIRED | The timestamp at which the block is claimed to have been created | 时间戳 <br>PUBLISHER_METADATA |
| validation_pass | — | 0 | 5 | INTEGER | REQUIRED | Number of validation passes (also number of lists of lists of operations) | `validation_pass` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| voting_period | — | 0 | 18 | INTEGER | NULLABLE | Voting period | 投票 · 周期 <br>PUBLISHER_METADATA |
| voting_period_kind | — | 0 | 15 | STRING | NULLABLE | The kind of the voting period | 投票 · 周期 · 种类 <br>PUBLISHER_METADATA |
| voting_period_position | — | 0 | 19 | INTEGER | NULLABLE | Voting period position | 投票 · 周期 · 位置 <br>PUBLISHER_METADATA |

#### delegation_operations

<!-- atlas-table "bigquery-public-data.crypto_tezos.delegation_operations" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_hash | — | 0 | 3 | STRING | REQUIRED | Block hash | 区块哈希 <br>PUBLISHER_METADATA |
| branch | — | 0 | 4 | STRING | NULLABLE | Branch | 分支 <br>PUBLISHER_METADATA |
| content_index | — | 0 | 9 | INTEGER | REQUIRED | Operation content index | 内容 · 索引 <br>PUBLISHER_METADATA |
| counter | — | 0 | 14 | INTEGER | NULLABLE | 未提供 | 计数器 <br>INFERRED |
| delegate | — | 0 | 12 | STRING | NULLABLE | 未提供 | 受托方 <br>INFERRED |
| fee | — | 0 | 13 | INTEGER | NULLABLE | 未提供 | 手续费 <br>INFERRED |
| gas_limit | — | 0 | 15 | INTEGER | NULLABLE | 未提供 | Gas · 上限 <br>INFERRED |
| internal_operation_index | — | 0 | 10 | INTEGER | NULLABLE | If operation is found in internal operation results, this field contains internal operation index | 内部 · 操作 · 索引 <br>PUBLISHER_METADATA |
| level | — | 0 | 1 | INTEGER | REQUIRED | Block level | 层级 <br>PUBLISHER_METADATA |
| operation_group_index | — | 0 | 7 | INTEGER | REQUIRED | Operation group index | 操作 · 分组 · 索引 <br>PUBLISHER_METADATA |
| operation_hash | — | 0 | 6 | STRING | REQUIRED | Operation hash | 操作 · 哈希值 <br>PUBLISHER_METADATA |
| operation_index | — | 0 | 8 | INTEGER | REQUIRED | Operation index | 操作 · 索引 <br>PUBLISHER_METADATA |
| signature | — | 0 | 5 | STRING | NULLABLE | Operation signature | 签名 <br>PUBLISHER_METADATA |
| source | — | 0 | 11 | STRING | NULLABLE | 未提供 | 来源 <br>INFERRED |
| status | — | 0 | 17 | STRING | NULLABLE | 未提供 | 状态码 <br>INFERRED |
| storage_limit | — | 0 | 16 | INTEGER | NULLABLE | 未提供 | 存储 · 上限 <br>INFERRED |
| timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | Block timestamp | 时间戳 <br>PUBLISHER_METADATA |

#### double_baking_evidence_operations

<!-- atlas-table "bigquery-public-data.crypto_tezos.double_baking_evidence_operations" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_hash | — | 0 | 3 | STRING | REQUIRED | Block hash | 区块哈希 <br>PUBLISHER_METADATA |
| branch | — | 0 | 4 | STRING | NULLABLE | Branch | 分支 <br>PUBLISHER_METADATA |
| content_index | — | 0 | 9 | INTEGER | REQUIRED | Operation content index | 内容 · 索引 <br>PUBLISHER_METADATA |
| denounced_1_context | — | 0 | 18 | STRING | NULLABLE | 未提供 | 被举报 · 1 · context（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| denounced_1_fitness | — | 0 | 17 | STRING | REPEATED | 未提供 | 被举报 · 1 · fitness（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| denounced_1_level | — | 0 | 11 | INTEGER | NULLABLE | 未提供 | 被举报 · 1 · 层级 <br>INFERRED |
| denounced_1_operations_hash | — | 0 | 16 | STRING | NULLABLE | 未提供 | 被举报 · 1 · 操作 · 哈希值 <br>INFERRED |
| denounced_1_predecessor | — | 0 | 13 | STRING | NULLABLE | 未提供 | 被举报 · 1 · predecessor（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| denounced_1_priority | — | 0 | 19 | INTEGER | NULLABLE | 未提供 | 被举报 · 1 · 优先 <br>INFERRED |
| denounced_1_proof_of_work_nonce | — | 0 | 20 | STRING | NULLABLE | 未提供 | 被举报 · 1 · 证明 · 的 · work · 随机数或序号（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| denounced_1_proto | — | 0 | 12 | INTEGER | NULLABLE | 未提供 | 被举报 · 1 · proto（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| denounced_1_signature | — | 0 | 21 | STRING | NULLABLE | 未提供 | 被举报 · 1 · 签名 <br>INFERRED |
| denounced_1_timestamp | — | 0 | 14 | TIMESTAMP | NULLABLE | 未提供 | 被举报 · 1 · 时间戳 <br>INFERRED |
| denounced_1_validation_pass | — | 0 | 15 | INTEGER | NULLABLE | 未提供 | 被举报 · 1 · validation · pass（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| denounced_2_context | — | 0 | 29 | STRING | NULLABLE | 未提供 | 被举报 · 2 · context（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| denounced_2_fitness | — | 0 | 28 | STRING | REPEATED | 未提供 | 被举报 · 2 · fitness（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| denounced_2_level | — | 0 | 22 | INTEGER | NULLABLE | 未提供 | 被举报 · 2 · 层级 <br>INFERRED |
| denounced_2_operations_hash | — | 0 | 27 | STRING | NULLABLE | 未提供 | 被举报 · 2 · 操作 · 哈希值 <br>INFERRED |
| denounced_2_predecessor | — | 0 | 24 | STRING | NULLABLE | 未提供 | 被举报 · 2 · predecessor（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| denounced_2_priority | — | 0 | 30 | INTEGER | NULLABLE | 未提供 | 被举报 · 2 · 优先 <br>INFERRED |
| denounced_2_proof_of_work_nonce | — | 0 | 31 | STRING | NULLABLE | 未提供 | 被举报 · 2 · 证明 · 的 · work · 随机数或序号（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| denounced_2_proto | — | 0 | 23 | INTEGER | NULLABLE | 未提供 | 被举报 · 2 · proto（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| denounced_2_signature | — | 0 | 32 | STRING | NULLABLE | 未提供 | 被举报 · 2 · 签名 <br>INFERRED |
| denounced_2_timestamp | — | 0 | 25 | TIMESTAMP | NULLABLE | 未提供 | 被举报 · 2 · 时间戳 <br>INFERRED |
| denounced_2_validation_pass | — | 0 | 26 | INTEGER | NULLABLE | 未提供 | 被举报 · 2 · validation · pass（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| internal_operation_index | — | 0 | 10 | INTEGER | NULLABLE | If operation is found in internal operation results, this field contains internal operation index | 内部 · 操作 · 索引 <br>PUBLISHER_METADATA |
| level | — | 0 | 1 | INTEGER | REQUIRED | Block level | 层级 <br>PUBLISHER_METADATA |
| operation_group_index | — | 0 | 7 | INTEGER | REQUIRED | Operation group index | 操作 · 分组 · 索引 <br>PUBLISHER_METADATA |
| operation_hash | — | 0 | 6 | STRING | REQUIRED | Operation hash | 操作 · 哈希值 <br>PUBLISHER_METADATA |
| operation_index | — | 0 | 8 | INTEGER | REQUIRED | Operation index | 操作 · 索引 <br>PUBLISHER_METADATA |
| signature | — | 0 | 5 | STRING | NULLABLE | Operation signature | 签名 <br>PUBLISHER_METADATA |
| timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | Block timestamp | 时间戳 <br>PUBLISHER_METADATA |

#### double_endorsement_evidence_operations

<!-- atlas-table "bigquery-public-data.crypto_tezos.double_endorsement_evidence_operations" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_hash | — | 0 | 3 | STRING | REQUIRED | Block hash | 区块哈希 <br>PUBLISHER_METADATA |
| branch | — | 0 | 4 | STRING | NULLABLE | Branch | 分支 <br>PUBLISHER_METADATA |
| content_index | — | 0 | 9 | INTEGER | REQUIRED | Operation content index | 内容 · 索引 <br>PUBLISHER_METADATA |
| denounced_1_branch | — | 0 | 11 | STRING | NULLABLE | 未提供 | 被举报 · 1 · 分支 <br>INFERRED |
| denounced_1_level | — | 0 | 13 | INTEGER | NULLABLE | 未提供 | 被举报 · 1 · 层级 <br>INFERRED |
| denounced_1_signature | — | 0 | 12 | STRING | NULLABLE | 未提供 | 被举报 · 1 · 签名 <br>INFERRED |
| denounced_2_branch | — | 0 | 14 | STRING | NULLABLE | 未提供 | 被举报 · 2 · 分支 <br>INFERRED |
| denounced_2_level | — | 0 | 16 | INTEGER | NULLABLE | 未提供 | 被举报 · 2 · 层级 <br>INFERRED |
| denounced_2_signature | — | 0 | 15 | STRING | NULLABLE | 未提供 | 被举报 · 2 · 签名 <br>INFERRED |
| internal_operation_index | — | 0 | 10 | INTEGER | NULLABLE | If operation is found in internal operation results, this field contains internal operation index | 内部 · 操作 · 索引 <br>PUBLISHER_METADATA |
| level | — | 0 | 1 | INTEGER | REQUIRED | Block level | 层级 <br>PUBLISHER_METADATA |
| operation_group_index | — | 0 | 7 | INTEGER | REQUIRED | Operation group index | 操作 · 分组 · 索引 <br>PUBLISHER_METADATA |
| operation_hash | — | 0 | 6 | STRING | REQUIRED | Operation hash | 操作 · 哈希值 <br>PUBLISHER_METADATA |
| operation_index | — | 0 | 8 | INTEGER | REQUIRED | Operation index | 操作 · 索引 <br>PUBLISHER_METADATA |
| signature | — | 0 | 5 | STRING | NULLABLE | Operation signature | 签名 <br>PUBLISHER_METADATA |
| timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | Block timestamp | 时间戳 <br>PUBLISHER_METADATA |

#### double_preendorsement_evidence_operations

<!-- atlas-table "bigquery-public-data.crypto_tezos.double_preendorsement_evidence_operations" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_hash | — | 0 | 3 | STRING | REQUIRED | Block hash | 区块哈希 <br>PUBLISHER_METADATA |
| branch | — | 0 | 4 | STRING | NULLABLE | Branch | 分支 <br>PUBLISHER_METADATA |
| content_index | — | 0 | 9 | INTEGER | REQUIRED | Operation content index | 内容 · 索引 <br>PUBLISHER_METADATA |
| denounced_1_branch | — | 0 | 11 | STRING | NULLABLE | 未提供 | 被举报 · 1 · 分支 <br>INFERRED |
| denounced_1_level | — | 0 | 13 | INTEGER | NULLABLE | 未提供 | 被举报 · 1 · 层级 <br>INFERRED |
| denounced_1_signature | — | 0 | 12 | STRING | NULLABLE | 未提供 | 被举报 · 1 · 签名 <br>INFERRED |
| denounced_2_branch | — | 0 | 14 | STRING | NULLABLE | 未提供 | 被举报 · 2 · 分支 <br>INFERRED |
| denounced_2_level | — | 0 | 16 | INTEGER | NULLABLE | 未提供 | 被举报 · 2 · 层级 <br>INFERRED |
| denounced_2_signature | — | 0 | 15 | STRING | NULLABLE | 未提供 | 被举报 · 2 · 签名 <br>INFERRED |
| internal_operation_index | — | 0 | 10 | INTEGER | NULLABLE | If operation is found in internal operation results, this field contains internal operation index | 内部 · 操作 · 索引 <br>PUBLISHER_METADATA |
| level | — | 0 | 1 | INTEGER | REQUIRED | Block level | 层级 <br>PUBLISHER_METADATA |
| operation_group_index | — | 0 | 7 | INTEGER | REQUIRED | Operation group index | 操作 · 分组 · 索引 <br>PUBLISHER_METADATA |
| operation_hash | — | 0 | 6 | STRING | REQUIRED | Operation hash | 操作 · 哈希值 <br>PUBLISHER_METADATA |
| operation_index | — | 0 | 8 | INTEGER | REQUIRED | Operation index | 操作 · 索引 <br>PUBLISHER_METADATA |
| signature | — | 0 | 5 | STRING | NULLABLE | Operation signature | 签名 <br>PUBLISHER_METADATA |
| timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | Block timestamp | 时间戳 <br>PUBLISHER_METADATA |

#### endorsement_operations

<!-- atlas-table "bigquery-public-data.crypto_tezos.endorsement_operations" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_hash | — | 0 | 3 | STRING | REQUIRED | Block hash | 区块哈希 <br>PUBLISHER_METADATA |
| branch | — | 0 | 4 | STRING | NULLABLE | Branch | 分支 <br>PUBLISHER_METADATA |
| content_index | — | 0 | 9 | INTEGER | REQUIRED | Operation content index | 内容 · 索引 <br>PUBLISHER_METADATA |
| delegate | — | 0 | 11 | STRING | NULLABLE | 未提供 | 受托方 <br>INFERRED |
| internal_operation_index | — | 0 | 10 | INTEGER | NULLABLE | If operation is found in internal operation results, this field contains internal operation index | 内部 · 操作 · 索引 <br>PUBLISHER_METADATA |
| level | — | 0 | 1 | INTEGER | REQUIRED | Block level | 层级 <br>PUBLISHER_METADATA |
| operation_group_index | — | 0 | 7 | INTEGER | REQUIRED | Operation group index | 操作 · 分组 · 索引 <br>PUBLISHER_METADATA |
| operation_hash | — | 0 | 6 | STRING | REQUIRED | Operation hash | 操作 · 哈希值 <br>PUBLISHER_METADATA |
| operation_index | — | 0 | 8 | INTEGER | REQUIRED | Operation index | 操作 · 索引 <br>PUBLISHER_METADATA |
| public_key | — | 0 | 12 | STRING | NULLABLE | 未提供 | 公开 · 键 <br>INFERRED |
| signature | — | 0 | 5 | STRING | NULLABLE | Operation signature | 签名 <br>PUBLISHER_METADATA |
| slots | — | 0 | 13 | INTEGER | REPEATED | 未提供 | `slots` 字段（INTEGER，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | Block timestamp | 时间戳 <br>PUBLISHER_METADATA |

#### endorsement_with_slot_operations

<!-- atlas-table "bigquery-public-data.crypto_tezos.endorsement_with_slot_operations" -->

`TABLE` · 粒度 包含 slot 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_hash | — | 0 | 3 | STRING | REQUIRED | Block hash | 区块哈希 <br>PUBLISHER_METADATA |
| branch | — | 0 | 4 | STRING | NULLABLE | Branch | 分支 <br>PUBLISHER_METADATA |
| content_index | — | 0 | 9 | INTEGER | REQUIRED | Operation content index | 内容 · 索引 <br>PUBLISHER_METADATA |
| delegate | — | 0 | 11 | STRING | NULLABLE | 未提供 | 受托方 <br>INFERRED |
| endorsement_branch | — | 0 | 12 | STRING | NULLABLE | 未提供 | endorsement · 分支（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| endorsement_signature | — | 0 | 13 | STRING | NULLABLE | 未提供 | endorsement · 签名（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| internal_operation_index | — | 0 | 10 | INTEGER | NULLABLE | If operation is found in internal operation results, this field contains internal operation index | 内部 · 操作 · 索引 <br>PUBLISHER_METADATA |
| level | — | 0 | 1 | INTEGER | REQUIRED | Block level | 层级 <br>PUBLISHER_METADATA |
| operation_group_index | — | 0 | 7 | INTEGER | REQUIRED | Operation group index | 操作 · 分组 · 索引 <br>PUBLISHER_METADATA |
| operation_hash | — | 0 | 6 | STRING | REQUIRED | Operation hash | 操作 · 哈希值 <br>PUBLISHER_METADATA |
| operation_index | — | 0 | 8 | INTEGER | REQUIRED | Operation index | 操作 · 索引 <br>PUBLISHER_METADATA |
| operations_kind | — | 0 | 14 | STRING | NULLABLE | 未提供 | 操作 · 种类 <br>INFERRED |
| operations_level | — | 0 | 15 | INTEGER | NULLABLE | 未提供 | 操作 · 层级 <br>INFERRED |
| signature | — | 0 | 5 | STRING | NULLABLE | Operation signature | 签名 <br>PUBLISHER_METADATA |
| slot | — | 0 | 16 | INTEGER | NULLABLE | 未提供 | 槽位 <br>INFERRED |
| slots | — | 0 | 17 | INTEGER | REPEATED | 未提供 | `slots` 字段（INTEGER，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | Block timestamp | 时间戳 <br>PUBLISHER_METADATA |

#### migrations

<!-- atlas-table "bigquery-public-data.crypto_tezos.migrations" -->

`TABLE` · 粒度 包含 address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 5 | STRING | NULLABLE | The address that was changed in the migration | 地址 <br>PUBLISHER_METADATA |
| balance_change | — | 0 | 6 | INTEGER | NULLABLE | Balance change | 余额 · 变动 <br>PUBLISHER_METADATA |
| block_hash | — | 0 | 3 | STRING | NULLABLE | Block hash where migration happened | 区块哈希 <br>PUBLISHER_METADATA |
| kind | — | 0 | 4 | STRING | NULLABLE | The kind of migration | 种类 <br>PUBLISHER_METADATA |
| level | — | 0 | 1 | INTEGER | NULLABLE | Block level where migration happened | 层级 <br>PUBLISHER_METADATA |
| timestamp | — | 0 | 2 | TIMESTAMP | NULLABLE | Block timestamp where migration happened | 时间戳 <br>PUBLISHER_METADATA |

#### origination_operations

<!-- atlas-table "bigquery-public-data.crypto_tezos.origination_operations" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| balance | — | 0 | 19 | INTEGER | NULLABLE | 未提供 | 余额 <br>INFERRED |
| block_hash | — | 0 | 3 | STRING | REQUIRED | Block hash | 区块哈希 <br>PUBLISHER_METADATA |
| branch | — | 0 | 4 | STRING | NULLABLE | Branch | 分支 <br>PUBLISHER_METADATA |
| content_index | — | 0 | 9 | INTEGER | REQUIRED | Operation content index | 内容 · 索引 <br>PUBLISHER_METADATA |
| counter | — | 0 | 15 | INTEGER | NULLABLE | 未提供 | 计数器 <br>INFERRED |
| delegate | — | 0 | 12 | STRING | NULLABLE | 未提供 | 受托方 <br>INFERRED |
| fee | — | 0 | 14 | INTEGER | NULLABLE | 未提供 | 手续费 <br>INFERRED |
| gas_limit | — | 0 | 16 | INTEGER | NULLABLE | 未提供 | Gas · 上限 <br>INFERRED |
| internal_operation_index | — | 0 | 10 | INTEGER | NULLABLE | If operation is found in internal operation results, this field contains internal operation index | 内部 · 操作 · 索引 <br>PUBLISHER_METADATA |
| level | — | 0 | 1 | INTEGER | REQUIRED | Block level | 层级 <br>PUBLISHER_METADATA |
| manager_public_key | — | 0 | 13 | STRING | NULLABLE | 未提供 | manager · 公开 · 键（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| operation_group_index | — | 0 | 7 | INTEGER | REQUIRED | Operation group index | 操作 · 分组 · 索引 <br>PUBLISHER_METADATA |
| operation_hash | — | 0 | 6 | STRING | REQUIRED | Operation hash | 操作 · 哈希值 <br>PUBLISHER_METADATA |
| operation_index | — | 0 | 8 | INTEGER | REQUIRED | Operation index | 操作 · 索引 <br>PUBLISHER_METADATA |
| originated_contracts | — | 0 | 21 | STRING | REPEATED | 未提供 | `originated_contracts` 字段（STRING，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| script | — | 0 | 20 | STRING | NULLABLE | 未提供 | 脚本 <br>INFERRED |
| signature | — | 0 | 5 | STRING | NULLABLE | Operation signature | 签名 <br>PUBLISHER_METADATA |
| source | — | 0 | 11 | STRING | NULLABLE | 未提供 | 来源 <br>INFERRED |
| status | — | 0 | 18 | STRING | NULLABLE | 未提供 | 状态码 <br>INFERRED |
| storage_limit | — | 0 | 17 | INTEGER | NULLABLE | 未提供 | 存储 · 上限 <br>INFERRED |
| timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | Block timestamp | 时间戳 <br>PUBLISHER_METADATA |

#### preendorsement_operations

<!-- atlas-table "bigquery-public-data.crypto_tezos.preendorsement_operations" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_hash | — | 0 | 3 | STRING | REQUIRED | Block hash | 区块哈希 <br>PUBLISHER_METADATA |
| branch | — | 0 | 4 | STRING | NULLABLE | Branch | 分支 <br>PUBLISHER_METADATA |
| content_index | — | 0 | 9 | INTEGER | REQUIRED | Operation content index | 内容 · 索引 <br>PUBLISHER_METADATA |
| delegate | — | 0 | 11 | STRING | NULLABLE | 未提供 | 受托方 <br>INFERRED |
| internal_operation_index | — | 0 | 10 | INTEGER | NULLABLE | If operation is found in internal operation results, this field contains internal operation index | 内部 · 操作 · 索引 <br>PUBLISHER_METADATA |
| level | — | 0 | 1 | INTEGER | REQUIRED | Block level | 层级 <br>PUBLISHER_METADATA |
| operation_group_index | — | 0 | 7 | INTEGER | REQUIRED | Operation group index | 操作 · 分组 · 索引 <br>PUBLISHER_METADATA |
| operation_hash | — | 0 | 6 | STRING | REQUIRED | Operation hash | 操作 · 哈希值 <br>PUBLISHER_METADATA |
| operation_index | — | 0 | 8 | INTEGER | REQUIRED | Operation index | 操作 · 索引 <br>PUBLISHER_METADATA |
| public_key | — | 0 | 12 | STRING | NULLABLE | 未提供 | 公开 · 键 <br>INFERRED |
| signature | — | 0 | 5 | STRING | NULLABLE | Operation signature | 签名 <br>PUBLISHER_METADATA |
| slots | — | 0 | 13 | INTEGER | REPEATED | 未提供 | `slots` 字段（INTEGER，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | Block timestamp | 时间戳 <br>PUBLISHER_METADATA |

#### proposals_operations

<!-- atlas-table "bigquery-public-data.crypto_tezos.proposals_operations" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_hash | — | 0 | 3 | STRING | REQUIRED | Block hash | 区块哈希 <br>PUBLISHER_METADATA |
| branch | — | 0 | 4 | STRING | NULLABLE | Branch | 分支 <br>PUBLISHER_METADATA |
| content_index | — | 0 | 9 | INTEGER | REQUIRED | Operation content index | 内容 · 索引 <br>PUBLISHER_METADATA |
| internal_operation_index | — | 0 | 10 | INTEGER | NULLABLE | If operation is found in internal operation results, this field contains internal operation index | 内部 · 操作 · 索引 <br>PUBLISHER_METADATA |
| level | — | 0 | 1 | INTEGER | REQUIRED | Block level | 层级 <br>PUBLISHER_METADATA |
| operation_group_index | — | 0 | 7 | INTEGER | REQUIRED | Operation group index | 操作 · 分组 · 索引 <br>PUBLISHER_METADATA |
| operation_hash | — | 0 | 6 | STRING | REQUIRED | Operation hash | 操作 · 哈希值 <br>PUBLISHER_METADATA |
| operation_index | — | 0 | 8 | INTEGER | REQUIRED | Operation index | 操作 · 索引 <br>PUBLISHER_METADATA |
| period | — | 0 | 13 | INTEGER | NULLABLE | 未提供 | 周期 <br>INFERRED |
| proposals | — | 0 | 12 | STRING | REPEATED | 未提供 | `proposals` 字段（STRING，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| signature | — | 0 | 5 | STRING | NULLABLE | Operation signature | 签名 <br>PUBLISHER_METADATA |
| source | — | 0 | 11 | STRING | NULLABLE | 未提供 | 来源 <br>INFERRED |
| timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | Block timestamp | 时间戳 <br>PUBLISHER_METADATA |

#### register_global_constant_operations

<!-- atlas-table "bigquery-public-data.crypto_tezos.register_global_constant_operations" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| amount | — | 0 | 14 | INTEGER | NULLABLE | 未提供 | 金额 <br>INFERRED |
| block_hash | — | 0 | 3 | STRING | REQUIRED | Block hash | 区块哈希 <br>PUBLISHER_METADATA |
| branch | — | 0 | 4 | STRING | NULLABLE | Branch | 分支 <br>PUBLISHER_METADATA |
| consumed_gas | — | 0 | 19 | INTEGER | NULLABLE | 未提供 | 消耗 · Gas <br>INFERRED |
| content_index | — | 0 | 9 | INTEGER | REQUIRED | Operation content index | 内容 · 索引 <br>PUBLISHER_METADATA |
| counter | — | 0 | 15 | INTEGER | NULLABLE | 未提供 | 计数器 <br>INFERRED |
| destination | — | 0 | 12 | STRING | NULLABLE | 未提供 | 目标 <br>INFERRED |
| fee | — | 0 | 13 | INTEGER | NULLABLE | 未提供 | 手续费 <br>INFERRED |
| gas_limit | — | 0 | 16 | INTEGER | NULLABLE | 未提供 | Gas · 上限 <br>INFERRED |
| internal_operation_index | — | 0 | 10 | INTEGER | NULLABLE | If operation is found in internal operation results, this field contains internal operation index | 内部 · 操作 · 索引 <br>PUBLISHER_METADATA |
| level | — | 0 | 1 | INTEGER | REQUIRED | Block level | 层级 <br>PUBLISHER_METADATA |
| operation_group_index | — | 0 | 7 | INTEGER | REQUIRED | Operation group index | 操作 · 分组 · 索引 <br>PUBLISHER_METADATA |
| operation_hash | — | 0 | 6 | STRING | REQUIRED | Operation hash | 操作 · 哈希值 <br>PUBLISHER_METADATA |
| operation_index | — | 0 | 8 | INTEGER | REQUIRED | Operation index | 操作 · 索引 <br>PUBLISHER_METADATA |
| signature | — | 0 | 5 | STRING | NULLABLE | Operation signature | 签名 <br>PUBLISHER_METADATA |
| source | — | 0 | 11 | STRING | NULLABLE | 未提供 | 来源 <br>INFERRED |
| status | — | 0 | 18 | STRING | NULLABLE | 未提供 | 状态码 <br>INFERRED |
| storage_limit | — | 0 | 17 | INTEGER | NULLABLE | 未提供 | 存储 · 上限 <br>INFERRED |
| storage_size | — | 0 | 20 | INTEGER | NULLABLE | 未提供 | 存储 · 大小 <br>INFERRED |
| timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | Block timestamp | 时间戳 <br>PUBLISHER_METADATA |
| value | — | 0 | 21 | STRING | NULLABLE | 未提供 | 值 <br>INFERRED |

#### reveal_operations

<!-- atlas-table "bigquery-public-data.crypto_tezos.reveal_operations" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_hash | — | 0 | 3 | STRING | REQUIRED | Block hash | 区块哈希 <br>PUBLISHER_METADATA |
| branch | — | 0 | 4 | STRING | NULLABLE | Branch | 分支 <br>PUBLISHER_METADATA |
| content_index | — | 0 | 9 | INTEGER | REQUIRED | Operation content index | 内容 · 索引 <br>PUBLISHER_METADATA |
| counter | — | 0 | 14 | INTEGER | NULLABLE | 未提供 | 计数器 <br>INFERRED |
| fee | — | 0 | 13 | INTEGER | NULLABLE | 未提供 | 手续费 <br>INFERRED |
| gas_limit | — | 0 | 15 | INTEGER | NULLABLE | 未提供 | Gas · 上限 <br>INFERRED |
| internal_operation_index | — | 0 | 10 | INTEGER | NULLABLE | If operation is found in internal operation results, this field contains internal operation index | 内部 · 操作 · 索引 <br>PUBLISHER_METADATA |
| level | — | 0 | 1 | INTEGER | REQUIRED | Block level | 层级 <br>PUBLISHER_METADATA |
| operation_group_index | — | 0 | 7 | INTEGER | REQUIRED | Operation group index | 操作 · 分组 · 索引 <br>PUBLISHER_METADATA |
| operation_hash | — | 0 | 6 | STRING | REQUIRED | Operation hash | 操作 · 哈希值 <br>PUBLISHER_METADATA |
| operation_index | — | 0 | 8 | INTEGER | REQUIRED | Operation index | 操作 · 索引 <br>PUBLISHER_METADATA |
| public_key | — | 0 | 12 | STRING | NULLABLE | 未提供 | 公开 · 键 <br>INFERRED |
| signature | — | 0 | 5 | STRING | NULLABLE | Operation signature | 签名 <br>PUBLISHER_METADATA |
| source | — | 0 | 11 | STRING | NULLABLE | 未提供 | 来源 <br>INFERRED |
| status | — | 0 | 17 | STRING | NULLABLE | 未提供 | 状态码 <br>INFERRED |
| storage_limit | — | 0 | 16 | INTEGER | NULLABLE | 未提供 | 存储 · 上限 <br>INFERRED |
| timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | Block timestamp | 时间戳 <br>PUBLISHER_METADATA |

#### seed_nonce_revelation_operations

<!-- atlas-table "bigquery-public-data.crypto_tezos.seed_nonce_revelation_operations" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_hash | — | 0 | 3 | STRING | REQUIRED | Block hash | 区块哈希 <br>PUBLISHER_METADATA |
| branch | — | 0 | 4 | STRING | NULLABLE | Branch | 分支 <br>PUBLISHER_METADATA |
| content_index | — | 0 | 9 | INTEGER | REQUIRED | Operation content index | 内容 · 索引 <br>PUBLISHER_METADATA |
| internal_operation_index | — | 0 | 10 | INTEGER | NULLABLE | If operation is found in internal operation results, this field contains internal operation index | 内部 · 操作 · 索引 <br>PUBLISHER_METADATA |
| level | — | 0 | 1 | INTEGER | REQUIRED | Block level | 层级 <br>PUBLISHER_METADATA |
| nonce | — | 0 | 11 | STRING | NULLABLE | 未提供 | 随机数或序号 <br>INFERRED |
| operation_group_index | — | 0 | 7 | INTEGER | REQUIRED | Operation group index | 操作 · 分组 · 索引 <br>PUBLISHER_METADATA |
| operation_hash | — | 0 | 6 | STRING | REQUIRED | Operation hash | 操作 · 哈希值 <br>PUBLISHER_METADATA |
| operation_index | — | 0 | 8 | INTEGER | REQUIRED | Operation index | 操作 · 索引 <br>PUBLISHER_METADATA |
| signature | — | 0 | 5 | STRING | NULLABLE | Operation signature | 签名 <br>PUBLISHER_METADATA |
| timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | Block timestamp | 时间戳 <br>PUBLISHER_METADATA |

#### set_deposits_limit_operations

<!-- atlas-table "bigquery-public-data.crypto_tezos.set_deposits_limit_operations" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_hash | — | 0 | 3 | STRING | REQUIRED | Block hash | 区块哈希 <br>PUBLISHER_METADATA |
| branch | — | 0 | 4 | STRING | NULLABLE | Branch | 分支 <br>PUBLISHER_METADATA |
| consumed_gas | — | 0 | 18 | INTEGER | NULLABLE | 未提供 | 消耗 · Gas <br>INFERRED |
| content_index | — | 0 | 9 | INTEGER | REQUIRED | Operation content index | 内容 · 索引 <br>PUBLISHER_METADATA |
| counter | — | 0 | 14 | INTEGER | NULLABLE | 未提供 | 计数器 <br>INFERRED |
| fee | — | 0 | 12 | INTEGER | NULLABLE | 未提供 | 手续费 <br>INFERRED |
| gas_limit | — | 0 | 15 | INTEGER | NULLABLE | 未提供 | Gas · 上限 <br>INFERRED |
| internal_operation_index | — | 0 | 10 | INTEGER | NULLABLE | If operation is found in internal operation results, this field contains internal operation index | 内部 · 操作 · 索引 <br>PUBLISHER_METADATA |
| level | — | 0 | 1 | INTEGER | REQUIRED | Block level | 层级 <br>PUBLISHER_METADATA |
| limit | — | 0 | 13 | INTEGER | NULLABLE | 未提供 | 上限 <br>INFERRED |
| operation_group_index | — | 0 | 7 | INTEGER | REQUIRED | Operation group index | 操作 · 分组 · 索引 <br>PUBLISHER_METADATA |
| operation_hash | — | 0 | 6 | STRING | REQUIRED | Operation hash | 操作 · 哈希值 <br>PUBLISHER_METADATA |
| operation_index | — | 0 | 8 | INTEGER | REQUIRED | Operation index | 操作 · 索引 <br>PUBLISHER_METADATA |
| signature | — | 0 | 5 | STRING | NULLABLE | Operation signature | 签名 <br>PUBLISHER_METADATA |
| source | — | 0 | 11 | STRING | NULLABLE | 未提供 | 来源 <br>INFERRED |
| status | — | 0 | 17 | STRING | NULLABLE | 未提供 | 状态码 <br>INFERRED |
| storage_limit | — | 0 | 16 | INTEGER | NULLABLE | 未提供 | 存储 · 上限 <br>INFERRED |
| timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | Block timestamp | 时间戳 <br>PUBLISHER_METADATA |

#### transaction_operations

<!-- atlas-table "bigquery-public-data.crypto_tezos.transaction_operations" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| amount | — | 0 | 14 | INTEGER | NULLABLE | 未提供 | 金额 <br>INFERRED |
| block_hash | — | 0 | 3 | STRING | REQUIRED | Block hash | 区块哈希 <br>PUBLISHER_METADATA |
| branch | — | 0 | 4 | STRING | NULLABLE | Branch | 分支 <br>PUBLISHER_METADATA |
| consumed_gas | — | 0 | 19 | INTEGER | NULLABLE | 未提供 | 消耗 · Gas <br>INFERRED |
| content_index | — | 0 | 9 | INTEGER | REQUIRED | Operation content index | 内容 · 索引 <br>PUBLISHER_METADATA |
| counter | — | 0 | 15 | INTEGER | NULLABLE | 未提供 | 计数器 <br>INFERRED |
| destination | — | 0 | 12 | STRING | NULLABLE | 未提供 | 目标 <br>INFERRED |
| fee | — | 0 | 13 | INTEGER | NULLABLE | 未提供 | 手续费 <br>INFERRED |
| gas_limit | — | 0 | 16 | INTEGER | NULLABLE | 未提供 | Gas · 上限 <br>INFERRED |
| internal_operation_index | — | 0 | 10 | INTEGER | NULLABLE | If operation is found in internal operation results, this field contains internal operation index | 内部 · 操作 · 索引 <br>PUBLISHER_METADATA |
| level | — | 0 | 1 | INTEGER | REQUIRED | Block level | 层级 <br>PUBLISHER_METADATA |
| operation_group_index | — | 0 | 7 | INTEGER | REQUIRED | Operation group index | 操作 · 分组 · 索引 <br>PUBLISHER_METADATA |
| operation_hash | — | 0 | 6 | STRING | REQUIRED | Operation hash | 操作 · 哈希值 <br>PUBLISHER_METADATA |
| operation_index | — | 0 | 8 | INTEGER | REQUIRED | Operation index | 操作 · 索引 <br>PUBLISHER_METADATA |
| parameters | — | 0 | 21 | STRING | NULLABLE | 未提供 | `parameters` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| signature | — | 0 | 5 | STRING | NULLABLE | Operation signature | 签名 <br>PUBLISHER_METADATA |
| source | — | 0 | 11 | STRING | NULLABLE | 未提供 | 来源 <br>INFERRED |
| status | — | 0 | 18 | STRING | NULLABLE | 未提供 | 状态码 <br>INFERRED |
| storage_limit | — | 0 | 17 | INTEGER | NULLABLE | 未提供 | 存储 · 上限 <br>INFERRED |
| storage_size | — | 0 | 20 | INTEGER | NULLABLE | 未提供 | 存储 · 大小 <br>INFERRED |
| timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | Block timestamp | 时间戳 <br>PUBLISHER_METADATA |

### public-data-finance.crypto_tezos

<!-- atlas-dataset public-data-finance.crypto_tezos 21 345 345 -->

**Mainnet / mainnet** · THIRD_PARTY · STALE_METADATA_365D · ACCESSIBLE

采集于 2026-11-26T11:46:59+00:00。位置 US。覆盖范围 —。

用途与来源说明 —。 [发现来源](https://raw.githubusercontent.com/blockchain-etl/public-datasets/master/README.md)

分类依据 数据集标识与链名称映射；Atlas 架构分类；侧链或执行子网按已采集范围标注；最近一张表的 API 最后修改时间超过 365 天；仅为元数据静默信号；公开目录上下文与数据集命名；未单列网络的链历史数据默认主网；项目所有者与发现来源。

[逻辑 ER 图源](../../diagrams/er/public-data-finance.crypto_tezos.mmd) · 已采集 21 表、345 字段路径。

#### 逻辑关联

| 起始表和字段 | 目标表和字段 | 证据 | 说明 |
| --- | --- | --- | --- |
| public-data-finance.crypto_tezos.preendorsement_operations block_hash | public-data-finance.crypto_tezos.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| public-data-finance.crypto_tezos.proposals_operations block_hash | public-data-finance.crypto_tezos.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| public-data-finance.crypto_tezos.operations block_hash | public-data-finance.crypto_tezos.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| public-data-finance.crypto_tezos.reveal_operations block_hash | public-data-finance.crypto_tezos.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| public-data-finance.crypto_tezos.double_baking_evidence_operations block_hash | public-data-finance.crypto_tezos.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| public-data-finance.crypto_tezos.migrations block_hash | public-data-finance.crypto_tezos.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| public-data-finance.crypto_tezos.balance_updates block_hash | public-data-finance.crypto_tezos.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| public-data-finance.crypto_tezos.double_preendorsement_evidence_operations block_hash | public-data-finance.crypto_tezos.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| public-data-finance.crypto_tezos.increase_paid_storage_operations block_hash | public-data-finance.crypto_tezos.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| public-data-finance.crypto_tezos.transaction_operations block_hash | public-data-finance.crypto_tezos.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| public-data-finance.crypto_tezos.set_deposits_limit_operations block_hash | public-data-finance.crypto_tezos.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| public-data-finance.crypto_tezos.activate_account_operations block_hash | public-data-finance.crypto_tezos.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| public-data-finance.crypto_tezos.double_endorsement_evidence_operations block_hash | public-data-finance.crypto_tezos.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| public-data-finance.crypto_tezos.delegation_operations block_hash | public-data-finance.crypto_tezos.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| public-data-finance.crypto_tezos.endorsement_operations block_hash | public-data-finance.crypto_tezos.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| public-data-finance.crypto_tezos.register_global_constant_operations block_hash | public-data-finance.crypto_tezos.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| public-data-finance.crypto_tezos.origination_operations block_hash | public-data-finance.crypto_tezos.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| public-data-finance.crypto_tezos.endorsement_with_slot_operations block_hash | public-data-finance.crypto_tezos.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| public-data-finance.crypto_tezos.ballot_operations block_hash | public-data-finance.crypto_tezos.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| public-data-finance.crypto_tezos.seed_nonce_revelation_operations block_hash | public-data-finance.crypto_tezos.blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |

#### activate_account_operations

<!-- atlas-table "public-data-finance.crypto_tezos.activate_account_operations" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_hash | — | 0 | 3 | STRING | REQUIRED | Block hash | 区块哈希 <br>PUBLISHER_METADATA |
| branch | — | 0 | 4 | STRING | NULLABLE | Branch | 分支 <br>PUBLISHER_METADATA |
| content_index | — | 0 | 9 | INTEGER | REQUIRED | Operation content index | 内容 · 索引 <br>PUBLISHER_METADATA |
| internal_operation_index | — | 0 | 10 | INTEGER | NULLABLE | If operation is found in internal operation results, this field contains internal operation index | 内部 · 操作 · 索引 <br>PUBLISHER_METADATA |
| level | — | 0 | 1 | INTEGER | REQUIRED | Block level | 层级 <br>PUBLISHER_METADATA |
| operation_group_index | — | 0 | 7 | INTEGER | REQUIRED | Operation group index | 操作 · 分组 · 索引 <br>PUBLISHER_METADATA |
| operation_hash | — | 0 | 6 | STRING | REQUIRED | Operation hash | 操作 · 哈希值 <br>PUBLISHER_METADATA |
| operation_index | — | 0 | 8 | INTEGER | REQUIRED | Operation index | 操作 · 索引 <br>PUBLISHER_METADATA |
| public_key_hash | — | 0 | 11 | STRING | NULLABLE | 未提供 | 公开 · 键 · 哈希值 <br>INFERRED |
| secret | — | 0 | 12 | STRING | NULLABLE | 未提供 | `secret` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| signature | — | 0 | 5 | STRING | NULLABLE | Operation signature | 签名 <br>PUBLISHER_METADATA |
| timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | Block timestamp | 时间戳 <br>PUBLISHER_METADATA |

#### balance_updates

<!-- atlas-table "public-data-finance.crypto_tezos.balance_updates" -->

`TABLE` · 粒度 余额变更记录（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| balance_update_index | — | 0 | 10 | INTEGER | NULLABLE | Balance update index | 余额 · update · 索引（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| block_hash | — | 0 | 3 | STRING | REQUIRED | Block hash where balance update is found | 区块哈希 <br>PUBLISHER_METADATA |
| category | — | 0 | 16 | STRING | NULLABLE | Balance update category if kind is freezer. One of: rewards, fees, deposits | `category` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| change | — | 0 | 15 | INTEGER | REQUIRED | Balance change | 变动 <br>PUBLISHER_METADATA |
| content_index | — | 0 | 8 | INTEGER | NULLABLE | If type is operation, this field contains content index of the operation where the balance update is found | 内容 · 索引 <br>PUBLISHER_METADATA |
| contract | — | 0 | 13 | STRING | NULLABLE | If kind is contract, this field contains contract address | 合约 <br>PUBLISHER_METADATA |
| delegate | — | 0 | 14 | STRING | NULLABLE | If kind is freezer, this field contains delegate address | 受托方 <br>PUBLISHER_METADATA |
| internal_operation_index | — | 0 | 9 | INTEGER | NULLABLE | If type is operation and balance update is found in an internal operation results, this field contains internal operation index of the operation where the balance update is found | 内部 · 操作 · 索引 <br>PUBLISHER_METADATA |
| kind | — | 0 | 12 | STRING | REQUIRED | The kind of balance update. One of: contract, freezer | 种类 <br>PUBLISHER_METADATA |
| level | — | 0 | 1 | INTEGER | REQUIRED | Block level where balance update is found | 层级 <br>PUBLISHER_METADATA |
| operation_group_index | — | 0 | 6 | INTEGER | NULLABLE | If type is operation, this field contains group index of the operation where the balance update is found | 操作 · 分组 · 索引 <br>PUBLISHER_METADATA |
| operation_hash | — | 0 | 5 | STRING | NULLABLE | If type is operation, this field contains hash of the operation where the balance update is found | 操作 · 哈希值 <br>PUBLISHER_METADATA |
| operation_index | — | 0 | 7 | INTEGER | NULLABLE | If type is operation, this field contains index of the operation where the balance update is found | 操作 · 索引 <br>PUBLISHER_METADATA |
| status | — | 0 | 11 | STRING | NULLABLE | Status of the operation if balance update is associated with an operation | 状态码 <br>PUBLISHER_METADATA |
| timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | Block timestamp where balance update is found | 时间戳 <br>PUBLISHER_METADATA |
| type | — | 0 | 4 | STRING | REQUIRED | The type of balance update: block if balance update is found in a block, operation_metadata if balance update is found in operation metadata, operation_result if balance update is found in operation results, internal_operation_result if balance update is found in internal operation result | 类型 <br>PUBLISHER_METADATA |

#### ballot_operations

<!-- atlas-table "public-data-finance.crypto_tezos.ballot_operations" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| ballot | — | 0 | 14 | STRING | NULLABLE | 未提供 | `ballot` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| block_hash | — | 0 | 3 | STRING | REQUIRED | Block hash | 区块哈希 <br>PUBLISHER_METADATA |
| branch | — | 0 | 4 | STRING | NULLABLE | Branch | 分支 <br>PUBLISHER_METADATA |
| content_index | — | 0 | 9 | INTEGER | REQUIRED | Operation content index | 内容 · 索引 <br>PUBLISHER_METADATA |
| internal_operation_index | — | 0 | 10 | INTEGER | NULLABLE | If operation is found in internal operation results, this field contains internal operation index | 内部 · 操作 · 索引 <br>PUBLISHER_METADATA |
| level | — | 0 | 1 | INTEGER | REQUIRED | Block level | 层级 <br>PUBLISHER_METADATA |
| operation_group_index | — | 0 | 7 | INTEGER | REQUIRED | Operation group index | 操作 · 分组 · 索引 <br>PUBLISHER_METADATA |
| operation_hash | — | 0 | 6 | STRING | REQUIRED | Operation hash | 操作 · 哈希值 <br>PUBLISHER_METADATA |
| operation_index | — | 0 | 8 | INTEGER | REQUIRED | Operation index | 操作 · 索引 <br>PUBLISHER_METADATA |
| period | — | 0 | 11 | INTEGER | NULLABLE | 未提供 | 周期 <br>INFERRED |
| proposal | — | 0 | 13 | STRING | NULLABLE | 未提供 | `proposal` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| signature | — | 0 | 5 | STRING | NULLABLE | Operation signature | 签名 <br>PUBLISHER_METADATA |
| source | — | 0 | 12 | STRING | NULLABLE | 未提供 | 来源 <br>INFERRED |
| timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | Block timestamp | 时间戳 <br>PUBLISHER_METADATA |

#### blocks

<!-- atlas-table "public-data-finance.crypto_tezos.blocks" -->

`TABLE` · 粒度 区块（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baker | — | 0 | 14 | STRING | NULLABLE | Public key hash of block baker (Base58Check-encoded) | `baker` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| block_hash | — | 0 | 11 | STRING | REQUIRED | Block identifier (Base58Check-encoded) | 区块哈希 <br>PUBLISHER_METADATA |
| chain_id | — | 0 | 10 | STRING | REQUIRED | Network identifier (Base58Check-encoded) | 链 · 标识 <br>PUBLISHER_METADATA |
| consumed_gas | — | 0 | 13 | INTEGER | NULLABLE | Gas consumed in a block | 消耗 · Gas <br>PUBLISHER_METADATA |
| context | — | 0 | 8 | STRING | REQUIRED | Hash of context (Base58Check-encoded) | `context` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| cycle | — | 0 | 16 | INTEGER | NULLABLE | Block cycle | `cycle` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| cycle_position | — | 0 | 17 | INTEGER | NULLABLE | Cycle position | cycle · 位置（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| expected_commitment | — | 0 | 20 | BOOLEAN | NULLABLE | Expected commitment | `expected_commitment` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| fitness | — | 0 | 7 | STRING | REPEATED | A sequence of sequences of unsigned bytes, ordered by length and then lexicographically. It represents the claimed fitness of the chain ending in this block | `fitness` 字段（STRING，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| level | — | 0 | 1 | INTEGER | REQUIRED | The height of the block, from the genesis block | 层级 <br>PUBLISHER_METADATA |
| nonce_hash | — | 0 | 12 | STRING | NULLABLE | A commitment to a random number, used to generate entropy on the chain | 随机数或序号 · 哈希值 <br>PUBLISHER_METADATA |
| number_of_operation_groups | — | 0 | 21 | INTEGER | REQUIRED | The number of operation groups in a block | 编号 · 的 · 操作 · groups（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| number_of_operations | — | 0 | 22 | INTEGER | REQUIRED | The number of operations in a block | 编号 · 的 · 操作 <br>PUBLISHER_METADATA |
| operations_hash | — | 0 | 6 | STRING | REQUIRED | The hash of a list of root hashes of Merkle trees of operations. There is one list of operations per validation pass | 操作 · 哈希值 <br>PUBLISHER_METADATA |
| predecessor | — | 0 | 3 | STRING | REQUIRED | The hash of the preceding block | `predecessor` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| proto | — | 0 | 2 | INTEGER | REQUIRED | Number of protocol changes since genesis (mod 256) | `proto` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| protocol | — | 0 | 9 | STRING | REQUIRED | Protocol version | 协议 <br>PUBLISHER_METADATA |
| timestamp | — | 0 | 4 | TIMESTAMP | REQUIRED | The timestamp at which the block is claimed to have been created | 时间戳 <br>PUBLISHER_METADATA |
| validation_pass | — | 0 | 5 | INTEGER | REQUIRED | Number of validation passes (also number of lists of lists of operations) | `validation_pass` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| voting_period | — | 0 | 18 | INTEGER | NULLABLE | Voting period | 投票 · 周期 <br>PUBLISHER_METADATA |
| voting_period_kind | — | 0 | 15 | STRING | NULLABLE | The kind of the voting period | 投票 · 周期 · 种类 <br>PUBLISHER_METADATA |
| voting_period_position | — | 0 | 19 | INTEGER | NULLABLE | Voting period position | 投票 · 周期 · 位置 <br>PUBLISHER_METADATA |

#### delegation_operations

<!-- atlas-table "public-data-finance.crypto_tezos.delegation_operations" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_hash | — | 0 | 3 | STRING | REQUIRED | Block hash | 区块哈希 <br>PUBLISHER_METADATA |
| branch | — | 0 | 4 | STRING | NULLABLE | Branch | 分支 <br>PUBLISHER_METADATA |
| content_index | — | 0 | 9 | INTEGER | REQUIRED | Operation content index | 内容 · 索引 <br>PUBLISHER_METADATA |
| counter | — | 0 | 14 | INTEGER | NULLABLE | 未提供 | 计数器 <br>INFERRED |
| delegate | — | 0 | 12 | STRING | NULLABLE | 未提供 | 受托方 <br>INFERRED |
| fee | — | 0 | 13 | INTEGER | NULLABLE | 未提供 | 手续费 <br>INFERRED |
| gas_limit | — | 0 | 15 | INTEGER | NULLABLE | 未提供 | Gas · 上限 <br>INFERRED |
| internal_operation_index | — | 0 | 10 | INTEGER | NULLABLE | If operation is found in internal operation results, this field contains internal operation index | 内部 · 操作 · 索引 <br>PUBLISHER_METADATA |
| level | — | 0 | 1 | INTEGER | REQUIRED | Block level | 层级 <br>PUBLISHER_METADATA |
| operation_group_index | — | 0 | 7 | INTEGER | REQUIRED | Operation group index | 操作 · 分组 · 索引 <br>PUBLISHER_METADATA |
| operation_hash | — | 0 | 6 | STRING | REQUIRED | Operation hash | 操作 · 哈希值 <br>PUBLISHER_METADATA |
| operation_index | — | 0 | 8 | INTEGER | REQUIRED | Operation index | 操作 · 索引 <br>PUBLISHER_METADATA |
| signature | — | 0 | 5 | STRING | NULLABLE | Operation signature | 签名 <br>PUBLISHER_METADATA |
| source | — | 0 | 11 | STRING | NULLABLE | 未提供 | 来源 <br>INFERRED |
| status | — | 0 | 17 | STRING | NULLABLE | 未提供 | 状态码 <br>INFERRED |
| storage_limit | — | 0 | 16 | INTEGER | NULLABLE | 未提供 | 存储 · 上限 <br>INFERRED |
| timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | Block timestamp | 时间戳 <br>PUBLISHER_METADATA |

#### double_baking_evidence_operations

<!-- atlas-table "public-data-finance.crypto_tezos.double_baking_evidence_operations" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_hash | — | 0 | 3 | STRING | REQUIRED | Block hash | 区块哈希 <br>PUBLISHER_METADATA |
| branch | — | 0 | 4 | STRING | NULLABLE | Branch | 分支 <br>PUBLISHER_METADATA |
| content_index | — | 0 | 9 | INTEGER | REQUIRED | Operation content index | 内容 · 索引 <br>PUBLISHER_METADATA |
| denounced_1_context | — | 0 | 18 | STRING | NULLABLE | 未提供 | 被举报 · 1 · context（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| denounced_1_fitness | — | 0 | 17 | STRING | REPEATED | 未提供 | 被举报 · 1 · fitness（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| denounced_1_level | — | 0 | 11 | INTEGER | NULLABLE | 未提供 | 被举报 · 1 · 层级 <br>INFERRED |
| denounced_1_operations_hash | — | 0 | 16 | STRING | NULLABLE | 未提供 | 被举报 · 1 · 操作 · 哈希值 <br>INFERRED |
| denounced_1_predecessor | — | 0 | 13 | STRING | NULLABLE | 未提供 | 被举报 · 1 · predecessor（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| denounced_1_priority | — | 0 | 19 | INTEGER | NULLABLE | 未提供 | 被举报 · 1 · 优先 <br>INFERRED |
| denounced_1_proof_of_work_nonce | — | 0 | 20 | STRING | NULLABLE | 未提供 | 被举报 · 1 · 证明 · 的 · work · 随机数或序号（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| denounced_1_proto | — | 0 | 12 | INTEGER | NULLABLE | 未提供 | 被举报 · 1 · proto（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| denounced_1_signature | — | 0 | 21 | STRING | NULLABLE | 未提供 | 被举报 · 1 · 签名 <br>INFERRED |
| denounced_1_timestamp | — | 0 | 14 | TIMESTAMP | NULLABLE | 未提供 | 被举报 · 1 · 时间戳 <br>INFERRED |
| denounced_1_validation_pass | — | 0 | 15 | INTEGER | NULLABLE | 未提供 | 被举报 · 1 · validation · pass（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| denounced_2_context | — | 0 | 29 | STRING | NULLABLE | 未提供 | 被举报 · 2 · context（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| denounced_2_fitness | — | 0 | 28 | STRING | REPEATED | 未提供 | 被举报 · 2 · fitness（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| denounced_2_level | — | 0 | 22 | INTEGER | NULLABLE | 未提供 | 被举报 · 2 · 层级 <br>INFERRED |
| denounced_2_operations_hash | — | 0 | 27 | STRING | NULLABLE | 未提供 | 被举报 · 2 · 操作 · 哈希值 <br>INFERRED |
| denounced_2_predecessor | — | 0 | 24 | STRING | NULLABLE | 未提供 | 被举报 · 2 · predecessor（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| denounced_2_priority | — | 0 | 30 | INTEGER | NULLABLE | 未提供 | 被举报 · 2 · 优先 <br>INFERRED |
| denounced_2_proof_of_work_nonce | — | 0 | 31 | STRING | NULLABLE | 未提供 | 被举报 · 2 · 证明 · 的 · work · 随机数或序号（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| denounced_2_proto | — | 0 | 23 | INTEGER | NULLABLE | 未提供 | 被举报 · 2 · proto（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| denounced_2_signature | — | 0 | 32 | STRING | NULLABLE | 未提供 | 被举报 · 2 · 签名 <br>INFERRED |
| denounced_2_timestamp | — | 0 | 25 | TIMESTAMP | NULLABLE | 未提供 | 被举报 · 2 · 时间戳 <br>INFERRED |
| denounced_2_validation_pass | — | 0 | 26 | INTEGER | NULLABLE | 未提供 | 被举报 · 2 · validation · pass（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| internal_operation_index | — | 0 | 10 | INTEGER | NULLABLE | If operation is found in internal operation results, this field contains internal operation index | 内部 · 操作 · 索引 <br>PUBLISHER_METADATA |
| level | — | 0 | 1 | INTEGER | REQUIRED | Block level | 层级 <br>PUBLISHER_METADATA |
| operation_group_index | — | 0 | 7 | INTEGER | REQUIRED | Operation group index | 操作 · 分组 · 索引 <br>PUBLISHER_METADATA |
| operation_hash | — | 0 | 6 | STRING | REQUIRED | Operation hash | 操作 · 哈希值 <br>PUBLISHER_METADATA |
| operation_index | — | 0 | 8 | INTEGER | REQUIRED | Operation index | 操作 · 索引 <br>PUBLISHER_METADATA |
| signature | — | 0 | 5 | STRING | NULLABLE | Operation signature | 签名 <br>PUBLISHER_METADATA |
| timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | Block timestamp | 时间戳 <br>PUBLISHER_METADATA |

#### double_endorsement_evidence_operations

<!-- atlas-table "public-data-finance.crypto_tezos.double_endorsement_evidence_operations" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_hash | — | 0 | 3 | STRING | REQUIRED | Block hash | 区块哈希 <br>PUBLISHER_METADATA |
| branch | — | 0 | 4 | STRING | NULLABLE | Branch | 分支 <br>PUBLISHER_METADATA |
| content_index | — | 0 | 9 | INTEGER | REQUIRED | Operation content index | 内容 · 索引 <br>PUBLISHER_METADATA |
| denounced_1_branch | — | 0 | 11 | STRING | NULLABLE | 未提供 | 被举报 · 1 · 分支 <br>INFERRED |
| denounced_1_level | — | 0 | 13 | INTEGER | NULLABLE | 未提供 | 被举报 · 1 · 层级 <br>INFERRED |
| denounced_1_signature | — | 0 | 12 | STRING | NULLABLE | 未提供 | 被举报 · 1 · 签名 <br>INFERRED |
| denounced_2_branch | — | 0 | 14 | STRING | NULLABLE | 未提供 | 被举报 · 2 · 分支 <br>INFERRED |
| denounced_2_level | — | 0 | 16 | INTEGER | NULLABLE | 未提供 | 被举报 · 2 · 层级 <br>INFERRED |
| denounced_2_signature | — | 0 | 15 | STRING | NULLABLE | 未提供 | 被举报 · 2 · 签名 <br>INFERRED |
| internal_operation_index | — | 0 | 10 | INTEGER | NULLABLE | If operation is found in internal operation results, this field contains internal operation index | 内部 · 操作 · 索引 <br>PUBLISHER_METADATA |
| level | — | 0 | 1 | INTEGER | REQUIRED | Block level | 层级 <br>PUBLISHER_METADATA |
| operation_group_index | — | 0 | 7 | INTEGER | REQUIRED | Operation group index | 操作 · 分组 · 索引 <br>PUBLISHER_METADATA |
| operation_hash | — | 0 | 6 | STRING | REQUIRED | Operation hash | 操作 · 哈希值 <br>PUBLISHER_METADATA |
| operation_index | — | 0 | 8 | INTEGER | REQUIRED | Operation index | 操作 · 索引 <br>PUBLISHER_METADATA |
| signature | — | 0 | 5 | STRING | NULLABLE | Operation signature | 签名 <br>PUBLISHER_METADATA |
| timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | Block timestamp | 时间戳 <br>PUBLISHER_METADATA |

#### double_preendorsement_evidence_operations

<!-- atlas-table "public-data-finance.crypto_tezos.double_preendorsement_evidence_operations" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_hash | — | 0 | 3 | STRING | REQUIRED | Block hash | 区块哈希 <br>PUBLISHER_METADATA |
| branch | — | 0 | 4 | STRING | NULLABLE | Branch | 分支 <br>PUBLISHER_METADATA |
| content_index | — | 0 | 9 | INTEGER | REQUIRED | Operation content index | 内容 · 索引 <br>PUBLISHER_METADATA |
| denounced_1_branch | — | 0 | 11 | STRING | NULLABLE | 未提供 | 被举报 · 1 · 分支 <br>INFERRED |
| denounced_1_level | — | 0 | 13 | INTEGER | NULLABLE | 未提供 | 被举报 · 1 · 层级 <br>INFERRED |
| denounced_1_signature | — | 0 | 12 | STRING | NULLABLE | 未提供 | 被举报 · 1 · 签名 <br>INFERRED |
| denounced_2_branch | — | 0 | 14 | STRING | NULLABLE | 未提供 | 被举报 · 2 · 分支 <br>INFERRED |
| denounced_2_level | — | 0 | 16 | INTEGER | NULLABLE | 未提供 | 被举报 · 2 · 层级 <br>INFERRED |
| denounced_2_signature | — | 0 | 15 | STRING | NULLABLE | 未提供 | 被举报 · 2 · 签名 <br>INFERRED |
| internal_operation_index | — | 0 | 10 | INTEGER | NULLABLE | If operation is found in internal operation results, this field contains internal operation index | 内部 · 操作 · 索引 <br>PUBLISHER_METADATA |
| level | — | 0 | 1 | INTEGER | REQUIRED | Block level | 层级 <br>PUBLISHER_METADATA |
| operation_group_index | — | 0 | 7 | INTEGER | REQUIRED | Operation group index | 操作 · 分组 · 索引 <br>PUBLISHER_METADATA |
| operation_hash | — | 0 | 6 | STRING | REQUIRED | Operation hash | 操作 · 哈希值 <br>PUBLISHER_METADATA |
| operation_index | — | 0 | 8 | INTEGER | REQUIRED | Operation index | 操作 · 索引 <br>PUBLISHER_METADATA |
| signature | — | 0 | 5 | STRING | NULLABLE | Operation signature | 签名 <br>PUBLISHER_METADATA |
| timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | Block timestamp | 时间戳 <br>PUBLISHER_METADATA |

#### endorsement_operations

<!-- atlas-table "public-data-finance.crypto_tezos.endorsement_operations" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_hash | — | 0 | 3 | STRING | REQUIRED | Block hash | 区块哈希 <br>PUBLISHER_METADATA |
| branch | — | 0 | 4 | STRING | NULLABLE | Branch | 分支 <br>PUBLISHER_METADATA |
| content_index | — | 0 | 9 | INTEGER | REQUIRED | Operation content index | 内容 · 索引 <br>PUBLISHER_METADATA |
| delegate | — | 0 | 11 | STRING | NULLABLE | 未提供 | 受托方 <br>INFERRED |
| internal_operation_index | — | 0 | 10 | INTEGER | NULLABLE | If operation is found in internal operation results, this field contains internal operation index | 内部 · 操作 · 索引 <br>PUBLISHER_METADATA |
| level | — | 0 | 1 | INTEGER | REQUIRED | Block level | 层级 <br>PUBLISHER_METADATA |
| operation_group_index | — | 0 | 7 | INTEGER | REQUIRED | Operation group index | 操作 · 分组 · 索引 <br>PUBLISHER_METADATA |
| operation_hash | — | 0 | 6 | STRING | REQUIRED | Operation hash | 操作 · 哈希值 <br>PUBLISHER_METADATA |
| operation_index | — | 0 | 8 | INTEGER | REQUIRED | Operation index | 操作 · 索引 <br>PUBLISHER_METADATA |
| public_key | — | 0 | 12 | STRING | NULLABLE | 未提供 | 公开 · 键 <br>INFERRED |
| signature | — | 0 | 5 | STRING | NULLABLE | Operation signature | 签名 <br>PUBLISHER_METADATA |
| slots | — | 0 | 13 | INTEGER | REPEATED | 未提供 | `slots` 字段（INTEGER，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | Block timestamp | 时间戳 <br>PUBLISHER_METADATA |

#### endorsement_with_slot_operations

<!-- atlas-table "public-data-finance.crypto_tezos.endorsement_with_slot_operations" -->

`TABLE` · 粒度 包含 slot 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_hash | — | 0 | 3 | STRING | REQUIRED | Block hash | 区块哈希 <br>PUBLISHER_METADATA |
| branch | — | 0 | 4 | STRING | NULLABLE | Branch | 分支 <br>PUBLISHER_METADATA |
| content_index | — | 0 | 9 | INTEGER | REQUIRED | Operation content index | 内容 · 索引 <br>PUBLISHER_METADATA |
| delegate | — | 0 | 11 | STRING | NULLABLE | 未提供 | 受托方 <br>INFERRED |
| endorsement_branch | — | 0 | 12 | STRING | NULLABLE | 未提供 | endorsement · 分支（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| endorsement_signature | — | 0 | 13 | STRING | NULLABLE | 未提供 | endorsement · 签名（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| internal_operation_index | — | 0 | 10 | INTEGER | NULLABLE | If operation is found in internal operation results, this field contains internal operation index | 内部 · 操作 · 索引 <br>PUBLISHER_METADATA |
| level | — | 0 | 1 | INTEGER | REQUIRED | Block level | 层级 <br>PUBLISHER_METADATA |
| operation_group_index | — | 0 | 7 | INTEGER | REQUIRED | Operation group index | 操作 · 分组 · 索引 <br>PUBLISHER_METADATA |
| operation_hash | — | 0 | 6 | STRING | REQUIRED | Operation hash | 操作 · 哈希值 <br>PUBLISHER_METADATA |
| operation_index | — | 0 | 8 | INTEGER | REQUIRED | Operation index | 操作 · 索引 <br>PUBLISHER_METADATA |
| operations_kind | — | 0 | 14 | STRING | NULLABLE | 未提供 | 操作 · 种类 <br>INFERRED |
| operations_level | — | 0 | 15 | INTEGER | NULLABLE | 未提供 | 操作 · 层级 <br>INFERRED |
| signature | — | 0 | 5 | STRING | NULLABLE | Operation signature | 签名 <br>PUBLISHER_METADATA |
| slot | — | 0 | 16 | INTEGER | NULLABLE | 未提供 | 槽位 <br>INFERRED |
| slots | — | 0 | 17 | INTEGER | REPEATED | 未提供 | `slots` 字段（INTEGER，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | Block timestamp | 时间戳 <br>PUBLISHER_METADATA |

#### increase_paid_storage_operations

<!-- atlas-table "public-data-finance.crypto_tezos.increase_paid_storage_operations" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_hash | — | 0 | 3 | STRING | REQUIRED | Block hash | 区块哈希 <br>PUBLISHER_METADATA |
| branch | — | 0 | 4 | STRING | NULLABLE | Branch | 分支 <br>PUBLISHER_METADATA |
| consumed_milligas | — | 0 | 18 | INTEGER | NULLABLE | 未提供 | 消耗 · milligas（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| content_index | — | 0 | 9 | INTEGER | REQUIRED | Operation content index | 内容 · 索引 <br>PUBLISHER_METADATA |
| counter | — | 0 | 14 | INTEGER | NULLABLE | 未提供 | 计数器 <br>INFERRED |
| fee | — | 0 | 12 | INTEGER | NULLABLE | 未提供 | 手续费 <br>INFERRED |
| gas_limit | — | 0 | 15 | INTEGER | NULLABLE | 未提供 | Gas · 上限 <br>INFERRED |
| internal_operation_index | — | 0 | 10 | INTEGER | NULLABLE | If operation is found in internal operation results, this field contains internal operation index | 内部 · 操作 · 索引 <br>PUBLISHER_METADATA |
| level | — | 0 | 1 | INTEGER | REQUIRED | Block level | 层级 <br>PUBLISHER_METADATA |
| limit | — | 0 | 13 | INTEGER | NULLABLE | 未提供 | 上限 <br>INFERRED |
| operation_group_index | — | 0 | 7 | INTEGER | REQUIRED | Operation group index | 操作 · 分组 · 索引 <br>PUBLISHER_METADATA |
| operation_hash | — | 0 | 6 | STRING | REQUIRED | Operation hash | 操作 · 哈希值 <br>PUBLISHER_METADATA |
| operation_index | — | 0 | 8 | INTEGER | REQUIRED | Operation index | 操作 · 索引 <br>PUBLISHER_METADATA |
| signature | — | 0 | 5 | STRING | NULLABLE | Operation signature | 签名 <br>PUBLISHER_METADATA |
| source | — | 0 | 11 | STRING | NULLABLE | 未提供 | 来源 <br>INFERRED |
| status | — | 0 | 17 | STRING | NULLABLE | 未提供 | 状态码 <br>INFERRED |
| storage_limit | — | 0 | 16 | INTEGER | NULLABLE | 未提供 | 存储 · 上限 <br>INFERRED |
| timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | Block timestamp | 时间戳 <br>PUBLISHER_METADATA |

#### migrations

<!-- atlas-table "public-data-finance.crypto_tezos.migrations" -->

`TABLE` · 粒度 包含 address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 5 | STRING | NULLABLE | The address that was changed in the migration | 地址 <br>PUBLISHER_METADATA |
| balance_change | — | 0 | 6 | INTEGER | NULLABLE | Balance change | 余额 · 变动 <br>PUBLISHER_METADATA |
| block_hash | — | 0 | 3 | STRING | NULLABLE | Block hash where migration happened | 区块哈希 <br>PUBLISHER_METADATA |
| kind | — | 0 | 4 | STRING | NULLABLE | The kind of migration | 种类 <br>PUBLISHER_METADATA |
| level | — | 0 | 1 | INTEGER | NULLABLE | Block level where migration happened | 层级 <br>PUBLISHER_METADATA |
| timestamp | — | 0 | 2 | TIMESTAMP | NULLABLE | Block timestamp where migration happened | 时间戳 <br>PUBLISHER_METADATA |

#### operations

<!-- atlas-table "public-data-finance.crypto_tezos.operations" -->

`VIEW` · 粒度 操作记录（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_hash | — | 0 | 3 | STRING | NULLABLE | 未提供 | 区块哈希 <br>INFERRED |
| branch | — | 0 | 4 | STRING | NULLABLE | 未提供 | 分支 <br>INFERRED |
| content_index | — | 0 | 9 | INTEGER | NULLABLE | 未提供 | 内容 · 索引 <br>INFERRED |
| internal_operation_index | — | 0 | 10 | INTEGER | NULLABLE | 未提供 | 内部 · 操作 · 索引 <br>INFERRED |
| level | — | 0 | 1 | INTEGER | NULLABLE | 未提供 | 层级 <br>INFERRED |
| operation_group_index | — | 0 | 7 | INTEGER | NULLABLE | 未提供 | 操作 · 分组 · 索引 <br>INFERRED |
| operation_hash | — | 0 | 6 | STRING | NULLABLE | 未提供 | 操作 · 哈希值 <br>INFERRED |
| operation_index | — | 0 | 8 | INTEGER | NULLABLE | 未提供 | 操作 · 索引 <br>INFERRED |
| operation_kind | — | 0 | 11 | STRING | NULLABLE | 未提供 | 操作 · 种类 <br>INFERRED |
| signature | — | 0 | 5 | STRING | NULLABLE | 未提供 | 签名 <br>INFERRED |
| timestamp | — | 0 | 2 | TIMESTAMP | NULLABLE | 未提供 | 时间戳 <br>INFERRED |

#### origination_operations

<!-- atlas-table "public-data-finance.crypto_tezos.origination_operations" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| balance | — | 0 | 19 | INTEGER | NULLABLE | 未提供 | 余额 <br>INFERRED |
| block_hash | — | 0 | 3 | STRING | REQUIRED | Block hash | 区块哈希 <br>PUBLISHER_METADATA |
| branch | — | 0 | 4 | STRING | NULLABLE | Branch | 分支 <br>PUBLISHER_METADATA |
| content_index | — | 0 | 9 | INTEGER | REQUIRED | Operation content index | 内容 · 索引 <br>PUBLISHER_METADATA |
| counter | — | 0 | 15 | INTEGER | NULLABLE | 未提供 | 计数器 <br>INFERRED |
| delegate | — | 0 | 12 | STRING | NULLABLE | 未提供 | 受托方 <br>INFERRED |
| fee | — | 0 | 14 | INTEGER | NULLABLE | 未提供 | 手续费 <br>INFERRED |
| gas_limit | — | 0 | 16 | INTEGER | NULLABLE | 未提供 | Gas · 上限 <br>INFERRED |
| internal_operation_index | — | 0 | 10 | INTEGER | NULLABLE | If operation is found in internal operation results, this field contains internal operation index | 内部 · 操作 · 索引 <br>PUBLISHER_METADATA |
| level | — | 0 | 1 | INTEGER | REQUIRED | Block level | 层级 <br>PUBLISHER_METADATA |
| manager_public_key | — | 0 | 13 | STRING | NULLABLE | 未提供 | manager · 公开 · 键（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| operation_group_index | — | 0 | 7 | INTEGER | REQUIRED | Operation group index | 操作 · 分组 · 索引 <br>PUBLISHER_METADATA |
| operation_hash | — | 0 | 6 | STRING | REQUIRED | Operation hash | 操作 · 哈希值 <br>PUBLISHER_METADATA |
| operation_index | — | 0 | 8 | INTEGER | REQUIRED | Operation index | 操作 · 索引 <br>PUBLISHER_METADATA |
| originated_contracts | — | 0 | 21 | STRING | REPEATED | 未提供 | `originated_contracts` 字段（STRING，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| script | — | 0 | 20 | STRING | NULLABLE | 未提供 | 脚本 <br>INFERRED |
| signature | — | 0 | 5 | STRING | NULLABLE | Operation signature | 签名 <br>PUBLISHER_METADATA |
| source | — | 0 | 11 | STRING | NULLABLE | 未提供 | 来源 <br>INFERRED |
| status | — | 0 | 18 | STRING | NULLABLE | 未提供 | 状态码 <br>INFERRED |
| storage_limit | — | 0 | 17 | INTEGER | NULLABLE | 未提供 | 存储 · 上限 <br>INFERRED |
| timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | Block timestamp | 时间戳 <br>PUBLISHER_METADATA |

#### preendorsement_operations

<!-- atlas-table "public-data-finance.crypto_tezos.preendorsement_operations" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_hash | — | 0 | 3 | STRING | REQUIRED | Block hash | 区块哈希 <br>PUBLISHER_METADATA |
| branch | — | 0 | 4 | STRING | NULLABLE | Branch | 分支 <br>PUBLISHER_METADATA |
| content_index | — | 0 | 9 | INTEGER | REQUIRED | Operation content index | 内容 · 索引 <br>PUBLISHER_METADATA |
| delegate | — | 0 | 11 | STRING | NULLABLE | 未提供 | 受托方 <br>INFERRED |
| internal_operation_index | — | 0 | 10 | INTEGER | NULLABLE | If operation is found in internal operation results, this field contains internal operation index | 内部 · 操作 · 索引 <br>PUBLISHER_METADATA |
| level | — | 0 | 1 | INTEGER | REQUIRED | Block level | 层级 <br>PUBLISHER_METADATA |
| operation_group_index | — | 0 | 7 | INTEGER | REQUIRED | Operation group index | 操作 · 分组 · 索引 <br>PUBLISHER_METADATA |
| operation_hash | — | 0 | 6 | STRING | REQUIRED | Operation hash | 操作 · 哈希值 <br>PUBLISHER_METADATA |
| operation_index | — | 0 | 8 | INTEGER | REQUIRED | Operation index | 操作 · 索引 <br>PUBLISHER_METADATA |
| public_key | — | 0 | 12 | STRING | NULLABLE | 未提供 | 公开 · 键 <br>INFERRED |
| signature | — | 0 | 5 | STRING | NULLABLE | Operation signature | 签名 <br>PUBLISHER_METADATA |
| slots | — | 0 | 13 | INTEGER | REPEATED | 未提供 | `slots` 字段（INTEGER，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | Block timestamp | 时间戳 <br>PUBLISHER_METADATA |

#### proposals_operations

<!-- atlas-table "public-data-finance.crypto_tezos.proposals_operations" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_hash | — | 0 | 3 | STRING | REQUIRED | Block hash | 区块哈希 <br>PUBLISHER_METADATA |
| branch | — | 0 | 4 | STRING | NULLABLE | Branch | 分支 <br>PUBLISHER_METADATA |
| content_index | — | 0 | 9 | INTEGER | REQUIRED | Operation content index | 内容 · 索引 <br>PUBLISHER_METADATA |
| internal_operation_index | — | 0 | 10 | INTEGER | NULLABLE | If operation is found in internal operation results, this field contains internal operation index | 内部 · 操作 · 索引 <br>PUBLISHER_METADATA |
| level | — | 0 | 1 | INTEGER | REQUIRED | Block level | 层级 <br>PUBLISHER_METADATA |
| operation_group_index | — | 0 | 7 | INTEGER | REQUIRED | Operation group index | 操作 · 分组 · 索引 <br>PUBLISHER_METADATA |
| operation_hash | — | 0 | 6 | STRING | REQUIRED | Operation hash | 操作 · 哈希值 <br>PUBLISHER_METADATA |
| operation_index | — | 0 | 8 | INTEGER | REQUIRED | Operation index | 操作 · 索引 <br>PUBLISHER_METADATA |
| period | — | 0 | 13 | INTEGER | NULLABLE | 未提供 | 周期 <br>INFERRED |
| proposals | — | 0 | 12 | STRING | REPEATED | 未提供 | `proposals` 字段（STRING，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| signature | — | 0 | 5 | STRING | NULLABLE | Operation signature | 签名 <br>PUBLISHER_METADATA |
| source | — | 0 | 11 | STRING | NULLABLE | 未提供 | 来源 <br>INFERRED |
| timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | Block timestamp | 时间戳 <br>PUBLISHER_METADATA |

#### register_global_constant_operations

<!-- atlas-table "public-data-finance.crypto_tezos.register_global_constant_operations" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| amount | — | 0 | 14 | INTEGER | NULLABLE | 未提供 | 金额 <br>INFERRED |
| block_hash | — | 0 | 3 | STRING | REQUIRED | Block hash | 区块哈希 <br>PUBLISHER_METADATA |
| branch | — | 0 | 4 | STRING | NULLABLE | Branch | 分支 <br>PUBLISHER_METADATA |
| consumed_gas | — | 0 | 19 | INTEGER | NULLABLE | 未提供 | 消耗 · Gas <br>INFERRED |
| content_index | — | 0 | 9 | INTEGER | REQUIRED | Operation content index | 内容 · 索引 <br>PUBLISHER_METADATA |
| counter | — | 0 | 15 | INTEGER | NULLABLE | 未提供 | 计数器 <br>INFERRED |
| destination | — | 0 | 12 | STRING | NULLABLE | 未提供 | 目标 <br>INFERRED |
| fee | — | 0 | 13 | INTEGER | NULLABLE | 未提供 | 手续费 <br>INFERRED |
| gas_limit | — | 0 | 16 | INTEGER | NULLABLE | 未提供 | Gas · 上限 <br>INFERRED |
| internal_operation_index | — | 0 | 10 | INTEGER | NULLABLE | If operation is found in internal operation results, this field contains internal operation index | 内部 · 操作 · 索引 <br>PUBLISHER_METADATA |
| level | — | 0 | 1 | INTEGER | REQUIRED | Block level | 层级 <br>PUBLISHER_METADATA |
| operation_group_index | — | 0 | 7 | INTEGER | REQUIRED | Operation group index | 操作 · 分组 · 索引 <br>PUBLISHER_METADATA |
| operation_hash | — | 0 | 6 | STRING | REQUIRED | Operation hash | 操作 · 哈希值 <br>PUBLISHER_METADATA |
| operation_index | — | 0 | 8 | INTEGER | REQUIRED | Operation index | 操作 · 索引 <br>PUBLISHER_METADATA |
| signature | — | 0 | 5 | STRING | NULLABLE | Operation signature | 签名 <br>PUBLISHER_METADATA |
| source | — | 0 | 11 | STRING | NULLABLE | 未提供 | 来源 <br>INFERRED |
| status | — | 0 | 18 | STRING | NULLABLE | 未提供 | 状态码 <br>INFERRED |
| storage_limit | — | 0 | 17 | INTEGER | NULLABLE | 未提供 | 存储 · 上限 <br>INFERRED |
| storage_size | — | 0 | 20 | INTEGER | NULLABLE | 未提供 | 存储 · 大小 <br>INFERRED |
| timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | Block timestamp | 时间戳 <br>PUBLISHER_METADATA |
| value | — | 0 | 21 | STRING | NULLABLE | 未提供 | 值 <br>INFERRED |

#### reveal_operations

<!-- atlas-table "public-data-finance.crypto_tezos.reveal_operations" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_hash | — | 0 | 3 | STRING | REQUIRED | Block hash | 区块哈希 <br>PUBLISHER_METADATA |
| branch | — | 0 | 4 | STRING | NULLABLE | Branch | 分支 <br>PUBLISHER_METADATA |
| content_index | — | 0 | 9 | INTEGER | REQUIRED | Operation content index | 内容 · 索引 <br>PUBLISHER_METADATA |
| counter | — | 0 | 14 | INTEGER | NULLABLE | 未提供 | 计数器 <br>INFERRED |
| fee | — | 0 | 13 | INTEGER | NULLABLE | 未提供 | 手续费 <br>INFERRED |
| gas_limit | — | 0 | 15 | INTEGER | NULLABLE | 未提供 | Gas · 上限 <br>INFERRED |
| internal_operation_index | — | 0 | 10 | INTEGER | NULLABLE | If operation is found in internal operation results, this field contains internal operation index | 内部 · 操作 · 索引 <br>PUBLISHER_METADATA |
| level | — | 0 | 1 | INTEGER | REQUIRED | Block level | 层级 <br>PUBLISHER_METADATA |
| operation_group_index | — | 0 | 7 | INTEGER | REQUIRED | Operation group index | 操作 · 分组 · 索引 <br>PUBLISHER_METADATA |
| operation_hash | — | 0 | 6 | STRING | REQUIRED | Operation hash | 操作 · 哈希值 <br>PUBLISHER_METADATA |
| operation_index | — | 0 | 8 | INTEGER | REQUIRED | Operation index | 操作 · 索引 <br>PUBLISHER_METADATA |
| public_key | — | 0 | 12 | STRING | NULLABLE | 未提供 | 公开 · 键 <br>INFERRED |
| signature | — | 0 | 5 | STRING | NULLABLE | Operation signature | 签名 <br>PUBLISHER_METADATA |
| source | — | 0 | 11 | STRING | NULLABLE | 未提供 | 来源 <br>INFERRED |
| status | — | 0 | 17 | STRING | NULLABLE | 未提供 | 状态码 <br>INFERRED |
| storage_limit | — | 0 | 16 | INTEGER | NULLABLE | 未提供 | 存储 · 上限 <br>INFERRED |
| timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | Block timestamp | 时间戳 <br>PUBLISHER_METADATA |

#### seed_nonce_revelation_operations

<!-- atlas-table "public-data-finance.crypto_tezos.seed_nonce_revelation_operations" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_hash | — | 0 | 3 | STRING | REQUIRED | Block hash | 区块哈希 <br>PUBLISHER_METADATA |
| branch | — | 0 | 4 | STRING | NULLABLE | Branch | 分支 <br>PUBLISHER_METADATA |
| content_index | — | 0 | 9 | INTEGER | REQUIRED | Operation content index | 内容 · 索引 <br>PUBLISHER_METADATA |
| internal_operation_index | — | 0 | 10 | INTEGER | NULLABLE | If operation is found in internal operation results, this field contains internal operation index | 内部 · 操作 · 索引 <br>PUBLISHER_METADATA |
| level | — | 0 | 1 | INTEGER | REQUIRED | Block level | 层级 <br>PUBLISHER_METADATA |
| nonce | — | 0 | 11 | STRING | NULLABLE | 未提供 | 随机数或序号 <br>INFERRED |
| operation_group_index | — | 0 | 7 | INTEGER | REQUIRED | Operation group index | 操作 · 分组 · 索引 <br>PUBLISHER_METADATA |
| operation_hash | — | 0 | 6 | STRING | REQUIRED | Operation hash | 操作 · 哈希值 <br>PUBLISHER_METADATA |
| operation_index | — | 0 | 8 | INTEGER | REQUIRED | Operation index | 操作 · 索引 <br>PUBLISHER_METADATA |
| signature | — | 0 | 5 | STRING | NULLABLE | Operation signature | 签名 <br>PUBLISHER_METADATA |
| timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | Block timestamp | 时间戳 <br>PUBLISHER_METADATA |

#### set_deposits_limit_operations

<!-- atlas-table "public-data-finance.crypto_tezos.set_deposits_limit_operations" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_hash | — | 0 | 3 | STRING | REQUIRED | Block hash | 区块哈希 <br>PUBLISHER_METADATA |
| branch | — | 0 | 4 | STRING | NULLABLE | Branch | 分支 <br>PUBLISHER_METADATA |
| consumed_gas | — | 0 | 18 | INTEGER | NULLABLE | 未提供 | 消耗 · Gas <br>INFERRED |
| content_index | — | 0 | 9 | INTEGER | REQUIRED | Operation content index | 内容 · 索引 <br>PUBLISHER_METADATA |
| counter | — | 0 | 14 | INTEGER | NULLABLE | 未提供 | 计数器 <br>INFERRED |
| fee | — | 0 | 12 | INTEGER | NULLABLE | 未提供 | 手续费 <br>INFERRED |
| gas_limit | — | 0 | 15 | INTEGER | NULLABLE | 未提供 | Gas · 上限 <br>INFERRED |
| internal_operation_index | — | 0 | 10 | INTEGER | NULLABLE | If operation is found in internal operation results, this field contains internal operation index | 内部 · 操作 · 索引 <br>PUBLISHER_METADATA |
| level | — | 0 | 1 | INTEGER | REQUIRED | Block level | 层级 <br>PUBLISHER_METADATA |
| limit | — | 0 | 13 | INTEGER | NULLABLE | 未提供 | 上限 <br>INFERRED |
| operation_group_index | — | 0 | 7 | INTEGER | REQUIRED | Operation group index | 操作 · 分组 · 索引 <br>PUBLISHER_METADATA |
| operation_hash | — | 0 | 6 | STRING | REQUIRED | Operation hash | 操作 · 哈希值 <br>PUBLISHER_METADATA |
| operation_index | — | 0 | 8 | INTEGER | REQUIRED | Operation index | 操作 · 索引 <br>PUBLISHER_METADATA |
| signature | — | 0 | 5 | STRING | NULLABLE | Operation signature | 签名 <br>PUBLISHER_METADATA |
| source | — | 0 | 11 | STRING | NULLABLE | 未提供 | 来源 <br>INFERRED |
| status | — | 0 | 17 | STRING | NULLABLE | 未提供 | 状态码 <br>INFERRED |
| storage_limit | — | 0 | 16 | INTEGER | NULLABLE | 未提供 | 存储 · 上限 <br>INFERRED |
| timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | Block timestamp | 时间戳 <br>PUBLISHER_METADATA |

#### transaction_operations

<!-- atlas-table "public-data-finance.crypto_tezos.transaction_operations" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| amount | — | 0 | 14 | INTEGER | NULLABLE | 未提供 | 金额 <br>INFERRED |
| block_hash | — | 0 | 3 | STRING | REQUIRED | Block hash | 区块哈希 <br>PUBLISHER_METADATA |
| branch | — | 0 | 4 | STRING | NULLABLE | Branch | 分支 <br>PUBLISHER_METADATA |
| consumed_gas | — | 0 | 19 | INTEGER | NULLABLE | 未提供 | 消耗 · Gas <br>INFERRED |
| content_index | — | 0 | 9 | INTEGER | REQUIRED | Operation content index | 内容 · 索引 <br>PUBLISHER_METADATA |
| counter | — | 0 | 15 | INTEGER | NULLABLE | 未提供 | 计数器 <br>INFERRED |
| destination | — | 0 | 12 | STRING | NULLABLE | 未提供 | 目标 <br>INFERRED |
| fee | — | 0 | 13 | INTEGER | NULLABLE | 未提供 | 手续费 <br>INFERRED |
| gas_limit | — | 0 | 16 | INTEGER | NULLABLE | 未提供 | Gas · 上限 <br>INFERRED |
| internal_operation_index | — | 0 | 10 | INTEGER | NULLABLE | If operation is found in internal operation results, this field contains internal operation index | 内部 · 操作 · 索引 <br>PUBLISHER_METADATA |
| level | — | 0 | 1 | INTEGER | REQUIRED | Block level | 层级 <br>PUBLISHER_METADATA |
| operation_group_index | — | 0 | 7 | INTEGER | REQUIRED | Operation group index | 操作 · 分组 · 索引 <br>PUBLISHER_METADATA |
| operation_hash | — | 0 | 6 | STRING | REQUIRED | Operation hash | 操作 · 哈希值 <br>PUBLISHER_METADATA |
| operation_index | — | 0 | 8 | INTEGER | REQUIRED | Operation index | 操作 · 索引 <br>PUBLISHER_METADATA |
| parameters | — | 0 | 21 | STRING | NULLABLE | 未提供 | `parameters` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| signature | — | 0 | 5 | STRING | NULLABLE | Operation signature | 签名 <br>PUBLISHER_METADATA |
| source | — | 0 | 11 | STRING | NULLABLE | 未提供 | 来源 <br>INFERRED |
| status | — | 0 | 18 | STRING | NULLABLE | 未提供 | 状态码 <br>INFERRED |
| storage_limit | — | 0 | 17 | INTEGER | NULLABLE | 未提供 | 存储 · 上限 <br>INFERRED |
| storage_size | — | 0 | 20 | INTEGER | NULLABLE | 未提供 | 存储 · 大小 <br>INFERRED |
| timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | Block timestamp | 时间戳 <br>PUBLISHER_METADATA |

## 同链版本与跨链对照

- **bigquery-public-data.crypto_tezos** ↔ **public-data-finance.crypto_tezos**。仅左 —，仅右 `increase_paid_storage_operations`, `operations`，同名结构有变 —，物理设计有变 —。

## 已知限制

中文说明为 Atlas 术语解释。业务含义待核验的字段保留 API 类型与模式。同名字段可能具有不同业务语义。逻辑关联未用链上数据验证唯一性、引用完整性或基数。
