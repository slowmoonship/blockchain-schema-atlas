# Aptos · BigQuery 数据字典

快照 UTC **2026-11-26-review**。

架构标签 Move-based、Account-based。Atlas 研究分类；支持重叠；所覆盖网络与数据范围见 dwd_datasets。

[返回全局目录](../index.md) · [分析口径](../data_dictionary.md)

## 数据集与表

### bigquery-public-data.crypto_aptos_mainnet_us

<!-- atlas-dataset bigquery-public-data.crypto_aptos_mainnet_us 8 109 188 -->

**Mainnet / mainnet** · THIRD_PARTY_GOOGLE_HOSTED · UNKNOWN · ACCESSIBLE

采集于 2026-11-26T11:46:51+00:00。位置 US。覆盖范围 —。

用途与来源说明 A community Analytics Hub exchange for the Aptos *mainnet* blockchain. Powered by Google Cloud BigQuery.<br><br>Source listing: &#91;Aptos Blockchain - Mainnet - Community Preview&#93;(/bigquery;cameo=analyticshub;pageName=listing-detail;pageResource=487975363010.us.aptos_blockchain_mainnet_community_preview_18f2dce18a9.aptos_blockchain_mainnet_community_preview_18f2df1d7d3)。 [发现来源](https://aptos.guide/build/apis/data-providers)

分类依据 数据集标识与链名称映射；Atlas 架构分类；侧链或执行子网按已采集范围标注；仅据 API 可访问性、结构与修订时间，生命周期待确认；公开目录上下文与数据集命名；未单列网络的链历史数据默认主网；BigQuery 原始说明中的社区或生产者署名。

[逻辑 ER 图源](../../diagrams/er/bigquery-public-data.crypto_aptos_mainnet_us.mmd) · 已采集 8 表、188 字段路径。

#### 逻辑关联

| 起始表和字段 | 目标表和字段 | 证据 | 说明 |
| --- | --- | --- | --- |
| bigquery-public-data.crypto_aptos_mainnet_us.signatures tx_hash | bigquery-public-data.crypto_aptos_mainnet_us.transactions tx_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_aptos_mainnet_us.table_items tx_hash | bigquery-public-data.crypto_aptos_mainnet_us.transactions tx_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_aptos_mainnet_us.changes tx_hash | bigquery-public-data.crypto_aptos_mainnet_us.transactions tx_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_aptos_mainnet_us.events tx_hash | bigquery-public-data.crypto_aptos_mainnet_us.transactions tx_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_aptos_mainnet_us.modules tx_hash | bigquery-public-data.crypto_aptos_mainnet_us.transactions tx_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_aptos_mainnet_us.resources tx_hash | bigquery-public-data.crypto_aptos_mainnet_us.transactions tx_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |

#### blocks

<!-- atlas-table "bigquery-public-data.crypto_aptos_mainnet_us.blocks" -->

`TABLE` · 粒度 区块（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 INTEGER_RANGE / block_height / —。 分区过滤 —。 聚簇 block_timestamp, blockmetadata_tx_version, proposer, round。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_hash | — | 0 | 1 | STRING | REQUIRED | The block's hash. | 区块哈希 <br>PUBLISHER_METADATA |
| block_height | — | 0 | 4 | INTEGER | REQUIRED | The block height. | 区块 · 高度 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | The timestamp of when the block was finalized. | 区块时间戳 <br>PUBLISHER_METADATA |
| block_unixtimestamp | — | 0 | 3 | RECORD | REQUIRED | The unix timestamp of when the block was finalized. | Unix 格式的区块时间戳 <br>PUBLISHER_METADATA |
| block_unixtimestamp.nanos | block_unixtimestamp | 1 | 2 | INTEGER | REQUIRED | The number of nanoseconds that have elapsed since the beginning of the second specified in the seconds field. | 纳秒 <br>PUBLISHER_METADATA |
| block_unixtimestamp.seconds | block_unixtimestamp | 1 | 1 | INTEGER | REQUIRED | The number of seconds since the unix epoch. | 秒 <br>PUBLISHER_METADATA |
| blockmetadata_tx_version | — | 0 | 5 | INTEGER | REQUIRED | The transaction version belongs to the block metadata transaction. | blockmetadata · 交易 · 版本（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| previous_block_votes_bitvec | — | 0 | 7 | BYTES | REQUIRED | The previous vote blocks. | 前一项 · 区块 · 投票 · bitvec（BYTES）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| proposer | — | 0 | 8 | STRING | REQUIRED | The address of the account that proposed the block.  Represented as a hex encoded 32 byte Aptos account address represented as a 64 character string, left-padded with zeros. | 提议者 <br>PUBLISHER_METADATA |
| round | — | 0 | 6 | INTEGER | REQUIRED | The shared counter used to select leaders during an epoch of the consensus protocol. | 轮次 <br>PUBLISHER_METADATA |

#### changes

<!-- atlas-table "bigquery-public-data.crypto_aptos_mainnet_us.changes" -->

`TABLE` · 粒度 包含 tx_hash、block_height、address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 INTEGER_RANGE / block_height / —。 分区过滤 —。 聚簇 block_timestamp, tx_version, change_type, state_key_hash。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 9 | STRING | NULLABLE | A hex encoded 32 byte Aptos account address.  This is represented in a string as a 64 character hex string, left padded with zeros. | 地址 <br>PUBLISHER_METADATA |
| block_height | — | 0 | 1 | INTEGER | REQUIRED | The block height this change occurred during. | 区块 · 高度 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | The timestamp of the block this change occurred during. | 区块时间戳 <br>PUBLISHER_METADATA |
| block_unixtimestamp | — | 0 | 3 | RECORD | REQUIRED | The unix timestamp of when the block was finalized. | Unix 格式的区块时间戳 <br>PUBLISHER_METADATA |
| block_unixtimestamp.nanos | block_unixtimestamp | 1 | 2 | INTEGER | REQUIRED | The number of nanoseconds that have elapsed since the beginning of the second specified in the seconds field. | 纳秒 <br>PUBLISHER_METADATA |
| block_unixtimestamp.seconds | block_unixtimestamp | 1 | 1 | INTEGER | REQUIRED | The number of seconds since the unix epoch. | 秒 <br>PUBLISHER_METADATA |
| change_index | — | 0 | 7 | INTEGER | REQUIRED | The index of the change within the transaction. | 变动 · 索引 <br>PUBLISHER_METADATA |
| change_type | — | 0 | 8 | STRING | REQUIRED | The type of change, either `delete_module`, `write_module`, `delete_resource`, `write_resource`, `delete_table_item`, or `write_table_item`. | 变更类型 <br>PUBLISHER_METADATA |
| state_key_hash | — | 0 | 10 | STRING | REQUIRED | The state key hash | 状态 · 键 · 哈希值 <br>PUBLISHER_METADATA |
| tx_hash | — | 0 | 5 | STRING | REQUIRED | The hash of the transaction containing the change. | 交易 · 哈希值 <br>PUBLISHER_METADATA |
| tx_sequence_number | — | 0 | 6 | INTEGER | NULLABLE | Only applicable with changes occuring during a `user` transactions, represents the `n` transaction committed by the account, and is incremented each time an account commits a transaction.  Can be used as an unique identifier for a transaction among a singular user. | 交易 · 序号 · 编号 <br>PUBLISHER_METADATA |
| tx_sequence_number_big | — | 0 | 11 | NUMERIC | NULLABLE | 未提供 | 交易 · 序号 · 编号 · 大数 <br>INFERRED |
| tx_version | — | 0 | 4 | INTEGER | REQUIRED | The version of the transaction containing the change. | 交易 · 版本 <br>PUBLISHER_METADATA |

#### events

<!-- atlas-table "bigquery-public-data.crypto_aptos_mainnet_us.events" -->

`TABLE` · 粒度 事件（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 INTEGER_RANGE / block_height / —。 分区过滤 —。 聚簇 block_timestamp, tx_version, event_type, address。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 8 | STRING | REQUIRED | A hex encoded 32 byte Aptos account address represented as a 64 character string, left-padded with zeros. | 地址 <br>PUBLISHER_METADATA |
| block_height | — | 0 | 1 | INTEGER | REQUIRED | The block height this event occurred during. | 区块 · 高度 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | The timestamp of when the block this event occurred during was finalized. | 区块时间戳 <br>PUBLISHER_METADATA |
| block_unixtimestamp | — | 0 | 3 | RECORD | REQUIRED | The unix timestamp of when the block was finalized. | Unix 格式的区块时间戳 <br>PUBLISHER_METADATA |
| block_unixtimestamp.nanos | block_unixtimestamp | 1 | 2 | INTEGER | REQUIRED | The number of nanoseconds that have elapsed since the beginning of the second specified in the seconds field. | 纳秒 <br>PUBLISHER_METADATA |
| block_unixtimestamp.seconds | block_unixtimestamp | 1 | 1 | INTEGER | REQUIRED | The number of seconds since the unix epoch. | 秒 <br>PUBLISHER_METADATA |
| creation_num | — | 0 | 9 | INTEGER | REQUIRED | 64bit unsigned incremental integer for events on each address. | creation · 数量或编号（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| data | — | 0 | 12 | JSON | REQUIRED | The event data. | 数据 <br>PUBLISHER_METADATA |
| event_index | — | 0 | 7 | INTEGER | REQUIRED | The index of the events within the transaction. | 事件 · 索引 <br>PUBLISHER_METADATA |
| event_type | — | 0 | 11 | STRING | REQUIRED | String representation of an on-chain Move type tag that is exposed in transaction payload. Values: `bool`, `u8`, `u16`, `u32`, `u64`, `u128`, `u256`, `address`, `signer`, vectors as `vector&lt;{non-reference MoveTypeId}&gt;`, and structs as `{address}::{module_name}::{struct_name}::&lt;{generic types}&gt;`.  Note addresses will be standardized to a 64 character string, left-padded with zeros. | 事件 · 类型 <br>PUBLISHER_METADATA |
| sequence_number | — | 0 | 10 | INTEGER | REQUIRED | Sequence number as an unsigned integer within an event. | 序列编号 <br>PUBLISHER_METADATA |
| tx_hash | — | 0 | 5 | STRING | REQUIRED | The transaction hash that this event occurred during. | 交易 · 哈希值 <br>PUBLISHER_METADATA |
| tx_sequence_number | — | 0 | 6 | INTEGER | NULLABLE | Only applicable with changes occuring during a `user` transactions, represents the `n` transaction committed by the account, and is incremented each time an account commits a transaction.  Can be used as an unique identifier for a transaction among a singular user.  | 交易 · 序号 · 编号 <br>PUBLISHER_METADATA |
| tx_sequence_number_big | — | 0 | 13 | NUMERIC | NULLABLE | 未提供 | 交易 · 序号 · 编号 · 大数 <br>INFERRED |
| tx_version | — | 0 | 4 | INTEGER | REQUIRED | The transaction version that this event occurred during. | 交易 · 版本 <br>PUBLISHER_METADATA |

