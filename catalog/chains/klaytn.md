# Klaytn / Kaia · BigQuery 数据字典

快照 UTC **2026-11-26-review**。

架构标签 EVM、Account-based。Atlas 研究分类；支持重叠；所覆盖网络与数据范围见 dwd_datasets。

[返回全局目录](../index.md) · [分析口径](../data_dictionary.md)

## 数据集与表

### public-data-finance.crypto_klaytn

<!-- atlas-dataset public-data-finance.crypto_klaytn 8 160 187 -->

**Mainnet / mainnet** · THIRD_PARTY · STALE_METADATA_365D · ACCESSIBLE

采集于 2026-11-26T11:46:58+00:00。位置 US。覆盖范围 —。

用途与来源说明 —。 [发现来源](https://bigquery.googleapis.com/bigquery/v2/projects/public-data-finance/datasets/crypto_klaytn)

分类依据 数据集标识与链名称映射；Atlas 架构分类；侧链或执行子网按已采集范围标注；最近一张表的 API 最后修改时间超过 365 天；仅为元数据静默信号；公开目录上下文与数据集命名；未单列网络的链历史数据默认主网；项目所有者与发现来源。

[逻辑 ER 图源](../../diagrams/er/public-data-finance.crypto_klaytn.mmd) · 已采集 8 表、187 字段路径。

#### 逻辑关联

| 起始表和字段 | 目标表和字段 | 证据 | 说明 |
| --- | --- | --- | --- |
| public-data-finance.crypto_klaytn.receipts block_hash | public-data-finance.crypto_klaytn.blocks hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| public-data-finance.crypto_klaytn.receipts transaction_hash | public-data-finance.crypto_klaytn.transactions hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| public-data-finance.crypto_klaytn.traces block_hash | public-data-finance.crypto_klaytn.blocks hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| public-data-finance.crypto_klaytn.token_transfers transaction_hash | public-data-finance.crypto_klaytn.transactions hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| public-data-finance.crypto_klaytn.logs transaction_hash | public-data-finance.crypto_klaytn.transactions hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| public-data-finance.crypto_klaytn.token_transfers token_address | public-data-finance.crypto_klaytn.tokens address | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| public-data-finance.crypto_klaytn.tokens transaction_hash | public-data-finance.crypto_klaytn.transactions hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| public-data-finance.crypto_klaytn.contracts block_hash | public-data-finance.crypto_klaytn.blocks hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| public-data-finance.crypto_klaytn.token_transfers block_hash | public-data-finance.crypto_klaytn.blocks hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| public-data-finance.crypto_klaytn.contracts transaction_hash | public-data-finance.crypto_klaytn.transactions hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| public-data-finance.crypto_klaytn.tokens block_hash | public-data-finance.crypto_klaytn.blocks hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| public-data-finance.crypto_klaytn.traces transaction_hash | public-data-finance.crypto_klaytn.transactions hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| public-data-finance.crypto_klaytn.logs block_hash | public-data-finance.crypto_klaytn.blocks hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| public-data-finance.crypto_klaytn.transactions block_hash | public-data-finance.crypto_klaytn.blocks hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |

#### blocks

<!-- atlas-table "public-data-finance.crypto_klaytn.blocks" -->

`TABLE` · 粒度 区块（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / block_timestamp / DAY。 分区过滤 —。 聚簇 block_timestamp。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| base_fee_per_gas | — | 0 | 21 | NUMERIC | NULLABLE | The base fee per gas. This value is returned only when EthTxTypeCompatibleBlock is activated for that block number | 每单位 Gas 的基础费用 <br>PUBLISHER_METADATA |
| block_score | — | 0 | 14 | NUMERIC | NULLABLE | Former difficulty. Always 1 in the BFT consensus engine | 区块 · score（NUMERIC）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 11 | TIMESTAMP | NULLABLE | The UTC timestamp for when the block was collated | 区块时间戳 <br>PUBLISHER_METADATA |
| block_unix_timestamp | — | 0 | 12 | FLOAT | NULLABLE | The unix timestamp for when the block was collated | Unix 格式的区块时间戳 <br>PUBLISHER_METADATA |
| committee | — | 0 | 18 | STRING | REPEATED | Array of addresses of committee members of this block. The committee is a subset of validators participated in the consensus protocol for this block | `committee` 字段（STRING，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| extra_data | — | 0 | 9 | STRING | NULLABLE | The extra data field of this block | 额外 · 数据 <br>PUBLISHER_METADATA |
| gas_used | — | 0 | 10 | NUMERIC | NULLABLE | The total used gas by all transactions in this block | 已消耗的 Gas <br>PUBLISHER_METADATA |
| governance_data | — | 0 | 16 | STRING | NULLABLE | RLP encoded governance configuration | governance · 数据（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| hash | — | 0 | 2 | STRING | NULLABLE | Hash of the block | 哈希值 <br>PUBLISHER_METADATA |
| logs_bloom | — | 0 | 4 | STRING | NULLABLE | The bloom filter for the logs of the block | 日志 · 布隆过滤器 <br>PUBLISHER_METADATA |
| number | — | 0 | 1 | INTEGER | NULLABLE | The block number | 编号 <br>PUBLISHER_METADATA |
| parent_hash | — | 0 | 3 | STRING | NULLABLE | Hash of the parent block | 父级哈希 <br>PUBLISHER_METADATA |
| proposer | — | 0 | 19 | STRING | NULLABLE | The address of the block proposer | 提议者 <br>PUBLISHER_METADATA |
| receipts_root | — | 0 | 7 | STRING | NULLABLE | The root of the receipts trie of the block | 交易回执树的根哈希 <br>PUBLISHER_METADATA |
| reward_address | — | 0 | 20 | STRING | NULLABLE | The address of the beneficiary to whom the block rewards were givem | 奖励 · 地址 <br>PUBLISHER_METADATA |
| size | — | 0 | 8 | INTEGER | NULLABLE | The size of this block in bytes | 大小 <br>PUBLISHER_METADATA |
| state_root | — | 0 | 6 | STRING | NULLABLE | The root of the final state trie of the block | 状态 · 根 <br>PUBLISHER_METADATA |
| total_block_score | — | 0 | 15 | NUMERIC | NULLABLE | Integer of the total blockScore of the chain until this block | 总计 · 区块 · score（NUMERIC）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| transaction_count | — | 0 | 13 | INTEGER | NULLABLE | The number of transactions in the block | 交易 · 数量 <br>PUBLISHER_METADATA |
| transactions_root | — | 0 | 5 | STRING | NULLABLE | The root of the transaction trie of the block | 交易 · 根 <br>PUBLISHER_METADATA |
| vote_data | — | 0 | 17 | STRING | NULLABLE | RLP encoded governance vote of the proposer | vote · 数据（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |

#### contracts

<!-- atlas-table "public-data-finance.crypto_klaytn.contracts" -->

`TABLE` · 粒度 合约或部署记录（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / block_timestamp / DAY。 分区过滤 —。 聚簇 block_timestamp。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 1 | STRING | NULLABLE | Address of the contract | 地址 <br>PUBLISHER_METADATA |
| block_hash | — | 0 | 8 | STRING | NULLABLE | Hash of the block | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 7 | INTEGER | NULLABLE | Block number corresponding | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 9 | TIMESTAMP | NULLABLE | The UTC timestamp for when the block was collated | 区块时间戳 <br>PUBLISHER_METADATA |
| block_unix_timestamp | — | 0 | 10 | FLOAT | NULLABLE | The unix timestamp for when the block was collated | Unix 格式的区块时间戳 <br>PUBLISHER_METADATA |
| bytecode | — | 0 | 2 | STRING | NULLABLE | Bytecode of the contract | 字节码 <br>PUBLISHER_METADATA |
| creator_address | — | 0 | 16 | STRING | NULLABLE | Token creator address | creator · 地址（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| function_sighashes | — | 0 | 3 | STRING | REPEATED | 4-byte function signature hashes | 函数签名哈希集合 <br>PUBLISHER_METADATA |
| is_erc1155 | — | 0 | 6 | BOOLEAN | NULLABLE | Whether this contract is an ERC1155 contract | 是否 · ERC-1155 <br>PUBLISHER_METADATA |
| is_erc20 | — | 0 | 4 | BOOLEAN | NULLABLE | Whether this contract is an ERC20 contract | 是否 · ERC-20 <br>PUBLISHER_METADATA |
| is_erc721 | — | 0 | 5 | BOOLEAN | NULLABLE | Whether this contract is an ERC721 contract | 是否 · ERC-721 <br>PUBLISHER_METADATA |
| trace_index | — | 0 | 14 | INTEGER | NULLABLE | Index of the trace | 执行轨迹 · 索引 <br>PUBLISHER_METADATA |
| trace_status | — | 0 | 15 | INTEGER | NULLABLE | Either 1 (success) or 0 (failure, due to any operation that can cause the call itself or any top-level call to revert) | 执行轨迹 · 状态码 <br>PUBLISHER_METADATA |
| transaction_hash | — | 0 | 11 | STRING | NULLABLE | Hash of the transactions | 交易哈希 <br>PUBLISHER_METADATA |
| transaction_index | — | 0 | 12 | INTEGER | NULLABLE | Integer of the transactions index position in the block | 交易在区块中的索引 <br>PUBLISHER_METADATA |
| transaction_receipt_status | — | 0 | 13 | INTEGER | NULLABLE | Either 1 (success) or 0 (failure) (post Byzantium) | 交易 · 回执 · 状态码 <br>PUBLISHER_METADATA |

#### logs

<!-- atlas-table "public-data-finance.crypto_klaytn.logs" -->

`TABLE` · 粒度 日志条目（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / block_timestamp / DAY。 分区过滤 —。 聚簇 block_timestamp。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 9 | STRING | NULLABLE | Address from which this log originated | 地址 <br>PUBLISHER_METADATA |
| block_hash | — | 0 | 2 | STRING | NULLABLE | Hash of the block | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 1 | INTEGER | NULLABLE | Block number corresponding | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | The UTC timestamp for when the block was collated | 区块时间戳 <br>PUBLISHER_METADATA |
| block_unix_timestamp | — | 0 | 4 | FLOAT | NULLABLE | The unix timestamp for when the block was collated | Unix 格式的区块时间戳 <br>PUBLISHER_METADATA |
| data | — | 0 | 10 | STRING | NULLABLE | Contains one or more 32 Bytes non-indexed arguments of the log | 数据 <br>PUBLISHER_METADATA |
| log_index | — | 0 | 8 | INTEGER | NULLABLE | Integer of the log index position in the block | 日志的索引 <br>PUBLISHER_METADATA |
| topics | — | 0 | 11 | STRING | REPEATED | Indexed log arguments (0 to 4 32-byte hex strings). (In solidity: The first topic is the hash of the signature of the event (e.g. Deposit(address,bytes32,uint256)), except you declared the event with the anonymous specifier.) | 主题 <br>PUBLISHER_METADATA |
| transaction_hash | — | 0 | 5 | STRING | NULLABLE | Integer of the transactions index position in the block | 交易哈希 <br>PUBLISHER_METADATA |
| transaction_index | — | 0 | 6 | INTEGER | NULLABLE | Hash of the transactions | 交易在区块中的索引 <br>PUBLISHER_METADATA |
| transaction_receipt_status | — | 0 | 7 | INTEGER | NULLABLE | Either 1 (success) or 0 (failure) (post Byzantium) | 交易 · 回执 · 状态码 <br>PUBLISHER_METADATA |

#### receipts

<!-- atlas-table "public-data-finance.crypto_klaytn.receipts" -->

`TABLE` · 粒度 交易回执（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / block_timestamp / DAY。 分区过滤 —。 聚簇 block_timestamp。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| access_list | — | 0 | 29 | RECORD | REPEATED | An array of accessList | 交易预声明访问的地址与存储键列表 <br>PUBLISHER_METADATA |
| access_list.address | access_list | 1 | 1 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| access_list.storage_keys | access_list | 1 | 2 | RECORD | NULLABLE | 未提供 | 存储 · 键 <br>INFERRED |
| access_list.storage_keys.hash | access_list.storage_keys | 2 | 1 | STRING | NULLABLE | 未提供 | 哈希值 <br>INFERRED |
| block_hash | — | 0 | 3 | STRING | NULLABLE | Hash of the block | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 4 | INTEGER | NULLABLE | Block number corresponding | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 33 | TIMESTAMP | NULLABLE | The UTC timestamp for when the block was collated | 区块时间戳 <br>PUBLISHER_METADATA |
| block_unix_timestamp | — | 0 | 34 | FLOAT | NULLABLE | The unix timestamp for when the block was collated | Unix 格式的区块时间戳 <br>PUBLISHER_METADATA |
| chain_id | — | 0 | 30 | INTEGER | NULLABLE | id of the chain | 链 · 标识 <br>PUBLISHER_METADATA |
| code_format | — | 0 | 15 | STRING | NULLABLE | (optional) The code format of smart contract code | 代码 · format（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| contract_address | — | 0 | 9 | STRING | NULLABLE | The contract address created, if the transaction was a contract creation, otherwise null | 合约 · 地址 <br>PUBLISHER_METADATA |
| effective_gas_price | — | 0 | 8 | NUMERIC | NULLABLE | The actual value per gas deducted from the senders account | 实际生效 · Gas · 价格 <br>PUBLISHER_METADATA |
| fee_payer | — | 0 | 12 | STRING | NULLABLE | (optional) Address of the fee payer | 手续费 · payer（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| fee_payer_signatures | — | 0 | 13 | RECORD | REPEATED | (optional) An array of fee payer’s signature objects. A signature object contains three fields (V, R, and S). V contains ECDSA recovery id. R contains ECDSA signature r while S contains ECDSA signature s | 手续费 · payer · 签名（RECORD）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| fee_payer_signatures.R | fee_payer_signatures | 1 | 2 | STRING | NULLABLE | 未提供 | 签名的 r 分量或协议专用字段，见原文 <br>INFERRED |
| fee_payer_signatures.S | fee_payer_signatures | 1 | 3 | STRING | NULLABLE | 未提供 | 签名的 s 分量或协议专用字段，见原文 <br>INFERRED |
| fee_payer_signatures.V | fee_payer_signatures | 1 | 1 | STRING | NULLABLE | 未提供 | 签名恢复相关分量或协议专用字段，见原文 <br>INFERRED |
| fee_ratio | — | 0 | 14 | INTEGER | NULLABLE | (optional) Fee ratio of the fee payer. If it is 30, 30% of the fee will be paid by the fee payer. 70% will be paid by the sender | 手续费 · ratio（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| from_address | — | 0 | 20 | STRING | NULLABLE | Address of the sender | 发送方地址 <br>PUBLISHER_METADATA |
| gas | — | 0 | 5 | NUMERIC | NULLABLE | Gas provided by the sender | Gas <br>PUBLISHER_METADATA |
| gas_price | — | 0 | 6 | NUMERIC | NULLABLE | Gas price provided by the sender in Peb | Gas 单价 <br>PUBLISHER_METADATA |
| gas_used | — | 0 | 7 | NUMERIC | NULLABLE | The total used gas by all transactions in this block | 已消耗的 Gas <br>PUBLISHER_METADATA |
| human_readable | — | 0 | 16 | BOOLEAN | NULLABLE | (optional) true if the address is humanReadable, false if the address is not humanReadable | `human_readable` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| input_data | — | 0 | 19 | STRING | NULLABLE | (optional) The data sent along with the transaction | 输入 · 数据 <br>PUBLISHER_METADATA |
| input_json | — | 0 | 28 | RECORD | NULLABLE | (optional) The data sent along with the transaction | 输入 · JSON <br>PUBLISHER_METADATA |
| input_json.blockCount | input_json | 1 | 1 | INTEGER | NULLABLE | 未提供 | 区块 · 数量 <br>INFERRED |
| input_json.blockHash | input_json | 1 | 2 | STRING | NULLABLE | 未提供 | 区块哈希 <br>INFERRED |
| input_json.blockNumber | input_json | 1 | 3 | INTEGER | NULLABLE | 未提供 | 区块编号 <br>INFERRED |
| input_json.id | input_json | 1 | 4 | STRING | NULLABLE | 未提供 | 标识 <br>INFERRED |
| input_json.parentHash | input_json | 1 | 5 | STRING | NULLABLE | 未提供 | 父级哈希 <br>INFERRED |
| input_json.receiptsRoot | input_json | 1 | 6 | STRING | NULLABLE | 未提供 | 交易回执树的根哈希 <br>INFERRED |
| input_json.stateRoot | input_json | 1 | 7 | STRING | NULLABLE | 未提供 | 状态 · 根 <br>INFERRED |
| input_json.transactionsRoot | input_json | 1 | 8 | STRING | NULLABLE | 未提供 | 交易 · 根 <br>INFERRED |
| input_json.txCount | input_json | 1 | 9 | INTEGER | NULLABLE | 未提供 | 交易 · 数量 <br>INFERRED |
| key | — | 0 | 18 | STRING | NULLABLE | (optional) key of the newly created account | 键 <br>PUBLISHER_METADATA |
| logs_bloom | — | 0 | 10 | STRING | NULLABLE | The bloom filter for the logs | 日志 · 布隆过滤器 <br>PUBLISHER_METADATA |
| max_fee_per_gas | — | 0 | 32 | NUMERIC | NULLABLE | Gas tip cap for dynamic fee transaction in peb | 每单位 Gas 的费用上限 <br>PUBLISHER_METADATA |
| max_priority_fee_per_gas | — | 0 | 31 | NUMERIC | NULLABLE | A maximum amount to pay for the transaction to execute | 每单位 Gas 的优先费用上限 <br>PUBLISHER_METADATA |
| nonce | — | 0 | 11 | INTEGER | NULLABLE | The number of transactions made by the sender prior to this one | 随机数或序号 <br>PUBLISHER_METADATA |
| sender_tx_hash | — | 0 | 24 | STRING | NULLABLE | Hash of a transaction that is signed only by the sender | 发送方 · 交易 · 哈希值 <br>PUBLISHER_METADATA |
| signatures | — | 0 | 25 | RECORD | REPEATED | An array of signature objects. A signature object contains three fields (V, R, and S). V contains ECDSA recovery id. R contains ECDSA signature r while S contains ECDSA signature s | 签名 <br>PUBLISHER_METADATA |
| signatures.R | signatures | 1 | 2 | STRING | NULLABLE | 未提供 | 签名的 r 分量或协议专用字段，见原文 <br>INFERRED |
| signatures.S | signatures | 1 | 3 | STRING | NULLABLE | 未提供 | 签名的 s 分量或协议专用字段，见原文 <br>INFERRED |
| signatures.V | signatures | 1 | 1 | STRING | NULLABLE | 未提供 | 签名恢复相关分量或协议专用字段，见原文 <br>INFERRED |
| status | — | 0 | 26 | INTEGER | NULLABLE | Either 1 (success) or 0 (failure) | 状态码 <br>PUBLISHER_METADATA |
| to_address | — | 0 | 21 | STRING | NULLABLE | Address of the receiver. Null when it is a contract creation transaction | 接收方地址 <br>PUBLISHER_METADATA |
| transaction_hash | — | 0 | 1 | STRING | NULLABLE | Hash of the transactions | 交易哈希 <br>PUBLISHER_METADATA |
| transaction_index | — | 0 | 2 | INTEGER | NULLABLE | Integer of the transactions index position in the block | 交易在区块中的索引 <br>PUBLISHER_METADATA |
| tx_error | — | 0 | 17 | STRING | NULLABLE | (optional) detailed error code if status is equal to zero | 交易 · 错误 <br>PUBLISHER_METADATA |
| type_int | — | 0 | 23 | INTEGER | NULLABLE | An integer representing the type of the transaction | 类型 · int（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| type_name | — | 0 | 22 | STRING | NULLABLE | A string representing the type of the transaction | 类型 · 名称 <br>PUBLISHER_METADATA |
| value | — | 0 | 27 | STRING | NULLABLE | (optional) Integer of the value sent with this transaction | 值 <br>PUBLISHER_METADATA |

#### token_transfers

<!-- atlas-table "public-data-finance.crypto_klaytn.token_transfers" -->

`TABLE` · 粒度 代币转账条目（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / block_timestamp / DAY。 分区过滤 —。 聚簇 block_timestamp。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_hash | — | 0 | 5 | STRING | NULLABLE | Hash of the block | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 6 | INTEGER | NULLABLE | Block number corresponding | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 7 | TIMESTAMP | NULLABLE | The UTC timestamp for when the block was collated | 区块时间戳 <br>PUBLISHER_METADATA |
| block_unix_timestamp | — | 0 | 8 | FLOAT | NULLABLE | The unix timestamp for when the block was collated | Unix 格式的区块时间戳 <br>PUBLISHER_METADATA |
| from_address | — | 0 | 2 | STRING | NULLABLE | Address of the sender | 发送方地址 <br>PUBLISHER_METADATA |
| log_index | — | 0 | 12 | INTEGER | NULLABLE | Integer of the log index position in the block | 日志的索引 <br>PUBLISHER_METADATA |
| to_address | — | 0 | 3 | STRING | NULLABLE | Address of the receiver | 接收方地址 <br>PUBLISHER_METADATA |
| token_address | — | 0 | 1 | STRING | NULLABLE | Token address | 代币 · 地址 <br>PUBLISHER_METADATA |
| transaction_hash | — | 0 | 9 | STRING | NULLABLE | Hash of the transactions | 交易哈希 <br>PUBLISHER_METADATA |
| transaction_index | — | 0 | 10 | INTEGER | NULLABLE | Integer of the transactions index position in the block | 交易在区块中的索引 <br>PUBLISHER_METADATA |
| transaction_receipt_status | — | 0 | 11 | INTEGER | NULLABLE | Either 1 (success) or 0 (failure) (post Byzantium) | 交易 · 回执 · 状态码 <br>PUBLISHER_METADATA |
| value | — | 0 | 4 | STRING | NULLABLE | Amount of tokens transferred (ERC20) / id of the token transferred (ERC721). Use safe_cast for casting to NUMERIC or FLOAT64 | 值 <br>PUBLISHER_METADATA |

#### tokens

<!-- atlas-table "public-data-finance.crypto_klaytn.tokens" -->

`TABLE` · 粒度 代币、铸币记录或代币观测记录（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / block_timestamp / DAY。 分区过滤 —。 聚簇 block_timestamp。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 1 | STRING | NULLABLE | The address of the token | 地址 <br>PUBLISHER_METADATA |
| block_hash | — | 0 | 11 | STRING | NULLABLE | Hash of the block | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 10 | INTEGER | NULLABLE | Block number corresponding | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 12 | TIMESTAMP | NULLABLE | The UTC timestamp for when the block was collated | 区块时间戳 <br>PUBLISHER_METADATA |
| block_unix_timestamp | — | 0 | 13 | FLOAT | NULLABLE | The unix timestamp for when the block was collated | Unix 格式的区块时间戳 <br>PUBLISHER_METADATA |
| creator_address | — | 0 | 19 | STRING | NULLABLE | Token creator address | creator · 地址（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| decimals | — | 0 | 4 | INTEGER | NULLABLE | The number of decimals the token uses. Use safe_cast for casting to NUMERIC or FLOAT64 | 小数位数 <br>PUBLISHER_METADATA |
| function_sighashes | — | 0 | 6 | STRING | REPEATED | 4-byte function signature hashes | 函数签名哈希集合 <br>PUBLISHER_METADATA |
| is_erc1155 | — | 0 | 9 | BOOLEAN | NULLABLE | Whether this contract is an ERC1155 contract | 是否 · ERC-1155 <br>PUBLISHER_METADATA |
| is_erc20 | — | 0 | 7 | BOOLEAN | NULLABLE | Whether this contract is an ERC20 contract | 是否 · ERC-20 <br>PUBLISHER_METADATA |
| is_erc721 | — | 0 | 8 | BOOLEAN | NULLABLE | Whether this contract is an ERC721 contract | 是否 · ERC-721 <br>PUBLISHER_METADATA |
| name | — | 0 | 3 | STRING | NULLABLE | The name of the token | 名称 <br>PUBLISHER_METADATA |
| symbol | — | 0 | 2 | STRING | NULLABLE | The symbol of the token | 符号 <br>PUBLISHER_METADATA |
| total_supply | — | 0 | 5 | STRING | NULLABLE | The total token supply. Use safe_cast for casting to NUMERIC or FLOAT64 | 总供应量 <br>PUBLISHER_METADATA |
| trace_index | — | 0 | 17 | INTEGER | NULLABLE | Trace index of the trace | 执行轨迹 · 索引 <br>PUBLISHER_METADATA |
| trace_status | — | 0 | 18 | INTEGER | NULLABLE | Either 1 (success) or 0 (failure, due to any operation that can cause the call itself or any top-level call to revert) | 执行轨迹 · 状态码 <br>PUBLISHER_METADATA |
| transaction_hash | — | 0 | 14 | STRING | NULLABLE | Hash of the transactions | 交易哈希 <br>PUBLISHER_METADATA |
| transaction_index | — | 0 | 15 | INTEGER | NULLABLE | Integer of the transactions index position in the block | 交易在区块中的索引 <br>PUBLISHER_METADATA |
| transaction_receipt_status | — | 0 | 16 | INTEGER | NULLABLE | Either 1 (success) or 0 (failure) (post Byzantium) | 交易 · 回执 · 状态码 <br>PUBLISHER_METADATA |

#### traces

<!-- atlas-table "public-data-finance.crypto_klaytn.traces" -->

`TABLE` · 粒度 执行轨迹条目（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / block_timestamp / DAY。 分区过滤 —。 聚簇 block_timestamp。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_hash | — | 0 | 2 | STRING | NULLABLE | Hash of the block | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 1 | INTEGER | NULLABLE | Block number corresponding | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | The UTC timestamp for when the block was collated | 区块时间戳 <br>PUBLISHER_METADATA |
| block_unix_timestamp | — | 0 | 4 | FLOAT | NULLABLE | The unix timestamp for when the block was collated | Unix 格式的区块时间戳 <br>PUBLISHER_METADATA |
| call_type | — | 0 | 14 | STRING | NULLABLE | One of call, callcode, delegatecall, staticcall | 调用 · 类型 <br>PUBLISHER_METADATA |
| error | — | 0 | 19 | STRING | NULLABLE | Error message | 错误 <br>PUBLISHER_METADATA |
| from_address | — | 0 | 8 | STRING | NULLABLE | Address of the sender, null when trace_type is reward | 发送方地址 <br>PUBLISHER_METADATA |
| gas | — | 0 | 15 | NUMERIC | NULLABLE | Gas provided with the message call | Gas <br>PUBLISHER_METADATA |
| gas_used | — | 0 | 16 | NUMERIC | NULLABLE | Gas used by the message call | 已消耗的 Gas <br>PUBLISHER_METADATA |
| input | — | 0 | 11 | STRING | NULLABLE | The data sent along with the message call | 输入 <br>PUBLISHER_METADATA |
| output | — | 0 | 12 | STRING | NULLABLE | The output of the message call, bytecode of contract when trace_type is create | 输出 <br>PUBLISHER_METADATA |
| status | — | 0 | 20 | INTEGER | NULLABLE | Either 1 (success) or 0 (failure, due to any operation that can cause the call itself or any top-level call to revert) | 状态码 <br>PUBLISHER_METADATA |
| subtraces | — | 0 | 17 | INTEGER | NULLABLE | Number of subtraces | 子轨迹 <br>PUBLISHER_METADATA |
| to_address | — | 0 | 9 | STRING | NULLABLE | Address of the receiver if trace_type is call, address of new contract or null if trace_type is create (or create 2), beneficiary address if trace_type is suicide, miner address if trace_type is reward | 接收方地址 <br>PUBLISHER_METADATA |
| trace_address | — | 0 | 18 | STRING | REPEATED | Comma separated list of trace address in call tree | 执行轨迹 · 地址 <br>PUBLISHER_METADATA |
| trace_index | — | 0 | 21 | INTEGER | NULLABLE | Trace index of the trace | 执行轨迹 · 索引 <br>PUBLISHER_METADATA |
| trace_type | — | 0 | 13 | STRING | NULLABLE | One of call, create, create2, suicide, reward | 执行轨迹 · 类型 <br>PUBLISHER_METADATA |
| transaction_hash | — | 0 | 5 | STRING | NULLABLE | Integer of the transactions index position in the block | 交易哈希 <br>PUBLISHER_METADATA |
| transaction_index | — | 0 | 6 | INTEGER | NULLABLE | Hash of the transactions | 交易在区块中的索引 <br>PUBLISHER_METADATA |
| transaction_receipt_status | — | 0 | 7 | INTEGER | NULLABLE | Either 1 (success) or 0 (failure) (post Byzantium) | 交易 · 回执 · 状态码 <br>PUBLISHER_METADATA |
| value | — | 0 | 10 | STRING | NULLABLE | Value transferred in Peb | 值 <br>PUBLISHER_METADATA |

#### transactions

<!-- atlas-table "public-data-finance.crypto_klaytn.transactions" -->

`TABLE` · 粒度 交易（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / block_timestamp / DAY。 分区过滤 —。 聚簇 block_timestamp。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| access_list | — | 0 | 26 | RECORD | REPEATED | An array of accessList | 交易预声明访问的地址与存储键列表 <br>PUBLISHER_METADATA |
| access_list.address | access_list | 1 | 1 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| access_list.storage_keys | access_list | 1 | 2 | RECORD | NULLABLE | 未提供 | 存储 · 键 <br>INFERRED |
| access_list.storage_keys.hash | access_list.storage_keys | 2 | 1 | STRING | NULLABLE | 未提供 | 哈希值 <br>INFERRED |
| block_hash | — | 0 | 3 | STRING | NULLABLE | Hash of the block | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 4 | INTEGER | NULLABLE | Block number corresponding | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 19 | TIMESTAMP | NULLABLE | The UTC timestamp for when the block was collated | 区块时间戳 <br>PUBLISHER_METADATA |
| block_unix_timestamp | — | 0 | 20 | FLOAT | NULLABLE | The unix timestamp for when the block was collated | Unix 格式的区块时间戳 <br>PUBLISHER_METADATA |
| fee_payer | — | 0 | 12 | STRING | NULLABLE | (optional) Address of the fee payer | 手续费 · payer（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| fee_payer_signatures | — | 0 | 13 | RECORD | REPEATED | (optional) An array of fee payer’s signature objects. A signature object contains three fields (V, R, and S). V contains ECDSA recovery id. R contains ECDSA signature r while S contains ECDSA signature s | 手续费 · payer · 签名（RECORD）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| fee_payer_signatures.R | fee_payer_signatures | 1 | 2 | STRING | NULLABLE | 未提供 | 签名的 r 分量或协议专用字段，见原文 <br>INFERRED |
| fee_payer_signatures.S | fee_payer_signatures | 1 | 3 | STRING | NULLABLE | 未提供 | 签名的 s 分量或协议专用字段，见原文 <br>INFERRED |
| fee_payer_signatures.V | fee_payer_signatures | 1 | 1 | STRING | NULLABLE | 未提供 | 签名恢复相关分量或协议专用字段，见原文 <br>INFERRED |
| fee_ratio | — | 0 | 14 | INTEGER | NULLABLE | (optional) Fee ratio of the fee payer. If it is 30, 30% of the fee will be paid by the fee payer. 70% will be paid by the sender | 手续费 · ratio（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| from_address | — | 0 | 6 | STRING | NULLABLE | Address of the sender | 发送方地址 <br>PUBLISHER_METADATA |
| gas | — | 0 | 9 | NUMERIC | NULLABLE | Gas provided by the sender | Gas <br>PUBLISHER_METADATA |
| gas_price | — | 0 | 10 | NUMERIC | NULLABLE | Gas price provided by the sender in Peb | Gas 单价 <br>PUBLISHER_METADATA |
| hash | — | 0 | 1 | STRING | NULLABLE | Hash of the transaction | 哈希值 <br>PUBLISHER_METADATA |
| input | — | 0 | 11 | STRING | NULLABLE | The data sent along with the transaction | 输入 <br>PUBLISHER_METADATA |
| max_fee_per_gas | — | 0 | 25 | NUMERIC | NULLABLE | Gas tip cap for dynamic fee transaction in peb | 每单位 Gas 的费用上限 <br>PUBLISHER_METADATA |
| max_priority_fee_per_gas | — | 0 | 24 | NUMERIC | NULLABLE | A maximum amount to pay for the transaction to execute | 每单位 Gas 的优先费用上限 <br>PUBLISHER_METADATA |
| nonce | — | 0 | 2 | INTEGER | NULLABLE | The number of transactions made by the sender prior to this one | 随机数或序号 <br>PUBLISHER_METADATA |
| receipt_contract_address | — | 0 | 22 | STRING | NULLABLE | The contract address created, if the transaction was a contract creation, otherwise null | 回执 · 合约 · 地址 <br>PUBLISHER_METADATA |
| receipt_gas_used | — | 0 | 21 | NUMERIC | NULLABLE | The amount of gas used by this specific transaction alone | 回执 · Gas · 消耗 <br>PUBLISHER_METADATA |
| receipt_status | — | 0 | 23 | INTEGER | NULLABLE | Either 1 (success) or 0 (failure) (post Byzantium) | 回执 · 状态码 <br>PUBLISHER_METADATA |
| sender_tx_hash | — | 0 | 15 | STRING | NULLABLE | Hash of a transaction that is signed only by the sender | 发送方 · 交易 · 哈希值 <br>PUBLISHER_METADATA |
| signatures | — | 0 | 16 | RECORD | REPEATED | An array of signature objects. A signature object contains three fields (V, R, and S). V contains ECDSA recovery id. R contains ECDSA signature r while S contains ECDSA signature s | 签名 <br>PUBLISHER_METADATA |
| signatures.R | signatures | 1 | 2 | STRING | NULLABLE | 未提供 | 签名的 r 分量或协议专用字段，见原文 <br>INFERRED |
| signatures.S | signatures | 1 | 3 | STRING | NULLABLE | 未提供 | 签名的 s 分量或协议专用字段，见原文 <br>INFERRED |
| signatures.V | signatures | 1 | 1 | STRING | NULLABLE | 未提供 | 签名恢复相关分量或协议专用字段，见原文 <br>INFERRED |
| to_address | — | 0 | 7 | STRING | NULLABLE | Address of the receiver. null when its a contract creation transaction | 接收方地址 <br>PUBLISHER_METADATA |
| transaction_index | — | 0 | 5 | INTEGER | NULLABLE | Integer of the transactions index position in the block | 交易在区块中的索引 <br>PUBLISHER_METADATA |
| tx_type | — | 0 | 17 | STRING | NULLABLE | A string representing the type of the transaction | 交易 · 类型 <br>PUBLISHER_METADATA |
| tx_type_int | — | 0 | 18 | INTEGER | NULLABLE | An integer representing the type of the transaction | 交易 · 类型 · int（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| value | — | 0 | 8 | NUMERIC | NULLABLE | Value transferred in Peb | 值 <br>PUBLISHER_METADATA |

## 同链版本与跨链对照

| 数据集 A | 数据集 B | 同名表 | 表名 | 字段类型 | 嵌套 | 物理设计 |
| --- | --- | --- | --- | --- | --- | --- |
| bigquery-public-data.crypto_polygon | public-data-finance.crypto_klaytn | 7 | 0.778 | 0.523 | 0.429 | 0.429 |
| public-data-finance.crypto_klaytn | public-data-finance.crypto_polygon | 7 | 0.778 | 0.523 | 0.429 | 0.429 |
| bigquery-public-data.crypto_ethereum_classic | public-data-finance.crypto_klaytn | 7 | 0.778 | 0.520 | 0.429 | 0.357 |
| public-data-finance.crypto_ethereum_kovan | public-data-finance.crypto_klaytn | 7 | 0.778 | 0.514 | 0.429 | 0.429 |


## 已知限制

中文说明为 Atlas 术语解释。业务含义待核验的字段保留 API 类型与模式。同名字段可能具有不同业务语义。逻辑关联未用链上数据验证唯一性、引用完整性或基数。
