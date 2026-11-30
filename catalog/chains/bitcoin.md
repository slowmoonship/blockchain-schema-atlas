# Bitcoin · BigQuery 数据字典

快照 UTC **2026-11-26-review**。

架构标签 Bitcoin-like、UTXO。Atlas 研究分类；支持重叠；所覆盖网络与数据范围见 dwd_datasets。

[返回全局目录](../index.md) · [分析口径](../data_dictionary.md)

## 数据集与表

### bigquery-public-data.bitcoin_blockchain

<!-- atlas-dataset bigquery-public-data.bitcoin_blockchain 2 22 49 -->

**Mainnet / mainnet** · GOOGLE_CATALOG · MIGRATED_LEGACY · ACCESSIBLE

采集于 2026-11-26T11:46:50+00:00。位置 US。覆盖范围 —。

用途与来源说明 Data Updated On : 2019-08-12<br>****NOTE: This dataset has been migrated to `bigquery-public-data.crypto_bitcoin`. Updates to the data are being sent to the new version of this dataset, whose schema is better aligned with our other cryptocurrency offerings. <br><br>This version of the data is no longer being updated and will be removed within the next 15 days.。 [发现来源](https://cloud.google.com/blog/topics/public-datasets/bitcoin-in-bigquery-blockchain-analytics-on-public-data)

分类依据 发现来源中的链名称与数据集标识对照；Atlas 架构分类；侧链或执行子网按已采集范围标注；BigQuery 原始说明明确给出迁移；公开目录上下文与数据集命名；未单列网络的链历史数据默认主网；Google 公共目录所有者；维护方未独立确认。

[逻辑 ER 图源](../../diagrams/er/bigquery-public-data.bitcoin_blockchain.mmd) · 已采集 2 表、49 字段路径。

#### blocks

<!-- atlas-table "bigquery-public-data.bitcoin_blockchain.blocks" -->

`TABLE` · 粒度 区块（按表名语义推定，未验证唯一键）。

原始表说明 ****NOTE: This dataset has been migrated to `bigquery-public-data.crypto_bitcoin`. Updates to the data are being sent to the new version of this dataset, whose schema is better aligned with our other cryptocurrency offerings. <br><br>This version of the data is no longer being updated and will be removed within the next 15 days.。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_id | — | 0 | 1 | STRING | NULLABLE | 未提供 | 区块 · 标识 <br>INFERRED |
| difficultyTarget | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 难度 · 目标 <br>INFERRED |
| merkle_root | — | 0 | 3 | STRING | NULLABLE | 未提供 | 默克尔树根 <br>INFERRED |
| nonce | — | 0 | 6 | INTEGER | NULLABLE | 未提供 | 随机数或序号 <br>INFERRED |
| previous_block | — | 0 | 2 | STRING | NULLABLE | 未提供 | 前一项 · 区块 <br>INFERRED |
| row_number | — | 0 | 11 | INTEGER | NULLABLE | 未提供 | row · 编号（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| timestamp | — | 0 | 4 | INTEGER | NULLABLE | 未提供 | 时间戳 <br>INFERRED |
| transactions | — | 0 | 10 | RECORD | REPEATED | 未提供 | 交易 <br>INFERRED |
| transactions.inputs | transactions | 1 | 2 | RECORD | REPEATED | 未提供 | 输入项 <br>INFERRED |
| transactions.inputs.input_pubkey_base58 | transactions.inputs | 2 | 5 | STRING | NULLABLE | 未提供 | 输入 · 公钥 · base58（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| transactions.inputs.input_pubkey_base58_error | transactions.inputs | 2 | 6 | STRING | NULLABLE | 未提供 | 输入 · 公钥 · base58 · 错误（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| transactions.inputs.input_script_bytes | transactions.inputs | 2 | 1 | BYTES | NULLABLE | 未提供 | 输入 · 脚本 · 字节 <br>INFERRED |
| transactions.inputs.input_script_string | transactions.inputs | 2 | 2 | STRING | NULLABLE | 未提供 | 输入 · 脚本 · 字符串 <br>INFERRED |
| transactions.inputs.input_script_string_error | transactions.inputs | 2 | 3 | STRING | NULLABLE | 未提供 | 输入 · 脚本 · 字符串 · 错误 <br>INFERRED |
| transactions.inputs.input_sequence_number | transactions.inputs | 2 | 4 | INTEGER | NULLABLE | 未提供 | 输入 · 序号 · 编号 <br>INFERRED |
| transactions.outputs | transactions | 1 | 3 | RECORD | REPEATED | 未提供 | 输出项 <br>INFERRED |
| transactions.outputs.output_pubkey_base58 | transactions.outputs | 2 | 5 | STRING | NULLABLE | 未提供 | 输出 · 公钥 · base58（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| transactions.outputs.output_pubkey_base58_error | transactions.outputs | 2 | 6 | STRING | NULLABLE | 未提供 | 输出 · 公钥 · base58 · 错误（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| transactions.outputs.output_satoshis | transactions.outputs | 2 | 1 | INTEGER | NULLABLE | 未提供 | 输出 · satoshis（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| transactions.outputs.output_script_bytes | transactions.outputs | 2 | 2 | BYTES | NULLABLE | 未提供 | 输出 · 脚本 · 字节 <br>INFERRED |
| transactions.outputs.output_script_string | transactions.outputs | 2 | 3 | STRING | NULLABLE | 未提供 | 输出 · 脚本 · 字符串 <br>INFERRED |
| transactions.outputs.output_script_string_error | transactions.outputs | 2 | 4 | STRING | NULLABLE | 未提供 | 输出 · 脚本 · 字符串 · 错误 <br>INFERRED |
| transactions.transaction_id | transactions | 1 | 1 | STRING | NULLABLE | 未提供 | 交易 · 标识 <br>INFERRED |
| version | — | 0 | 7 | INTEGER | NULLABLE | 未提供 | 版本 <br>INFERRED |
| work_error | — | 0 | 9 | STRING | NULLABLE | 未提供 | work · 错误（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| work_terahash | — | 0 | 8 | INTEGER | NULLABLE | 未提供 | `work_terahash` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |

#### transactions

<!-- atlas-table "bigquery-public-data.bitcoin_blockchain.transactions" -->

`TABLE` · 粒度 交易（按表名语义推定，未验证唯一键）。

原始表说明 ****NOTE: This dataset has been migrated to `bigquery-public-data.crypto_bitcoin`. Updates to the data are being sent to the new version of this dataset, whose schema is better aligned with our other cryptocurrency offerings. <br><br>This version of the data is no longer being updated and will be removed within the next 15 days.。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_id | — | 0 | 5 | STRING | NULLABLE | 未提供 | 区块 · 标识 <br>INFERRED |
| inputs | — | 0 | 3 | RECORD | REPEATED | 未提供 | 输入项 <br>INFERRED |
| inputs.input_pubkey_base58 | inputs | 1 | 5 | STRING | NULLABLE | 未提供 | 输入 · 公钥 · base58（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| inputs.input_pubkey_base58_error | inputs | 1 | 6 | STRING | NULLABLE | 未提供 | 输入 · 公钥 · base58 · 错误（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| inputs.input_script_bytes | inputs | 1 | 1 | BYTES | NULLABLE | 未提供 | 输入 · 脚本 · 字节 <br>INFERRED |
| inputs.input_script_string | inputs | 1 | 2 | STRING | NULLABLE | 未提供 | 输入 · 脚本 · 字符串 <br>INFERRED |
| inputs.input_script_string_error | inputs | 1 | 3 | STRING | NULLABLE | 未提供 | 输入 · 脚本 · 字符串 · 错误 <br>INFERRED |
| inputs.input_sequence_number | inputs | 1 | 4 | INTEGER | NULLABLE | 未提供 | 输入 · 序号 · 编号 <br>INFERRED |
| merkle_root | — | 0 | 7 | STRING | NULLABLE | 未提供 | 默克尔树根 <br>INFERRED |
| nonce | — | 0 | 8 | INTEGER | NULLABLE | 未提供 | 随机数或序号 <br>INFERRED |
| outputs | — | 0 | 4 | RECORD | REPEATED | 未提供 | 输出项 <br>INFERRED |
| outputs.output_pubkey_base58 | outputs | 1 | 5 | STRING | NULLABLE | 未提供 | 输出 · 公钥 · base58（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| outputs.output_pubkey_base58_error | outputs | 1 | 6 | STRING | NULLABLE | 未提供 | 输出 · 公钥 · base58 · 错误（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| outputs.output_satoshis | outputs | 1 | 1 | INTEGER | NULLABLE | 未提供 | 输出 · satoshis（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| outputs.output_script_bytes | outputs | 1 | 2 | BYTES | NULLABLE | 未提供 | 输出 · 脚本 · 字节 <br>INFERRED |
| outputs.output_script_string | outputs | 1 | 3 | STRING | NULLABLE | 未提供 | 输出 · 脚本 · 字符串 <br>INFERRED |
| outputs.output_script_string_error | outputs | 1 | 4 | STRING | NULLABLE | 未提供 | 输出 · 脚本 · 字符串 · 错误 <br>INFERRED |
| previous_block | — | 0 | 6 | STRING | NULLABLE | 未提供 | 前一项 · 区块 <br>INFERRED |
| timestamp | — | 0 | 1 | INTEGER | NULLABLE | 未提供 | 时间戳 <br>INFERRED |
| transaction_id | — | 0 | 2 | STRING | NULLABLE | 未提供 | 交易 · 标识 <br>INFERRED |
| version | — | 0 | 9 | INTEGER | NULLABLE | 未提供 | 版本 <br>INFERRED |
| work_error | — | 0 | 11 | STRING | NULLABLE | 未提供 | work · 错误（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| work_terahash | — | 0 | 10 | INTEGER | NULLABLE | 未提供 | `work_terahash` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |

### bigquery-public-data.crypto_bitcoin

<!-- atlas-dataset bigquery-public-data.crypto_bitcoin 4 55 72 -->

**Mainnet / mainnet** · GOOGLE_MANAGED · UNKNOWN · ACCESSIBLE

采集于 2026-11-26T11:46:51+00:00。位置 US。覆盖范围 —。

用途与来源说明 Comprehensive dataset of Bitcoin blockchain data, maintained by Google<br><br>Source listing: &#91;Bitcoin Blockchain - Preview&#93;(/bigquery;cameo=analyticshub;pageName=listing-detail;pageResource=267067226573.us.cw3_public_datasets_exchange.bitcoin_blockchain_preview_1a01f674a34)。 [发现来源](https://cloud.google.com/blog/products/data-analytics/introducing-six-new-cryptocurrencies-in-bigquery-public-datasets-and-how-to-analyze-them)

分类依据 数据集标识与链名称映射；Atlas 架构分类；侧链或执行子网按已采集范围标注；仅据 API 可访问性、结构与修订时间，生命周期待确认；公开目录上下文与数据集命名；未单列网络的链历史数据默认主网；BigQuery 数据集原始维护说明；历史生产者可能是社区。

[逻辑 ER 图源](../../diagrams/er/bigquery-public-data.crypto_bitcoin.mmd) · 已采集 4 表、72 字段路径。

#### 逻辑关联

| 起始表和字段 | 目标表和字段 | 证据 | 说明 |
| --- | --- | --- | --- |
| bigquery-public-data.crypto_bitcoin.transactions block_hash | bigquery-public-data.crypto_bitcoin.blocks hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_bitcoin.outputs block_hash | bigquery-public-data.crypto_bitcoin.blocks hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_bitcoin.inputs spent_transaction_hash, spent_output_index | bigquery-public-data.crypto_bitcoin.outputs transaction_hash, index | INFERRED | UTXO 引用的复合字段名和类型兼容；未验证唯一性 |
| bigquery-public-data.crypto_bitcoin.inputs block_hash | bigquery-public-data.crypto_bitcoin.blocks hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_bitcoin.outputs transaction_hash | bigquery-public-data.crypto_bitcoin.transactions hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_bitcoin.inputs transaction_hash | bigquery-public-data.crypto_bitcoin.transactions hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |

#### blocks

<!-- atlas-table "bigquery-public-data.crypto_bitcoin.blocks" -->

`VIEW` · 粒度 区块（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bits | — | 0 | 11 | STRING | NULLABLE | 未提供 | 比特或难度压缩编码 <br>INFERRED |
| coinbase_param | — | 0 | 12 | STRING | NULLABLE | 未提供 | 铸币交易 · 参数 <br>INFERRED |
| hash | — | 0 | 1 | STRING | NULLABLE | 未提供 | 哈希值 <br>INFERRED |
| merkle_root | — | 0 | 7 | STRING | NULLABLE | 未提供 | 默克尔树根 <br>INFERRED |
| nonce | — | 0 | 10 | STRING | NULLABLE | 未提供 | 随机数或序号 <br>INFERRED |
| number | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 编号 <br>INFERRED |
| size | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 大小 <br>INFERRED |
| stripped_size | — | 0 | 3 | INTEGER | NULLABLE | 未提供 | 去除附加数据后 · 大小 <br>INFERRED |
| timestamp | — | 0 | 8 | TIMESTAMP | NULLABLE | 未提供 | 时间戳 <br>INFERRED |
| timestamp_month | — | 0 | 9 | DATE | NULLABLE | 未提供 | 时间戳 · 月份 <br>INFERRED |
| transaction_count | — | 0 | 13 | INTEGER | NULLABLE | 未提供 | 交易 · 数量 <br>INFERRED |
| version | — | 0 | 6 | INTEGER | NULLABLE | 未提供 | 版本 <br>INFERRED |
| weight | — | 0 | 4 | INTEGER | NULLABLE | 未提供 | 权重 <br>INFERRED |

#### inputs

<!-- atlas-table "bigquery-public-data.crypto_bitcoin.inputs" -->

`VIEW` · 粒度 交易输入项（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| addresses | — | 0 | 13 | STRING | REPEATED | Addresses which own the spent output | 地址 <br>PUBLISHER_METADATA |
| block_hash | — | 0 | 2 | STRING | NULLABLE | Hash of the block which contains this transaction | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 3 | INTEGER | NULLABLE | Number of the block which contains this transaction | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 4 | TIMESTAMP | NULLABLE | Timestamp of the block which contains this transaction | 区块时间戳 <br>PUBLISHER_METADATA |
| index | — | 0 | 5 | INTEGER | NULLABLE | 0-indexed number of an input within a transaction | 索引 <br>PUBLISHER_METADATA |
| required_signatures | — | 0 | 11 | INTEGER | NULLABLE | The number of signatures required to authorize the spent output | 所需 · 签名 <br>PUBLISHER_METADATA |
| script_asm | — | 0 | 8 | STRING | NULLABLE | Symbolic representation of the bitcoin's script language op-codes | 脚本的汇编表示 <br>PUBLISHER_METADATA |
| script_hex | — | 0 | 9 | STRING | NULLABLE | Hexadecimal representation of the bitcoin's script language op-codes | 脚本的十六进制表示 <br>PUBLISHER_METADATA |
| sequence | — | 0 | 10 | INTEGER | NULLABLE | A number intended to allow unconfirmed time-locked transactions to be updated before being finalized; not currently used except to disable locktime in a transaction | 序号 <br>PUBLISHER_METADATA |
| spent_output_index | — | 0 | 7 | INTEGER | NULLABLE | The index of the output this input spends | 被引用输出在原交易中的索引 <br>PUBLISHER_METADATA |
| spent_transaction_hash | — | 0 | 6 | STRING | NULLABLE | The hash of the transaction which contains the output that this input spends | 被引用的已花费输出所属交易的哈希 <br>PUBLISHER_METADATA |
| transaction_hash | — | 0 | 1 | STRING | NULLABLE | The hash of the transaction which contains this input | 交易哈希 <br>PUBLISHER_METADATA |
| type | — | 0 | 12 | STRING | NULLABLE | The address type of the spent output | 类型 <br>PUBLISHER_METADATA |
| value | — | 0 | 14 | NUMERIC | NULLABLE | The value in base currency attached to the spent output | 值 <br>PUBLISHER_METADATA |

#### outputs

<!-- atlas-table "bigquery-public-data.crypto_bitcoin.outputs" -->

`VIEW` · 粒度 交易输出项（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| addresses | — | 0 | 10 | STRING | REPEATED | Addresses which own this output | 地址 <br>PUBLISHER_METADATA |
| block_hash | — | 0 | 2 | STRING | NULLABLE | Hash of the block which contains this transaction | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 3 | INTEGER | NULLABLE | Number of the block which contains this transaction | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 4 | TIMESTAMP | NULLABLE | Timestamp of the block which contains this transaction | 区块时间戳 <br>PUBLISHER_METADATA |
| index | — | 0 | 5 | INTEGER | NULLABLE | 0-indexed number of an output within a transaction used by a later transaction to refer to that specific output | 索引 <br>PUBLISHER_METADATA |
| required_signatures | — | 0 | 8 | INTEGER | NULLABLE | The number of signatures required to authorize spending of this output | 所需 · 签名 <br>PUBLISHER_METADATA |
| script_asm | — | 0 | 6 | STRING | NULLABLE | Symbolic representation of the bitcoin's script language op-codes | 脚本的汇编表示 <br>PUBLISHER_METADATA |
| script_hex | — | 0 | 7 | STRING | NULLABLE | Hexadecimal representation of the bitcoin's script language op-codes | 脚本的十六进制表示 <br>PUBLISHER_METADATA |
| transaction_hash | — | 0 | 1 | STRING | NULLABLE | The hash of the transaction which contains this output | 交易哈希 <br>PUBLISHER_METADATA |
| type | — | 0 | 9 | STRING | NULLABLE | The address type of the output | 类型 <br>PUBLISHER_METADATA |
| value | — | 0 | 11 | NUMERIC | NULLABLE | The value in base currency attached to this output | 值 <br>PUBLISHER_METADATA |

#### transactions

<!-- atlas-table "bigquery-public-data.crypto_bitcoin.transactions" -->

`VIEW` · 粒度 交易（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_hash | — | 0 | 6 | STRING | NULLABLE | 未提供 | 区块哈希 <br>INFERRED |
| block_number | — | 0 | 7 | INTEGER | NULLABLE | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 8 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| block_timestamp_month | — | 0 | 9 | DATE | NULLABLE | 未提供 | 区块 · 时间戳 · 月份 <br>INFERRED |
| fee | — | 0 | 15 | NUMERIC | NULLABLE | 未提供 | 手续费 <br>INFERRED |
| hash | — | 0 | 1 | STRING | NULLABLE | 未提供 | 哈希值 <br>INFERRED |
| input_count | — | 0 | 10 | INTEGER | NULLABLE | 未提供 | 输入 · 数量 <br>INFERRED |
| input_value | — | 0 | 12 | NUMERIC | NULLABLE | 未提供 | 输入 · 值 <br>INFERRED |
| inputs | — | 0 | 16 | RECORD | REPEATED | 未提供 | 输入项 <br>INFERRED |
| inputs.addresses | inputs | 1 | 9 | STRING | REPEATED | 未提供 | 地址 <br>INFERRED |
| inputs.index | inputs | 1 | 1 | INTEGER | NULLABLE | 未提供 | 索引 <br>INFERRED |
| inputs.required_signatures | inputs | 1 | 7 | INTEGER | NULLABLE | 未提供 | 所需 · 签名 <br>INFERRED |
| inputs.script_asm | inputs | 1 | 4 | STRING | NULLABLE | 未提供 | 脚本的汇编表示 <br>INFERRED |
| inputs.script_hex | inputs | 1 | 5 | STRING | NULLABLE | 未提供 | 脚本的十六进制表示 <br>INFERRED |
| inputs.sequence | inputs | 1 | 6 | INTEGER | NULLABLE | 未提供 | 序号 <br>INFERRED |
| inputs.spent_output_index | inputs | 1 | 3 | INTEGER | NULLABLE | 未提供 | 被引用输出在原交易中的索引 <br>INFERRED |
| inputs.spent_transaction_hash | inputs | 1 | 2 | STRING | NULLABLE | 未提供 | 被引用的已花费输出所属交易的哈希 <br>INFERRED |
| inputs.type | inputs | 1 | 8 | STRING | NULLABLE | 未提供 | 类型 <br>INFERRED |
| inputs.value | inputs | 1 | 10 | NUMERIC | NULLABLE | 未提供 | 值 <br>INFERRED |
| is_coinbase | — | 0 | 14 | BOOLEAN | NULLABLE | 未提供 | 是否为铸币交易 <br>INFERRED |
| lock_time | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 锁定 · 时间 <br>INFERRED |
| output_count | — | 0 | 11 | INTEGER | NULLABLE | 未提供 | 输出 · 数量 <br>INFERRED |
| output_value | — | 0 | 13 | NUMERIC | NULLABLE | 未提供 | 输出 · 值 <br>INFERRED |
| outputs | — | 0 | 17 | RECORD | REPEATED | 未提供 | 输出项 <br>INFERRED |
| outputs.addresses | outputs | 1 | 6 | STRING | REPEATED | 未提供 | 地址 <br>INFERRED |
| outputs.index | outputs | 1 | 1 | INTEGER | NULLABLE | 未提供 | 索引 <br>INFERRED |
| outputs.required_signatures | outputs | 1 | 4 | INTEGER | NULLABLE | 未提供 | 所需 · 签名 <br>INFERRED |
| outputs.script_asm | outputs | 1 | 2 | STRING | NULLABLE | 未提供 | 脚本的汇编表示 <br>INFERRED |
| outputs.script_hex | outputs | 1 | 3 | STRING | NULLABLE | 未提供 | 脚本的十六进制表示 <br>INFERRED |
| outputs.type | outputs | 1 | 5 | STRING | NULLABLE | 未提供 | 类型 <br>INFERRED |
| outputs.value | outputs | 1 | 7 | NUMERIC | NULLABLE | 未提供 | 值 <br>INFERRED |
| size | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 大小 <br>INFERRED |
| version | — | 0 | 4 | INTEGER | NULLABLE | 未提供 | 版本 <br>INFERRED |
| virtual_size | — | 0 | 3 | INTEGER | NULLABLE | 未提供 | 虚拟 · 大小 <br>INFERRED |

## 同链版本与跨链对照

| 数据集 A | 数据集 B | 同名表 | 表名 | 字段类型 | 嵌套 | 物理设计 |
| --- | --- | --- | --- | --- | --- | --- |
| bigquery-public-data.crypto_bitcoin | bigquery-public-data.crypto_bitcoin_cash | 4 | 1.000 | 1.000 | 0.952 | 0.500 |
| bigquery-public-data.crypto_bitcoin | bigquery-public-data.crypto_dash | 4 | 1.000 | 1.000 | 0.952 | 0.500 |
| bigquery-public-data.crypto_bitcoin | bigquery-public-data.crypto_dogecoin | 4 | 1.000 | 1.000 | 0.952 | 0.500 |
| bigquery-public-data.crypto_bitcoin | bigquery-public-data.crypto_litecoin | 4 | 1.000 | 1.000 | 0.952 | 0.500 |

- **bigquery-public-data.bitcoin_blockchain** ↔ **bigquery-public-data.crypto_bitcoin**。仅左 —，仅右 `inputs`, `outputs`，同名结构有变 `blocks`, `transactions`，物理设计有变 —。

## 已知限制

中文说明为 Atlas 术语解释。业务含义待核验的字段保留 API 类型与模式。同名字段可能具有不同业务语义。逻辑关联未用链上数据验证唯一性、引用完整性或基数。
