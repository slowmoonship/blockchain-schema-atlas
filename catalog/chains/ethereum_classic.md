# Ethereum Classic · BigQuery 数据字典

快照 UTC **2026-11-26-review**。

架构标签 EVM、Account-based。Atlas 研究分类；支持重叠；所覆盖网络与数据范围见 dwd_datasets。

[返回全局目录](../index.md) · [分析口径](../data_dictionary.md)

## 数据集与表

### bigquery-public-data.crypto_ethereum_classic

<!-- atlas-dataset bigquery-public-data.crypto_ethereum_classic 8 91 91 -->

**Mainnet / mainnet** · GOOGLE_CATALOG · STALE_METADATA_365D · ACCESSIBLE

采集于 2026-11-26T11:46:51+00:00。位置 US。覆盖范围 —。

用途与来源说明 Data Updated On : 2020-11-23<br>。 [发现来源](https://classix.dev/etc-in-bigquery)

分类依据 数据集标识与链名称映射；Atlas 架构分类；侧链或执行子网按已采集范围标注；最近一张表的 API 最后修改时间超过 365 天；仅为元数据静默信号；公开目录上下文与数据集命名；未单列网络的链历史数据默认主网；Google 公共目录所有者；维护方未独立确认。

[逻辑 ER 图源](../../diagrams/er/bigquery-public-data.crypto_ethereum_classic.mmd) · 已采集 8 表、91 字段路径。

#### 逻辑关联

| 起始表和字段 | 目标表和字段 | 证据 | 说明 |
| --- | --- | --- | --- |
| bigquery-public-data.crypto_ethereum_classic.logs transaction_hash | bigquery-public-data.crypto_ethereum_classic.transactions hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_ethereum_classic.traces transaction_hash | bigquery-public-data.crypto_ethereum_classic.transactions hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_ethereum_classic.token_transfers block_hash | bigquery-public-data.crypto_ethereum_classic.blocks hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_ethereum_classic.contracts block_hash | bigquery-public-data.crypto_ethereum_classic.blocks hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_ethereum_classic.tokens block_hash | bigquery-public-data.crypto_ethereum_classic.blocks hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_ethereum_classic.token_transfers transaction_hash | bigquery-public-data.crypto_ethereum_classic.transactions hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_ethereum_classic.traces block_hash | bigquery-public-data.crypto_ethereum_classic.blocks hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_ethereum_classic.token_transfers token_address | bigquery-public-data.crypto_ethereum_classic.tokens address | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_ethereum_classic.transactions block_hash | bigquery-public-data.crypto_ethereum_classic.blocks hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_ethereum_classic.logs block_hash | bigquery-public-data.crypto_ethereum_classic.blocks hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |

#### balances

<!-- atlas-table "bigquery-public-data.crypto_ethereum_classic.balances" -->

`TABLE` · 粒度 包含 address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 This table contains Ether balances of all addresses, updated daily.<br>Data is exported using https://github.com/medvedev1088/ethereum-etl。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 1 | STRING | REQUIRED | Address | 地址 <br>PUBLISHER_METADATA |
| eth_balance | — | 0 | 2 | NUMERIC | NULLABLE | Ether balance | eth · 余额（NUMERIC）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |

#### blocks

<!-- atlas-table "bigquery-public-data.crypto_ethereum_classic.blocks" -->

`TABLE` · 粒度 区块（按表名语义推定，未验证唯一键）。

原始表说明 The Ethereum blockchain is composed of a series of blocks. This table contains a set of all blocks in the blockchain and their attributes.<br>Data is exported using https://github.com/medvedev1088/ethereum-etl。

分区 TIME_UNIT_COLUMN / timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| difficulty | — | 0 | 12 | NUMERIC | NULLABLE | Integer of the difficulty for this block | 难度 <br>PUBLISHER_METADATA |
| extra_data | — | 0 | 15 | STRING | NULLABLE | The extra data field of this block | 额外 · 数据 <br>PUBLISHER_METADATA |
| gas_limit | — | 0 | 16 | INTEGER | NULLABLE | The maximum gas allowed in this block | Gas · 上限 <br>PUBLISHER_METADATA |
| gas_used | — | 0 | 17 | INTEGER | NULLABLE | The total used gas by all transactions in this block | 已消耗的 Gas <br>PUBLISHER_METADATA |
| hash | — | 0 | 3 | STRING | REQUIRED | Hash of the block | 哈希值 <br>PUBLISHER_METADATA |
| logs_bloom | — | 0 | 7 | STRING | NULLABLE | The bloom filter for the logs of the block | 日志 · 布隆过滤器 <br>PUBLISHER_METADATA |
| miner | — | 0 | 11 | STRING | NULLABLE | The address of the beneficiary to whom the mining rewards were given | 矿工 <br>PUBLISHER_METADATA |
| nonce | — | 0 | 5 | STRING | REQUIRED | Hash of the generated proof-of-work | 随机数或序号 <br>PUBLISHER_METADATA |
| number | — | 0 | 2 | INTEGER | REQUIRED | The block number | 编号 <br>PUBLISHER_METADATA |
| parent_hash | — | 0 | 4 | STRING | NULLABLE | Hash of the parent block | 父级哈希 <br>PUBLISHER_METADATA |
| receipts_root | — | 0 | 10 | STRING | NULLABLE | The root of the receipts trie of the block | 交易回执树的根哈希 <br>PUBLISHER_METADATA |
| sha3_uncles | — | 0 | 6 | STRING | NULLABLE | SHA3 of the uncles data in the block | SHA-3 · 叔块 <br>PUBLISHER_METADATA |
| size | — | 0 | 14 | INTEGER | NULLABLE | The size of this block in bytes | 大小 <br>PUBLISHER_METADATA |
| state_root | — | 0 | 9 | STRING | NULLABLE | The root of the final state trie of the block | 状态 · 根 <br>PUBLISHER_METADATA |
| timestamp | — | 0 | 1 | TIMESTAMP | REQUIRED | The timestamp for when the block was collated | 时间戳 <br>PUBLISHER_METADATA |
| total_difficulty | — | 0 | 13 | NUMERIC | NULLABLE | Integer of the total difficulty of the chain until this block | 总计 · 难度 <br>PUBLISHER_METADATA |
| transaction_count | — | 0 | 18 | INTEGER | NULLABLE | The number of transactions in the block | 交易 · 数量 <br>PUBLISHER_METADATA |
| transactions_root | — | 0 | 8 | STRING | NULLABLE | The root of the transaction trie of the block | 交易 · 根 <br>PUBLISHER_METADATA |

#### contracts

<!-- atlas-table "bigquery-public-data.crypto_ethereum_classic.contracts" -->

`TABLE` · 粒度 合约或部署记录（按表名语义推定，未验证唯一键）。

原始表说明 Some transactions create smart contracts from their input bytes, and this smart contract is stored at a particular 20-byte address.<br>This table contains a subset of Ethereum addresses that contain contract byte-code, as well as some basic analysis of that byte-code.<br>Data is exported using https://github.com/medvedev1088/ethereum-etl。

分区 TIME_UNIT_COLUMN / block_timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 1 | STRING | REQUIRED | Address of the contract | 地址 <br>PUBLISHER_METADATA |
| block_hash | — | 0 | 8 | STRING | REQUIRED | Hash of the block where this contract was created | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 7 | INTEGER | REQUIRED | Block number where this contract was created | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 6 | TIMESTAMP | REQUIRED | Timestamp of the block where this contract was created | 区块时间戳 <br>PUBLISHER_METADATA |
| bytecode | — | 0 | 2 | STRING | NULLABLE | Bytecode of the contract | 字节码 <br>PUBLISHER_METADATA |
| function_sighashes | — | 0 | 3 | STRING | REPEATED | 4-byte function signature hashes | 函数签名哈希集合 <br>PUBLISHER_METADATA |
| is_erc20 | — | 0 | 4 | BOOLEAN | NULLABLE | Whether this contract is an ERC20 contract | 是否 · ERC-20 <br>PUBLISHER_METADATA |
| is_erc721 | — | 0 | 5 | BOOLEAN | NULLABLE | Whether this contract is an ERC721 contract | 是否 · ERC-721 <br>PUBLISHER_METADATA |

#### logs

<!-- atlas-table "bigquery-public-data.crypto_ethereum_classic.logs" -->

`TABLE` · 粒度 日志条目（按表名语义推定，未验证唯一键）。

原始表说明 Similar to the token_transfers table, the logs table contains data for smart contract events. However, it contains all log data, not only ERC20 token transfers.<br>This table is generally useful for reporting on any logged event type on the Ethereum blockchain.<br>Data is exported using https://github.com/medvedev1088/ethereum-etl。

分区 TIME_UNIT_COLUMN / block_timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 4 | STRING | NULLABLE | Address from which this log originated | 地址 <br>PUBLISHER_METADATA |
| block_hash | — | 0 | 9 | STRING | REQUIRED | Hash of the block where this log was in | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 8 | INTEGER | REQUIRED | The block number where this log was in | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 7 | TIMESTAMP | REQUIRED | Timestamp of the block where this log was in | 区块时间戳 <br>PUBLISHER_METADATA |
| data | — | 0 | 5 | STRING | NULLABLE | Contains one or more 32 Bytes non-indexed arguments of the log | 数据 <br>PUBLISHER_METADATA |
| log_index | — | 0 | 1 | INTEGER | REQUIRED | Integer of the log index position in the block | 日志的索引 <br>PUBLISHER_METADATA |
| topics | — | 0 | 6 | STRING | REPEATED | Indexed log arguments (0 to 4 32-byte hex strings). (In solidity: The first topic is the hash of the signature of the event (e.g. Deposit(address,bytes32,uint256)), except you declared the event with the anonymous specifier.) | 主题 <br>PUBLISHER_METADATA |
| transaction_hash | — | 0 | 2 | STRING | REQUIRED | Hash of the transactions this log was created from | 交易哈希 <br>PUBLISHER_METADATA |
| transaction_index | — | 0 | 3 | INTEGER | REQUIRED | Integer of the transactions index position log was created from | 交易在区块中的索引 <br>PUBLISHER_METADATA |

#### token_transfers

<!-- atlas-table "bigquery-public-data.crypto_ethereum_classic.token_transfers" -->

`TABLE` · 粒度 代币转账条目（按表名语义推定，未验证唯一键）。

原始表说明 The most popular type of transaction on the Ethereum blockchain invokes a contract of type ERC20 to perform a transfer operation, moving some number of tokens from one 20-byte address to another 20-byte address.<br>This table contains the subset of those transactions and has further processed and denormalized the data to make it easier to consume for analysis of token transfer events.<br>Data is exported using https://github.com/medvedev1088/ethereum-etl<br>。

分区 TIME_UNIT_COLUMN / block_timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_hash | — | 0 | 9 | STRING | REQUIRED | Hash of the block where this transfer was in | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 8 | INTEGER | REQUIRED | Block number where this transfer was in | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 7 | TIMESTAMP | REQUIRED | Timestamp of the block where this transfer was in | 区块时间戳 <br>PUBLISHER_METADATA |
| from_address | — | 0 | 2 | STRING | NULLABLE | Address of the sender | 发送方地址 <br>PUBLISHER_METADATA |
| log_index | — | 0 | 6 | INTEGER | REQUIRED | Log index in the transaction receipt | 日志的索引 <br>PUBLISHER_METADATA |
| to_address | — | 0 | 3 | STRING | NULLABLE | Address of the receiver | 接收方地址 <br>PUBLISHER_METADATA |
| token_address | — | 0 | 1 | STRING | REQUIRED | ERC20 token address | 代币 · 地址 <br>PUBLISHER_METADATA |
| transaction_hash | — | 0 | 5 | STRING | REQUIRED | Transaction hash | 交易哈希 <br>PUBLISHER_METADATA |
| value | — | 0 | 4 | STRING | NULLABLE | Amount of tokens transferred (ERC20) / id of the token transferred (ERC721). Use safe_cast for casting to NUMERIC or FLOAT64 | 值 <br>PUBLISHER_METADATA |

#### tokens

<!-- atlas-table "bigquery-public-data.crypto_ethereum_classic.tokens" -->

`TABLE` · 粒度 代币、铸币记录或代币观测记录（按表名语义推定，未验证唯一键）。

原始表说明 Token data.<br>Data is exported using https://github.com/medvedev1088/ethereum-etl。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 1 | STRING | REQUIRED | The address of the ERC20 token | 地址 <br>PUBLISHER_METADATA |
| block_hash | — | 0 | 8 | STRING | REQUIRED | Hash of the block where this token was created | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 7 | INTEGER | REQUIRED | Block number where this token was created | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 6 | TIMESTAMP | REQUIRED | Timestamp of the block where this token was created | 区块时间戳 <br>PUBLISHER_METADATA |
| decimals | — | 0 | 4 | STRING | NULLABLE | The number of decimals the token uses. Use safe_cast for casting to NUMERIC or FLOAT64 | 小数位数 <br>PUBLISHER_METADATA |
| name | — | 0 | 3 | STRING | NULLABLE | The name of the ERC20 token | 名称 <br>PUBLISHER_METADATA |
| symbol | — | 0 | 2 | STRING | NULLABLE | The symbol of the ERC20 token | 符号 <br>PUBLISHER_METADATA |
| total_supply | — | 0 | 5 | STRING | NULLABLE | The total token supply. Use safe_cast for casting to NUMERIC or FLOAT64 | 总供应量 <br>PUBLISHER_METADATA |

#### traces

<!-- atlas-table "bigquery-public-data.crypto_ethereum_classic.traces" -->

`TABLE` · 粒度 执行轨迹条目（按表名语义推定，未验证唯一键）。

原始表说明 Traces exported using Parity trace module https://wiki.parity.io/JSONRPC-trace-module.<br>Data is exported using https://github.com/medvedev1088/ethereum-etl<br>。

分区 TIME_UNIT_COLUMN / block_timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_hash | — | 0 | 19 | STRING | REQUIRED | Hash of the block where this trace was in | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 18 | INTEGER | REQUIRED | Block number where this trace was in | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 17 | TIMESTAMP | REQUIRED | Timestamp of the block where this trace was in | 区块时间戳 <br>PUBLISHER_METADATA |
| call_type | — | 0 | 9 | STRING | NULLABLE | One of call, callcode, delegatecall, staticcall | 调用 · 类型 <br>PUBLISHER_METADATA |
| error | — | 0 | 15 | STRING | NULLABLE | Error if message call failed. This field doesn't contain top-level trace errors. | 错误 <br>PUBLISHER_METADATA |
| from_address | — | 0 | 3 | STRING | NULLABLE | Address of the sender, null when trace_type is genesis or reward | 发送方地址 <br>PUBLISHER_METADATA |
| gas | — | 0 | 11 | INTEGER | NULLABLE | Gas provided with the message call | Gas <br>PUBLISHER_METADATA |
| gas_used | — | 0 | 12 | INTEGER | NULLABLE | Gas used by the message call | 已消耗的 Gas <br>PUBLISHER_METADATA |
| input | — | 0 | 6 | STRING | NULLABLE | The data sent along with the message call | 输入 <br>PUBLISHER_METADATA |
| output | — | 0 | 7 | STRING | NULLABLE | The output of the message call, bytecode of contract when trace_type is create | 输出 <br>PUBLISHER_METADATA |
| reward_type | — | 0 | 10 | STRING | NULLABLE | One of block, uncle | 奖励 · 类型 <br>PUBLISHER_METADATA |
| status | — | 0 | 16 | INTEGER | NULLABLE | Either 1 (success) or 0 (failure, due to any operation that can cause the call itself or any top-level call to revert) | 状态码 <br>PUBLISHER_METADATA |
| subtraces | — | 0 | 13 | INTEGER | NULLABLE | Number of subtraces | 子轨迹 <br>PUBLISHER_METADATA |
| to_address | — | 0 | 4 | STRING | NULLABLE | Address of the receiver if trace_type is call, address of new contract or null if trace_type is create, beneficiary address if trace_type is suicide, miner address if trace_type is reward, shareholder address if trace_type is genesis, WithdrawDAO address if trace_type is daofork | 接收方地址 <br>PUBLISHER_METADATA |
| trace_address | — | 0 | 14 | STRING | NULLABLE | Comma separated list of trace address in call tree | 执行轨迹 · 地址 <br>PUBLISHER_METADATA |
| trace_id | — | 0 | 20 | STRING | NULLABLE | Unique string that identifies the trace. For transaction-scoped traces it is {trace_type}_{transaction_hash}_{trace_address}. For block-scoped traces it is {trace_type}_{block_number}_{index_within_block} | 执行轨迹 · 标识 <br>PUBLISHER_METADATA |
| trace_type | — | 0 | 8 | STRING | REQUIRED | One of call, create, suicide, reward, genesis, daofork | 执行轨迹 · 类型 <br>PUBLISHER_METADATA |
| transaction_hash | — | 0 | 1 | STRING | NULLABLE | Transaction hash where this trace was in | 交易哈希 <br>PUBLISHER_METADATA |
| transaction_index | — | 0 | 2 | INTEGER | NULLABLE | Integer of the transactions index position in the block | 交易在区块中的索引 <br>PUBLISHER_METADATA |
| value | — | 0 | 5 | NUMERIC | NULLABLE | Value transferred in Wei | 值 <br>PUBLISHER_METADATA |

#### transactions

<!-- atlas-table "bigquery-public-data.crypto_ethereum_classic.transactions" -->

`TABLE` · 粒度 交易（按表名语义推定，未验证唯一键）。

原始表说明 Each block in the blockchain is composed of zero or more transactions. Each transaction has a source address, a target address, an amount of Ether transferred, and an array of input bytes.<br>This table contains a set of all transactions from all blocks, and contains a block identifier to get associated block-specific information associated with each transaction.<br>Data is exported using https://github.com/medvedev1088/ethereum-etl<br>。

分区 TIME_UNIT_COLUMN / block_timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_hash | — | 0 | 17 | STRING | REQUIRED | Hash of the block where this transaction was in | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 16 | INTEGER | REQUIRED | Block number where this transaction was in | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 15 | TIMESTAMP | REQUIRED | Timestamp of the block where this transaction was in | 区块时间戳 <br>PUBLISHER_METADATA |
| from_address | — | 0 | 4 | STRING | REQUIRED | Address of the sender | 发送方地址 <br>PUBLISHER_METADATA |
| gas | — | 0 | 7 | INTEGER | NULLABLE | Gas provided by the sender | Gas <br>PUBLISHER_METADATA |
| gas_price | — | 0 | 8 | INTEGER | NULLABLE | Gas price provided by the sender in Wei | Gas 单价 <br>PUBLISHER_METADATA |
| hash | — | 0 | 1 | STRING | REQUIRED | Hash of the transaction | 哈希值 <br>PUBLISHER_METADATA |
| input | — | 0 | 9 | STRING | NULLABLE | The data sent along with the transaction | 输入 <br>PUBLISHER_METADATA |
| nonce | — | 0 | 2 | INTEGER | REQUIRED | The number of transactions made by the sender prior to this one | 随机数或序号 <br>PUBLISHER_METADATA |
| receipt_contract_address | — | 0 | 12 | STRING | NULLABLE | The contract address created, if the transaction was a contract creation, otherwise null | 回执 · 合约 · 地址 <br>PUBLISHER_METADATA |
| receipt_cumulative_gas_used | — | 0 | 10 | INTEGER | NULLABLE | The total amount of gas used when this transaction was executed in the block | 回执 · cumulative · Gas · 消耗（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| receipt_gas_used | — | 0 | 11 | INTEGER | NULLABLE | The amount of gas used by this specific transaction alone | 回执 · Gas · 消耗 <br>PUBLISHER_METADATA |
| receipt_root | — | 0 | 13 | STRING | NULLABLE | 32 bytes of post-transaction stateroot (pre Byzantium) | 回执 · 根 <br>PUBLISHER_METADATA |
| receipt_status | — | 0 | 14 | INTEGER | NULLABLE | Either 1 (success) or 0 (failure) (post Byzantium) | 回执 · 状态码 <br>PUBLISHER_METADATA |
| to_address | — | 0 | 5 | STRING | NULLABLE | Address of the receiver. null when its a contract creation transaction | 接收方地址 <br>PUBLISHER_METADATA |
| transaction_index | — | 0 | 3 | INTEGER | REQUIRED | Integer of the transactions index position in the block | 交易在区块中的索引 <br>PUBLISHER_METADATA |
| value | — | 0 | 6 | NUMERIC | NULLABLE | Value transferred in Wei | 值 <br>PUBLISHER_METADATA |

### classix-etc-data.crypto_ethereum_classic

<!-- atlas-dataset classix-etc-data.crypto_ethereum_classic 8 104 108 -->

**Mainnet / mainnet** · THIRD_PARTY · UNKNOWN · ACCESSIBLE

采集于 2026-11-26T11:46:54+00:00。位置 US。覆盖范围 —。

用途与来源说明 Ethereum Classic chain data exported by Classix from besu-archive-ar with ethereum-etl, crypto_ethereum schema。 [发现来源](https://classix.dev/etc-in-bigquery)

分类依据 发现来源中的链名称与数据集标识对照；Atlas 架构分类；侧链或执行子网按已采集范围标注；仅据 API 可访问性、结构与修订时间，生命周期待确认；公开目录上下文与数据集命名；未单列网络的链历史数据默认主网；项目所有者与发现来源。

[逻辑 ER 图源](../../diagrams/er/classix-etc-data.crypto_ethereum_classic.mmd) · 已采集 8 表、108 字段路径。

#### 逻辑关联

| 起始表和字段 | 目标表和字段 | 证据 | 说明 |
| --- | --- | --- | --- |
| classix-etc-data.crypto_ethereum_classic.token_transfers token_address | classix-etc-data.crypto_ethereum_classic.tokens address | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| classix-etc-data.crypto_ethereum_classic.logs transaction_hash | classix-etc-data.crypto_ethereum_classic.transactions hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| classix-etc-data.crypto_ethereum_classic.logs block_hash | classix-etc-data.crypto_ethereum_classic.blocks hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| classix-etc-data.crypto_ethereum_classic.traces block_hash | classix-etc-data.crypto_ethereum_classic.blocks hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| classix-etc-data.crypto_ethereum_classic.contracts block_hash | classix-etc-data.crypto_ethereum_classic.blocks hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| classix-etc-data.crypto_ethereum_classic.transactions block_hash | classix-etc-data.crypto_ethereum_classic.blocks hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| classix-etc-data.crypto_ethereum_classic.tokens block_hash | classix-etc-data.crypto_ethereum_classic.blocks hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| classix-etc-data.crypto_ethereum_classic.token_transfers transaction_hash | classix-etc-data.crypto_ethereum_classic.transactions hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| classix-etc-data.crypto_ethereum_classic.token_transfers block_hash | classix-etc-data.crypto_ethereum_classic.blocks hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| classix-etc-data.crypto_ethereum_classic.traces transaction_hash | classix-etc-data.crypto_ethereum_classic.transactions hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |

#### balances

<!-- atlas-table "classix-etc-data.crypto_ethereum_classic.balances" -->

`TABLE` · 粒度 包含 address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 ETC balance per address in wei, rebuilt weekly by etc-bq balances. eth_balance keeps the crypto_ethereum column name.。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 1 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| eth_balance | — | 0 | 2 | NUMERIC | NULLABLE | 未提供 | eth · 余额（NUMERIC）；部分术语和业务口径待核验。 <br>INFERRED |

#### blocks

<!-- atlas-table "classix-etc-data.crypto_ethereum_classic.blocks" -->

`TABLE` · 粒度 区块（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / timestamp / MONTH。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| base_fee_per_gas | — | 0 | 19 | INTEGER | NULLABLE | Protocol base fee per gas, which can move up or down | 每单位 Gas 的基础费用 <br>PUBLISHER_METADATA |
| blob_gas_used | — | 0 | 22 | INTEGER | NULLABLE | The total amount of blob gas consumed by transactions in the block | blob · Gas · 消耗（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| difficulty | — | 0 | 12 | NUMERIC | NULLABLE | Integer of the difficulty for this block | 难度 <br>PUBLISHER_METADATA |
| excess_blob_gas | — | 0 | 23 | INTEGER | NULLABLE | A running total of blob gas consumed in excess of the target, prior to the block. This is used to set blob gas pricing | excess · blob · Gas（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| extra_data | — | 0 | 15 | STRING | NULLABLE | The extra data field of this block | 额外 · 数据 <br>PUBLISHER_METADATA |
| gas_limit | — | 0 | 16 | INTEGER | NULLABLE | The maximum gas allowed in this block | Gas · 上限 <br>PUBLISHER_METADATA |
| gas_used | — | 0 | 17 | INTEGER | NULLABLE | The total used gas by all transactions in this block | 已消耗的 Gas <br>PUBLISHER_METADATA |
| hash | — | 0 | 3 | STRING | REQUIRED | Hash of the block | 哈希值 <br>PUBLISHER_METADATA |
| logs_bloom | — | 0 | 7 | STRING | NULLABLE | The bloom filter for the logs of the block | 日志 · 布隆过滤器 <br>PUBLISHER_METADATA |
| miner | — | 0 | 11 | STRING | NULLABLE | The address of the beneficiary to whom the mining rewards were given | 矿工 <br>PUBLISHER_METADATA |
| nonce | — | 0 | 5 | STRING | REQUIRED | Hash of the generated proof-of-work | 随机数或序号 <br>PUBLISHER_METADATA |
| number | — | 0 | 2 | INTEGER | REQUIRED | The block number | 编号 <br>PUBLISHER_METADATA |
| parent_hash | — | 0 | 4 | STRING | NULLABLE | Hash of the parent block | 父级哈希 <br>PUBLISHER_METADATA |
| receipts_root | — | 0 | 10 | STRING | NULLABLE | The root of the receipts trie of the block | 交易回执树的根哈希 <br>PUBLISHER_METADATA |
| sha3_uncles | — | 0 | 6 | STRING | NULLABLE | SHA3 of the uncles data in the block | SHA-3 · 叔块 <br>PUBLISHER_METADATA |
| size | — | 0 | 14 | INTEGER | NULLABLE | The size of this block in bytes | 大小 <br>PUBLISHER_METADATA |
| state_root | — | 0 | 9 | STRING | NULLABLE | The root of the final state trie of the block | 状态 · 根 <br>PUBLISHER_METADATA |
| timestamp | — | 0 | 1 | TIMESTAMP | REQUIRED | The timestamp for when the block was collated | 时间戳 <br>PUBLISHER_METADATA |
| total_difficulty | — | 0 | 13 | NUMERIC | NULLABLE | Integer of the total difficulty of the chain until this block | 总计 · 难度 <br>PUBLISHER_METADATA |
| transaction_count | — | 0 | 18 | INTEGER | NULLABLE | The number of transactions in the block | 交易 · 数量 <br>PUBLISHER_METADATA |
| transactions_root | — | 0 | 8 | STRING | NULLABLE | The root of the transaction trie of the block | 交易 · 根 <br>PUBLISHER_METADATA |
| withdrawals | — | 0 | 21 | RECORD | REPEATED | Validator withdrawals | 提款 <br>PUBLISHER_METADATA |
| withdrawals.address | withdrawals | 1 | 3 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| withdrawals.amount | withdrawals | 1 | 4 | STRING | NULLABLE | 未提供 | 金额 <br>INFERRED |
| withdrawals.index | withdrawals | 1 | 1 | INTEGER | NULLABLE | 未提供 | 索引 <br>INFERRED |
| withdrawals.validator_index | withdrawals | 1 | 2 | INTEGER | NULLABLE | 未提供 | 验证者 · 索引 <br>INFERRED |
| withdrawals_root | — | 0 | 20 | STRING | NULLABLE | The root of the withdrawal trie of the block | 提款 · 根 <br>PUBLISHER_METADATA |

#### contracts

<!-- atlas-table "classix-etc-data.crypto_ethereum_classic.contracts" -->

`TABLE` · 粒度 合约或部署记录（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / block_timestamp / MONTH。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 1 | STRING | REQUIRED | Address of the contract | 地址 <br>PUBLISHER_METADATA |
| block_hash | — | 0 | 8 | STRING | REQUIRED | Hash of the block where this contract was created | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 7 | INTEGER | REQUIRED | Block number where this contract was created | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 6 | TIMESTAMP | REQUIRED | Timestamp of the block where this contract was created | 区块时间戳 <br>PUBLISHER_METADATA |
| bytecode | — | 0 | 2 | STRING | NULLABLE | Bytecode of the contract | 字节码 <br>PUBLISHER_METADATA |
| function_sighashes | — | 0 | 3 | STRING | REPEATED | 4-byte function signature hashes | 函数签名哈希集合 <br>PUBLISHER_METADATA |
| is_erc20 | — | 0 | 4 | BOOLEAN | NULLABLE | Whether this contract is an ERC20 contract | 是否 · ERC-20 <br>PUBLISHER_METADATA |
| is_erc721 | — | 0 | 5 | BOOLEAN | NULLABLE | Whether this contract is an ERC721 contract | 是否 · ERC-721 <br>PUBLISHER_METADATA |

#### logs

<!-- atlas-table "classix-etc-data.crypto_ethereum_classic.logs" -->

`TABLE` · 粒度 日志条目（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / block_timestamp / MONTH。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 4 | STRING | NULLABLE | Address from which this log originated | 地址 <br>PUBLISHER_METADATA |
| block_hash | — | 0 | 9 | STRING | REQUIRED | Hash of the block where this log was in | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 8 | INTEGER | REQUIRED | The block number where this log was in | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 7 | TIMESTAMP | REQUIRED | Timestamp of the block where this log was in | 区块时间戳 <br>PUBLISHER_METADATA |
| data | — | 0 | 5 | STRING | NULLABLE | Contains one or more 32 Bytes non-indexed arguments of the log | 数据 <br>PUBLISHER_METADATA |
| log_index | — | 0 | 1 | INTEGER | REQUIRED | Integer of the log index position in the block | 日志的索引 <br>PUBLISHER_METADATA |
| topics | — | 0 | 6 | STRING | REPEATED | Indexed log arguments (0 to 4 32-byte hex strings). (In solidity: The first topic is the hash of the signature of the event (e.g. Deposit(address,bytes32,uint256)), except you declared the event with the anonymous specifier.) | 主题 <br>PUBLISHER_METADATA |
| transaction_hash | — | 0 | 2 | STRING | REQUIRED | Hash of the transactions this log was created from | 交易哈希 <br>PUBLISHER_METADATA |
| transaction_index | — | 0 | 3 | INTEGER | REQUIRED | Integer of the transactions index position log was created from | 交易在区块中的索引 <br>PUBLISHER_METADATA |

#### token_transfers

<!-- atlas-table "classix-etc-data.crypto_ethereum_classic.token_transfers" -->

`TABLE` · 粒度 代币转账条目（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / block_timestamp / MONTH。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_hash | — | 0 | 9 | STRING | REQUIRED | Hash of the block where this transfer was in | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 8 | INTEGER | REQUIRED | Block number where this transfer was in | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 7 | TIMESTAMP | REQUIRED | Timestamp of the block where this transfer was in | 区块时间戳 <br>PUBLISHER_METADATA |
| from_address | — | 0 | 2 | STRING | NULLABLE | Address of the sender | 发送方地址 <br>PUBLISHER_METADATA |
| log_index | — | 0 | 6 | INTEGER | REQUIRED | Log index in the transaction receipt | 日志的索引 <br>PUBLISHER_METADATA |
| to_address | — | 0 | 3 | STRING | NULLABLE | Address of the receiver | 接收方地址 <br>PUBLISHER_METADATA |
| token_address | — | 0 | 1 | STRING | REQUIRED | ERC20 token address | 代币 · 地址 <br>PUBLISHER_METADATA |
| transaction_hash | — | 0 | 5 | STRING | REQUIRED | Transaction hash | 交易哈希 <br>PUBLISHER_METADATA |
| value | — | 0 | 4 | STRING | NULLABLE | Amount of tokens transferred (ERC20) / id of the token transferred (ERC721). Use safe_cast for casting to NUMERIC or FLOAT64 | 值 <br>PUBLISHER_METADATA |

#### tokens

<!-- atlas-table "classix-etc-data.crypto_ethereum_classic.tokens" -->

`TABLE` · 粒度 代币、铸币记录或代币观测记录（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / block_timestamp / MONTH。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 1 | STRING | REQUIRED | The address of the ERC20 token | 地址 <br>PUBLISHER_METADATA |
| block_hash | — | 0 | 8 | STRING | REQUIRED | Hash of the block where this token was created | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 7 | INTEGER | REQUIRED | Block number where this token was created | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 6 | TIMESTAMP | REQUIRED | Timestamp of the block where this token was created | 区块时间戳 <br>PUBLISHER_METADATA |
| decimals | — | 0 | 4 | STRING | NULLABLE | The number of decimals the token uses. Use safe_cast for casting to NUMERIC or FLOAT64 | 小数位数 <br>PUBLISHER_METADATA |
| name | — | 0 | 3 | STRING | NULLABLE | The name of the ERC20 token | 名称 <br>PUBLISHER_METADATA |
| symbol | — | 0 | 2 | STRING | NULLABLE | The symbol of the ERC20 token | 符号 <br>PUBLISHER_METADATA |
| total_supply | — | 0 | 5 | STRING | NULLABLE | The total token supply. Use safe_cast for casting to NUMERIC or FLOAT64 | 总供应量 <br>PUBLISHER_METADATA |

#### traces

<!-- atlas-table "classix-etc-data.crypto_ethereum_classic.traces" -->

`TABLE` · 粒度 执行轨迹条目（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / block_timestamp / MONTH。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_hash | — | 0 | 20 | STRING | REQUIRED | Hash of the block where this trace was in | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 19 | INTEGER | REQUIRED | Block number where this trace was in | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 18 | TIMESTAMP | REQUIRED | Timestamp of the block where this trace was in | 区块时间戳 <br>PUBLISHER_METADATA |
| call_type | — | 0 | 9 | STRING | NULLABLE | One of call, callcode, delegatecall, staticcall | 调用 · 类型 <br>PUBLISHER_METADATA |
| error | — | 0 | 15 | STRING | NULLABLE | Error if message call failed. This field doesn't contain top-level trace errors. | 错误 <br>PUBLISHER_METADATA |
| from_address | — | 0 | 3 | STRING | NULLABLE | Address of the sender, null when trace_type is genesis or reward | 发送方地址 <br>PUBLISHER_METADATA |
| gas | — | 0 | 11 | INTEGER | NULLABLE | Gas provided with the message call | Gas <br>PUBLISHER_METADATA |
| gas_used | — | 0 | 12 | INTEGER | NULLABLE | Gas used by the message call | 已消耗的 Gas <br>PUBLISHER_METADATA |
| input | — | 0 | 6 | STRING | NULLABLE | The data sent along with the message call | 输入 <br>PUBLISHER_METADATA |
| output | — | 0 | 7 | STRING | NULLABLE | The output of the message call, bytecode of contract when trace_type is create | 输出 <br>PUBLISHER_METADATA |
| reward_type | — | 0 | 10 | STRING | NULLABLE | One of block, uncle | 奖励 · 类型 <br>PUBLISHER_METADATA |
| status | — | 0 | 16 | INTEGER | NULLABLE | Either 1 (success) or 0 (failure, due to any operation that can cause the call itself or any top-level call to revert) | 状态码 <br>PUBLISHER_METADATA |
| subtraces | — | 0 | 13 | INTEGER | NULLABLE | Number of subtraces | 子轨迹 <br>PUBLISHER_METADATA |
| to_address | — | 0 | 4 | STRING | NULLABLE | Address of the receiver if trace_type is call, address of new contract or null if trace_type is create, beneficiary address if trace_type is suicide, miner address if trace_type is reward, shareholder address if trace_type is genesis, WithdrawDAO address if trace_type is daofork | 接收方地址 <br>PUBLISHER_METADATA |
| trace_address | — | 0 | 14 | STRING | NULLABLE | Comma separated list of trace address in call tree | 执行轨迹 · 地址 <br>PUBLISHER_METADATA |
| trace_id | — | 0 | 17 | STRING | NULLABLE | Unique string that identifies the trace. For transaction-scoped traces it is {trace_type}_{transaction_hash}_{trace_address}. For block-scoped traces it is {trace_type}_{block_number}_{index_within_block} | 执行轨迹 · 标识 <br>PUBLISHER_METADATA |
| trace_type | — | 0 | 8 | STRING | REQUIRED | One of call, create, suicide, reward, genesis, daofork | 执行轨迹 · 类型 <br>PUBLISHER_METADATA |
| transaction_hash | — | 0 | 1 | STRING | NULLABLE | Transaction hash where this trace was in | 交易哈希 <br>PUBLISHER_METADATA |
| transaction_index | — | 0 | 2 | INTEGER | NULLABLE | Integer of the transactions index position in the block | 交易在区块中的索引 <br>PUBLISHER_METADATA |
| value | — | 0 | 5 | NUMERIC | NULLABLE | Value transferred in Wei | 值 <br>PUBLISHER_METADATA |

#### transactions

<!-- atlas-table "classix-etc-data.crypto_ethereum_classic.transactions" -->

`TABLE` · 粒度 交易（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / block_timestamp / MONTH。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| blob_versioned_hashes | — | 0 | 23 | STRING | REPEATED | A list of hashed outputs from kzg_to_versioned_hash | `blob_versioned_hashes` 字段（STRING，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| block_hash | — | 0 | 17 | STRING | REQUIRED | Hash of the block where this transaction was in | 区块哈希 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 16 | INTEGER | REQUIRED | Block number where this transaction was in | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 15 | TIMESTAMP | REQUIRED | Timestamp of the block where this transaction was in | 区块时间戳 <br>PUBLISHER_METADATA |
| from_address | — | 0 | 4 | STRING | REQUIRED | Address of the sender | 发送方地址 <br>PUBLISHER_METADATA |
| gas | — | 0 | 7 | INTEGER | NULLABLE | Gas provided by the sender | Gas <br>PUBLISHER_METADATA |
| gas_price | — | 0 | 8 | INTEGER | NULLABLE | Gas price provided by the sender in Wei | Gas 单价 <br>PUBLISHER_METADATA |
| hash | — | 0 | 1 | STRING | REQUIRED | Hash of the transaction | 哈希值 <br>PUBLISHER_METADATA |
| input | — | 0 | 9 | STRING | NULLABLE | The data sent along with the transaction | 输入 <br>PUBLISHER_METADATA |
| max_fee_per_blob_gas | — | 0 | 22 | INTEGER | NULLABLE | The maximum fee a user is willing to pay per blob gas | 最大 · 手续费 · 每 · blob · Gas（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| max_fee_per_gas | — | 0 | 18 | INTEGER | NULLABLE | Total fee that covers both base and priority fees | 每单位 Gas 的费用上限 <br>PUBLISHER_METADATA |
| max_priority_fee_per_gas | — | 0 | 19 | INTEGER | NULLABLE | Fee given to miners to incentivize them to include the transaction | 每单位 Gas 的优先费用上限 <br>PUBLISHER_METADATA |
| nonce | — | 0 | 2 | INTEGER | REQUIRED | The number of transactions made by the sender prior to this one | 随机数或序号 <br>PUBLISHER_METADATA |
| receipt_blob_gas_price | — | 0 | 24 | INTEGER | NULLABLE | Blob gas price | 回执 · blob · Gas · 价格（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| receipt_blob_gas_used | — | 0 | 25 | INTEGER | NULLABLE | Blob gas used | 回执 · blob · Gas · 消耗（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| receipt_contract_address | — | 0 | 12 | STRING | NULLABLE | The contract address created, if the transaction was a contract creation, otherwise null | 回执 · 合约 · 地址 <br>PUBLISHER_METADATA |
| receipt_cumulative_gas_used | — | 0 | 10 | INTEGER | NULLABLE | The total amount of gas used when this transaction was executed in the block | 回执 · cumulative · Gas · 消耗（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| receipt_effective_gas_price | — | 0 | 21 | INTEGER | NULLABLE | The actual value per gas deducted from the senders account. Replacement of gas_price after EIP-1559 | 回执 · 实际生效 · Gas · 价格 <br>PUBLISHER_METADATA |
| receipt_gas_used | — | 0 | 11 | INTEGER | NULLABLE | The amount of gas used by this specific transaction alone | 回执 · Gas · 消耗 <br>PUBLISHER_METADATA |
| receipt_root | — | 0 | 13 | STRING | NULLABLE | 32 bytes of post-transaction stateroot (pre Byzantium) | 回执 · 根 <br>PUBLISHER_METADATA |
| receipt_status | — | 0 | 14 | INTEGER | NULLABLE | Either 1 (success) or 0 (failure) (post Byzantium) | 回执 · 状态码 <br>PUBLISHER_METADATA |
| to_address | — | 0 | 5 | STRING | NULLABLE | Address of the receiver. null when its a contract creation transaction | 接收方地址 <br>PUBLISHER_METADATA |
| transaction_index | — | 0 | 3 | INTEGER | REQUIRED | Integer of the transactions index position in the block | 交易在区块中的索引 <br>PUBLISHER_METADATA |
| transaction_type | — | 0 | 20 | INTEGER | NULLABLE | Transaction type. One of 0 (Legacy), 1 (Legacy), 2 (EIP-1559) | 交易 · 类型 <br>PUBLISHER_METADATA |
| value | — | 0 | 6 | NUMERIC | NULLABLE | Value transferred in Wei | 值 <br>PUBLISHER_METADATA |

## 同链版本与跨链对照

| 数据集 A | 数据集 B | 同名表 | 表名 | 字段类型 | 嵌套 | 物理设计 |
| --- | --- | --- | --- | --- | --- | --- |
| bigquery-public-data.crypto_ethereum_classic | public-data-finance.crypto_ethereum_kovan | 8 | 1.000 | 0.946 | 1.000 | 0.875 |
| classix-etc-data.crypto_ethereum_classic | public-data-finance.crypto_ethereum_kovan | 8 | 1.000 | 0.928 | 0.750 | 0.125 |
| bigquery-public-data.crypto_ethereum_classic | bigquery-public-data.crypto_polygon | 7 | 0.778 | 0.952 | 1.000 | 0.857 |
| bigquery-public-data.crypto_ethereum_classic | public-data-finance.crypto_polygon | 7 | 0.778 | 0.952 | 1.000 | 0.857 |

- **bigquery-public-data.crypto_ethereum_classic** ↔ **classix-etc-data.crypto_ethereum_classic**。仅左 —，仅右 —，同名结构有变 `balances`, `blocks`, `traces`, `transactions`，物理设计有变 `blocks`, `contracts`, `logs`, `token_transfers`, `tokens`, `traces`, `transactions`。

## 已知限制

中文说明为 Atlas 术语解释。业务含义待核验的字段保留 API 类型与模式。同名字段可能具有不同业务语义。逻辑关联未用链上数据验证唯一性、引用完整性或基数。