#### modules

<!-- atlas-table "bigquery-public-data.crypto_aptos_mainnet_us.modules" -->

`TABLE` · 粒度 模块或模块变更记录（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 INTEGER_RANGE / block_height / —。 分区过滤 —。 聚簇 block_timestamp, tx_version, name, address。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 8 | STRING | REQUIRED | A hex encoded 32 byte Aptos account address represented as a 64 character string, left-padded with zeros. | 地址 <br>PUBLISHER_METADATA |
| block_height | — | 0 | 1 | INTEGER | REQUIRED | The block height when the module was written/modified/deleted. | 区块 · 高度 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | The timestamp of when the block that contains the module was written/modified/deleted. | 区块时间戳 <br>PUBLISHER_METADATA |
| block_unixtimestamp | — | 0 | 3 | RECORD | REQUIRED | The unix timestamp of when the block was finalized. | Unix 格式的区块时间戳 <br>PUBLISHER_METADATA |
| block_unixtimestamp.nanos | block_unixtimestamp | 1 | 2 | INTEGER | REQUIRED | The number of nanoseconds that have elapsed since the beginning of the second specified in the seconds field. | 纳秒 <br>PUBLISHER_METADATA |
| block_unixtimestamp.seconds | block_unixtimestamp | 1 | 1 | INTEGER | REQUIRED | The number of seconds since the unix epoch. | 秒 <br>PUBLISHER_METADATA |
| bytecode | — | 0 | 7 | BYTES | REQUIRED | The bytecode associated with this module. | 字节码 <br>PUBLISHER_METADATA |
| change_index | — | 0 | 6 | INTEGER | REQUIRED | The index of the change in the transaction where the module was written/modified/deleted. | 变动 · 索引 <br>PUBLISHER_METADATA |
| exposed_functions | — | 0 | 11 | RECORD | REPEATED | Records of the public functions of the modules, may be empty if missing ABI info. | `exposed_functions` 字段（RECORD，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| exposed_functions.generic_type_params | exposed_functions | 1 | 4 | RECORD | REPEATED | The generic type parameters' constraints. | 泛型 · 类型 · 参数 <br>PUBLISHER_METADATA |
| exposed_functions.generic_type_params.constraints | exposed_functions.generic_type_params | 2 | 1 | STRING | REPEATED | The constraints associated with the parameter. | 约束 <br>PUBLISHER_METADATA |
| exposed_functions.is_entry | exposed_functions | 1 | 3 | BOOLEAN | REQUIRED | Whether the function can be called as an entry function directly in a transaction. | 是否 · 条目 <br>PUBLISHER_METADATA |
| exposed_functions.name | exposed_functions | 1 | 1 | STRING | REQUIRED | The name of the exposed function. | 名称 <br>PUBLISHER_METADATA |
| exposed_functions.params | exposed_functions | 1 | 5 | STRING | REPEATED | Parameters associated with the move function. | 参数 <br>PUBLISHER_METADATA |
| exposed_functions.return | exposed_functions | 1 | 6 | STRING | REPEATED | Return type of the function. | `return` 字段（STRING，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| exposed_functions.visibility | exposed_functions | 1 | 2 | STRING | REQUIRED | Move function visibility.  Should be `private`, `public`, or `friend`. | `visibility` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| friends | — | 0 | 10 | RECORD | REPEATED | Friends of the module, may be empty if missing ABI info. | `friends` 字段（RECORD，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| friends.address | friends | 1 | 1 | STRING | REQUIRED | A hex encoded 32 byte Aptos account address represented as a 64 character string, left-padded with zeros. | 地址 <br>PUBLISHER_METADATA |
| friends.name | friends | 1 | 2 | STRING | REQUIRED | The name of the friend. | 名称 <br>PUBLISHER_METADATA |
| name | — | 0 | 9 | STRING | NULLABLE | The name of the module, may not be available if missing ABI info. | 名称 <br>PUBLISHER_METADATA |
| structs | — | 0 | 12 | RECORD | REPEATED | Structs of the module, may be empty if missing ABI info. | `structs` 字段（RECORD，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| structs.abilities | structs | 1 | 3 | STRING | REPEATED | Abilities associated with the struct in the module. | `abilities` 字段（STRING，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| structs.fields | structs | 1 | 5 | RECORD | REPEATED | Field names associated with the struct in the module. | `fields` 字段（RECORD，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| structs.fields.name | structs.fields | 2 | 1 | STRING | REQUIRED | The name of the field. | 名称 <br>PUBLISHER_METADATA |
| structs.fields.type | structs.fields | 2 | 2 | STRING | REQUIRED | The field type. | 类型 <br>PUBLISHER_METADATA |
| structs.generic_type_params | structs | 1 | 4 | RECORD | REPEATED | The generic type parameters' constraints. | 泛型 · 类型 · 参数 <br>PUBLISHER_METADATA |
| structs.generic_type_params.constraints | structs.generic_type_params | 2 | 1 | STRING | REPEATED | The constraints associated with the parameter. | 约束 <br>PUBLISHER_METADATA |
| structs.generic_type_params.is_phantom | structs.generic_type_params | 2 | 2 | BOOLEAN | REQUIRED | Whether represents a phantom field | 是否 · phantom（BOOLEAN）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| structs.is_native | structs | 1 | 2 | BOOLEAN | REQUIRED | Whether the struct is native struct of the module. | 是否对应原生资产 <br>PUBLISHER_METADATA |
| structs.name | structs | 1 | 1 | STRING | REQUIRED | Name of the struct in the module. | 名称 <br>PUBLISHER_METADATA |
| tx_hash | — | 0 | 5 | STRING | REQUIRED | The hash of the transaction when the module was written/modified/deleted. | 交易 · 哈希值 <br>PUBLISHER_METADATA |
| tx_version | — | 0 | 4 | INTEGER | REQUIRED | The transaction version when the written/modified/deleted. | 交易 · 版本 <br>PUBLISHER_METADATA |

#### resources

<!-- atlas-table "bigquery-public-data.crypto_aptos_mainnet_us.resources" -->

`TABLE` · 粒度 资源或资源变更记录（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 INTEGER_RANGE / block_height / —。 分区过滤 —。 聚簇 block_timestamp, tx_version, change_type, address。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 8 | STRING | NULLABLE | A hex encoded 32 byte Aptos account address.  This is represented in a string as a 64 character hex string, left padded with zeros. | 地址 <br>PUBLISHER_METADATA |
| block_height | — | 0 | 1 | INTEGER | REQUIRED | The block height this resource write/delete occurred during. | 区块 · 高度 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | The timestamp of the block this change occurred during. | 区块时间戳 <br>PUBLISHER_METADATA |
| block_unixtimestamp | — | 0 | 3 | RECORD | REQUIRED | The unix timestamp of when the block was finalized. | Unix 格式的区块时间戳 <br>PUBLISHER_METADATA |
| block_unixtimestamp.nanos | block_unixtimestamp | 1 | 2 | INTEGER | REQUIRED | The number of nanoseconds that have elapsed since the beginning of the second specified in the seconds field. | 纳秒 <br>PUBLISHER_METADATA |
| block_unixtimestamp.seconds | block_unixtimestamp | 1 | 1 | INTEGER | REQUIRED | The number of seconds since the unix epoch. | 秒 <br>PUBLISHER_METADATA |
| change_index | — | 0 | 7 | INTEGER | REQUIRED | The index of the change within the transaction. | 变动 · 索引 <br>PUBLISHER_METADATA |
| change_type | — | 0 | 10 | STRING | REQUIRED | The type of change, either `delete_resource` or `write_resource`. | 变更类型 <br>PUBLISHER_METADATA |
| resource | — | 0 | 13 | JSON | NULLABLE | Applicable when type is `write_resource`, the data representing the resource. | 资源 <br>PUBLISHER_METADATA |
| state_key_hash | — | 0 | 9 | STRING | REQUIRED | The state key hash | 状态 · 键 · 哈希值 <br>PUBLISHER_METADATA |
| struct_tag | — | 0 | 11 | RECORD | NULLABLE | A struct tag representing the resource written. | 结构 · 标签 <br>PUBLISHER_METADATA |
| struct_tag.address | struct_tag | 1 | 1 | STRING | REQUIRED | A hex encoded 32 byte Aptos account address represented as a 64 character string, left-padded with zeros. | 地址 <br>PUBLISHER_METADATA |
| struct_tag.generic_type_params | struct_tag | 1 | 4 | STRING | REPEATED | List of the generic type parameters | 泛型 · 类型 · 参数 <br>PUBLISHER_METADATA |
| struct_tag.module | struct_tag | 1 | 2 | STRING | REQUIRED | Module of the struct tag | 模块 <br>PUBLISHER_METADATA |
| struct_tag.name | struct_tag | 1 | 3 | STRING | REQUIRED | The name of the struct tag | 名称 <br>PUBLISHER_METADATA |
| tx_hash | — | 0 | 5 | STRING | REQUIRED | The hash of the transaction containing the change. | 交易 · 哈希值 <br>PUBLISHER_METADATA |
| tx_sequence_number | — | 0 | 6 | INTEGER | NULLABLE | Only applicable with changes occuring during a `user` transactions, represents the `n` transaction committed by the account, and is incremented each time an account commits a transaction.  Can be used as an unique identifier for a transaction among a singular user.  | 交易 · 序号 · 编号 <br>PUBLISHER_METADATA |
| tx_sequence_number_big | — | 0 | 14 | NUMERIC | NULLABLE | 未提供 | 交易 · 序号 · 编号 · 大数 <br>INFERRED |
| tx_version | — | 0 | 4 | INTEGER | REQUIRED | The version of the transaction containing the change. | 交易 · 版本 <br>PUBLISHER_METADATA |
| type_str | — | 0 | 12 | STRING | NULLABLE | String representing the type of the resource. | 类型 · str（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |

