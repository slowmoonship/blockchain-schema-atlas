# Bitcoin Cash · BigQuery 数据字典

快照 UTC **2026-11-26-review**。

架构标签 Bitcoin-like、UTXO。Atlas 研究分类；支持重叠；所覆盖网络与数据范围见 dwd_datasets。

[返回全局目录](../index.md) · [分析口径](../data_dictionary.md)

## 数据集与表

### bigquery-public-data.crypto_bitcoin_cash

<!-- atlas-dataset bigquery-public-data.crypto_bitcoin_cash 4 55 72 -->

**Mainnet / mainnet** · GOOGLE_CATALOG · STALE_METADATA_365D · ACCESSIBLE

采集于 2026-11-26T11:46:51+00:00。位置 US。覆盖范围 —。

用途与来源说明 —。 [发现来源](https://cloud.google.com/blog/products/data-analytics/introducing-six-new-cryptocurrencies-in-bigquery-public-datasets-and-how-to-analyze-them)

分类依据 数据集标识与链名称映射；Atlas 架构分类；侧链或执行子网按已采集范围标注；最近一张表的 API 最后修改时间超过 365 天；仅为元数据静默信号；公开目录上下文与数据集命名；未单列网络的链历史数据默认主网；Google 公共目录所有者；维护方未独立确认。

[逻辑 ER 图源](../../diagrams/er/bigquery-public-data.crypto_bitcoin_cash.mmd) · 已采集 4 表、72 字段路径。

#### 逻辑关联

| 起始表和字段 | 目标表和字段 | 证据 | 说明 |
| --- | --- | --- | --- |
| bigquery-public-data.crypto_bitcoin_cash.inputs block_hash | bigquery-public-data.crypto_bitcoin_cash.blocks hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_bitcoin_cash.outputs block_hash | bigquery-public-data.crypto_bitcoin_cash.blocks hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_bitcoin_cash.outputs transaction_hash | bigquery-public-data.crypto_bitcoin_cash.transactions hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_bitcoin_cash.inputs spent_transaction_hash, spent_output_index | bigquery-public-data.crypto_bitcoin_cash.outputs transaction_hash, index | INFERRED | UTXO 引用的复合字段名和类型兼容；未验证唯一性 |
| bigquery-public-data.crypto_bitcoin_cash.inputs transaction_hash | bigquery-public-data.crypto_bitcoin_cash.transactions hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_bitcoin_cash.transactions block_hash | bigquery-public-data.crypto_bitcoin_cash.blocks hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |

#### blocks

<!-- atlas-table "bigquery-public-data.crypto_bitcoin_cash.blocks" -->

`TABLE` · 粒度 区块（按表名语义推定，未验证唯一键）。

原始表说明 All blocks.<br>Data is exported using https://github.com/blockchain-etl/bitcoin-etl。

分区 TIME_UNIT_COLUMN / timestamp_month / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| bits | — | 0 | 11 | STRING | NULLABLE | Difficulty threshold specified in block header | 比特或难度压缩编码 <br>PUBLISHER_METADATA |
| coinbase_param | — | 0 | 12 | STRING | NULLABLE | Data specified in the coinbase transaction of this block | 铸币交易 · 参数 <br>PUBLISHER_METADATA |
| hash | — | 0 | 1 | STRING | REQUIRED | Hash of this block | 哈希值 <br>PUBLISHER_METADATA |
| merkle_root | — | 0 | 7 | STRING | NULLABLE | The root node of a Merkle tree, where leaves are transaction hashes | 默克尔树根 <br>PUBLISHER_METADATA |
| nonce | — | 0 | 10 | STRING | NULLABLE | Difficulty solution specified in block header | 随机数或序号 <br>PUBLISHER_METADATA |
| number | — | 0 | 5 | INTEGER | REQUIRED | The number of the block | 编号 <br>PUBLISHER_METADATA |
| size | — | 0 | 2 | INTEGER | NULLABLE | The size of block data in bytes | 大小 <br>PUBLISHER_METADATA |
| stripped_size | — | 0 | 3 | INTEGER | NULLABLE | The size of block data in bytes excluding witness data | 去除附加数据后 · 大小 <br>PUBLISHER_METADATA |
| timestamp | — | 0 | 8 | TIMESTAMP | REQUIRED | Block creation timestamp specified in block header | 时间戳 <br>PUBLISHER_METADATA |
| timestamp_month | — | 0 | 9 | DATE | REQUIRED | Month of the block creation timestamp specified in block header | 时间戳 · 月份 <br>PUBLISHER_METADATA |
| transaction_count | — | 0 | 13 | INTEGER | NULLABLE | Number of transactions included in this block | 交易 · 数量 <br>PUBLISHER_METADATA |
| version | — | 0 | 6 | INTEGER | NULLABLE | Protocol version specified in block header | 版本 <br>PUBLISHER_METADATA |
| weight | — | 0 | 4 | INTEGER | NULLABLE | Three times the base size plus the total size. https://github.com/bitcoin/bips/blob/master/bip-0141.mediawiki | 权重 <br>PUBLISHER_METADATA |

#### inputs

<!-- atlas-table "bigquery-public-data.crypto_bitcoin_cash.inputs" -->

`VIEW` · 粒度 交易输入项（按表名语义推定，未验证唯一键）。

原始表说明 Inputs from all transactions.<br>Data is exported using https://github.com/blockchain-etl/bitcoin-etl。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| addresses | — | 0 | 13 | STRING | REPEATED | 未提供 | 地址 <br>INFERRED |
| block_hash | — | 0 | 2 | STRING | NULLABLE | 未提供 | 区块哈希 <br>INFERRED |
| block_number | — | 0 | 3 | INTEGER | NULLABLE | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 4 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| index | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 索引 <br>INFERRED |
| required_signatures | — | 0 | 11 | INTEGER | NULLABLE | 未提供 | 所需 · 签名 <br>INFERRED |
| script_asm | — | 0 | 8 | STRING | NULLABLE | 未提供 | 脚本的汇编表示 <br>INFERRED |
| script_hex | — | 0 | 9 | STRING | NULLABLE | 未提供 | 脚本的十六进制表示 <br>INFERRED |
| sequence | — | 0 | 10 | INTEGER | NULLABLE | 未提供 | 序号 <br>INFERRED |
| spent_output_index | — | 0 | 7 | INTEGER | NULLABLE | 未提供 | 被引用输出在原交易中的索引 <br>INFERRED |
| spent_transaction_hash | — | 0 | 6 | STRING | NULLABLE | 未提供 | 被引用的已花费输出所属交易的哈希 <br>INFERRED |
| transaction_hash | — | 0 | 1 | STRING | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |
| type | — | 0 | 12 | STRING | NULLABLE | 未提供 | 类型 <br>INFERRED |
| value | — | 0 | 14 | NUMERIC | NULLABLE | 未提供 | 值 <br>INFERRED |

#### outputs

<!-- atlas-table "bigquery-public-data.crypto_bitcoin_cash.outputs" -->

`VIEW` · 粒度 交易输出项（按表名语义推定，未验证唯一键）。

原始表说明 Outputs from all transactions.<br>Data is exported using https://github.com/blockchain-etl/bitcoin-etl。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| addresses | — | 0 | 10 | STRING | REPEATED | 未提供 | 地址 <br>INFERRED |
| block_hash | — | 0 | 2 | STRING | NULLABLE | 未提供 | 区块哈希 <br>INFERRED |
| block_number | — | 0 | 3 | INTEGER | NULLABLE | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 4 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| index | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 索引 <br>INFERRED |
| required_signatures | — | 0 | 8 | INTEGER | NULLABLE | 未提供 | 所需 · 签名 <br>INFERRED |
| script_asm | — | 0 | 6 | STRING | NULLABLE | 未提供 | 脚本的汇编表示 <br>INFERRED |
| script_hex | — | 0 | 7 | STRING | NULLABLE | 未提供 | 脚本的十六进制表示 <br>INFERRED |
| transaction_hash | — | 0 | 1 | STRING | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |
| type | — | 0 | 9 | STRING | NULLABLE | 未提供 | 类型 <br>INFERRED |
| value | — | 0 | 11 | NUMERIC | NULLABLE | 未提供 | 值 <br>INFERRED |

#### transactions

<!-- atlas-table "bigquery-public-data.crypto_bitcoin_cash.transactions" -->

`TABLE` · 粒度 交易（按表名语义推定，未验证唯一键）。

原始表说明 All transactions.<br>Data is exported using https://github.com/blockchain-etl/bitcoin-etl<br>。

分区 TIME_UNIT_COLUMN / block_timestamp_month / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_hash | — | 0 | 6 | STRING | REQUIRED | Hash of the block which contains this transaction | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 7 | INTEGER | REQUIRED | Number of the block which contains this transaction | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 8 | TIMESTAMP | REQUIRED | Timestamp of the block which contains this transaction | 区块时间戳 <br>PUBLISHER_METADATA |
| block_timestamp_month | — | 0 | 9 | DATE | REQUIRED | Month of the block which contains this transaction | 区块 · 时间戳 · 月份 <br>PUBLISHER_METADATA |
| fee | — | 0 | 15 | NUMERIC | NULLABLE | The fee paid by this transaction | 手续费 <br>PUBLISHER_METADATA |
| hash | — | 0 | 1 | STRING | REQUIRED | The hash of this transaction | 哈希值 <br>PUBLISHER_METADATA |
| input_count | — | 0 | 10 | INTEGER | NULLABLE | The number of inputs in the transaction | 输入 · 数量 <br>PUBLISHER_METADATA |
| input_value | — | 0 | 12 | NUMERIC | NULLABLE | Total value of inputs in the transaction | 输入 · 值 <br>PUBLISHER_METADATA |
| inputs | — | 0 | 16 | RECORD | REPEATED | Transaction inputs | 输入项 <br>PUBLISHER_METADATA |
| inputs.addresses | inputs | 1 | 9 | STRING | REPEATED | Addresses which own the spent output | 地址 <br>PUBLISHER_METADATA |
| inputs.index | inputs | 1 | 1 | INTEGER | REQUIRED | 0-indexed number of an input within a transaction | 索引 <br>PUBLISHER_METADATA |
| inputs.required_signatures | inputs | 1 | 7 | INTEGER | NULLABLE | The number of signatures required to authorize the spent output | 所需 · 签名 <br>PUBLISHER_METADATA |
| inputs.script_asm | inputs | 1 | 4 | STRING | NULLABLE | Symbolic representation of the bitcoin's script language op-codes | 脚本的汇编表示 <br>PUBLISHER_METADATA |
| inputs.script_hex | inputs | 1 | 5 | STRING | NULLABLE | Hexadecimal representation of the bitcoin's script language op-codes | 脚本的十六进制表示 <br>PUBLISHER_METADATA |
| inputs.sequence | inputs | 1 | 6 | INTEGER | NULLABLE | A number intended to allow unconfirmed time-locked transactions to be updated before being finalized; not currently used except to disable locktime in a transaction | 序号 <br>PUBLISHER_METADATA |
| inputs.spent_output_index | inputs | 1 | 3 | INTEGER | NULLABLE | The index of the output this input spends | 被引用输出在原交易中的索引 <br>PUBLISHER_METADATA |
| inputs.spent_transaction_hash | inputs | 1 | 2 | STRING | NULLABLE | The hash of the transaction which contains the output that this input spends | 被引用的已花费输出所属交易的哈希 <br>PUBLISHER_METADATA |
| inputs.type | inputs | 1 | 8 | STRING | NULLABLE | The address type of the spent output | 类型 <br>PUBLISHER_METADATA |
| inputs.value | inputs | 1 | 10 | NUMERIC | NULLABLE | The value in base currency attached to the spent output | 值 <br>PUBLISHER_METADATA |
| is_coinbase | — | 0 | 14 | BOOLEAN | NULLABLE | true if this transaction is a coinbase transaction | 是否为铸币交易 <br>PUBLISHER_METADATA |
| lock_time | — | 0 | 5 | INTEGER | NULLABLE | Earliest time that miners can include the transaction in their hashing of the Merkle root to attach it in the latest block of the blockchain | 锁定 · 时间 <br>PUBLISHER_METADATA |
| output_count | — | 0 | 11 | INTEGER | NULLABLE | The number of outputs in the transaction | 输出 · 数量 <br>PUBLISHER_METADATA |
| output_value | — | 0 | 13 | NUMERIC | NULLABLE | Total value of outputs in the transaction | 输出 · 值 <br>PUBLISHER_METADATA |
| outputs | — | 0 | 17 | RECORD | REPEATED | Transaction outputs | 输出项 <br>PUBLISHER_METADATA |
| outputs.addresses | outputs | 1 | 6 | STRING | REPEATED | Addresses which own this output | 地址 <br>PUBLISHER_METADATA |
| outputs.index | outputs | 1 | 1 | INTEGER | REQUIRED | 0-indexed number of an output within a transaction used by a later transaction to refer to that specific output | 索引 <br>PUBLISHER_METADATA |
| outputs.required_signatures | outputs | 1 | 4 | INTEGER | NULLABLE | The number of signatures required to authorize spending of this output | 所需 · 签名 <br>PUBLISHER_METADATA |
| outputs.script_asm | outputs | 1 | 2 | STRING | NULLABLE | Symbolic representation of the bitcoin's script language op-codes | 脚本的汇编表示 <br>PUBLISHER_METADATA |
| outputs.script_hex | outputs | 1 | 3 | STRING | NULLABLE | Hexadecimal representation of the bitcoin's script language op-codes | 脚本的十六进制表示 <br>PUBLISHER_METADATA |
| outputs.type | outputs | 1 | 5 | STRING | NULLABLE | The address type of the output | 类型 <br>PUBLISHER_METADATA |
| outputs.value | outputs | 1 | 7 | NUMERIC | NULLABLE | The value in base currency attached to this output | 值 <br>PUBLISHER_METADATA |
| size | — | 0 | 2 | INTEGER | NULLABLE | The size of this transaction in bytes | 大小 <br>PUBLISHER_METADATA |
| version | — | 0 | 4 | INTEGER | NULLABLE | Protocol version specified in block which contained this transaction | 版本 <br>PUBLISHER_METADATA |
| virtual_size | — | 0 | 3 | INTEGER | NULLABLE | The virtual transaction size (differs from size for witness transactions) | 虚拟 · 大小 <br>PUBLISHER_METADATA |

## 同链版本与跨链对照

| 数据集 A | 数据集 B | 同名表 | 表名 | 字段类型 | 嵌套 | 物理设计 |
| --- | --- | --- | --- | --- | --- | --- |
| bigquery-public-data.crypto_bitcoin_cash | bigquery-public-data.crypto_dash | 4 | 1.000 | 1.000 | 1.000 | 1.000 |
| bigquery-public-data.crypto_bitcoin_cash | bigquery-public-data.crypto_dogecoin | 4 | 1.000 | 1.000 | 1.000 | 1.000 |
| bigquery-public-data.crypto_bitcoin_cash | bigquery-public-data.crypto_litecoin | 4 | 1.000 | 1.000 | 1.000 | 1.000 |
| bigquery-public-data.crypto_bitcoin_cash | bigquery-public-data.crypto_zcash | 4 | 1.000 | 1.000 | 1.000 | 1.000 |


## 已知限制

中文说明为 Atlas 术语解释。业务含义待核验的字段保留 API 类型与模式。同名字段可能具有不同业务语义。逻辑关联未用链上数据验证唯一性、引用完整性或基数。
