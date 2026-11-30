# Algorand · BigQuery 数据字典

快照 UTC **2026-11-26-review**。

架构标签 Account-based。Atlas 研究分类；支持重叠；所覆盖网络与数据范围见 dwd_datasets。

[返回全局目录](../index.md) · [分析口径](../data_dictionary.md)

## 数据集与表

### nodely-data-pub.algorand_mainnet_daily

<!-- atlas-dataset nodely-data-pub.algorand_mainnet_daily 10 192 200 -->

**Mainnet / mainnet** · THIRD_PARTY · UNKNOWN · ACCESSIBLE

采集于 2026-11-26T11:46:58+00:00。位置 US。覆盖范围 —。

用途与来源说明 Algorand Blockchain dataset.<br>Daily snapshots loaded at 00:10 UTC. <br>Contact sales@nodely.io for access to realtime data. 。 [发现来源](https://nodely.io/docs/public/bigquery/)

分类依据 发现来源中的链名称与数据集标识对照；Atlas 架构分类；侧链或执行子网按已采集范围标注；仅据 API 可访问性、结构与修订时间，生命周期待确认；公开目录上下文与数据集命名；未单列网络的链历史数据默认主网；项目所有者与发现来源。

[逻辑 ER 图源](../../diagrams/er/nodely-data-pub.algorand_mainnet_daily.mmd) · 已采集 10 表、200 字段路径。

#### 逻辑关联

| 起始表和字段 | 目标表和字段 | 证据 | 说明 |
| --- | --- | --- | --- |
| nodely-data-pub.algorand_mainnet_daily.contracts block_number | nodely-data-pub.algorand_mainnet_daily.blocks block_number | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| nodely-data-pub.algorand_mainnet_daily.transactions block_number | nodely-data-pub.algorand_mainnet_daily.blocks block_number | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| nodely-data-pub.algorand_mainnet_daily.tokens manager_addr_id | nodely-data-pub.algorand_mainnet_daily.accounts addr_id | DECLARED | tables.get.tableConstraints.foreignKeys |
| nodely-data-pub.algorand_mainnet_daily.transactions clawback_from_addr_id | nodely-data-pub.algorand_mainnet_daily.accounts addr_id | DECLARED | tables.get.tableConstraints.foreignKeys |
| nodely-data-pub.algorand_mainnet_daily.contracts creator_addr_id | nodely-data-pub.algorand_mainnet_daily.accounts addr_id | DECLARED | tables.get.tableConstraints.foreignKeys |
| nodely-data-pub.algorand_mainnet_daily.transactions token_id | nodely-data-pub.algorand_mainnet_daily.tokens token_id | DECLARED | tables.get.tableConstraints.foreignKeys |
| nodely-data-pub.algorand_mainnet_daily.token_holdings addr_id | nodely-data-pub.algorand_mainnet_daily.accounts addr_id | DECLARED | tables.get.tableConstraints.foreignKeys |
| nodely-data-pub.algorand_mainnet_daily.contracts addr_id | nodely-data-pub.algorand_mainnet_daily.accounts addr_id | DECLARED | tables.get.tableConstraints.foreignKeys |
| nodely-data-pub.algorand_mainnet_daily.transactions close_to_addr_id | nodely-data-pub.algorand_mainnet_daily.accounts addr_id | DECLARED | tables.get.tableConstraints.foreignKeys |
| nodely-data-pub.algorand_mainnet_daily.transactions from_addr_id | nodely-data-pub.algorand_mainnet_daily.accounts addr_id | DECLARED | tables.get.tableConstraints.foreignKeys |
| nodely-data-pub.algorand_mainnet_daily.token_holdings block_number | nodely-data-pub.algorand_mainnet_daily.blocks block_number | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| nodely-data-pub.algorand_mainnet_daily.transactions rekey_to_addr_id | nodely-data-pub.algorand_mainnet_daily.accounts addr_id | DECLARED | tables.get.tableConstraints.foreignKeys |
| nodely-data-pub.algorand_mainnet_daily.transactions_by_addr block_number | nodely-data-pub.algorand_mainnet_daily.blocks block_number | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| nodely-data-pub.algorand_mainnet_daily.tokens block_number | nodely-data-pub.algorand_mainnet_daily.blocks block_number | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| nodely-data-pub.algorand_mainnet_daily.transactions to_addr_id | nodely-data-pub.algorand_mainnet_daily.accounts addr_id | DECLARED | tables.get.tableConstraints.foreignKeys |
| nodely-data-pub.algorand_mainnet_daily.token_holdings token_id | nodely-data-pub.algorand_mainnet_daily.tokens token_id | DECLARED | tables.get.tableConstraints.foreignKeys |
| nodely-data-pub.algorand_mainnet_daily.accounts block_number | nodely-data-pub.algorand_mainnet_daily.blocks block_number | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| nodely-data-pub.algorand_mainnet_daily.transactions auth_by_addr_id | nodely-data-pub.algorand_mainnet_daily.accounts addr_id | DECLARED | tables.get.tableConstraints.foreignKeys |
| nodely-data-pub.algorand_mainnet_daily.accounts_by_addr block_number | nodely-data-pub.algorand_mainnet_daily.blocks block_number | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| nodely-data-pub.algorand_mainnet_daily.tokens reserve_addr_id | nodely-data-pub.algorand_mainnet_daily.accounts addr_id | DECLARED | tables.get.tableConstraints.foreignKeys |
| nodely-data-pub.algorand_mainnet_daily.tokens creator_addr_id | nodely-data-pub.algorand_mainnet_daily.accounts addr_id | DECLARED | tables.get.tableConstraints.foreignKeys |
| nodely-data-pub.algorand_mainnet_daily.transactions_by_addr transaction_hash | nodely-data-pub.algorand_mainnet_daily.transactions transaction_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |

#### accounts

<!-- atlas-table "nodely-data-pub.algorand_mainnet_daily.accounts" -->

`TABLE` · 粒度 账户或账户观测记录（按表名语义推定，未验证唯一键）。

原始表说明 Account state. Use v_accounts_last_state to render latest state. See: https://nodely.io/docs/public/bigquery。

分区 TIME_UNIT_COLUMN / block_timestamp / MONTH。 分区过滤 —。 聚簇 addr_id。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| addr_id | — | 0 | 1 | INTEGER | REQUIRED | id of the address | 地址 · 标识 <br>PUBLISHER_METADATA |
| address | — | 0 | 2 | STRING | REQUIRED | Algorand string representation of the account address | 地址 <br>PUBLISHER_METADATA |
| balance_micro | — | 0 | 3 | NUMERIC | REQUIRED | Account microAlgo balance | 余额 · micro（NUMERIC）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 7 | INTEGER | REQUIRED | Block of the first inflow that created the account | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 8 | TIMESTAMP | REQUIRED | Timestamp of the first inflow that created the account | 区块时间戳 <br>PUBLISHER_METADATA |
| boxes | — | 0 | 19 | INTEGER | REQUIRED | Number of K/V storage entries in this account | `boxes` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| contract_id | — | 0 | 12 | INTEGER | NULLABLE | Id of smart contract that owns this account | 合约标识 <br>PUBLISHER_METADATA |
| is_deleted | — | 0 | 5 | BOOLEAN | REQUIRED | Is account closed | 是否 · deleted（BOOLEAN）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| is_online | — | 0 | 6 | BOOLEAN | REQUIRED | Is account registered to vote | 是否 · online（BOOLEAN）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| last_closed_at | — | 0 | 9 | INTEGER | NULLABLE | Block of the last account close operation | 最近一次 · 已关闭 · 发生时间 <br>PUBLISHER_METADATA |
| last_closed_at_ts | — | 0 | 10 | TIMESTAMP | NULLABLE | Timestamp of the last account close operation | 最近一次 · 已关闭 · 发生时间 · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| mbr_micro | — | 0 | 18 | INTEGER | REQUIRED | Microalgos locked in this account as 'minimum balance' | `mbr_micro` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| nft_count | — | 0 | 13 | INTEGER | REQUIRED | Number of different tokens with total numner == 1 this account holds | nft · 数量（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| rekeyed_to_addr_id | — | 0 | 11 | INTEGER | NULLABLE | Address id of account that is solely authorized to sign for this account | rekeyed · 接收方 · 地址 · 标识（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| rekeyed_to_contract_id | — | 0 | 20 | INTEGER | NULLABLE | Id of smart contract that can spend from this account | rekeyed · 接收方 · 合约 · 标识（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| row_ver | — | 0 | 21 | INTEGER | REQUIRED | Row version (block number), use the latest one | `row_ver` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| token_count | — | 0 | 14 | INTEGER | REQUIRED | Number of different tokens (of any type) this account holds | 代币 · 数量 <br>PUBLISHER_METADATA |
| type | — | 0 | 4 | STRING | NULLABLE | Account type : sig&#124;msig&#124;contract. sig/msig detection needs at least one outflow | 类型 <br>PUBLISHER_METADATA |
| usd_stables_balance | — | 0 | 15 | FLOAT | REQUIRED | USD value of all stable USD tokens this account holds | usd · stables · 余额（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| voting_from_block | — | 0 | 16 | INTEGER | NULLABLE | First block this account can vote on | 投票 · 发出方 · 区块 <br>PUBLISHER_METADATA |
| voting_until_block | — | 0 | 17 | INTEGER | NULLABLE | Last block this account can vote on | 投票 · until · 区块（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |

#### accounts_by_addr

<!-- atlas-table "nodely-data-pub.algorand_mainnet_daily.accounts_by_addr" -->

`MATERIALIZED_VIEW` · 粒度 包含 block_number、address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 address。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| addr_id | — | 0 | 1 | INTEGER | NULLABLE | 未提供 | 地址 · 标识 <br>INFERRED |
| address | — | 0 | 2 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| balance_micro | — | 0 | 3 | NUMERIC | NULLABLE | 未提供 | 余额 · micro（NUMERIC）；部分术语和业务口径待核验。 <br>INFERRED |
| block_number | — | 0 | 7 | INTEGER | NULLABLE | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 8 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| boxes | — | 0 | 19 | INTEGER | NULLABLE | 未提供 | `boxes` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| contract_id | — | 0 | 12 | INTEGER | NULLABLE | 未提供 | 合约标识 <br>INFERRED |
| is_deleted | — | 0 | 5 | BOOLEAN | NULLABLE | 未提供 | 是否 · deleted（BOOLEAN）；部分术语和业务口径待核验。 <br>INFERRED |
| is_online | — | 0 | 6 | BOOLEAN | NULLABLE | 未提供 | 是否 · online（BOOLEAN）；部分术语和业务口径待核验。 <br>INFERRED |
| last_closed_at | — | 0 | 9 | INTEGER | NULLABLE | 未提供 | 最近一次 · 已关闭 · 发生时间 <br>INFERRED |
| last_closed_at_ts | — | 0 | 10 | TIMESTAMP | NULLABLE | 未提供 | 最近一次 · 已关闭 · 发生时间 · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>INFERRED |
| mbr_micro | — | 0 | 18 | INTEGER | NULLABLE | 未提供 | `mbr_micro` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| nft_count | — | 0 | 13 | INTEGER | NULLABLE | 未提供 | nft · 数量（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| rekeyed_to_addr_id | — | 0 | 11 | INTEGER | NULLABLE | 未提供 | rekeyed · 接收方 · 地址 · 标识（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| rekeyed_to_contract_id | — | 0 | 20 | INTEGER | NULLABLE | 未提供 | rekeyed · 接收方 · 合约 · 标识（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| row_ver | — | 0 | 21 | INTEGER | NULLABLE | 未提供 | `row_ver` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| token_count | — | 0 | 14 | INTEGER | NULLABLE | 未提供 | 代币 · 数量 <br>INFERRED |
| type | — | 0 | 4 | STRING | NULLABLE | 未提供 | 类型 <br>INFERRED |
| usd_stables_balance | — | 0 | 15 | FLOAT | NULLABLE | 未提供 | usd · stables · 余额（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| voting_from_block | — | 0 | 16 | INTEGER | NULLABLE | 未提供 | 投票 · 发出方 · 区块 <br>INFERRED |
| voting_until_block | — | 0 | 17 | INTEGER | NULLABLE | 未提供 | 投票 · until · 区块（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |

#### blocks

<!-- atlas-table "nodely-data-pub.algorand_mainnet_daily.blocks" -->

`CLONE` · 粒度 区块（按表名语义推定，未验证唯一键）。

原始表说明 Blocks stats. See: https://nodely.io/docs/public/bigquery。

分区 TIME_UNIT_COLUMN / block_timestamp / MONTH。 分区过滤 —。 聚簇 block_number。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| acfg_cnt | — | 0 | 20 | INTEGER | REQUIRED | Count of token configuration TX | acfg · 计数（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| addresses_dc | — | 0 | 17 | INTEGER | REQUIRED | Addresses distinct count in the block | 地址 · dc（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| addresses_new_cnt | — | 0 | 14 | INTEGER | REQUIRED | New addresses seen in the block | 地址 · new · 计数（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| afrz_cnt | — | 0 | 22 | INTEGER | REQUIRED | Count of token (un)freeze TX | afrz · 计数（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| appl_cnt | — | 0 | 23 | INTEGER | REQUIRED | Count of contract call TX | appl · 计数（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| axfer_cnt | — | 0 | 21 | INTEGER | REQUIRED | Count of token transfer TX | axfer · 计数（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| block_algo_sum | — | 0 | 5 | FLOAT | REQUIRED | sum of Algo transacted in the block | 区块 · algo · sum（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| block_gas_sum_malgo | — | 0 | 6 | INTEGER | REQUIRED | total fees in microAlgos | 区块 · Gas · sum · malgo（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 2 | INTEGER | REQUIRED | block number | 区块编号 <br>PUBLISHER_METADATA |
| block_rewards_malgo | — | 0 | 7 | INTEGER | REQUIRED | rewards to proposer in microAlgos | 区块 · 奖励 · malgo（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 1 | TIMESTAMP | REQUIRED | block timestamp | 区块时间戳 <br>PUBLISHER_METADATA |
| block_tx_cnt | — | 0 | 8 | INTEGER | REQUIRED | successful transactions in the block | 区块 · 交易 · 计数 <br>PUBLISHER_METADATA |
| constract_id_top | — | 0 | 13 | INTEGER | REQUIRED | Top called contract id in the block | constract · 标识 · top（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| contract_dc | — | 0 | 11 | INTEGER | REQUIRED | Contracts distinct count in the block | 合约 · dc（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| group_cnt | — | 0 | 15 | INTEGER | REQUIRED | Atomic group count in the block | 分组 · 计数 <br>PUBLISHER_METADATA |
| group_max | — | 0 | 16 | INTEGER | REQUIRED | TX count in the largest group | 分组 · 最大 <br>PUBLISHER_METADATA |
| keyreg_cnt | — | 0 | 19 | INTEGER | REQUIRED | Count of key (un)registration TX | keyreg · 计数（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| nft_dc | — | 0 | 10 | INTEGER | REQUIRED | NFTs distinct count in the block | `nft_dc` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| pay_cnt | — | 0 | 18 | INTEGER | REQUIRED | Count of Algo payment TX | pay · 计数（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| proposer_addr_id | — | 0 | 3 | INTEGER | REQUIRED | address id of block proposer | 提议者 · 地址 · 标识 <br>PUBLISHER_METADATA |
| stpf_cnt | — | 0 | 24 | INTEGER | REQUIRED | Count of state proof TX | stpf · 计数（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| token_id_top | — | 0 | 12 | INTEGER | REQUIRED | Top transacted token id in the block | 代币 · 标识 · top（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| tokens_dc | — | 0 | 9 | INTEGER | REQUIRED | tokens distinct count in the block | 代币 · dc（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| voter_addr_ids | — | 0 | 4 | RECORD | REQUIRED | list of cert voters addr ids, up to 75% threshold, random node sample | voter · 地址 · ids（RECORD）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| voter_addr_ids.list | voter_addr_ids | 1 | 1 | RECORD | REPEATED | 未提供 | 列表 <br>INFERRED |
| voter_addr_ids.list.element | voter_addr_ids.list | 2 | 1 | INTEGER | NULLABLE | 未提供 | 元素 <br>INFERRED |

#### contracts

<!-- atlas-table "nodely-data-pub.algorand_mainnet_daily.contracts" -->

`TABLE` · 粒度 合约或部署记录（按表名语义推定，未验证唯一键）。

原始表说明 Algorand mainnet contracts. See: https://nodely.io/docs/public/bigquery。

分区 TIME_UNIT_COLUMN / block_timestamp / MONTH。 分区过滤 —。 聚簇 contract_id。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| addr_id | — | 0 | 12 | INTEGER | NULLABLE | Id of account address of the contract | 地址 · 标识 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 2 | INTEGER | REQUIRED | Block the contract was created at | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 3 | TIMESTAMP | REQUIRED | Timestamp the contract was created at | 区块时间戳 <br>PUBLISHER_METADATA |
| boxes | — | 0 | 13 | INTEGER | REQUIRED | Number of boxes this contract holds | `boxes` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| clear_code | — | 0 | 10 | BYTES | NULLABLE | Contract clear bytecode | clear · 代码（BYTES）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| clear_code_hash_sha256 | — | 0 | 11 | BYTES | NULLABLE | SHA256 of the contract clear bytecodwe | clear · 代码 · 哈希值 · sha256（BYTES）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| closed_at | — | 0 | 6 | INTEGER | NULLABLE | Block numnber the contract got deleted at | 关闭时间 <br>PUBLISHER_METADATA |
| closed_at_ts | — | 0 | 7 | TIMESTAMP | NULLABLE | Timestamp the contract got deleted at | 已关闭 · 发生时间 · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| code | — | 0 | 8 | BYTES | NULLABLE | Contract byte code | 代码 <br>PUBLISHER_METADATA |
| code_hash_sha256 | — | 0 | 9 | BYTES | NULLABLE | SHA256 of the contract bytecode | 代码 · 哈希值 · sha256（BYTES）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| contract_id | — | 0 | 1 | INTEGER | REQUIRED | Id of the contract (app) | 合约标识 <br>PUBLISHER_METADATA |
| creator_addr_id | — | 0 | 4 | INTEGER | REQUIRED | Addr_id of the creating account | creator · 地址 · 标识（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| is_deleted | — | 0 | 5 | BOOLEAN | REQUIRED | Is the contract deleted | 是否 · deleted（BOOLEAN）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| row_ver | — | 0 | 16 | INTEGER | REQUIRED | Row version (block number), use the latest one | `row_ver` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| users | — | 0 | 14 | INTEGER | REQUIRED | Number of addresses that ever opted into this contract | `users` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| users_current | — | 0 | 15 | INTEGER | REQUIRED | Number of addresses that are not opted into the contract | `users_current` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |

#### token_holdings

<!-- atlas-table "nodely-data-pub.algorand_mainnet_daily.token_holdings" -->

`TABLE` · 粒度 包含 block_number 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 Native tokens holdings. Use v_token_holding_last_state to render latest state. See: https://nodely.io/docs/public/bigquery。

分区 TIME_UNIT_COLUMN / block_timestamp / MONTH。 分区过滤 —。 聚簇 token_id, addr_id。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| addr_id | — | 0 | 2 | INTEGER | REQUIRED | Holder address id | 地址 · 标识 <br>PUBLISHER_METADATA |
| balance_float | — | 0 | 5 | FLOAT | REQUIRED | Balance , decimal shifter | 余额 · float（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| balance_int | — | 0 | 4 | NUMERIC | REQUIRED | Balance without decimal shift | 余额 · int（NUMERIC）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 10 | INTEGER | REQUIRED | Block number when address opted-in to the token | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 11 | TIMESTAMP | REQUIRED | Opt-in timestamp | 区块时间戳 <br>PUBLISHER_METADATA |
| closed_at | — | 0 | 12 | INTEGER | NULLABLE | Block number holding got deleted (opted-out) | 关闭时间 <br>PUBLISHER_METADATA |
| closed_at_ts | — | 0 | 13 | TIMESTAMP | NULLABLE | Opt-out timestamp | 已关闭 · 发生时间 · ts（TIMESTAMP）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| is_circulating | — | 0 | 7 | BOOLEAN | REQUIRED | Does this balance count towards circulating supply | 是否 · circulating（BOOLEAN）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| is_deleted | — | 0 | 9 | BOOLEAN | REQUIRED | Is the holding deleted | 是否 · deleted（BOOLEAN）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| is_frozen | — | 0 | 8 | BOOLEAN | REQUIRED | Is the token frozen | 是否 · frozen（BOOLEAN）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| row_ver | — | 0 | 14 | INTEGER | REQUIRED | Row version | `row_ver` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| token_id | — | 0 | 1 | INTEGER | REQUIRED | ID of the token / NFT | 代币标识 <br>PUBLISHER_METADATA |
| token_total | — | 0 | 3 | NUMERIC | REQUIRED | Total number of tokens minted | 代币 · 总计 <br>PUBLISHER_METADATA |
| unit_name | — | 0 | 6 | STRING | REQUIRED | Unit name (ticker) | unit · 名称（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |

#### tokens

<!-- atlas-table "nodely-data-pub.algorand_mainnet_daily.tokens" -->

`TABLE` · 粒度 代币、铸币记录或代币观测记录（按表名语义推定，未验证唯一键）。

原始表说明 Native tokens (Algorand Standard Assets). Use v_tokens_last_state to render latest state. See: https://nodely.io/docs/public/bigquery。

分区 TIME_UNIT_COLUMN / block_timestamp / MONTH。 分区过滤 —。 聚簇 token_id。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| arcs | — | 0 | 13 | RECORD | REQUIRED | List of standards this token follows | `arcs` 字段（RECORD，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| arcs.list | arcs | 1 | 1 | RECORD | REPEATED | 未提供 | 列表 <br>INFERRED |
| arcs.list.element | arcs.list | 2 | 1 | INTEGER | NULLABLE | 未提供 | 元素 <br>INFERRED |
| block_number | — | 0 | 2 | INTEGER | REQUIRED | Block number of token creation | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 3 | TIMESTAMP | REQUIRED | Timestamp of token creation | 区块时间戳 <br>PUBLISHER_METADATA |
| clawback_addr_id | — | 0 | 8 | INTEGER | NULLABLE | ID of the clawback address | clawback · 地址 · 标识（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| closed_at | — | 0 | 19 | INTEGER | NULLABLE | Block number of the token deletion | 关闭时间 <br>PUBLISHER_METADATA |
| closed_at_timestamp | — | 0 | 20 | TIMESTAMP | NULLABLE | Timestamp of the token deletion | 已关闭 · 发生时间 · 时间戳 <br>PUBLISHER_METADATA |
| creator_addr_id | — | 0 | 4 | INTEGER | NULLABLE | ID of the creator address | creator · 地址 · 标识（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| decimals | — | 0 | 17 | INTEGER | REQUIRED | Decimal shift | 小数位数 <br>PUBLISHER_METADATA |
| default_frozen | — | 0 | 15 | BOOLEAN | REQUIRED | Is the token frozen by default | `default_frozen` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| freeze_addr_id | — | 0 | 5 | INTEGER | NULLABLE | ID of the freeze address | freeze · 地址 · 标识（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| ipfs_json | — | 0 | 14 | STRING | NULLABLE | JSON object with metadata downloaded from IPFS | ipfs · JSON（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| is_deleted | — | 0 | 18 | BOOLEAN | REQUIRED | Is the token deleted | 是否 · deleted（BOOLEAN）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| is_nft | — | 0 | 12 | BOOLEAN | REQUIRED | Is this an NFT (total = 1) | 是否为非同质化代币 <br>PUBLISHER_METADATA |
| manager_addr_id | — | 0 | 6 | INTEGER | NULLABLE | ID of the manager address | manager · 地址 · 标识（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| name | — | 0 | 10 | STRING | NULLABLE | Token full name | 名称 <br>PUBLISHER_METADATA |
| reserve_addr_id | — | 0 | 7 | INTEGER | NULLABLE | ID of the reserve address | reserve · 地址 · 标识（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| row_ver | — | 0 | 21 | INTEGER | REQUIRED | Row version | `row_ver` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| token_id | — | 0 | 1 | INTEGER | REQUIRED | ID of the native token (ASA) | 代币标识 <br>PUBLISHER_METADATA |
| token_total | — | 0 | 16 | NUMERIC | REQUIRED | Total number of tokens | 代币 · 总计 <br>PUBLISHER_METADATA |
| unit_name | — | 0 | 9 | STRING | NULLABLE | Token unit name  (ticker) | unit · 名称（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| url | — | 0 | 11 | STRING | NULLABLE | URL associated with the token | `url` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |

#### transactions

<!-- atlas-table "nodely-data-pub.algorand_mainnet_daily.transactions" -->

`CLONE` · 粒度 交易（按表名语义推定，未验证唯一键）。

原始表说明 Algorand mainnet transactions. See: https://nodely.io/docs/public/bigquery。

分区 TIME_UNIT_COLUMN / block_timestamp / MONTH。 分区过滤 —。 聚簇 block_number, transaction_offset。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| auth_by_addr_id | — | 0 | 17 | INTEGER | NULLABLE | Transaction authorized by this address id (if sender is rekeyed) | 授权 · by · 地址 · 标识（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| block_number | — | 0 | 1 | INTEGER | REQUIRED | Number of the block in which this transaction was located. | 区块编号 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | Unix timestamp when the block was assembled | 区块时间戳 <br>PUBLISHER_METADATA |
| clawback_from_addr_id | — | 0 | 20 | INTEGER | NULLABLE | Address id of the account the token is clawed back from | clawback · 发出方 · 地址 · 标识（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| close_to_addr_id | — | 0 | 11 | INTEGER | NULLABLE | Address id of recipient of the closing balance | 关闭 · 接收方 · 地址 · 标识 <br>PUBLISHER_METADATA |
| close_value_float | — | 0 | 12 | FLOAT | REQUIRED | Closing balance amount, decimal adjusted | 关闭 · 值 · float（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| close_value_int | — | 0 | 13 | NUMERIC | REQUIRED | Closing balance amount without decimal shift | 关闭 · 值 · int（NUMERIC）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| contract_id | — | 0 | 25 | INTEGER | NULLABLE | ID of the contract called | 合约标识 <br>PUBLISHER_METADATA |
| deltas | — | 0 | 32 | STRING | NULLABLE | JSON object with global and local state deltas for app calls | `deltas` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| depth | — | 0 | 29 | INTEGER | NULLABLE | the depth of the transaction in the tree | `depth` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| from_addr_id | — | 0 | 7 | INTEGER | NULLABLE | Sender address id | 发出方 · 地址 · 标识 <br>PUBLISHER_METADATA |
| gas | — | 0 | 14 | INTEGER | REQUIRED | Transaction free in microAlgos | Gas <br>PUBLISHER_METADATA |
| has_inners | — | 0 | 18 | BOOLEAN | REQUIRED | Transaction has inner transactions  | 是否具有 · inners（BOOLEAN）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| inners_all | — | 0 | 30 | INTEGER | NULLABLE | number of all inners spawned by this transaction (recursive)  | `inners_all` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| inners_direct | — | 0 | 31 | INTEGER | NULLABLE | number of all direct (1st level) inners spawned by this transaction  | `inners_direct` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| input | — | 0 | 26 | STRING | NULLABLE | Extra TX data / app call input | 输入 <br>PUBLISHER_METADATA |
| is_inner | — | 0 | 19 | BOOLEAN | REQUIRED | Transaction is an inner transaction issued by smart contract | 是否 · 内部 <br>PUBLISHER_METADATA |
| note | — | 0 | 15 | STRING | NULLABLE | Optional note (up to 1KB) | `note` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| parent_offset | — | 0 | 28 | INTEGER | NULLABLE | transaction offset pointing to parent transaction | 父级 · offset（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| rekey_to_addr_id | — | 0 | 16 | INTEGER | NULLABLE | Account rekey to address id | rekey · 接收方 · 地址 · 标识（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| root_offset | — | 0 | 27 | INTEGER | NULLABLE | transaction offset pointing to the root (outer) transation | 根 · offset（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| to_addr_id | — | 0 | 8 | INTEGER | NULLABLE | Recipient address id | 接收方 · 地址 · 标识 <br>PUBLISHER_METADATA |
| token_cfg | — | 0 | 21 | RECORD | REQUIRED | new address ids for reserve/clawback/freezer/manger in random order | 代币 · cfg（RECORD）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| token_cfg.list | token_cfg | 1 | 1 | RECORD | REPEATED | 未提供 | 列表 <br>INFERRED |
| token_cfg.list.element | token_cfg.list | 2 | 1 | INTEGER | NULLABLE | 未提供 | 元素 <br>INFERRED |
| token_id | — | 0 | 22 | INTEGER | NULLABLE | Asset id (token/nft) | 代币标识 <br>PUBLISHER_METADATA |
| token_total | — | 0 | 23 | NUMERIC | NULLABLE | Total number of assets minted | 代币 · 总计 <br>PUBLISHER_METADATA |
| token_unit_name | — | 0 | 24 | STRING | NULLABLE | Asset unit name | 代币 · unit · 名称（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| transaction_group | — | 0 | 4 | BYTES | NULLABLE | Parent atomic group id (binary) | 交易 · 分组 <br>PUBLISHER_METADATA |
| transaction_hash | — | 0 | 3 | STRING | REQUIRED | Hash of the transaction | 交易哈希 <br>PUBLISHER_METADATA |
| transaction_offset | — | 0 | 5 | INTEGER | REQUIRED | Transaction's index position in the block | 交易 · offset（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| transaction_type | — | 0 | 6 | STRING | REQUIRED | One of acc_close acc_payment acc_payment_create app_call app_clear app_close app_delete app_optin app_update asa_clawback asa_config asa_create asa_destroy asa_freeze asa_optin asa_optout asa_transfer asa_unfreeze key_reg key_unreg stpf | 交易 · 类型 <br>PUBLISHER_METADATA |
| value_float | — | 0 | 9 | FLOAT | REQUIRED | Decimal adjusted amount of Algo or token | 值 · float（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| value_int | — | 0 | 10 | NUMERIC | REQUIRED | Integer amount of Algo or Token without decimal shift | 值 · int（NUMERIC）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |

#### transactions_by_addr

<!-- atlas-table "nodely-data-pub.algorand_mainnet_daily.transactions_by_addr" -->

`VIEW` · 粒度 交易（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| addr_id | — | 0 | 1 | INTEGER | NULLABLE | 未提供 | 地址 · 标识 <br>INFERRED |
| auth_by_addr_id | — | 0 | 18 | INTEGER | NULLABLE | 未提供 | 授权 · by · 地址 · 标识（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| block_number | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 区块编号 <br>INFERRED |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| clawback_from_addr_id | — | 0 | 21 | INTEGER | NULLABLE | 未提供 | clawback · 发出方 · 地址 · 标识（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| close_to_addr_id | — | 0 | 12 | INTEGER | NULLABLE | 未提供 | 关闭 · 接收方 · 地址 · 标识 <br>INFERRED |
| close_value_float | — | 0 | 13 | FLOAT | NULLABLE | 未提供 | 关闭 · 值 · float（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| close_value_int | — | 0 | 14 | NUMERIC | NULLABLE | 未提供 | 关闭 · 值 · int（NUMERIC）；部分术语和业务口径待核验。 <br>INFERRED |
| contract_id | — | 0 | 26 | INTEGER | NULLABLE | 未提供 | 合约标识 <br>INFERRED |
| depth | — | 0 | 30 | INTEGER | NULLABLE | 未提供 | `depth` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| from_addr_id | — | 0 | 8 | INTEGER | NULLABLE | 未提供 | 发出方 · 地址 · 标识 <br>INFERRED |
| gas | — | 0 | 15 | INTEGER | NULLABLE | 未提供 | Gas <br>INFERRED |
| has_inners | — | 0 | 19 | BOOLEAN | NULLABLE | 未提供 | 是否具有 · inners（BOOLEAN）；部分术语和业务口径待核验。 <br>INFERRED |
| inners_all | — | 0 | 31 | INTEGER | NULLABLE | 未提供 | `inners_all` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| inners_direct | — | 0 | 32 | INTEGER | NULLABLE | 未提供 | `inners_direct` 字段（INTEGER，单值）；中文业务含义待核验。 <br>UNKNOWN |
| input | — | 0 | 27 | STRING | NULLABLE | 未提供 | 输入 <br>INFERRED |
| is_inner | — | 0 | 20 | BOOLEAN | NULLABLE | 未提供 | 是否 · 内部 <br>INFERRED |
| note | — | 0 | 16 | STRING | NULLABLE | 未提供 | `note` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| parent_offset | — | 0 | 29 | INTEGER | NULLABLE | 未提供 | 父级 · offset（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| rekey_to_addr_id | — | 0 | 17 | INTEGER | NULLABLE | 未提供 | rekey · 接收方 · 地址 · 标识（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| root_offset | — | 0 | 28 | INTEGER | NULLABLE | 未提供 | 根 · offset（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| to_addr_id | — | 0 | 9 | INTEGER | NULLABLE | 未提供 | 接收方 · 地址 · 标识 <br>INFERRED |
| token_cfg | — | 0 | 22 | RECORD | NULLABLE | 未提供 | 代币 · cfg（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| token_cfg.list | token_cfg | 1 | 1 | RECORD | REPEATED | 未提供 | 列表 <br>INFERRED |
| token_cfg.list.element | token_cfg.list | 2 | 1 | INTEGER | NULLABLE | 未提供 | 元素 <br>INFERRED |
| token_id | — | 0 | 23 | INTEGER | NULLABLE | 未提供 | 代币标识 <br>INFERRED |
| token_total | — | 0 | 24 | NUMERIC | NULLABLE | 未提供 | 代币 · 总计 <br>INFERRED |
| token_unit_name | — | 0 | 25 | STRING | NULLABLE | 未提供 | 代币 · unit · 名称（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| transaction_group | — | 0 | 5 | BYTES | NULLABLE | 未提供 | 交易 · 分组 <br>INFERRED |
| transaction_hash | — | 0 | 4 | STRING | NULLABLE | 未提供 | 交易哈希 <br>INFERRED |
| transaction_offset | — | 0 | 6 | INTEGER | NULLABLE | 未提供 | 交易 · offset（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| transaction_type | — | 0 | 7 | STRING | NULLABLE | 未提供 | 交易 · 类型 <br>INFERRED |
| value_float | — | 0 | 10 | FLOAT | NULLABLE | 未提供 | 值 · float（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| value_int | — | 0 | 11 | NUMERIC | NULLABLE | 未提供 | 值 · int（NUMERIC）；部分术语和业务口径待核验。 <br>INFERRED |

#### v_flows_simple

<!-- atlas-table "nodely-data-pub.algorand_mainnet_daily.v_flows_simple" -->

`VIEW` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| addr_id | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 地址 · 标识 <br>INFERRED |
| block_timestamp | — | 0 | 1 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| dir | — | 0 | 4 | STRING | NULLABLE | 未提供 | `dir` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| flow_value | — | 0 | 5 | FLOAT | NULLABLE | 未提供 | flow · 值（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| gas_algo | — | 0 | 6 | FLOAT | NULLABLE | 未提供 | Gas · algo（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| is_inner | — | 0 | 9 | BOOLEAN | NULLABLE | 未提供 | 是否 · 内部 <br>INFERRED |
| other_addr_id | — | 0 | 3 | INTEGER | NULLABLE | 未提供 | other · 地址 · 标识（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| token_id | — | 0 | 8 | INTEGER | NULLABLE | 未提供 | 代币标识 <br>INFERRED |
| transaction_type | — | 0 | 10 | STRING | NULLABLE | 未提供 | 交易 · 类型 <br>INFERRED |
| xfer | — | 0 | 7 | STRING | NULLABLE | 未提供 | `xfer` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |

#### v_sample_queries_inside

<!-- atlas-table "nodely-data-pub.algorand_mainnet_daily.v_sample_queries_inside" -->

`VIEW` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| see_details | — | 0 | 1 | STRING | NULLABLE | 未提供 | `see_details` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |

## 同链版本与跨链对照

| 数据集 A | 数据集 B | 同名表 | 表名 | 字段类型 | 嵌套 | 物理设计 |
| --- | --- | --- | --- | --- | --- | --- |
| bigquery-public-data.crypto_ethereum_classic | nodely-data-pub.algorand_mainnet_daily | 4 | 0.286 | 0.071 | 0.000 | 0.000 |
| bigquery-public-data.crypto_polygon | nodely-data-pub.algorand_mainnet_daily | 4 | 0.286 | 0.069 | 0.000 | 0.000 |
| nodely-data-pub.algorand_mainnet_daily | public-data-finance.crypto_ethereum_kovan | 4 | 0.286 | 0.069 | 0.000 | 0.000 |
| nodely-data-pub.algorand_mainnet_daily | public-data-finance.crypto_polygon | 4 | 0.286 | 0.069 | 0.000 | 0.000 |


## 已知限制

中文说明为 Atlas 术语解释。业务含义待核验的字段保留 API 类型与模式。同名字段可能具有不同业务语义。逻辑关联未用链上数据验证唯一性、引用完整性或基数。