#### signatures

<!-- atlas-table "bigquery-public-data.crypto_aptos_mainnet_us.signatures" -->

`TABLE` · 粒度 包含 tx_hash、block_height 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 INTEGER_RANGE / block_height / —。 分区过滤 —。 聚簇 block_timestamp, tx_version, build_type, signer。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_height | — | 0 | 1 | INTEGER | REQUIRED | The height of the block. | 区块 · 高度 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | Timestamp of when the block was finalized. | 区块时间戳 <br>PUBLISHER_METADATA |
| block_unixtimestamp | — | 0 | 3 | RECORD | REQUIRED | The unix timestamp of when the block was finalized. | Unix 格式的区块时间戳 <br>PUBLISHER_METADATA |
| block_unixtimestamp.nanos | block_unixtimestamp | 1 | 2 | INTEGER | REQUIRED | The number of nanoseconds that have elapsed since the beginning of the second specified in the seconds field. | 纳秒 <br>PUBLISHER_METADATA |
| block_unixtimestamp.seconds | block_unixtimestamp | 1 | 1 | INTEGER | REQUIRED | The number of seconds since the unix epoch. | 秒 <br>PUBLISHER_METADATA |
| build_type | — | 0 | 7 | STRING | REQUIRED | Describes how the signature was built: `ed25519`, `multi_ed25519`, `multi_agent`, `fee_payer`, `single_sender` | build · 类型（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| is_fee_payer | — | 0 | 11 | BOOLEAN | NULLABLE | Whether this signature was a fee payer signature. Null if not applicable. | 是否 · 手续费 · payer（BOOLEAN）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| is_secondary | — | 0 | 10 | BOOLEAN | NULLABLE | Whether this signature was a secondary signature.  Null if not applicable. | 是否 · secondary（BOOLEAN）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| is_sender | — | 0 | 12 | BOOLEAN | NULLABLE | Whether this signature was the sender signature. Null if not applicable. | 是否 · 发送方 <br>PUBLISHER_METADATA |
| public_key | — | 0 | 8 | RECORD | REQUIRED | The public key attached to the signature. | 公开 · 键 <br>PUBLISHER_METADATA |
| public_key.index | public_key | 1 | 3 | INTEGER | NULLABLE | Applicable when part of a Multi-Ed25519 | 索引 <br>PUBLISHER_METADATA |
| public_key.type | public_key | 1 | 1 | STRING | REQUIRED | The public key type: `unspecified`, `ed25519`, `secp256k1_ecdsa`, `secp256r1_ecdsa`. | 类型 <br>PUBLISHER_METADATA |
| public_key.value | public_key | 1 | 2 | STRING | REQUIRED | The hex value represents the public key. | 值 <br>PUBLISHER_METADATA |
| signature | — | 0 | 9 | RECORD | NULLABLE | The signature value attached to this signature.  If Null, the public key was a part of the transaction but did not sign. | 签名 <br>PUBLISHER_METADATA |
| signature.index | signature | 1 | 3 | INTEGER | NULLABLE | Applicable when signature was part of a multi key signature | 索引 <br>PUBLISHER_METADATA |
| signature.type | signature | 1 | 1 | STRING | REQUIRED | The public key type: `unspecified`, `ed25519`, `secp256k1_ecdsa`, `webauthn`, `ZkId`. | 类型 <br>PUBLISHER_METADATA |
| signature.value | signature | 1 | 2 | STRING | REQUIRED | The hex value representing the signature bytes. | 值 <br>PUBLISHER_METADATA |
| signer | — | 0 | 13 | STRING | REQUIRED | Address of the signer's account | 签名方 <br>PUBLISHER_METADATA |
| threshold | — | 0 | 6 | INTEGER | NULLABLE | The number of required signatures, applicable with Multi-Ed25519 signatures | 阈值 <br>PUBLISHER_METADATA |
| tx_hash | — | 0 | 5 | STRING | REQUIRED | A hash representing this transaction. | 交易 · 哈希值 <br>PUBLISHER_METADATA |
| tx_version | — | 0 | 4 | INTEGER | NULLABLE | An unique identifier for a transaction. | 交易 · 版本 <br>PUBLISHER_METADATA |

#### table_items

<!-- atlas-table "bigquery-public-data.crypto_aptos_mainnet_us.table_items" -->

`TABLE` · 粒度 表项或表项变更记录（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 INTEGER_RANGE / block_height / —。 分区过滤 —。 聚簇 block_timestamp, tx_version, change_type, address。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 9 | STRING | NULLABLE | The table_handle. A hex encoded 32 byte Aptos account address.  This is represented in a string as a 64 character hex string, left padded with zeros. | 地址 <br>PUBLISHER_METADATA |
| block_height | — | 0 | 1 | INTEGER | REQUIRED | The block height this table write/delete occurred during. | 区块 · 高度 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | The timestamp of the block this table write/delete occurred during. | 区块时间戳 <br>PUBLISHER_METADATA |
| block_unixtimestamp | — | 0 | 3 | RECORD | REQUIRED | The unix timestamp of when the block was finalized. | Unix 格式的区块时间戳 <br>PUBLISHER_METADATA |
| block_unixtimestamp.nanos | block_unixtimestamp | 1 | 2 | INTEGER | REQUIRED | The number of nanoseconds that have elapsed since the beginning of the second specified in the seconds field. | 纳秒 <br>PUBLISHER_METADATA |
| block_unixtimestamp.seconds | block_unixtimestamp | 1 | 1 | INTEGER | REQUIRED | The number of seconds since the unix epoch. | 秒 <br>PUBLISHER_METADATA |
| change_index | — | 0 | 7 | INTEGER | REQUIRED | The index of the change within the transaction in which this table item write/delete occurred. | 变动 · 索引 <br>PUBLISHER_METADATA |
| change_type | — | 0 | 8 | STRING | REQUIRED | The type of change: `delete_table_item`, or `write_table_item`. | 变更类型 <br>PUBLISHER_METADATA |
| key | — | 0 | 11 | RECORD | REQUIRED | The key when writing/deleting a table item. | 键 <br>PUBLISHER_METADATA |
| key.name | key | 1 | 1 | STRING | REQUIRED | The key's name. | 名称 <br>PUBLISHER_METADATA |
| key.type | key | 1 | 2 | STRING | REQUIRED | The key's type. | 类型 <br>PUBLISHER_METADATA |
| state_key_hash | — | 0 | 10 | STRING | REQUIRED | The state key hash. | 状态 · 键 · 哈希值 <br>PUBLISHER_METADATA |
| tx_hash | — | 0 | 5 | STRING | REQUIRED | The hash of the transaction containing the change. | 交易 · 哈希值 <br>PUBLISHER_METADATA |
| tx_sequence_number | — | 0 | 6 | INTEGER | NULLABLE | Only applicable with changes occuring during a `user` transactions, represents the `n` transaction committed by the account, and is incremented each time an account commits a transaction.  Can be used as an unique identifier for a transaction among a singular user. | 交易 · 序号 · 编号 <br>PUBLISHER_METADATA |
| tx_sequence_number_big | — | 0 | 13 | NUMERIC | NULLABLE | 未提供 | 交易 · 序号 · 编号 · 大数 <br>INFERRED |
| tx_version | — | 0 | 4 | INTEGER | REQUIRED | The version of the transaction containing the change. | 交易 · 版本 <br>PUBLISHER_METADATA |
| value | — | 0 | 12 | RECORD | NULLABLE | The value when writing a table item, only applicable when change_type is `write_table_item`. | 值 <br>PUBLISHER_METADATA |
| value.content | value | 1 | 1 | STRING | REQUIRED | The value's content. | 内容 <br>PUBLISHER_METADATA |
| value.type | value | 1 | 2 | STRING | REQUIRED | The value's type. | 类型 <br>PUBLISHER_METADATA |

#### transactions

<!-- atlas-table "bigquery-public-data.crypto_aptos_mainnet_us.transactions" -->

