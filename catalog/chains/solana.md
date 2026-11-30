# Solana · BigQuery 数据字典

快照 UTC **2026-11-26-review**。

架构标签 Instruction-based、Account-based。Atlas 研究分类；支持重叠；所覆盖网络与数据范围见 dwd_datasets。

[返回全局目录](../index.md) · [分析口径](../data_dictionary.md)

## 数据集与表

### bigquery-public-data.crypto_solana_mainnet_us

<!-- atlas-dataset bigquery-public-data.crypto_solana_mainnet_us 8 106 141 -->

**Mainnet / mainnet** · THIRD_PARTY_GOOGLE_HOSTED · UNKNOWN · ACCESSIBLE

采集于 2026-11-26T11:46:53+00:00。位置 us-central1。覆盖范围 —。

用途与来源说明 A community dataset for the Solana blockchain. Powered by Google Cloud BigQuery.<br><br>Source listing: &#91;Solana Cryptocurrency - Community Preview&#93;(/bigquery;cameo=analyticshub;pageName=listing-detail;pageResource=208882271657.us-central1.solana_exchange_us_central_1_18b4ade6676.solana_cryptocurrency_community_preview_18b5fb65edf)。 [发现来源](https://cloud.google.com/application/web3/discover/realtime-blockchain-events-with-pubsub)

分类依据 数据集标识与链名称映射；Atlas 架构分类；侧链或执行子网按已采集范围标注；仅据 API 可访问性、结构与修订时间，生命周期待确认；公开目录上下文与数据集命名；未单列网络的链历史数据默认主网；BigQuery 原始说明中的社区或生产者署名。

[逻辑 ER 图源](../../diagrams/er/bigquery-public-data.crypto_solana_mainnet_us.mmd) · 已采集 8 表、141 字段路径。

#### 逻辑关联

| 起始表和字段 | 目标表和字段 | 证据 | 说明 |
| --- | --- | --- | --- |
| bigquery-public-data.crypto_solana_mainnet_us.Accounts mint | bigquery-public-data.crypto_solana_mainnet_us.Tokens mint | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_solana_mainnet_us.Accounts tx_signature | bigquery-public-data.crypto_solana_mainnet_us.Transactions signature | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_solana_mainnet_us.Token Transfers mint | bigquery-public-data.crypto_solana_mainnet_us.Tokens mint | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_solana_mainnet_us.Instructions block_hash | bigquery-public-data.crypto_solana_mainnet_us.Blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_solana_mainnet_us.Instructions tx_signature | bigquery-public-data.crypto_solana_mainnet_us.Transactions signature | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_solana_mainnet_us.Tokens block_hash | bigquery-public-data.crypto_solana_mainnet_us.Blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_solana_mainnet_us.Tokens tx_signature | bigquery-public-data.crypto_solana_mainnet_us.Transactions signature | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_solana_mainnet_us.Token Transfers tx_signature | bigquery-public-data.crypto_solana_mainnet_us.Transactions signature | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_solana_mainnet_us.Token Transfers block_hash | bigquery-public-data.crypto_solana_mainnet_us.Blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_solana_mainnet_us.Accounts block_hash | bigquery-public-data.crypto_solana_mainnet_us.Blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_solana_mainnet_us.Block Rewards block_hash | bigquery-public-data.crypto_solana_mainnet_us.Blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| bigquery-public-data.crypto_solana_mainnet_us.Transactions block_hash | bigquery-public-data.crypto_solana_mainnet_us.Blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |

#### Accounts

<!-- atlas-table "bigquery-public-data.crypto_solana_mainnet_us.Accounts" -->