`TABLE` · 粒度 交易（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 INTEGER_RANGE / block_height / —。 分区过滤 —。 聚簇 block_timestamp, tx_version, sender, sequence_number。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| accumulator_root_hash | — | 0 | 13 | STRING | NULLABLE | The root hash of the Merkle accumulator. | accumulator · 根 · 哈希值（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| block_height | — | 0 | 1 | INTEGER | REQUIRED | The height of the block containing this transaction. | 区块 · 高度 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | Timestamp of when the block containing this transaction was finalized. | 区块时间戳 <br>PUBLISHER_METADATA |
| block_unixtimestamp | — | 0 | 3 | RECORD | REQUIRED | The unix timestamp of when the block was finalized. | Unix 格式的区块时间戳 <br>PUBLISHER_METADATA |
| block_unixtimestamp.nanos | block_unixtimestamp | 1 | 2 | INTEGER | REQUIRED | The number of nanoseconds that have elapsed since the beginning of the second specified in the seconds field. | 纳秒 <br>PUBLISHER_METADATA |
| block_unixtimestamp.seconds | block_unixtimestamp | 1 | 1 | INTEGER | REQUIRED | The number of seconds since the unix epoch. | 秒 <br>PUBLISHER_METADATA |
| event_root_hash | — | 0 | 8 | STRING | REQUIRED | The event root hash of the transaction. | 事件 · 根 · 哈希值 <br>PUBLISHER_METADATA |
| expiration_timestamp | — | 0 | 20 | TIMESTAMP | NULLABLE | Time that user transaction would expire, only applicable for `user` transactions.  Some timestamps far from the Unix epoch may be null for user transactions, whereas the column `expiration_unixtimestamp` should always be filled. | 过期 · 时间戳 <br>PUBLISHER_METADATA |
| expiration_unixtimestamp | — | 0 | 21 | RECORD | NULLABLE | The Unix timestamp that the user transaction would expire.  Only applicable for `user` transactions. | 过期 · Unix 时间戳 <br>PUBLISHER_METADATA |
| expiration_unixtimestamp.nanos | expiration_unixtimestamp | 1 | 2 | INTEGER | REQUIRED | The number of nanoseconds that have elapsed since the beginning of the second specified in the seconds field. | 纳秒 <br>PUBLISHER_METADATA |
| expiration_unixtimestamp.seconds | expiration_unixtimestamp | 1 | 1 | INTEGER | REQUIRED | The number of seconds since the unix epoch. | 秒 <br>PUBLISHER_METADATA |
| gas_unit_price | — | 0 | 16 | INTEGER | NULLABLE | The price per unit of gas that a sender is willing to pay to execute a transaction represented as Octa or units of 10E-8 utility tokens. | Gas · unit · 价格（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| gas_used | — | 0 | 10 | INTEGER | NULLABLE | The amount of computational resources consumed to process this transaction, measured in Octa (APT = Octa / 1E8). | 已消耗的 Gas <br>PUBLISHER_METADATA |
| max_gas_amount | — | 0 | 15 | INTEGER | NULLABLE | The maximum amount of gas that a sender is willing to pay for a transaction. Gas charges are equal to the base gas cost covered by computation and IO multiplied by the gas price. Gas costs also include storage with an Apt-fixed priced storage model. This is represented as Octas or units of 10E-8 Aptos utility tokens. | 最大 · Gas · 金额 <br>PUBLISHER_METADATA |
| num_changes | — | 0 | 19 | RECORD | REQUIRED | The number of changes that occured, organized per change type.  The `total` field represents the total of all the different changes. | 数量或编号 · 变动 <br>PUBLISHER_METADATA |
| num_changes.delete_module | num_changes | 1 | 2 | INTEGER | REQUIRED | The total number of changes deleting modules occured. | delete · 模块（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| num_changes.delete_resource | num_changes | 1 | 3 | INTEGER | REQUIRED | The total number of changes deleting resources occured. | delete · 资源（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| num_changes.delete_table_item | num_changes | 1 | 4 | INTEGER | REQUIRED | The total number of changes deleting table items occured. | `delete_table_item` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| num_changes.total | num_changes | 1 | 1 | INTEGER | REQUIRED | The total amount of changes to occur in this transaction. | 总计 <br>PUBLISHER_METADATA |
| num_changes.write_module | num_changes | 1 | 5 | INTEGER | REQUIRED | The total number of changes writing modules occured. | 写入 · 模块 <br>PUBLISHER_METADATA |
| num_changes.write_resource | num_changes | 1 | 6 | INTEGER | REQUIRED | The total number of changes writing resources occured. | 写入 · 资源 <br>PUBLISHER_METADATA |
| num_changes.write_table_item | num_changes | 1 | 7 | INTEGER | REQUIRED | The total number of changes writing table items occured. | 写入 · table · item（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| num_events | — | 0 | 18 | INTEGER | NULLABLE | The number of events that occurred.  If null, no events can occur in that type of transaction, if 0 then no events occurred. | 数量或编号 · 事件 <br>PUBLISHER_METADATA |
| num_signatures | — | 0 | 24 | INTEGER | NULLABLE | The number of signature records produced. | 数量或编号 · 签名 <br>PUBLISHER_METADATA |
| payload | — | 0 | 23 | RECORD | NULLABLE | The core content or instructions of the transactions, the payload indicates an action or set of actions to occur on the blockchain. | 载荷 <br>PUBLISHER_METADATA |
| payload.arguments | payload | 1 | 4 | STRING | REPEATED | Applicable when type is `entry_function` or `script`. Arguments of the function. | 参数 <br>PUBLISHER_METADATA |
| payload.code | payload | 1 | 6 | RECORD | NULLABLE | Applicable when type is `script_payload`, contains the bytecode and its ABI. | 代码 <br>PUBLISHER_METADATA |
| payload.code.abi | payload.code | 2 | 2 | RECORD | NULLABLE | The application binary interface associated with the code. | `abi` 字段（RECORD，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| payload.code.abi.generic_type_params | payload.code.abi | 3 | 5 | RECORD | REPEATED | The generic types associated with the different parameters. | 泛型 · 类型 · 参数 <br>PUBLISHER_METADATA |
| payload.code.abi.generic_type_params.constraints | payload.code.abi.generic_type_params | 4 | 2 | STRING | REPEATED | The generic types. | 约束 <br>PUBLISHER_METADATA |
| payload.code.abi.generic_type_params.generics_types | payload.code.abi.generic_type_params | 4 | 1 | STRING | REPEATED | DEPRECATED | `generics_types` 字段（STRING，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| payload.code.abi.is_entry | payload.code.abi | 3 | 3 | BOOLEAN | REQUIRED | Whether the code can be invoked by other users or contracts. | 是否 · 条目 <br>PUBLISHER_METADATA |
| payload.code.abi.is_view | payload.code.abi | 3 | 4 | BOOLEAN | NULLABLE | Indicates the code is read only. | 是否 · view（BOOLEAN）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| payload.code.abi.name | payload.code.abi | 3 | 1 | STRING | REQUIRED | Name associated with the code. | 名称 <br>PUBLISHER_METADATA |
| payload.code.abi.params | payload.code.abi | 3 | 6 | STRING | REPEATED | The parameters applied. | 参数 <br>PUBLISHER_METADATA |
| payload.code.abi.return | payload.code.abi | 3 | 7 | STRING | REPEATED | The return values. | `return` 字段（STRING，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| payload.code.abi.visibility | payload.code.abi | 3 | 2 | STRING | REQUIRED | The visibility; should be `unspecified`, `private`, `public`, or `friend`. | `visibility` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| payload.code.bytecode | payload.code | 2 | 1 | BYTES | NULLABLE | The bytecode of the code. | 字节码 <br>PUBLISHER_METADATA |
| payload.entry_function_id_str | payload | 1 | 2 | STRING | NULLABLE | 未提供 | 条目 · 函数 · 标识 · str（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| payload.execute_as | payload | 1 | 5 | STRING | NULLABLE | A hex encoded 32 byte Aptos account address, address represented as a 64 character string, left-padded with zeroes. | `execute_as` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| payload.function | payload | 1 | 1 | STRING | NULLABLE | Applicable when type is `entry_function`. Entry function id is string representation of a entry function defined on-chain. The format {address}::{module name}::{function name}.  Both module name and function name are case-sensitive.  Addresses are represented as a 64 character hex string. | 函数 <br>PUBLISHER_METADATA |
| payload.multisig_address | payload | 1 | 7 | STRING | NULLABLE | The multisig address, applicable when payload type is `multisig`. | multisig · 地址（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| payload.tx_payload | payload | 1 | 8 | RECORD | NULLABLE | Sometimes applicable when the payload type is `multisig`, containing additional payload. | 交易 · 载荷 <br>PUBLISHER_METADATA |
| payload.tx_payload.arguments | payload.tx_payload | 2 | 3 | STRING | REPEATED | The argument values. | 参数 <br>PUBLISHER_METADATA |
| payload.tx_payload.function | payload.tx_payload | 2 | 1 | STRING | REQUIRED | Location of the function being called. | 函数 <br>PUBLISHER_METADATA |
| payload.tx_payload.type_arguments | payload.tx_payload | 2 | 2 | STRING | REPEATED | The types of the arguments. | 类型 · 参数 <br>PUBLISHER_METADATA |
| payload.type_arguments | payload | 1 | 3 | STRING | REPEATED | Applicable when type is `entry_function` or `script`. Type arguments of the function. | 类型 · 参数 <br>PUBLISHER_METADATA |
| payload_type | — | 0 | 22 | STRING | NULLABLE | One of the following payload types: `entry_function`, `script`, `module_bundle`, `multisig`. | 载荷 · 类型 <br>PUBLISHER_METADATA |
| sender | — | 0 | 17 | STRING | NULLABLE | Sender is the address of the originator account for a transaction, represented as a 64 character hex string, left-padded with zeros. | 发送方 <br>PUBLISHER_METADATA |
| sequence_number | — | 0 | 14 | INTEGER | NULLABLE | Only applicable with `user` transactions, represents the `n` transaction committed by the account, and is incremented each time an account commits a transaction.  Can be used as an unique identifier for a transaction among a singular user. | 序列编号 <br>PUBLISHER_METADATA |
| sequence_number_big | — | 0 | 25 | NUMERIC | NULLABLE | 未提供 | 序号 · 编号 · 大数 <br>INFERRED |
| state_change_hash | — | 0 | 7 | STRING | REQUIRED | A hash representing the changes of the blockchain state after the transaction | 状态 · 变动 · 哈希值 <br>PUBLISHER_METADATA |
| state_checkpoint_hash | — | 0 | 9 | STRING | NULLABLE | A hash representing the state of the blockchain at the moment of this transaction. | 状态 · 检查点 · 哈希值 <br>PUBLISHER_METADATA |
| success | — | 0 | 11 | BOOLEAN | REQUIRED | Whether the transaction was successful. | 成功 <br>PUBLISHER_METADATA |
| tx_hash | — | 0 | 6 | STRING | REQUIRED | A hash representing this transaction. | 交易 · 哈希值 <br>PUBLISHER_METADATA |
| tx_type | — | 0 | 4 | STRING | REQUIRED | The type of the transaction, limited to `user`, `genesis`, `block_metadata`, and `state_checkpoint`.  No `pending` transactions are added. | 交易 · 类型 <br>PUBLISHER_METADATA |
| tx_version | — | 0 | 5 | INTEGER | REQUIRED | An unique identifier for a transaction. | 交易 · 版本 <br>PUBLISHER_METADATA |
| vm_status | — | 0 | 12 | STRING | NULLABLE | The VM status of the transaction; can be useful during failure. | vm · 状态码（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |

### bigquery-public-data.crypto_aptos_testnet_us

<!-- atlas-dataset bigquery-public-data.crypto_aptos_testnet_us 8 109 188 -->

**Testnet / testnet** · THIRD_PARTY_GOOGLE_HOSTED · UNKNOWN · ACCESSIBLE

采集于 2026-11-26T11:46:50+00:00。位置 US。覆盖范围 —。

用途与来源说明 A community Analytics Hub exchange for the Aptos *testnet* blockchain. Powered by Google Cloud BigQuery.<br><br>Source listing: &#91;Aptos Blockchain - Testnet - Community Preview&#93;(/bigquery;cameo=analyticshub;pageName=listing-detail;pageResource=487975363010.us.aptos_blockchain_mainnet_community_preview_18f2dce18a9.aptos_blockchain_testnet_community_preview_18f2dfa5415)。 [发现来源](https://cloud.google.com/application/web3/discover/realtime-blockchain-events-with-pubsub)

分类依据 数据集标识与链名称映射；Atlas 架构分类；侧链或执行子网按已采集范围标注；仅据 API 可访问性、结构与修订时间，生命周期待确认；数据集网络后缀；BigQuery 原始说明中的社区或生产者署名。

[逻辑 ER 图源](../../diagrams/er/bigquery-public-data.crypto_aptos_testnet_us.mmd) · 已采集 8 表、188 字段路径。

#### 逻辑关联

| 起始表和字段 | 目标表和字段 | 证据 | 说明 |
| --- | --- | --- | --- |
| bigquery-public-data.crypto_aptos_testnet_us.resources tx_hash | bigquery-public-data.crypto_aptos_testnet_us.transactions tx_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_aptos_testnet_us.signatures tx_hash | bigquery-public-data.crypto_aptos_testnet_us.transactions tx_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_aptos_testnet_us.table_items tx_hash | bigquery-public-data.crypto_aptos_testnet_us.transactions tx_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_aptos_testnet_us.changes tx_hash | bigquery-public-data.crypto_aptos_testnet_us.transactions tx_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_aptos_testnet_us.modules tx_hash | bigquery-public-data.crypto_aptos_testnet_us.transactions tx_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_aptos_testnet_us.events tx_hash | bigquery-public-data.crypto_aptos_testnet_us.transactions tx_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |

#### blocks

<!-- atlas-table "bigquery-public-data.crypto_aptos_testnet_us.blocks" -->

`TABLE` · 粒度 区块（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 INTEGER_RANGE / block_height / —。 分区过滤 —。 聚簇 block_timestamp, blockmetadata_tx_version, proposer, round。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_hash | — | 0 | 1 | STRING | REQUIRED | The block's hash. | 区块哈希 <br>PUBLISHER_METADATA |
| block_height | — | 0 | 4 | INTEGER | REQUIRED | The block height. | 区块 · 高度 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | The timestamp of when the block was finalized. | 区块时间戳 <br>PUBLISHER_METADATA |
| block_unixtimestamp | — | 0 | 3 | RECORD | REQUIRED | The unix timestamp of when the block was finalized. | Unix 格式的区块时间戳 <br>PUBLISHER_METADATA |
| block_unixtimestamp.nanos | block_unixtimestamp | 1 | 2 | INTEGER | REQUIRED | The number of nanoseconds that have elapsed since the beginning of the second specified in the seconds field. | 纳秒 <br>PUBLISHER_METADATA |
| block_unixtimestamp.seconds | block_unixtimestamp | 1 | 1 | INTEGER | REQUIRED | The number of seconds since the unix epoch. | 秒 <br>PUBLISHER_METADATA |
| blockmetadata_tx_version | — | 0 | 5 | INTEGER | REQUIRED | The transaction version belongs to the block metadata transaction. | blockmetadata · 交易 · 版本（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| previous_block_votes_bitvec | — | 0 | 7 | BYTES | REQUIRED | The previous vote blocks. | 前一项 · 区块 · 投票 · bitvec（BYTES）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| proposer | — | 0 | 8 | STRING | REQUIRED | The address of the account that proposed the block.  Represented as a hex encoded 32 byte Aptos account address represented as a 64 character string, left-padded with zeros. | 提议者 <br>PUBLISHER_METADATA |
| round | — | 0 | 6 | INTEGER | REQUIRED | The shared counter used to select leaders during an epoch of the consensus protocol. | 轮次 <br>PUBLISHER_METADATA |

#### changes

<!-- atlas-table "bigquery-public-data.crypto_aptos_testnet_us.changes" -->

`TABLE` · 粒度 包含 tx_hash、block_height、address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 INTEGER_RANGE / block_height / —。 分区过滤 —。 聚簇 block_timestamp, tx_version, change_type, state_key_hash。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 9 | STRING | NULLABLE | A hex encoded 32 byte Aptos account address.  This is represented in a string as a 64 character hex string, left padded with zeros. | 地址 <br>PUBLISHER_METADATA |
| block_height | — | 0 | 1 | INTEGER | REQUIRED | The block height this change occurred during. | 区块 · 高度 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | The timestamp of the block this change occurred during. | 区块时间戳 <br>PUBLISHER_METADATA |
| block_unixtimestamp | — | 0 | 3 | RECORD | REQUIRED | The unix timestamp of when the block was finalized. | Unix 格式的区块时间戳 <br>PUBLISHER_METADATA |
| block_unixtimestamp.nanos | block_unixtimestamp | 1 | 2 | INTEGER | REQUIRED | The number of nanoseconds that have elapsed since the beginning of the second specified in the seconds field. | 纳秒 <br>PUBLISHER_METADATA |
| block_unixtimestamp.seconds | block_unixtimestamp | 1 | 1 | INTEGER | REQUIRED | The number of seconds since the unix epoch. | 秒 <br>PUBLISHER_METADATA |
| change_index | — | 0 | 7 | INTEGER | REQUIRED | The index of the change within the transaction. | 变动 · 索引 <br>PUBLISHER_METADATA |
| change_type | — | 0 | 8 | STRING | REQUIRED | The type of change, either `delete_module`, `write_module`, `delete_resource`, `write_resource`, `delete_table_item`, or `write_table_item`. | 变更类型 <br>PUBLISHER_METADATA |
| state_key_hash | — | 0 | 10 | STRING | REQUIRED | The state key hash | 状态 · 键 · 哈希值 <br>PUBLISHER_METADATA |
| tx_hash | — | 0 | 5 | STRING | REQUIRED | The hash of the transaction containing the change. | 交易 · 哈希值 <br>PUBLISHER_METADATA |
| tx_sequence_number | — | 0 | 6 | INTEGER | NULLABLE | Only applicable with changes occuring during a `user` transactions, represents the `n` transaction committed by the account, and is incremented each time an account commits a transaction.  Can be used as an unique identifier for a transaction among a singular user. | 交易 · 序号 · 编号 <br>PUBLISHER_METADATA |
| tx_sequence_number_big | — | 0 | 11 | NUMERIC | NULLABLE | 未提供 | 交易 · 序号 · 编号 · 大数 <br>INFERRED |
| tx_version | — | 0 | 4 | INTEGER | REQUIRED | The version of the transaction containing the change. | 交易 · 版本 <br>PUBLISHER_METADATA |

#### events

<!-- atlas-table "bigquery-public-data.crypto_aptos_testnet_us.events" -->

`TABLE` · 粒度 事件（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 INTEGER_RANGE / block_height / —。 分区过滤 —。 聚簇 block_timestamp, tx_version, event_type, address。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 8 | STRING | REQUIRED | A hex encoded 32 byte Aptos account address represented as a 64 character string, left-padded with zeros. | 地址 <br>PUBLISHER_METADATA |
| block_height | — | 0 | 1 | INTEGER | REQUIRED | The block height this event occurred during. | 区块 · 高度 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | The timestamp of when the block this event occurred during was finalized. | 区块时间戳 <br>PUBLISHER_METADATA |
| block_unixtimestamp | — | 0 | 3 | RECORD | REQUIRED | The unix timestamp of when the block was finalized. | Unix 格式的区块时间戳 <br>PUBLISHER_METADATA |
| block_unixtimestamp.nanos | block_unixtimestamp | 1 | 2 | INTEGER | REQUIRED | The number of nanoseconds that have elapsed since the beginning of the second specified in the seconds field. | 纳秒 <br>PUBLISHER_METADATA |
| block_unixtimestamp.seconds | block_unixtimestamp | 1 | 1 | INTEGER | REQUIRED | The number of seconds since the unix epoch. | 秒 <br>PUBLISHER_METADATA |
| creation_num | — | 0 | 9 | INTEGER | REQUIRED | 64bit unsigned incremental integer for events on each address. | creation · 数量或编号（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| data | — | 0 | 12 | JSON | REQUIRED | The event data. | 数据 <br>PUBLISHER_METADATA |
| event_index | — | 0 | 7 | INTEGER | REQUIRED | The index of the events within the transaction. | 事件 · 索引 <br>PUBLISHER_METADATA |
| event_type | — | 0 | 11 | STRING | REQUIRED | String representation of an on-chain Move type tag that is exposed in transaction payload. Values: `bool`, `u8`, `u16`, `u32`, `u64`, `u128`, `u256`, `address`, `signer`, vectors as `vector&lt;{non-reference MoveTypeId}&gt;`, and structs as `{address}::{module_name}::{struct_name}::&lt;{generic types}&gt;`.  Note addresses will be standardized to a 64 character string, left-padded with zeros. | 事件 · 类型 <br>PUBLISHER_METADATA |
| sequence_number | — | 0 | 10 | INTEGER | REQUIRED | Sequence number as an unsigned integer within an event. | 序列编号 <br>PUBLISHER_METADATA |
| tx_hash | — | 0 | 5 | STRING | REQUIRED | The transaction hash that this event occurred during. | 交易 · 哈希值 <br>PUBLISHER_METADATA |
| tx_sequence_number | — | 0 | 6 | INTEGER | NULLABLE | Only applicable with changes occuring during a `user` transactions, represents the `n` transaction committed by the account, and is incremented each time an account commits a transaction.  Can be used as an unique identifier for a transaction among a singular user.  | 交易 · 序号 · 编号 <br>PUBLISHER_METADATA |
| tx_sequence_number_big | — | 0 | 13 | NUMERIC | NULLABLE | 未提供 | 交易 · 序号 · 编号 · 大数 <br>INFERRED |
| tx_version | — | 0 | 4 | INTEGER | REQUIRED | The transaction version that this event occurred during. | 交易 · 版本 <br>PUBLISHER_METADATA |

#### modules

<!-- atlas-table "bigquery-public-data.crypto_aptos_testnet_us.modules" -->

`TABLE` · 粒度 模块或模块变更记录（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 INTEGER_RANGE / block_height / —。 分区过滤 —。 聚簇 block_timestamp, tx_version, name, address。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 8 | STRING | REQUIRED | A hex encoded 32 byte Aptos account address represented as a 64 character string, left-padded with zeros. | 地址 <br>PUBLISHER_METADATA |
| block_height | — | 0 | 1 | INTEGER | REQUIRED | The block height when the module was written/modified/deleted. | 区块 · 高度 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | The timestamp of when the block that contains the module was written/modified/deleted. | 区块时间戳 <br>PUBLISHER_METADATA |
| block_unixtimestamp | — | 0 | 3 | RECORD | REQUIRED | The unix timestamp of when the block was finalized. | Unix 格式的区块时间戳 <br>PUBLISHER_METADATA |
| block_unixtimestamp.nanos | block_unixtimestamp | 1 | 2 | INTEGER | REQUIRED | The number of nanoseconds that have elapsed since the beginning of the second specified in the seconds field. | 纳秒 <br>PUBLISHER_METADATA |
| block_unixtimestamp.seconds | block_unixtimestamp | 1 | 1 | INTEGER | REQUIRED | The number of seconds since the unix epoch. | 秒 <br>PUBLISHER_METADATA |
| bytecode | — | 0 | 7 | BYTES | REQUIRED | The bytecode associated with this module. | 字节码 <br>PUBLISHER_METADATA |
| change_index | — | 0 | 6 | INTEGER | REQUIRED | The index of the change in the transaction where the module was written/modified/deleted. | 变动 · 索引 <br>PUBLISHER_METADATA |
| exposed_functions | — | 0 | 11 | RECORD | REPEATED | Records of the public functions of the modules, may be empty if missing ABI info. | `exposed_functions` 字段（RECORD，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| exposed_functions.generic_type_params | exposed_functions | 1 | 4 | RECORD | REPEATED | The generic type parameters' constraints. | 泛型 · 类型 · 参数 <br>PUBLISHER_METADATA |
| exposed_functions.generic_type_params.constraints | exposed_functions.generic_type_params | 2 | 1 | STRING | REPEATED | The constraints associated with the parameter. | 约束 <br>PUBLISHER_METADATA |
| exposed_functions.is_entry | exposed_functions | 1 | 3 | BOOLEAN | REQUIRED | Whether the function can be called as an entry function directly in a transaction. | 是否 · 条目 <br>PUBLISHER_METADATA |
| exposed_functions.name | exposed_functions | 1 | 1 | STRING | REQUIRED | The name of the exposed function. | 名称 <br>PUBLISHER_METADATA |
| exposed_functions.params | exposed_functions | 1 | 5 | STRING | REPEATED | Parameters associated with the move function. | 参数 <br>PUBLISHER_METADATA |
| exposed_functions.return | exposed_functions | 1 | 6 | STRING | REPEATED | Return type of the function. | `return` 字段（STRING，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| exposed_functions.visibility | exposed_functions | 1 | 2 | STRING | REQUIRED | Move function visibility.  Should be `private`, `public`, or `friend`. | `visibility` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| friends | — | 0 | 10 | RECORD | REPEATED | Friends of the module, may be empty if missing ABI info. | `friends` 字段（RECORD，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| friends.address | friends | 1 | 1 | STRING | REQUIRED | A hex encoded 32 byte Aptos account address represented as a 64 character string, left-padded with zeros. | 地址 <br>PUBLISHER_METADATA |
| friends.name | friends | 1 | 2 | STRING | REQUIRED | The name of the friend. | 名称 <br>PUBLISHER_METADATA |
| name | — | 0 | 9 | STRING | NULLABLE | The name of the module, may not be available if missing ABI info. | 名称 <br>PUBLISHER_METADATA |
| structs | — | 0 | 12 | RECORD | REPEATED | Structs of the module, may be empty if missing ABI info. | `structs` 字段（RECORD，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| structs.abilities | structs | 1 | 3 | STRING | REPEATED | Abilities associated with the struct in the module. | `abilities` 字段（STRING，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| structs.fields | structs | 1 | 5 | RECORD | REPEATED | Field names associated with the struct in the module. | `fields` 字段（RECORD，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| structs.fields.name | structs.fields | 2 | 1 | STRING | REQUIRED | The name of the field. | 名称 <br>PUBLISHER_METADATA |
| structs.fields.type | structs.fields | 2 | 2 | STRING | REQUIRED | The field type. | 类型 <br>PUBLISHER_METADATA |
| structs.generic_type_params | structs | 1 | 4 | RECORD | REPEATED | The generic type parameters' constraints. | 泛型 · 类型 · 参数 <br>PUBLISHER_METADATA |
| structs.generic_type_params.constraints | structs.generic_type_params | 2 | 1 | STRING | REPEATED | The constraints associated with the parameter. | 约束 <br>PUBLISHER_METADATA |
| structs.generic_type_params.is_phantom | structs.generic_type_params | 2 | 2 | BOOLEAN | REQUIRED | Whether represents a phantom field | 是否 · phantom（BOOLEAN）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| structs.is_native | structs | 1 | 2 | BOOLEAN | REQUIRED | Whether the struct is native struct of the module. | 是否对应原生资产 <br>PUBLISHER_METADATA |
| structs.name | structs | 1 | 1 | STRING | REQUIRED | Name of the struct in the module. | 名称 <br>PUBLISHER_METADATA |
| tx_hash | — | 0 | 5 | STRING | REQUIRED | The hash of the transaction when the module was written/modified/deleted. | 交易 · 哈希值 <br>PUBLISHER_METADATA |
| tx_version | — | 0 | 4 | INTEGER | REQUIRED | The transaction version when the written/modified/deleted. | 交易 · 版本 <br>PUBLISHER_METADATA |

#### resources

<!-- atlas-table "bigquery-public-data.crypto_aptos_testnet_us.resources" -->

`TABLE` · 粒度 资源或资源变更记录（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 INTEGER_RANGE / block_height / —。 分区过滤 —。 聚簇 block_timestamp, tx_version, change_type, address。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 8 | STRING | NULLABLE | A hex encoded 32 byte Aptos account address.  This is represented in a string as a 64 character hex string, left padded with zeros. | 地址 <br>PUBLISHER_METADATA |
| block_height | — | 0 | 1 | INTEGER | REQUIRED | The block height this resource write/delete occurred during. | 区块 · 高度 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | The timestamp of the block this change occurred during. | 区块时间戳 <br>PUBLISHER_METADATA |
| block_unixtimestamp | — | 0 | 3 | RECORD | REQUIRED | The unix timestamp of when the block was finalized. | Unix 格式的区块时间戳 <br>PUBLISHER_METADATA |
| block_unixtimestamp.nanos | block_unixtimestamp | 1 | 2 | INTEGER | REQUIRED | The number of nanoseconds that have elapsed since the beginning of the second specified in the seconds field. | 纳秒 <br>PUBLISHER_METADATA |
| block_unixtimestamp.seconds | block_unixtimestamp | 1 | 1 | INTEGER | REQUIRED | The number of seconds since the unix epoch. | 秒 <br>PUBLISHER_METADATA |
| change_index | — | 0 | 7 | INTEGER | REQUIRED | The index of the change within the transaction. | 变动 · 索引 <br>PUBLISHER_METADATA |
| change_type | — | 0 | 10 | STRING | REQUIRED | The type of change, either `delete_resource` or `write_resource`. | 变更类型 <br>PUBLISHER_METADATA |
| resource | — | 0 | 13 | JSON | NULLABLE | Applicable when type is `write_resource`, the data representing the resource. | 资源 <br>PUBLISHER_METADATA |
| state_key_hash | — | 0 | 9 | STRING | REQUIRED | The state key hash | 状态 · 键 · 哈希值 <br>PUBLISHER_METADATA |
| struct_tag | — | 0 | 11 | RECORD | NULLABLE | A struct tag representing the resource written. | 结构 · 标签 <br>PUBLISHER_METADATA |
| struct_tag.address | struct_tag | 1 | 1 | STRING | REQUIRED | A hex encoded 32 byte Aptos account address represented as a 64 character string, left-padded with zeros. | 地址 <br>PUBLISHER_METADATA |
| struct_tag.generic_type_params | struct_tag | 1 | 4 | STRING | REPEATED | List of the generic type parameters | 泛型 · 类型 · 参数 <br>PUBLISHER_METADATA |
| struct_tag.module | struct_tag | 1 | 2 | STRING | REQUIRED | Module of the struct tag | 模块 <br>PUBLISHER_METADATA |
| struct_tag.name | struct_tag | 1 | 3 | STRING | REQUIRED | The name of the struct tag | 名称 <br>PUBLISHER_METADATA |
| tx_hash | — | 0 | 5 | STRING | REQUIRED | The hash of the transaction containing the change. | 交易 · 哈希值 <br>PUBLISHER_METADATA |
| tx_sequence_number | — | 0 | 6 | INTEGER | NULLABLE | Only applicable with changes occuring during a `user` transactions, represents the `n` transaction committed by the account, and is incremented each time an account commits a transaction.  Can be used as an unique identifier for a transaction among a singular user.  | 交易 · 序号 · 编号 <br>PUBLISHER_METADATA |
| tx_sequence_number_big | — | 0 | 14 | NUMERIC | NULLABLE | 未提供 | 交易 · 序号 · 编号 · 大数 <br>INFERRED |
| tx_version | — | 0 | 4 | INTEGER | REQUIRED | The version of the transaction containing the change. | 交易 · 版本 <br>PUBLISHER_METADATA |
| type_str | — | 0 | 12 | STRING | NULLABLE | String representing the type of the resource. | 类型 · str（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |

#### signatures

<!-- atlas-table "bigquery-public-data.crypto_aptos_testnet_us.signatures" -->

`TABLE` · 粒度 包含 tx_hash、block_height 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 INTEGER_RANGE / block_height / —。 分区过滤 —。 聚簇 block_timestamp, tx_version, build_type, signer。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_height | — | 0 | 1 | INTEGER | REQUIRED | The height of the block. | 区块 · 高度 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | Timestamp of when the block was finalized. | 区块时间戳 <br>PUBLISHER_METADATA |
| block_unixtimestamp | — | 0 | 3 | RECORD | REQUIRED | The unix timestamp of when the block was finalized. | Unix 格式的区块时间戳 <br>PUBLISHER_METADATA |
| block_unixtimestamp.nanos | block_unixtimestamp | 1 | 2 | INTEGER | REQUIRED | The number of nanoseconds that have elapsed since the beginning of the second specified in the seconds field. | 纳秒 <br>PUBLISHER_METADATA |
| block_unixtimestamp.seconds | block_unixtimestamp | 1 | 1 | INTEGER | REQUIRED | The number of seconds since the unix epoch. | 秒 <br>PUBLISHER_METADATA |
| build_type | — | 0 | 7 | STRING | REQUIRED | Describes how the signature was built: `ed25519`, `multi_ed25519`, `multi_agent`, `fee_payer`, `single_sender` | build · 类型（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| is_fee_payer | — | 0 | 11 | BOOLEAN | NULLABLE | Whether this signature was a fee payer signature. Null if not applicable. | 是否 · 手续费 · payer（BOOLEAN）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| is_secondary | — | 0 | 10 | BOOLEAN | NULLABLE | Whether this signature was a secondary signature.  Null if not applicable. | 是否 · secondary（BOOLEAN）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| is_sender | — | 0 | 12 | BOOLEAN | NULLABLE | Whether this signature was the sender signature. Null if not applicable. | 是否 · 发送方 <br>PUBLISHER_METADATA |
| public_key | — | 0 | 8 | RECORD | REQUIRED | The public key attached to the signature. | 公开 · 键 <br>PUBLISHER_METADATA |
| public_key.index | public_key | 1 | 3 | INTEGER | NULLABLE | Applicable when part of a Multi-Ed25519 | 索引 <br>PUBLISHER_METADATA |
| public_key.type | public_key | 1 | 1 | STRING | REQUIRED | The public key type: `unspecified`, `ed25519`, `secp256k1_ecdsa`, `secp256r1_ecdsa`. | 类型 <br>PUBLISHER_METADATA |
| public_key.value | public_key | 1 | 2 | STRING | REQUIRED | The hex value represents the public key. | 值 <br>PUBLISHER_METADATA |
| signature | — | 0 | 9 | RECORD | NULLABLE | The signature value attached to this signature.  If Null, the public key was a part of the transaction but did not sign. | 签名 <br>PUBLISHER_METADATA |
| signature.index | signature | 1 | 3 | INTEGER | NULLABLE | Applicable when signature was part of a multi key signature | 索引 <br>PUBLISHER_METADATA |
| signature.type | signature | 1 | 1 | STRING | REQUIRED | The public key type: `unspecified`, `ed25519`, `secp256k1_ecdsa`, `webauthn`, `ZkId`. | 类型 <br>PUBLISHER_METADATA |
| signature.value | signature | 1 | 2 | STRING | REQUIRED | The hex value representing the signature bytes. | 值 <br>PUBLISHER_METADATA |
| signer | — | 0 | 13 | STRING | REQUIRED | Address of the signer's account | 签名方 <br>PUBLISHER_METADATA |
| threshold | — | 0 | 6 | INTEGER | NULLABLE | The number of required signatures, applicable with Multi-Ed25519 signatures | 阈值 <br>PUBLISHER_METADATA |
| tx_hash | — | 0 | 5 | STRING | REQUIRED | A hash representing this transaction. | 交易 · 哈希值 <br>PUBLISHER_METADATA |
| tx_version | — | 0 | 4 | INTEGER | NULLABLE | An unique identifier for a transaction. | 交易 · 版本 <br>PUBLISHER_METADATA |

#### table_items

<!-- atlas-table "bigquery-public-data.crypto_aptos_testnet_us.table_items" -->

`TABLE` · 粒度 表项或表项变更记录（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 INTEGER_RANGE / block_height / —。 分区过滤 —。 聚簇 block_timestamp, tx_version, change_type, address。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 9 | STRING | NULLABLE | The table_handle. A hex encoded 32 byte Aptos account address.  This is represented in a string as a 64 character hex string, left padded with zeros. | 地址 <br>PUBLISHER_METADATA |
| block_height | — | 0 | 1 | INTEGER | REQUIRED | The block height this table write/delete occurred during. | 区块 · 高度 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | The timestamp of the block this table write/delete occurred during. | 区块时间戳 <br>PUBLISHER_METADATA |
| block_unixtimestamp | — | 0 | 3 | RECORD | REQUIRED | The unix timestamp of when the block was finalized. | Unix 格式的区块时间戳 <br>PUBLISHER_METADATA |
| block_unixtimestamp.nanos | block_unixtimestamp | 1 | 2 | INTEGER | REQUIRED | The number of nanoseconds that have elapsed since the beginning of the second specified in the seconds field. | 纳秒 <br>PUBLISHER_METADATA |
| block_unixtimestamp.seconds | block_unixtimestamp | 1 | 1 | INTEGER | REQUIRED | The number of seconds since the unix epoch. | 秒 <br>PUBLISHER_METADATA |
| change_index | — | 0 | 7 | INTEGER | REQUIRED | The index of the change within the transaction in which this table item write/delete occurred. | 变动 · 索引 <br>PUBLISHER_METADATA |
| change_type | — | 0 | 8 | STRING | REQUIRED | The type of change: `delete_table_item`, or `write_table_item`. | 变更类型 <br>PUBLISHER_METADATA |
| key | — | 0 | 11 | RECORD | REQUIRED | The key when writing/deleting a table item. | 键 <br>PUBLISHER_METADATA |
| key.name | key | 1 | 1 | STRING | REQUIRED | The key's name. | 名称 <br>PUBLISHER_METADATA |
| key.type | key | 1 | 2 | STRING | REQUIRED | The key's type. | 类型 <br>PUBLISHER_METADATA |
| state_key_hash | — | 0 | 10 | STRING | REQUIRED | The state key hash. | 状态 · 键 · 哈希值 <br>PUBLISHER_METADATA |
| tx_hash | — | 0 | 5 | STRING | REQUIRED | The hash of the transaction containing the change. | 交易 · 哈希值 <br>PUBLISHER_METADATA |
| tx_sequence_number | — | 0 | 6 | INTEGER | NULLABLE | Only applicable with changes occuring during a `user` transactions, represents the `n` transaction committed by the account, and is incremented each time an account commits a transaction.  Can be used as an unique identifier for a transaction among a singular user. | 交易 · 序号 · 编号 <br>PUBLISHER_METADATA |
| tx_sequence_number_big | — | 0 | 13 | NUMERIC | NULLABLE | 未提供 | 交易 · 序号 · 编号 · 大数 <br>INFERRED |
| tx_version | — | 0 | 4 | INTEGER | REQUIRED | The version of the transaction containing the change. | 交易 · 版本 <br>PUBLISHER_METADATA |
| value | — | 0 | 12 | RECORD | NULLABLE | The value when writing a table item, only applicable when change_type is `write_table_item`. | 值 <br>PUBLISHER_METADATA |
| value.content | value | 1 | 1 | STRING | REQUIRED | The value's content. | 内容 <br>PUBLISHER_METADATA |
| value.type | value | 1 | 2 | STRING | REQUIRED | The value's type. | 类型 <br>PUBLISHER_METADATA |

#### transactions

<!-- atlas-table "bigquery-public-data.crypto_aptos_testnet_us.transactions" -->