`TABLE` · 粒度 账户或账户观测记录（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / block_timestamp / MONTH。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| account_type | — | 0 | 13 | STRING | NULLABLE | The type of the account, e.g. "account" or "mint" | 账户 · 类型 <br>PUBLISHER_METADATA |
| authorized_voters | — | 0 | 20 | RECORD | REPEATED | A list of authorized voters, used for vote accounts | 已授权 · voters（RECORD）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| authorized_voters.authorized_voter | authorized_voters | 1 | 1 | STRING | NULLABLE | The vote authority account | 已授权 · voter（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| authorized_voters.epoch | authorized_voters | 1 | 2 | INTEGER | NULLABLE | The authorized epoch | 纪元 <br>PUBLISHER_METADATA |
| authorized_withdrawer | — | 0 | 21 | STRING | NULLABLE | The public key of the authorized withdrawer account | 已授权 · withdrawer（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| block_hash | — | 0 | 2 | STRING | NULLABLE | The block's hash | 区块哈希 <br>PUBLISHER_METADATA |
| block_slot | — | 0 | 1 | INTEGER | NULLABLE | The block's slot | 区块 · 槽位 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | The block's timestamp | 区块时间戳 <br>PUBLISHER_METADATA |
| commission | — | 0 | 24 | INTEGER | NULLABLE | The percentage of rewards payout owed to the vote account | 佣金 <br>PUBLISHER_METADATA |
| data | — | 0 | 29 | RECORD | REPEATED | The raw data, specified if the account could not be parsed | 数据 <br>PUBLISHER_METADATA |
| data.encoding | data | 1 | 2 | STRING | NULLABLE | The encoding type of the raw data | `encoding` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| data.raw | data | 1 | 1 | STRING | NULLABLE | The raw data | 原始 <br>PUBLISHER_METADATA |
| epoch_credits | — | 0 | 25 | RECORD | REPEATED | The latest history of earned credits for up to five epochs | 纪元积分记录 <br>PUBLISHER_METADATA |
| epoch_credits.credits | epoch_credits | 1 | 1 | STRING | NULLABLE | The earned credits | `credits` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| epoch_credits.epoch | epoch_credits | 1 | 2 | INTEGER | NULLABLE | The epoch of the earned credits | 纪元 <br>PUBLISHER_METADATA |
| epoch_credits.previous_credits | epoch_credits | 1 | 3 | STRING | NULLABLE | The previous credits earned | 前一项 · credits（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| executable | — | 0 | 7 | BOOLEAN | NULLABLE | True if the account data is executable, false otherwise | 是否可执行 <br>PUBLISHER_METADATA |
| is_native | — | 0 | 14 | BOOLEAN | NULLABLE | Used for token accounts to specify if the token is native | 是否对应原生资产 <br>PUBLISHER_METADATA |
| lamports | — | 0 | 8 | NUMERIC | NULLABLE | The account's balance, in Lamports | `lamports` 字段（NUMERIC，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA · SOL 最小计量单位 lamport。Accounts 表示账户余额，Block Rewards 表示奖励金额。 [依据](https://bigquery.googleapis.com/bigquery/v2/projects/bigquery-public-data/datasets/crypto_solana_mainnet_us/tables/Accounts) |
| last_timestamp | — | 0 | 28 | RECORD | REPEATED | The most recent vote and timestamp from the vote account | 最近一次 · 时间戳 <br>PUBLISHER_METADATA |
| last_timestamp.slot | last_timestamp | 1 | 1 | INTEGER | NULLABLE | The slot voted on most recently | 槽位 <br>PUBLISHER_METADATA |
| last_timestamp.timestamp | last_timestamp | 1 | 2 | TIMESTAMP | NULLABLE | The timestamp of the most recent vote | 时间戳 <br>PUBLISHER_METADATA |
| mint | — | 0 | 15 | STRING | NULLABLE | Used for token accounts to specify the SPL token address | 铸造 <br>PUBLISHER_METADATA |
| node_pubkey | — | 0 | 23 | STRING | NULLABLE | The validator identity, as a base-58 encoded string | node · 公钥（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA · 验证者身份的 base58 编码公钥。 [依据](https://bigquery.googleapis.com/bigquery/v2/projects/bigquery-public-data/datasets/crypto_solana_mainnet_us/tables/Accounts) |
| owner | — | 0 | 9 | STRING | NULLABLE | The program assigned to the account | 所有者 <br>PUBLISHER_METADATA |
| prior_voters | — | 0 | 22 | RECORD | REPEATED | Stores historical authorized voters, if the authorized voter has changed | `prior_voters` 字段（RECORD，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| prior_voters.authorized_pubkey | prior_voters | 1 | 1 | STRING | NULLABLE | The pubkey of the authorized voter | 已授权 · 公钥 <br>PUBLISHER_METADATA |
| prior_voters.epoch_of_last_authorized_switch | prior_voters | 1 | 2 | INTEGER | NULLABLE | The epoch when the authorized voter last changed | 纪元 · 的 · 最近一次 · 已授权 · switch（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| prior_voters.target_epoch | prior_voters | 1 | 3 | INTEGER | NULLABLE | The epoch of the authorized voter change | 目标 · 纪元 <br>PUBLISHER_METADATA |
| program | — | 0 | 11 | STRING | NULLABLE | The owner program of the account | 程序 <br>PUBLISHER_METADATA |
| program_data | — | 0 | 19 | STRING | NULLABLE | The raw data, for program accounts | 程序 · 数据 <br>PUBLISHER_METADATA |
| pubkey | — | 0 | 4 | STRING | NULLABLE | The account's public key | 公钥 <br>PUBLISHER_METADATA |
| rent_epoch | — | 0 | 10 | INTEGER | NULLABLE | The next epoch when this account will owe rent | rent · 纪元（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| retrieval_timestamp | — | 0 | 6 | TIMESTAMP | NULLABLE | A timestamp of when the account data was retrieved | retrieval · 时间戳（TIMESTAMP）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA · 账户数据被摄取或检索的时间点。 [依据](https://bigquery.googleapis.com/bigquery/v2/projects/bigquery-public-data/datasets/crypto_solana_mainnet_us/tables/Accounts) |
| root_slot | — | 0 | 27 | INTEGER | NULLABLE | Used for vote accounts. Current root slot for the account | 根 · 槽位 <br>PUBLISHER_METADATA |
| space | — | 0 | 12 | INTEGER | NULLABLE | The fixed storage space (in bytes) | `space` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| state | — | 0 | 16 | STRING | NULLABLE | The state of the account at the time the data was requested from the node | 状态 <br>PUBLISHER_METADATA |
| token_amount | — | 0 | 17 | NUMERIC | NULLABLE | Used for token accounts to specify the balance | 代币 · 金额 <br>PUBLISHER_METADATA |
| token_amount_decimals | — | 0 | 18 | INTEGER | NULLABLE | Used for token accounts to specify the balance's divisiibility | 代币 · 金额 · 小数位数 <br>PUBLISHER_METADATA |
| tx_signature | — | 0 | 5 | STRING | NULLABLE | The signature of the transaction that created the account | 交易签名 <br>PUBLISHER_METADATA |
| votes | — | 0 | 26 | RECORD | REPEATED | Used for vote accounts. The votes by the account | 投票 <br>PUBLISHER_METADATA |
| votes.confirmation_count | votes | 1 | 1 | INTEGER | NULLABLE | The confirmation progress | confirmation · 数量（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| votes.slot | votes | 1 | 2 | INTEGER | NULLABLE | The slot of the block voted on | 槽位 <br>PUBLISHER_METADATA |

#### Block Rewards

<!-- atlas-table "bigquery-public-data.crypto_solana_mainnet_us.Block Rewards" -->

`TABLE` · 粒度 区块奖励记录（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / block_timestamp / MONTH。 分区过滤 True。 聚簇 pubkey。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_hash | — | 0 | 2 | STRING | NULLABLE | The block's hash | 区块哈希 <br>PUBLISHER_METADATA |
| block_slot | — | 0 | 1 | INTEGER | NULLABLE | The block's slot | 区块 · 槽位 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | The block's timestamp | 区块时间戳 <br>PUBLISHER_METADATA |
| commission | — | 0 | 4 | NUMERIC | NULLABLE | The fee that the validator collected from staking delegators | 佣金 <br>PUBLISHER_METADATA |
| lamports | — | 0 | 5 | NUMERIC | NULLABLE | The amount of reward SOL, in Lamports | `lamports` 字段（NUMERIC，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA · SOL 最小计量单位 lamport。Accounts 表示账户余额，Block Rewards 表示奖励金额。 [依据](https://bigquery.googleapis.com/bigquery/v2/projects/bigquery-public-data/datasets/crypto_solana_mainnet_us/tables/Block%20Rewards) |
| post_balance | — | 0 | 6 | NUMERIC | NULLABLE | The account balance, in Lamports, after receiving the reward | post · 余额（NUMERIC）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA · 收到区块奖励后账户的 lamport 余额。 [依据](https://bigquery.googleapis.com/bigquery/v2/projects/bigquery-public-data/datasets/crypto_solana_mainnet_us/tables/Block%20Rewards) |
| pubkey | — | 0 | 7 | STRING | NULLABLE | The public key of the account that received the reward | 公钥 <br>PUBLISHER_METADATA |
| reward_type | — | 0 | 8 | STRING | NULLABLE | The type of reward, such as fee, rent, voting, or staking | 奖励 · 类型 <br>PUBLISHER_METADATA |

#### Blocks

<!-- atlas-table "bigquery-public-data.crypto_solana_mainnet_us.Blocks" -->

`TABLE` · 粒度 区块（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / block_timestamp / MONTH。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_hash | — | 0 | 2 | STRING | NULLABLE | The block's hash | 区块哈希 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | The block's timestamp | 区块时间戳 <br>PUBLISHER_METADATA |
| height | — | 0 | 4 | INTEGER | NULLABLE | The block height at the block | 高度 <br>PUBLISHER_METADATA |
| leader | — | 0 | 8 | STRING | NULLABLE | The leading validator account | 领导节点 <br>PUBLISHER_METADATA |
| leader_reward | — | 0 | 7 | NUMERIC | NULLABLE | The amount of rewarded SOL, in Lamports, of the leading validator | 领导节点 · 奖励 <br>PUBLISHER_METADATA |
| previous_block_hash | — | 0 | 5 | STRING | NULLABLE | The hash of the previous block | 前一项 · 区块 · 哈希值 <br>PUBLISHER_METADATA |
| slot | — | 0 | 1 | INTEGER | NULLABLE | The block's slot | 槽位 <br>PUBLISHER_METADATA |
| transaction_count | — | 0 | 6 | INTEGER | NULLABLE | The number of transactions in the block | 交易 · 数量 <br>PUBLISHER_METADATA |

#### Instructions

<!-- atlas-table "bigquery-public-data.crypto_solana_mainnet_us.Instructions" -->

`TABLE` · 粒度 指令（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / block_timestamp / DAY。 分区过滤 True。 聚簇 program_id。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| accounts | — | 0 | 7 | STRING | REPEATED | 未提供 | 账户 <br>INFERRED |
| block_hash | — | 0 | 2 | STRING | NULLABLE | 未提供 | 区块哈希 <br>INFERRED |
| block_slot | — | 0 | 1 | INTEGER | NULLABLE | 未提供 | 区块 · 槽位 <br>INFERRED |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| data | — | 0 | 8 | STRING | NULLABLE | 未提供 | 数据 <br>INFERRED |
| index | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 索引 <br>INFERRED |
| instruction_type | — | 0 | 12 | STRING | NULLABLE | 未提供 | 指令 · 类型 <br>INFERRED |
| params | — | 0 | 13 | RECORD | REPEATED | 未提供 | 参数 <br>INFERRED |
| params.key | params | 1 | 1 | STRING | NULLABLE | 未提供 | 键 <br>INFERRED |
| params.value | params | 1 | 2 | STRING | NULLABLE | 未提供 | 值 <br>INFERRED |
| parent_index | — | 0 | 6 | INTEGER | NULLABLE | 未提供 | 父级 · 索引 <br>INFERRED |
| parsed | — | 0 | 9 | STRING | NULLABLE | 未提供 | `parsed` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| program | — | 0 | 10 | STRING | NULLABLE | 未提供 | 程序 <br>INFERRED |
| program_id | — | 0 | 11 | STRING | NULLABLE | 未提供 | 程序 · 标识 <br>INFERRED |
| tx_signature | — | 0 | 4 | STRING | NULLABLE | 未提供 | 交易签名 <br>INFERRED |

#### Token Transfers

<!-- atlas-table "bigquery-public-data.crypto_solana_mainnet_us.Token Transfers" -->

`TABLE` · 粒度 代币转账条目（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / block_timestamp / DAY。 分区过滤 True。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| authority | — | 0 | 7 | STRING | NULLABLE | 未提供 | `authority` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| block_hash | — | 0 | 2 | STRING | NULLABLE | 未提供 | 区块哈希 <br>INFERRED |
| block_slot | — | 0 | 1 | INTEGER | NULLABLE | 未提供 | 区块 · 槽位 <br>INFERRED |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| decimals | — | 0 | 9 | NUMERIC | NULLABLE | 未提供 | 小数位数 <br>INFERRED |
| destination | — | 0 | 6 | STRING | NULLABLE | 未提供 | 目标 <br>INFERRED |
| fee | — | 0 | 12 | NUMERIC | NULLABLE | 未提供 | 手续费 <br>INFERRED |
| fee_decimals | — | 0 | 13 | NUMERIC | NULLABLE | 未提供 | 手续费 · 小数位数 <br>INFERRED |
| memo | — | 0 | 14 | STRING | NULLABLE | 未提供 | 附言 <br>INFERRED |
| mint | — | 0 | 10 | STRING | NULLABLE | 未提供 | 铸造 <br>INFERRED |
| mint_authority | — | 0 | 11 | STRING | NULLABLE | 未提供 | 铸造 · authority（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| source | — | 0 | 5 | STRING | NULLABLE | 未提供 | 来源 <br>INFERRED |
| transfer_type | — | 0 | 15 | STRING | NULLABLE | 未提供 | 转账 · 类型 <br>INFERRED |
| tx_signature | — | 0 | 4 | STRING | NULLABLE | 未提供 | 交易签名 <br>INFERRED |
| value | — | 0 | 8 | NUMERIC | NULLABLE | 未提供 | 值 <br>INFERRED |

#### Tokens

<!-- atlas-table "bigquery-public-data.crypto_solana_mainnet_us.Tokens" -->

`TABLE` · 粒度 代币、铸币记录或代币观测记录（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / block_timestamp / MONTH。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_hash | — | 0 | 2 | STRING | NULLABLE | The block's timestamp | 区块哈希 <br>PUBLISHER_METADATA |
| block_slot | — | 0 | 1 | INTEGER | NULLABLE | The block's slot | 区块 · 槽位 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | The block's hash | 区块时间戳 <br>PUBLISHER_METADATA |
| creators | — | 0 | 13 | RECORD | REPEATED | 未提供 | `creators` 字段（RECORD，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| creators.address | creators | 1 | 1 | STRING | NULLABLE | The address of the creator's account | 地址 <br>PUBLISHER_METADATA |
| creators.share | creators | 1 | 3 | INTEGER | NULLABLE | The proportion of ownership (as a percentage) that this creator has over the token | `share` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA · 创作者份额百分比。 [依据](https://bigquery.googleapis.com/bigquery/v2/projects/bigquery-public-data/datasets/crypto_solana_mainnet_us/tables/Tokens) |
| creators.verified | creators | 1 | 2 | BOOLEAN | NULLABLE | The verification status of the creator | `verified` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| is_mutable | — | 0 | 15 | BOOLEAN | NULLABLE | True if the token can be modified after its creation, false otherwise | 是否 · mutable（BOOLEAN）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| is_nft | — | 0 | 6 | BOOLEAN | NULLABLE | True if the token is an NFT, false otherwise | 是否为非同质化代币 <br>PUBLISHER_METADATA |
| mint | — | 0 | 7 | STRING | NULLABLE | The mint account of the token | 铸造 <br>PUBLISHER_METADATA |
| name | — | 0 | 9 | STRING | NULLABLE | The name of the token | 名称 <br>PUBLISHER_METADATA |
| primary_sale_happened | — | 0 | 14 | BOOLEAN | NULLABLE | True if the token has had its primary sale, false otherwise | `primary_sale_happened` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| retrieval_timestamp | — | 0 | 5 | TIMESTAMP | NULLABLE | The timestamp from when the token data was retrieved | retrieval · 时间戳（TIMESTAMP）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA · 代币元数据被检索的时间点。 [依据](https://bigquery.googleapis.com/bigquery/v2/projects/bigquery-public-data/datasets/crypto_solana_mainnet_us/tables/Tokens) |
| seller_fee_basis_points | — | 0 | 12 | NUMERIC | NULLABLE | The fee that the seller is charged when the token is traded. Value is in basis points | 卖方 · 手续费 · basis · points（NUMERIC）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA · 卖方手续费率，单位为基点（1 基点为 0.01%）。 [依据](https://bigquery.googleapis.com/bigquery/v2/projects/bigquery-public-data/datasets/crypto_solana_mainnet_us/tables/Tokens) |
| symbol | — | 0 | 10 | STRING | NULLABLE | The symbol of the token | 符号 <br>PUBLISHER_METADATA |
| tx_signature | — | 0 | 4 | STRING | NULLABLE | The signature of the transaction that transferred the token | 交易签名 <br>PUBLISHER_METADATA |
| update_authority | — | 0 | 8 | STRING | NULLABLE | The account with the authority to update the token | `update_authority` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| uri | — | 0 | 11 | STRING | NULLABLE | A URI to an external JSON that provides information about the token | `uri` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |

#### Transactions

<!-- atlas-table "bigquery-public-data.crypto_solana_mainnet_us.Transactions" -->

`TABLE` · 粒度 交易（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / block_timestamp / DAY。 分区过滤 True。 聚簇 signature。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| accounts | — | 0 | 11 | RECORD | REPEATED | 未提供 | 账户 <br>INFERRED |
| accounts.pubkey | accounts | 1 | 1 | STRING | NULLABLE | 未提供 | 公钥 <br>INFERRED |
| accounts.signer | accounts | 1 | 2 | BOOLEAN | NULLABLE | 未提供 | 签名方 <br>INFERRED |
| accounts.writable | accounts | 1 | 3 | BOOLEAN | NULLABLE | 未提供 | `writable` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>UNKNOWN |
| balance_changes | — | 0 | 13 | RECORD | REPEATED | 未提供 | 余额变更项 <br>INFERRED |
| balance_changes.account | balance_changes | 1 | 1 | STRING | NULLABLE | 未提供 | 账户 <br>INFERRED |
| balance_changes.after | balance_changes | 1 | 3 | NUMERIC | NULLABLE | 未提供 | `after` 字段（NUMERIC，单值）；中文业务含义待核验。 <br>UNKNOWN |
| balance_changes.before | balance_changes | 1 | 2 | NUMERIC | NULLABLE | 未提供 | 早于 <br>INFERRED |
| block_hash | — | 0 | 2 | STRING | NULLABLE | 未提供 | 区块哈希 <br>INFERRED |
| block_slot | — | 0 | 1 | INTEGER | NULLABLE | 未提供 | 区块 · 槽位 <br>INFERRED |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| compute_units_consumed | — | 0 | 10 | NUMERIC | NULLABLE | 未提供 | compute · units · 消耗（NUMERIC）；部分术语和业务口径待核验。 <br>INFERRED |
| err | — | 0 | 9 | STRING | NULLABLE | 未提供 | `err` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| fee | — | 0 | 7 | NUMERIC | NULLABLE | 未提供 | 手续费 <br>INFERRED |
| index | — | 0 | 6 | INTEGER | NULLABLE | 未提供 | 索引 <br>INFERRED |
| log_messages | — | 0 | 12 | STRING | REPEATED | 未提供 | 日志 · 消息 <br>INFERRED |
| post_token_balances | — | 0 | 15 | RECORD | REPEATED | 未提供 | 交易后的代币余额 <br>INFERRED |
| post_token_balances.account_index | post_token_balances | 1 | 1 | INTEGER | NULLABLE | 未提供 | 账户 · 索引 <br>INFERRED |
| post_token_balances.amount | post_token_balances | 1 | 4 | BIGNUMERIC | NULLABLE | 未提供 | 金额 <br>INFERRED |
| post_token_balances.decimals | post_token_balances | 1 | 5 | INTEGER | NULLABLE | 未提供 | 小数位数 <br>INFERRED |
| post_token_balances.mint | post_token_balances | 1 | 2 | STRING | NULLABLE | 未提供 | 铸造 <br>INFERRED |
| post_token_balances.owner | post_token_balances | 1 | 3 | STRING | NULLABLE | 未提供 | 所有者 <br>INFERRED |
| pre_token_balances | — | 0 | 14 | RECORD | REPEATED | 未提供 | 交易前的代币余额 <br>INFERRED |
| pre_token_balances.account_index | pre_token_balances | 1 | 1 | INTEGER | NULLABLE | 未提供 | 账户 · 索引 <br>INFERRED |
| pre_token_balances.amount | pre_token_balances | 1 | 4 | BIGNUMERIC | NULLABLE | 未提供 | 金额 <br>INFERRED |
| pre_token_balances.decimals | pre_token_balances | 1 | 5 | INTEGER | NULLABLE | 未提供 | 小数位数 <br>INFERRED |
| pre_token_balances.mint | pre_token_balances | 1 | 2 | STRING | NULLABLE | 未提供 | 铸造 <br>INFERRED |
| pre_token_balances.owner | pre_token_balances | 1 | 3 | STRING | NULLABLE | 未提供 | 所有者 <br>INFERRED |
| recent_block_hash | — | 0 | 4 | STRING | NULLABLE | 未提供 | recent · 区块 · 哈希值（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| signature | — | 0 | 5 | STRING | NULLABLE | 未提供 | 签名 <br>INFERRED |
| status | — | 0 | 8 | STRING | NULLABLE | 未提供 | 状态码 <br>INFERRED |

#### tmp_weekly_usage

<!-- atlas-table "bigquery-public-data.crypto_solana_mainnet_us.tmp_weekly_usage" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| num_jobs | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 数量或编号 · jobs（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| terabytes_processed | — | 0 | 3 | FLOAT | NULLABLE | 未提供 | `terabytes_processed` 字段（FLOAT，单值）；中文业务含义待核验。 <br>UNKNOWN |
| week | — | 0 | 1 | TIMESTAMP | NULLABLE | 未提供 | `week` 字段（TIMESTAMP，单值）；中文业务含义待核验。 <br>UNKNOWN |

### solana-data-sandbox.crypto_solana_mainnet_us

<!-- atlas-dataset solana-data-sandbox.crypto_solana_mainnet_us 8 106 141 -->

**Mainnet / mainnet** · THIRD_PARTY · UNKNOWN · ACCESSIBLE

采集于 2026-11-26T11:46:59+00:00。位置 us-central1。覆盖范围 —。

用途与来源说明 Official community dataset for Solana blockchain on BigQuery. Live via bigquery-public-data.。 [发现来源](https://raw.githubusercontent.com/blockchain-etl/public-datasets/master/README.md)

分类依据 数据集标识与链名称映射；Atlas 架构分类；侧链或执行子网按已采集范围标注；仅据 API 可访问性、结构与修订时间，生命周期待确认；公开目录上下文与数据集命名；未单列网络的链历史数据默认主网；项目所有者与发现来源。

[逻辑 ER 图源](../../diagrams/er/solana-data-sandbox.crypto_solana_mainnet_us.mmd) · 已采集 8 表、141 字段路径。

#### 逻辑关联

| 起始表和字段 | 目标表和字段 | 证据 | 说明 |
| --- | --- | --- | --- |
| solana-data-sandbox.crypto_solana_mainnet_us.Transactions block_hash | solana-data-sandbox.crypto_solana_mainnet_us.Blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| solana-data-sandbox.crypto_solana_mainnet_us.Token Transfers mint | solana-data-sandbox.crypto_solana_mainnet_us.Tokens mint | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| solana-data-sandbox.crypto_solana_mainnet_us.Token Transfers tx_signature | solana-data-sandbox.crypto_solana_mainnet_us.Transactions signature | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| solana-data-sandbox.crypto_solana_mainnet_us.Block Rewards block_hash | solana-data-sandbox.crypto_solana_mainnet_us.Blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| solana-data-sandbox.crypto_solana_mainnet_us.Instructions tx_signature | solana-data-sandbox.crypto_solana_mainnet_us.Transactions signature | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| solana-data-sandbox.crypto_solana_mainnet_us.Instructions block_hash | solana-data-sandbox.crypto_solana_mainnet_us.Blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| solana-data-sandbox.crypto_solana_mainnet_us.Accounts tx_signature | solana-data-sandbox.crypto_solana_mainnet_us.Transactions signature | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| solana-data-sandbox.crypto_solana_mainnet_us.Accounts mint | solana-data-sandbox.crypto_solana_mainnet_us.Tokens mint | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| solana-data-sandbox.crypto_solana_mainnet_us.Token Transfers block_hash | solana-data-sandbox.crypto_solana_mainnet_us.Blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| solana-data-sandbox.crypto_solana_mainnet_us.Tokens tx_signature | solana-data-sandbox.crypto_solana_mainnet_us.Transactions signature | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| solana-data-sandbox.crypto_solana_mainnet_us.Accounts block_hash | solana-data-sandbox.crypto_solana_mainnet_us.Blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |
| solana-data-sandbox.crypto_solana_mainnet_us.Tokens block_hash | solana-data-sandbox.crypto_solana_mainnet_us.Blocks block_hash | INFERRED | 字段名与类型支持候选关联；基数、唯一性和语义仍待核验 |

#### Accounts

<!-- atlas-table "solana-data-sandbox.crypto_solana_mainnet_us.Accounts" -->

`TABLE` · 粒度 账户或账户观测记录（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / block_timestamp / MONTH。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| account_type | — | 0 | 13 | STRING | NULLABLE | The type of the account, e.g. "account" or "mint" | 账户 · 类型 <br>PUBLISHER_METADATA |
| authorized_voters | — | 0 | 20 | RECORD | REPEATED | A list of authorized voters, used for vote accounts | 已授权 · voters（RECORD）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| authorized_voters.authorized_voter | authorized_voters | 1 | 1 | STRING | NULLABLE | The vote authority account | 已授权 · voter（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| authorized_voters.epoch | authorized_voters | 1 | 2 | INTEGER | NULLABLE | The authorized epoch | 纪元 <br>PUBLISHER_METADATA |
| authorized_withdrawer | — | 0 | 21 | STRING | NULLABLE | The public key of the authorized withdrawer account | 已授权 · withdrawer（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| block_hash | — | 0 | 2 | STRING | NULLABLE | The block's hash | 区块哈希 <br>PUBLISHER_METADATA |
| block_slot | — | 0 | 1 | INTEGER | NULLABLE | The block's slot | 区块 · 槽位 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | The block's timestamp | 区块时间戳 <br>PUBLISHER_METADATA |
| commission | — | 0 | 24 | INTEGER | NULLABLE | The percentage of rewards payout owed to the vote account | 佣金 <br>PUBLISHER_METADATA |
| data | — | 0 | 29 | RECORD | REPEATED | The raw data, specified if the account could not be parsed | 数据 <br>PUBLISHER_METADATA |
| data.encoding | data | 1 | 2 | STRING | NULLABLE | The encoding type of the raw data | `encoding` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| data.raw | data | 1 | 1 | STRING | NULLABLE | The raw data | 原始 <br>PUBLISHER_METADATA |
| epoch_credits | — | 0 | 25 | RECORD | REPEATED | The latest history of earned credits for up to five epochs | 纪元积分记录 <br>PUBLISHER_METADATA |
| epoch_credits.credits | epoch_credits | 1 | 1 | STRING | NULLABLE | The earned credits | `credits` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| epoch_credits.epoch | epoch_credits | 1 | 2 | INTEGER | NULLABLE | The epoch of the earned credits | 纪元 <br>PUBLISHER_METADATA |
| epoch_credits.previous_credits | epoch_credits | 1 | 3 | STRING | NULLABLE | The previous credits earned | 前一项 · credits（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| executable | — | 0 | 7 | BOOLEAN | NULLABLE | True if the account data is executable, false otherwise | 是否可执行 <br>PUBLISHER_METADATA |
| is_native | — | 0 | 14 | BOOLEAN | NULLABLE | Used for token accounts to specify if the token is native | 是否对应原生资产 <br>PUBLISHER_METADATA |
| lamports | — | 0 | 8 | NUMERIC | NULLABLE | The account's balance, in Lamports | `lamports` 字段（NUMERIC，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA · SOL 最小计量单位 lamport。Accounts 表示账户余额，Block Rewards 表示奖励金额。 [依据](https://bigquery.googleapis.com/bigquery/v2/projects/solana-data-sandbox/datasets/crypto_solana_mainnet_us/tables/Accounts) |
| last_timestamp | — | 0 | 28 | RECORD | REPEATED | The most recent vote and timestamp from the vote account | 最近一次 · 时间戳 <br>PUBLISHER_METADATA |
| last_timestamp.slot | last_timestamp | 1 | 1 | INTEGER | NULLABLE | The slot voted on most recently | 槽位 <br>PUBLISHER_METADATA |
| last_timestamp.timestamp | last_timestamp | 1 | 2 | TIMESTAMP | NULLABLE | The timestamp of the most recent vote | 时间戳 <br>PUBLISHER_METADATA |
| mint | — | 0 | 15 | STRING | NULLABLE | Used for token accounts to specify the SPL token address | 铸造 <br>PUBLISHER_METADATA |
| node_pubkey | — | 0 | 23 | STRING | NULLABLE | The validator identity, as a base-58 encoded string | node · 公钥（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA · 验证者身份的 base58 编码公钥。 [依据](https://bigquery.googleapis.com/bigquery/v2/projects/solana-data-sandbox/datasets/crypto_solana_mainnet_us/tables/Accounts) |
| owner | — | 0 | 9 | STRING | NULLABLE | The program assigned to the account | 所有者 <br>PUBLISHER_METADATA |
| prior_voters | — | 0 | 22 | RECORD | REPEATED | Stores historical authorized voters, if the authorized voter has changed | `prior_voters` 字段（RECORD，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| prior_voters.authorized_pubkey | prior_voters | 1 | 1 | STRING | NULLABLE | The pubkey of the authorized voter | 已授权 · 公钥 <br>PUBLISHER_METADATA |
| prior_voters.epoch_of_last_authorized_switch | prior_voters | 1 | 2 | INTEGER | NULLABLE | The epoch when the authorized voter last changed | 纪元 · 的 · 最近一次 · 已授权 · switch（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| prior_voters.target_epoch | prior_voters | 1 | 3 | INTEGER | NULLABLE | The epoch of the authorized voter change | 目标 · 纪元 <br>PUBLISHER_METADATA |
| program | — | 0 | 11 | STRING | NULLABLE | The owner program of the account | 程序 <br>PUBLISHER_METADATA |
| program_data | — | 0 | 19 | STRING | NULLABLE | The raw data, for program accounts | 程序 · 数据 <br>PUBLISHER_METADATA |
| pubkey | — | 0 | 4 | STRING | NULLABLE | The account's public key | 公钥 <br>PUBLISHER_METADATA |
| rent_epoch | — | 0 | 10 | INTEGER | NULLABLE | The next epoch when this account will owe rent | rent · 纪元（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| retrieval_timestamp | — | 0 | 6 | TIMESTAMP | NULLABLE | A timestamp of when the account data was retrieved | retrieval · 时间戳（TIMESTAMP）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA · 账户数据被摄取或检索的时间点。 [依据](https://bigquery.googleapis.com/bigquery/v2/projects/solana-data-sandbox/datasets/crypto_solana_mainnet_us/tables/Accounts) |
| root_slot | — | 0 | 27 | INTEGER | NULLABLE | Used for vote accounts. Current root slot for the account | 根 · 槽位 <br>PUBLISHER_METADATA |
| space | — | 0 | 12 | INTEGER | NULLABLE | The fixed storage space (in bytes) | `space` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| state | — | 0 | 16 | STRING | NULLABLE | The state of the account at the time the data was requested from the node | 状态 <br>PUBLISHER_METADATA |
| token_amount | — | 0 | 17 | NUMERIC | NULLABLE | Used for token accounts to specify the balance | 代币 · 金额 <br>PUBLISHER_METADATA |
| token_amount_decimals | — | 0 | 18 | INTEGER | NULLABLE | Used for token accounts to specify the balance's divisiibility | 代币 · 金额 · 小数位数 <br>PUBLISHER_METADATA |
| tx_signature | — | 0 | 5 | STRING | NULLABLE | The signature of the transaction that created the account | 交易签名 <br>PUBLISHER_METADATA |
| votes | — | 0 | 26 | RECORD | REPEATED | Used for vote accounts. The votes by the account | 投票 <br>PUBLISHER_METADATA |
| votes.confirmation_count | votes | 1 | 1 | INTEGER | NULLABLE | The confirmation progress | confirmation · 数量（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| votes.slot | votes | 1 | 2 | INTEGER | NULLABLE | The slot of the block voted on | 槽位 <br>PUBLISHER_METADATA |

#### Block Rewards

<!-- atlas-table "solana-data-sandbox.crypto_solana_mainnet_us.Block Rewards" -->

`TABLE` · 粒度 区块奖励记录（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / block_timestamp / MONTH。 分区过滤 True。 聚簇 pubkey。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_hash | — | 0 | 2 | STRING | NULLABLE | The block's hash | 区块哈希 <br>PUBLISHER_METADATA |
| block_slot | — | 0 | 1 | INTEGER | NULLABLE | The block's slot | 区块 · 槽位 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | The block's timestamp | 区块时间戳 <br>PUBLISHER_METADATA |
| commission | — | 0 | 4 | NUMERIC | NULLABLE | The fee that the validator collected from staking delegators | 佣金 <br>PUBLISHER_METADATA |
| lamports | — | 0 | 5 | NUMERIC | NULLABLE | The amount of reward SOL, in Lamports | `lamports` 字段（NUMERIC，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA · SOL 最小计量单位 lamport。Accounts 表示账户余额，Block Rewards 表示奖励金额。 [依据](https://bigquery.googleapis.com/bigquery/v2/projects/solana-data-sandbox/datasets/crypto_solana_mainnet_us/tables/Block%20Rewards) |
| post_balance | — | 0 | 6 | NUMERIC | NULLABLE | The account balance, in Lamports, after receiving the reward | post · 余额（NUMERIC）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA · 收到区块奖励后账户的 lamport 余额。 [依据](https://bigquery.googleapis.com/bigquery/v2/projects/solana-data-sandbox/datasets/crypto_solana_mainnet_us/tables/Block%20Rewards) |
| pubkey | — | 0 | 7 | STRING | NULLABLE | The public key of the account that received the reward | 公钥 <br>PUBLISHER_METADATA |
| reward_type | — | 0 | 8 | STRING | NULLABLE | The type of reward, such as fee, rent, voting, or staking | 奖励 · 类型 <br>PUBLISHER_METADATA |

#### Blocks

<!-- atlas-table "solana-data-sandbox.crypto_solana_mainnet_us.Blocks" -->

`TABLE` · 粒度 区块（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / block_timestamp / MONTH。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_hash | — | 0 | 2 | STRING | NULLABLE | The block's hash | 区块哈希 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | The block's timestamp | 区块时间戳 <br>PUBLISHER_METADATA |
| height | — | 0 | 4 | INTEGER | NULLABLE | The block height at the block | 高度 <br>PUBLISHER_METADATA |
| leader | — | 0 | 8 | STRING | NULLABLE | The leading validator account | 领导节点 <br>PUBLISHER_METADATA |
| leader_reward | — | 0 | 7 | NUMERIC | NULLABLE | The amount of rewarded SOL, in Lamports, of the leading validator | 领导节点 · 奖励 <br>PUBLISHER_METADATA |
| previous_block_hash | — | 0 | 5 | STRING | NULLABLE | The hash of the previous block | 前一项 · 区块 · 哈希值 <br>PUBLISHER_METADATA |
| slot | — | 0 | 1 | INTEGER | NULLABLE | The block's slot | 槽位 <br>PUBLISHER_METADATA |
| transaction_count | — | 0 | 6 | INTEGER | NULLABLE | The number of transactions in the block | 交易 · 数量 <br>PUBLISHER_METADATA |

#### Instructions

<!-- atlas-table "solana-data-sandbox.crypto_solana_mainnet_us.Instructions" -->

`TABLE` · 粒度 指令（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / block_timestamp / DAY。 分区过滤 True。 聚簇 program_id。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| accounts | — | 0 | 7 | STRING | REPEATED | 未提供 | 账户 <br>INFERRED |
| block_hash | — | 0 | 2 | STRING | NULLABLE | 未提供 | 区块哈希 <br>INFERRED |
| block_slot | — | 0 | 1 | INTEGER | NULLABLE | 未提供 | 区块 · 槽位 <br>INFERRED |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| data | — | 0 | 8 | STRING | NULLABLE | 未提供 | 数据 <br>INFERRED |
| index | — | 0 | 5 | INTEGER | NULLABLE | 未提供 | 索引 <br>INFERRED |
| instruction_type | — | 0 | 12 | STRING | NULLABLE | 未提供 | 指令 · 类型 <br>INFERRED |
| params | — | 0 | 13 | RECORD | REPEATED | 未提供 | 参数 <br>INFERRED |
| params.key | params | 1 | 1 | STRING | NULLABLE | 未提供 | 键 <br>INFERRED |
| params.value | params | 1 | 2 | STRING | NULLABLE | 未提供 | 值 <br>INFERRED |
| parent_index | — | 0 | 6 | INTEGER | NULLABLE | 未提供 | 父级 · 索引 <br>INFERRED |
| parsed | — | 0 | 9 | STRING | NULLABLE | 未提供 | `parsed` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| program | — | 0 | 10 | STRING | NULLABLE | 未提供 | 程序 <br>INFERRED |
| program_id | — | 0 | 11 | STRING | NULLABLE | 未提供 | 程序 · 标识 <br>INFERRED |
| tx_signature | — | 0 | 4 | STRING | NULLABLE | 未提供 | 交易签名 <br>INFERRED |

#### Token Transfers

<!-- atlas-table "solana-data-sandbox.crypto_solana_mainnet_us.Token Transfers" -->

`TABLE` · 粒度 代币转账条目（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / block_timestamp / DAY。 分区过滤 True。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| authority | — | 0 | 7 | STRING | NULLABLE | 未提供 | `authority` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| block_hash | — | 0 | 2 | STRING | NULLABLE | 未提供 | 区块哈希 <br>INFERRED |
| block_slot | — | 0 | 1 | INTEGER | NULLABLE | 未提供 | 区块 · 槽位 <br>INFERRED |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| decimals | — | 0 | 9 | NUMERIC | NULLABLE | 未提供 | 小数位数 <br>INFERRED |
| destination | — | 0 | 6 | STRING | NULLABLE | 未提供 | 目标 <br>INFERRED |
| fee | — | 0 | 12 | NUMERIC | NULLABLE | 未提供 | 手续费 <br>INFERRED |
| fee_decimals | — | 0 | 13 | NUMERIC | NULLABLE | 未提供 | 手续费 · 小数位数 <br>INFERRED |
| memo | — | 0 | 14 | STRING | NULLABLE | 未提供 | 附言 <br>INFERRED |
| mint | — | 0 | 10 | STRING | NULLABLE | 未提供 | 铸造 <br>INFERRED |
| mint_authority | — | 0 | 11 | STRING | NULLABLE | 未提供 | 铸造 · authority（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| source | — | 0 | 5 | STRING | NULLABLE | 未提供 | 来源 <br>INFERRED |
| transfer_type | — | 0 | 15 | STRING | NULLABLE | 未提供 | 转账 · 类型 <br>INFERRED |
| tx_signature | — | 0 | 4 | STRING | NULLABLE | 未提供 | 交易签名 <br>INFERRED |
| value | — | 0 | 8 | NUMERIC | NULLABLE | 未提供 | 值 <br>INFERRED |

#### Tokens

<!-- atlas-table "solana-data-sandbox.crypto_solana_mainnet_us.Tokens" -->

`TABLE` · 粒度 代币、铸币记录或代币观测记录（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / block_timestamp / MONTH。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| block_hash | — | 0 | 2 | STRING | NULLABLE | The block's timestamp | 区块哈希 <br>PUBLISHER_METADATA |
| block_slot | — | 0 | 1 | INTEGER | NULLABLE | The block's slot | 区块 · 槽位 <br>PUBLISHER_METADATA |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | The block's hash | 区块时间戳 <br>PUBLISHER_METADATA |
| creators | — | 0 | 13 | RECORD | REPEATED | 未提供 | `creators` 字段（RECORD，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| creators.address | creators | 1 | 1 | STRING | NULLABLE | The address of the creator's account | 地址 <br>PUBLISHER_METADATA |
| creators.share | creators | 1 | 3 | INTEGER | NULLABLE | The proportion of ownership (as a percentage) that this creator has over the token | `share` 字段（INTEGER，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA · 创作者份额百分比。 [依据](https://bigquery.googleapis.com/bigquery/v2/projects/solana-data-sandbox/datasets/crypto_solana_mainnet_us/tables/Tokens) |
| creators.verified | creators | 1 | 2 | BOOLEAN | NULLABLE | The verification status of the creator | `verified` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| is_mutable | — | 0 | 15 | BOOLEAN | NULLABLE | True if the token can be modified after its creation, false otherwise | 是否 · mutable（BOOLEAN）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| is_nft | — | 0 | 6 | BOOLEAN | NULLABLE | True if the token is an NFT, false otherwise | 是否为非同质化代币 <br>PUBLISHER_METADATA |
| mint | — | 0 | 7 | STRING | NULLABLE | The mint account of the token | 铸造 <br>PUBLISHER_METADATA |
| name | — | 0 | 9 | STRING | NULLABLE | The name of the token | 名称 <br>PUBLISHER_METADATA |
| primary_sale_happened | — | 0 | 14 | BOOLEAN | NULLABLE | True if the token has had its primary sale, false otherwise | `primary_sale_happened` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| retrieval_timestamp | — | 0 | 5 | TIMESTAMP | NULLABLE | The timestamp from when the token data was retrieved | retrieval · 时间戳（TIMESTAMP）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA · 代币元数据被检索的时间点。 [依据](https://bigquery.googleapis.com/bigquery/v2/projects/solana-data-sandbox/datasets/crypto_solana_mainnet_us/tables/Tokens) |
| seller_fee_basis_points | — | 0 | 12 | NUMERIC | NULLABLE | The fee that the seller is charged when the token is traded. Value is in basis points | 卖方 · 手续费 · basis · points（NUMERIC）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA · 卖方手续费率，单位为基点（1 基点为 0.01%）。 [依据](https://bigquery.googleapis.com/bigquery/v2/projects/solana-data-sandbox/datasets/crypto_solana_mainnet_us/tables/Tokens) |
| symbol | — | 0 | 10 | STRING | NULLABLE | The symbol of the token | 符号 <br>PUBLISHER_METADATA |
| tx_signature | — | 0 | 4 | STRING | NULLABLE | The signature of the transaction that transferred the token | 交易签名 <br>PUBLISHER_METADATA |
| update_authority | — | 0 | 8 | STRING | NULLABLE | The account with the authority to update the token | `update_authority` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| uri | — | 0 | 11 | STRING | NULLABLE | A URI to an external JSON that provides information about the token | `uri` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |

#### Transactions

<!-- atlas-table "solana-data-sandbox.crypto_solana_mainnet_us.Transactions" -->

`TABLE` · 粒度 交易（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / block_timestamp / DAY。 分区过滤 True。 聚簇 signature。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| accounts | — | 0 | 11 | RECORD | REPEATED | 未提供 | 账户 <br>INFERRED |
| accounts.pubkey | accounts | 1 | 1 | STRING | NULLABLE | 未提供 | 公钥 <br>INFERRED |
| accounts.signer | accounts | 1 | 2 | BOOLEAN | NULLABLE | 未提供 | 签名方 <br>INFERRED |
| accounts.writable | accounts | 1 | 3 | BOOLEAN | NULLABLE | 未提供 | `writable` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>UNKNOWN |
| balance_changes | — | 0 | 13 | RECORD | REPEATED | 未提供 | 余额变更项 <br>INFERRED |
| balance_changes.account | balance_changes | 1 | 1 | STRING | NULLABLE | 未提供 | 账户 <br>INFERRED |
| balance_changes.after | balance_changes | 1 | 3 | NUMERIC | NULLABLE | 未提供 | `after` 字段（NUMERIC，单值）；中文业务含义待核验。 <br>UNKNOWN |
| balance_changes.before | balance_changes | 1 | 2 | NUMERIC | NULLABLE | 未提供 | 早于 <br>INFERRED |
| block_hash | — | 0 | 2 | STRING | NULLABLE | 未提供 | 区块哈希 <br>INFERRED |
| block_slot | — | 0 | 1 | INTEGER | NULLABLE | 未提供 | 区块 · 槽位 <br>INFERRED |
| block_timestamp | — | 0 | 3 | TIMESTAMP | NULLABLE | 未提供 | 区块时间戳 <br>INFERRED |
| compute_units_consumed | — | 0 | 10 | NUMERIC | NULLABLE | 未提供 | compute · units · 消耗（NUMERIC）；部分术语和业务口径待核验。 <br>INFERRED |
| err | — | 0 | 9 | STRING | NULLABLE | 未提供 | `err` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| fee | — | 0 | 7 | NUMERIC | NULLABLE | 未提供 | 手续费 <br>INFERRED |
| index | — | 0 | 6 | INTEGER | NULLABLE | 未提供 | 索引 <br>INFERRED |
| log_messages | — | 0 | 12 | STRING | REPEATED | 未提供 | 日志 · 消息 <br>INFERRED |
| post_token_balances | — | 0 | 15 | RECORD | REPEATED | 未提供 | 交易后的代币余额 <br>INFERRED |
| post_token_balances.account_index | post_token_balances | 1 | 1 | INTEGER | NULLABLE | 未提供 | 账户 · 索引 <br>INFERRED |
| post_token_balances.amount | post_token_balances | 1 | 4 | BIGNUMERIC | NULLABLE | 未提供 | 金额 <br>INFERRED |
| post_token_balances.decimals | post_token_balances | 1 | 5 | INTEGER | NULLABLE | 未提供 | 小数位数 <br>INFERRED |
| post_token_balances.mint | post_token_balances | 1 | 2 | STRING | NULLABLE | 未提供 | 铸造 <br>INFERRED |
| post_token_balances.owner | post_token_balances | 1 | 3 | STRING | NULLABLE | 未提供 | 所有者 <br>INFERRED |
| pre_token_balances | — | 0 | 14 | RECORD | REPEATED | 未提供 | 交易前的代币余额 <br>INFERRED |
| pre_token_balances.account_index | pre_token_balances | 1 | 1 | INTEGER | NULLABLE | 未提供 | 账户 · 索引 <br>INFERRED |
| pre_token_balances.amount | pre_token_balances | 1 | 4 | BIGNUMERIC | NULLABLE | 未提供 | 金额 <br>INFERRED |
| pre_token_balances.decimals | pre_token_balances | 1 | 5 | INTEGER | NULLABLE | 未提供 | 小数位数 <br>INFERRED |
| pre_token_balances.mint | pre_token_balances | 1 | 2 | STRING | NULLABLE | 未提供 | 铸造 <br>INFERRED |
| pre_token_balances.owner | pre_token_balances | 1 | 3 | STRING | NULLABLE | 未提供 | 所有者 <br>INFERRED |
| recent_block_hash | — | 0 | 4 | STRING | NULLABLE | 未提供 | recent · 区块 · 哈希值（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| signature | — | 0 | 5 | STRING | NULLABLE | 未提供 | 签名 <br>INFERRED |
| status | — | 0 | 8 | STRING | NULLABLE | 未提供 | 状态码 <br>INFERRED |

#### tmp_weekly_usage

<!-- atlas-table "solana-data-sandbox.crypto_solana_mainnet_us.tmp_weekly_usage" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| num_jobs | — | 0 | 2 | INTEGER | NULLABLE | 未提供 | 数量或编号 · jobs（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| terabytes_processed | — | 0 | 3 | FLOAT | NULLABLE | 未提供 | `terabytes_processed` 字段（FLOAT，单值）；中文业务含义待核验。 <br>UNKNOWN |
| week | — | 0 | 1 | TIMESTAMP | NULLABLE | 未提供 | `week` 字段（TIMESTAMP，单值）；中文业务含义待核验。 <br>UNKNOWN |

## 同链版本与跨链对照

| 数据集 A | 数据集 B | 同名表 | 表名 | 字段类型 | 嵌套 | 物理设计 |
| --- | --- | --- | --- | --- | --- | --- |
| bigquery-public-data.crypto_ethereum_classic | bigquery-public-data.crypto_solana_mainnet_us | 4 | 0.333 | 0.089 | 0.500 | 0.208 |
| bigquery-public-data.crypto_ethereum_classic | solana-data-sandbox.crypto_solana_mainnet_us | 4 | 0.333 | 0.089 | 0.500 | 0.208 |
| bigquery-public-data.crypto_polygon | bigquery-public-data.crypto_solana_mainnet_us | 4 | 0.333 | 0.088 | 0.500 | 0.208 |
| bigquery-public-data.crypto_polygon | solana-data-sandbox.crypto_solana_mainnet_us | 4 | 0.333 | 0.088 | 0.500 | 0.208 |

- **bigquery-public-data.crypto_solana_mainnet_us** ↔ **solana-data-sandbox.crypto_solana_mainnet_us**。仅左 —，仅右 —，同名结构有变 —，物理设计有变 —。

## 已知限制

中文说明为 Atlas 术语解释。业务含义待核验的字段保留 API 类型与模式。同名字段可能具有不同业务语义。逻辑关联未用链上数据验证唯一性、引用完整性或基数。