`TABLE` · 粒度 交易（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 INTEGER_RANGE / block_height / —。 分区过滤 —。 聚簇 block_timestamp, tx_version, sender, sequence_number。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| accumulator_root_hash | — | 0 | 13 | STRING | NULLABLE | The root hash of the Merkle accumulator. | accumulator · 根 · 哈希值（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| block_height | — | 0 | 1 | INTEGER | REQUIRED | The height of the block containing this transaction. | 区块 · 高度 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | Timestamp of when the block containing this transaction was finalized. | 区块时间戳 <br>PUBLISHER_METADATA |
| block_unixtimestamp | — | 0 | 3 | RECORD | REQUIRED | The unix timestamp of when the block was finalized. | Unix 格式的区块时间戳 <br>PUBLISHER_METADATA |
| block_unixtimestamp.nanos | block_unixtimestamp | 1 | 2 | INTEGER | REQUIRED | The number of nanoseconds that have elapsed since the beginning of the second specified in the seconds field. | 纳秒 <br>PUBLISHER_METADATA |
| block_unixtimestamp.seconds | block_unixtimestamp | 1 | 1 | INTEGER | REQUIRED | The number of seconds since the unix epoch. | 秒 <br>PUBLISHER_METADATA |
| event_root_hash | — | 0 | 8 | STRING | REQUIRED | The event root hash of the transaction. | 事件 · 根 · 哈希值 <br>PUBLISHER_METADATA |
| expiration_timestamp | — | 0 | 20 | TIMESTAMP | NULLABLE | Time that user transaction would expire, only applicable for `user` transactions.  Some timestamps far from the Unix epoch may be null for user transactions, whereas the column `expiration_unixtimestamp` should always be filled. | 过期 · 时间戳 <br>PUBLISHER_METADATA |
| expiration_unixtimestamp | — | 0 | 21 | RECORD | NULLABLE | The Unix timestamp that the user transaction would expire.  Only applicable for `user` transactions. | 过期 · Unix 时间戳 <br>PUBLISHER_METADATA |
| expiration_unixtimestamp.nanos | expiration_unixtimestamp | 1 | 2 | INTEGER | REQUIRED | The number of nanoseconds that have elapsed since the beginning of the second specified in the seconds field. | 纳秒 <br>PUBLISHER_METADATA |
| expiration_unixtimestamp.seconds | expiration_unixtimestamp | 1 | 1 | INTEGER | REQUIRED | The number of seconds since the unix epoch. | 秒 <br>PUBLISHER_METADATA |
| gas_unit_price | — | 0 | 16 | INTEGER | NULLABLE | The price per unit of gas that a sender is willing to pay to execute a transaction represented as Octa or units of 10E-8 utility tokens. | Gas · unit · 价格（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| gas_used | — | 0 | 10 | INTEGER | NULLABLE | The amount of computational resources consumed to process this transaction, measured in Octa (APT = Octa / 1E8). | 已消耗的 Gas <br>PUBLISHER_METADATA |
| max_gas_amount | — | 0 | 15 | INTEGER | NULLABLE | The maximum amount of gas that a sender is willing to pay for a transaction. Gas charges are equal to the base gas cost covered by computation and IO multiplied by the gas price. Gas costs also include storage with an Apt-fixed priced storage model. This is represented as Octas or units of 10E-8 Aptos utility tokens. | 最大 · Gas · 金额 <br>PUBLISHER_METADATA |
| num_changes | — | 0 | 19 | RECORD | REQUIRED | The number of changes that occured, organized per change type.  The `total` field represents the total of all the different changes. | 数量或编号 · 变动 <br>PUBLISHER_METADATA |
| num_changes.delete_module | num_changes | 1 | 2 | INTEGER | REQUIRED | The total number of changes deleting modules occured. | delete · 模块（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| num_changes.delete_resource | num_changes | 1 | 3 | INTEGER | REQUIRED | The total number of changes deleting resources occured. | delete · 资源（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| num_changes.delete_table_item | num_changes | 1 | 4 | INTEGER | REQUIRED | The total number of changes deleting table items occured. | `delete_table_item` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| num_changes.total | num_changes | 1 | 1 | INTEGER | REQUIRED | The total amount of changes to occur in this transaction. | 总计 <br>PUBLISHER_METADATA |
| num_changes.write_module | num_changes | 1 | 5 | INTEGER | REQUIRED | The total number of changes writing modules occured. | 写入 · 模块 <br>PUBLISHER_METADATA |
| num_changes.write_resource | num_changes | 1 | 6 | INTEGER | REQUIRED | The total number of changes writing resources occured. | 写入 · 资源 <br>PUBLISHER_METADATA |
| num_changes.write_table_item | num_changes | 1 | 7 | INTEGER | REQUIRED | The total number of changes writing table items occured. | 写入 · table · item（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| num_events | — | 0 | 18 | INTEGER | NULLABLE | The number of events that occurred.  If null, no events can occur in that type of transaction, if 0 then no events occurred. | 数量或编号 · 事件 <br>PUBLISHER_METADATA |
| num_signatures | — | 0 | 24 | INTEGER | NULLABLE | The number of signature records produced. | 数量或编号 · 签名 <br>PUBLISHER_METADATA |
| payload | — | 0 | 23 | RECORD | NULLABLE | The core content or instructions of the transactions, the payload indicates an action or set of actions to occur on the blockchain. | 载荷 <br>PUBLISHER_METADATA |
| payload.arguments | payload | 1 | 4 | STRING | REPEATED | Applicable when type is `entry_function` or `script`. Arguments of the function. | 参数 <br>PUBLISHER_METADATA |
| payload.code | payload | 1 | 6 | RECORD | NULLABLE | Applicable when type is `script_payload`, contains the bytecode and its ABI. | 代码 <br>PUBLISHER_METADATA |
| payload.code.abi | payload.code | 2 | 2 | RECORD | NULLABLE | The application binary interface associated with the code. | `abi` 字段（RECORD，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| payload.code.abi.generic_type_params | payload.code.abi | 3 | 5 | RECORD | REPEATED | The generic types associated with the different parameters. | 泛型 · 类型 · 参数 <br>PUBLISHER_METADATA |
| payload.code.abi.generic_type_params.constraints | payload.code.abi.generic_type_params | 4 | 2 | STRING | REPEATED | The generic types. | 约束 <br>PUBLISHER_METADATA |
| payload.code.abi.generic_type_params.generics_types | payload.code.abi.generic_type_params | 4 | 1 | STRING | REPEATED | DEPRECATED | `generics_types` 字段（STRING，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| payload.code.abi.is_entry | payload.code.abi | 3 | 3 | BOOLEAN | REQUIRED | Whether the code can be invoked by other users or contracts. | 是否 · 条目 <br>PUBLISHER_METADATA |
| payload.code.abi.is_view | payload.code.abi | 3 | 4 | BOOLEAN | NULLABLE | Indicates the code is read only. | 是否 · view（BOOLEAN）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| payload.code.abi.name | payload.code.abi | 3 | 1 | STRING | REQUIRED | Name associated with the code. | 名称 <br>PUBLISHER_METADATA |
| payload.code.abi.params | payload.code.abi | 3 | 6 | STRING | REPEATED | The parameters applied. | 参数 <br>PUBLISHER_METADATA |
| payload.code.abi.return | payload.code.abi | 3 | 7 | STRING | REPEATED | The return values. | `return` 字段（STRING，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| payload.code.abi.visibility | payload.code.abi | 3 | 2 | STRING | REQUIRED | The visibility; should be `unspecified`, `private`, `public`, or `friend`. | `visibility` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| payload.code.bytecode | payload.code | 2 | 1 | BYTES | NULLABLE | The bytecode of the code. | 字节码 <br>PUBLISHER_METADATA |
| payload.entry_function_id_str | payload | 1 | 2 | STRING | NULLABLE | 未提供 | 条目 · 函数 · 标识 · str（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| payload.execute_as | payload | 1 | 5 | STRING | NULLABLE | A hex encoded 32 byte Aptos account address, address represented as a 64 character string, left-padded with zeroes. | `execute_as` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| payload.function | payload | 1 | 1 | STRING | NULLABLE | Applicable when type is `entry_function`. Entry function id is string representation of a entry function defined on-chain. The format {address}::{module name}::{function name}.  Both module name and function name are case-sensitive.  Addresses are represented as a 64 character hex string. | 函数 <br>PUBLISHER_METADATA |
| payload.multisig_address | payload | 1 | 7 | STRING | NULLABLE | The multisig address, applicable when payload type is `multisig`. | multisig · 地址（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| payload.tx_payload | payload | 1 | 8 | RECORD | NULLABLE | Sometimes applicable when the payload type is `multisig`, containing additional payload. | 交易 · 载荷 <br>PUBLISHER_METADATA |
| payload.tx_payload.arguments | payload.tx_payload | 2 | 3 | STRING | REPEATED | The argument values. | 参数 <br>PUBLISHER_METADATA |
| payload.tx_payload.function | payload.tx_payload | 2 | 1 | STRING | REQUIRED | Location of the function being called. | 函数 <br>PUBLISHER_METADATA |
| payload.tx_payload.type_arguments | payload.tx_payload | 2 | 2 | STRING | REPEATED | The types of the arguments. | 类型 · 参数 <br>PUBLISHER_METADATA |
| payload.type_arguments | payload | 1 | 3 | STRING | REPEATED | Applicable when type is `entry_function` or `script`. Type arguments of the function. | 类型 · 参数 <br>PUBLISHER_METADATA |
| payload_type | — | 0 | 22 | STRING | NULLABLE | One of the following payload types: `entry_function`, `script`, `module_bundle`, `multisig`. | 载荷 · 类型 <br>PUBLISHER_METADATA |
| sender | — | 0 | 17 | STRING | NULLABLE | Sender is the address of the originator account for a transaction, represented as a 64 character hex string, left-padded with zeros. | 发送方 <br>PUBLISHER_METADATA |
| sequence_number | — | 0 | 14 | INTEGER | NULLABLE | Only applicable with `user` transactions, represents the `n` transaction committed by the account, and is incremented each time an account commits a transaction.  Can be used as an unique identifier for a transaction among a singular user. | 序列编号 <br>PUBLISHER_METADATA |
| sequence_number_big | — | 0 | 25 | NUMERIC | NULLABLE | 未提供 | 序号 · 编号 · 大数 <br>INFERRED |
| state_change_hash | — | 0 | 7 | STRING | REQUIRED | A hash representing the changes of the blockchain state after the transaction | 状态 · 变动 · 哈希值 <br>PUBLISHER_METADATA |
| state_checkpoint_hash | — | 0 | 9 | STRING | NULLABLE | A hash representing the state of the blockchain at the moment of this transaction. | 状态 · 检查点 · 哈希值 <br>PUBLISHER_METADATA |
| success | — | 0 | 11 | BOOLEAN | REQUIRED | Whether the transaction was successful. | 成功 <br>PUBLISHER_METADATA |
| tx_hash | — | 0 | 6 | STRING | REQUIRED | A hash representing this transaction. | 交易 · 哈希值 <br>PUBLISHER_METADATA |
| tx_type | — | 0 | 4 | STRING | REQUIRED | The type of the transaction, limited to `user`, `genesis`, `block_metadata`, and `state_checkpoint`.  No `pending` transactions are added. | 交易 · 类型 <br>PUBLISHER_METADATA |
| tx_version | — | 0 | 5 | INTEGER | REQUIRED | An unique identifier for a transaction. | 交易 · 版本 <br>PUBLISHER_METADATA |
| vm_status | — | 0 | 12 | STRING | NULLABLE | The VM status of the transaction; can be useful during failure. | vm · 状态码（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |

## 同链版本与跨链对照


当前同链版本或跨链数据集未达到比较条件。

## 已知限制

中文说明为 Atlas 术语解释。业务含义待核验的字段保留 API 类型与模式。同名字段可能具有不同业务语义。逻辑关联未用链上数据验证唯一性、引用完整性或基数。
