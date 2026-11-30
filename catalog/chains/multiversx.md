# MultiversX · BigQuery 数据字典

快照 UTC **2026-11-26-review**。

架构标签 Account-based。Atlas 研究分类；支持重叠；所覆盖网络与数据范围见 dwd_datasets。

[返回全局目录](../index.md) · [分析口径](../data_dictionary.md)

## 数据集与表

### bigquery-public-data.crypto_multiversx_mainnet_eu

<!-- atlas-dataset bigquery-public-data.crypto_multiversx_mainnet_eu 18 365 484 -->

**Mainnet / mainnet** · GOOGLE_CATALOG · UNKNOWN · ACCESSIBLE

采集于 2026-11-26T11:46:52+00:00。位置 EU。覆盖范围 —。

用途与来源说明 Analyze MultiversX Blockchain data using Google BigQuery.<br><br>Source listing: &#91;MultiversX Blockchain&#93;(/bigquery;cameo=analyticshub;pageName=listing-detail;pageResource=667383445384.eu.cryptomultiversx_mainnet_eu_18c57cf094a.multiversx_blockchain_18c57e5a361)。 [发现来源](https://docs.multiversx.com/sdk-and-tools/google-bigquery/)

分类依据 数据集标识与链名称映射；Atlas 架构分类；侧链或执行子网按已采集范围标注；仅据 API 可访问性、结构与修订时间，生命周期待确认；公开目录上下文与数据集命名；未单列网络的链历史数据默认主网；Google 公共目录所有者；维护方未独立确认。

[逻辑 ER 图源](../../diagrams/er/bigquery-public-data.crypto_multiversx_mainnet_eu.mmd) · 已采集 18 表、484 字段路径。

#### accounts

<!-- atlas-table "bigquery-public-data.crypto_multiversx_mainnet_eu.accounts" -->

`TABLE` · 粒度 账户或账户观测记录（按表名语义推定，未验证唯一键）。

原始表说明 Accounts data.。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| _id | — | 0 | 1 | STRING | NULLABLE | The address of the account, in bech32 encoding. Same as `address`. | 标识 <br>PUBLISHER_METADATA |
| address | — | 0 | 2 | STRING | NULLABLE | The address in bech32 encoding. Should be equal to the `_id` field. | 地址 <br>PUBLISHER_METADATA |
| balance | — | 0 | 4 | STRING | NULLABLE | The EGLD balance, in atomic units. E.g. '1500000000000000000' means 1.5 EGLD. | 余额 <br>PUBLISHER_METADATA |
| balanceNum | — | 0 | 5 | FLOAT | NULLABLE | See `balance`. This value is expressed in EGLD. | 余额 · 数量或编号 <br>PUBLISHER_METADATA |
| codeHash | — | 0 | 14 | STRING | NULLABLE | The current code hash of the smart contract. | 代码 · 哈希值 <br>PUBLISHER_METADATA |
| codeMetadata | — | 0 | 16 | STRING | NULLABLE | The code metadata of the smart contract. | 代码 · 元数据 <br>PUBLISHER_METADATA |
| currentOwner | — | 0 | 13 | STRING | NULLABLE | The address in a bech32 format of the current owner of the smart contract. This field is populated only for the smart contract addresses. | current · 所有者（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| developerRewards | — | 0 | 9 | STRING | NULLABLE | The developer rewards (for smart contract calls), in atomic units of EGLD. E.g. '1500000000000000000' means 1.5 EGLD. | developer · 奖励（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| developerRewardsNum | — | 0 | 10 | FLOAT | NULLABLE | See `developerRewards`. This value is expressed in EGLD. | developer · 奖励 · 数量或编号（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| nonce | — | 0 | 6 | FLOAT | NULLABLE | The sequence number of the address. | 随机数或序号 <br>PUBLISHER_METADATA |
| rootHash | — | 0 | 15 | STRING | NULLABLE | The root hash of the smart contract's data trie. | 根 · 哈希值 <br>PUBLISHER_METADATA |
| shardID | — | 0 | 7 | NUMERIC | NULLABLE | The shard of the account. | 分片 · 标识 <br>PUBLISHER_METADATA |
| timestamp | — | 0 | 8 | TIMESTAMP | NULLABLE | The last moment when the address balance was changed. | 时间戳 <br>PUBLISHER_METADATA |
| timestampMs | — | 0 | 17 | INTEGER | NULLABLE | The last moment when the address balance was changed, in milliseconds. | 毫秒级时间戳 <br>PUBLISHER_METADATA |
| totalBalanceWithStake | — | 0 | 11 | STRING | NULLABLE | Total balance of the account, including the staked amount, in atomic units of EGLD. E.g. '1500000000000000000' means 1.5 EGLD. | 总计 · 余额 · with · 质押（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| totalBalanceWithStakeNum | — | 0 | 12 | FLOAT | NULLABLE | See `totalBalanceWithStake`. This value is expressed in EGLD. | 总计 · 余额 · with · 质押 · 数量或编号（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| userName | — | 0 | 3 | STRING | NULLABLE | The herotag the address possesses. | user · 名称（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |

#### accountsesdt

<!-- atlas-table "bigquery-public-data.crypto_multiversx_mainnet_eu.accountsesdt" -->

`TABLE` · 粒度 包含 address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 ESDTs of accounts.。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| _id | — | 0 | 1 | STRING | NULLABLE | A unique identifier (opaque). | 标识 <br>PUBLISHER_METADATA |
| address | — | 0 | 2 | STRING | NULLABLE | The address in bech32 encoding. | 地址 <br>PUBLISHER_METADATA |
| balance | — | 0 | 3 | STRING | NULLABLE | The ESDT balance, in atomic units. | 余额 <br>PUBLISHER_METADATA |
| balanceNum | — | 0 | 4 | FLOAT | NULLABLE | See `balance`. | 余额 · 数量或编号 <br>PUBLISHER_METADATA |
| currentOwner | — | 0 | 5 | STRING | NULLABLE | 未提供 | current · 所有者（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| data | — | 0 | 6 | RECORD | NULLABLE | A structure that contains additional information about a token. | 数据 <br>PUBLISHER_METADATA |
| data.attributes | data | 1 | 1 | STRING | NULLABLE | The attributes of the token. | 属性 <br>PUBLISHER_METADATA |
| data.creator | data | 1 | 2 | STRING | NULLABLE | The creator of the token (address). | `creator` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| data.hash | data | 1 | 3 | STRING | NULLABLE | Arbitrary field that should contain the hash of the NFT metadata. | 哈希值 <br>PUBLISHER_METADATA |
| data.metadata | data | 1 | 4 | STRING | NULLABLE | Token metadata. | 元数据 <br>PUBLISHER_METADATA |
| data.name | data | 1 | 5 | STRING | NULLABLE | Token name. | 名称 <br>PUBLISHER_METADATA |
| data.nonEmptyURIs | data | 1 | 6 | BOOLEAN | NULLABLE | Whether the token has non empty uris. | `nonEmptyURIs` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| data.royalties | data | 1 | 8 | NUMERIC | NULLABLE | NFT royalties. Numeric value between 0 and 10000 (0 meaning 0% and 10000 meaning 100%). | `royalties` 字段（NUMERIC，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| data.tags | data | 1 | 9 | STRING | REPEATED | 未提供 | `tags` 字段（STRING，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| data.uris | data | 1 | 10 | STRING | REPEATED | A list of URIs. | `uris` 字段（STRING，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| data.whiteListedStorage | data | 1 | 7 | BOOLEAN | NULLABLE | Whether the token has whitelisted storage. An NFT/SFT has whitelisted storage if the URI belongs to one of the allowed decentralized storage services, such as IPFS or Pinata. | white · listed · 存储（BOOLEAN）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| frozen | — | 0 | 14 | BOOLEAN | NULLABLE | Whether the tokens in question are 'frozen' for this account. | `frozen` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| identifier | — | 0 | 7 | STRING | NULLABLE | The extended identifier. E.g. `TOKEN-01abdc-01`. | `identifier` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| paused | — | 0 | 15 | BOOLEAN | NULLABLE | Whether the token (collection) is 'paused'. | `paused` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| properties | — | 0 | 8 | STRING | NULLABLE | 未提供 | `properties` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| shardID | — | 0 | 9 | NUMERIC | NULLABLE | Shard of the account. | 分片 · 标识 <br>PUBLISHER_METADATA |
| timestamp | — | 0 | 10 | TIMESTAMP | NULLABLE | The timestamp when the address balance was changed. | 时间戳 <br>PUBLISHER_METADATA |
| timestampMs | — | 0 | 16 | INTEGER | NULLABLE | The timestamp when the address balance was changed, in milliseconds. | 毫秒级时间戳 <br>PUBLISHER_METADATA |
| token | — | 0 | 11 | STRING | NULLABLE | The name of the token. | 代币 <br>PUBLISHER_METADATA |
| tokenNonce | — | 0 | 12 | FLOAT | NULLABLE | The sequence number of the token. This field is empty in the case of `FungibleESDT`. | 代币 · 随机数或序号 <br>PUBLISHER_METADATA |
| type | — | 0 | 13 | STRING | NULLABLE | The type of the ESDT token. It can be `FungibleESDT`, `NonFungibleESDT`, `SemiFungibleESDT`, or `MetaESDT`. | 类型 <br>PUBLISHER_METADATA |

#### accountsesdthistory

<!-- atlas-table "bigquery-public-data.crypto_multiversx_mainnet_eu.accountsesdthistory" -->

`TABLE` · 粒度 包含 address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 ESDTs of accounts (with history).。

分区 — / — / —。 分区过滤 —。 聚簇 timestamp。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| _id | — | 0 | 1 | STRING | NULLABLE | A unique identifier (opaque). | 标识 <br>PUBLISHER_METADATA |
| address | — | 0 | 2 | STRING | NULLABLE | The address in bech32 encoding. | 地址 <br>PUBLISHER_METADATA |
| balance | — | 0 | 3 | STRING | NULLABLE | The (historical) ESDT balance, in atomic units. | 余额 <br>PUBLISHER_METADATA |
| identifier | — | 0 | 4 | STRING | NULLABLE | The identifier field is composed of the `token` field and the `nonce` field, hex encoded. | `identifier` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| isSender | — | 0 | 5 | BOOLEAN | NULLABLE | Whether the account was the sender (of the ESDT) when the balance changed. | 是否 · 发送方 <br>PUBLISHER_METADATA |
| isSmartContract | — | 0 | 6 | BOOLEAN | NULLABLE | Whether the address is a smart contract address. | 是否 · smart · 合约（BOOLEAN）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| shardID | — | 0 | 7 | NUMERIC | NULLABLE | The shard of the account. | 分片 · 标识 <br>PUBLISHER_METADATA |
| timestamp | — | 0 | 8 | TIMESTAMP | NULLABLE | The timestamp when the address balance was changed. | 时间戳 <br>PUBLISHER_METADATA |
| timestampMs | — | 0 | 11 | INTEGER | NULLABLE | The timestamp when the address balance was changed, in milliseconds. | 毫秒级时间戳 <br>PUBLISHER_METADATA |
| token | — | 0 | 9 | STRING | NULLABLE | The token name of the token. | 代币 <br>PUBLISHER_METADATA |
| tokenNonce | — | 0 | 10 | FLOAT | NULLABLE | The sequence number of the token. This field can be empty in the case of `FungibleESDT`. | 代币 · 随机数或序号 <br>PUBLISHER_METADATA |

#### accountshistory

<!-- atlas-table "bigquery-public-data.crypto_multiversx_mainnet_eu.accountshistory" -->

`TABLE` · 粒度 包含 address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 Accounts data (with history).。

分区 — / — / —。 分区过滤 —。 聚簇 timestamp。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| _id | — | 0 | 1 | STRING | NULLABLE | A unique identifier (opaque). | 标识 <br>PUBLISHER_METADATA |
| address | — | 0 | 2 | STRING | NULLABLE | The address in bech32 encoding. | 地址 <br>PUBLISHER_METADATA |
| balance | — | 0 | 3 | STRING | NULLABLE | The (historical) EGLD balance, in atomic units. E.g. '1500000000000000000' means 1.5 EGLD. | 余额 <br>PUBLISHER_METADATA |
| isSender | — | 0 | 4 | BOOLEAN | NULLABLE | Whether the account was the sender (of the EGLD) when the balance changed. | 是否 · 发送方 <br>PUBLISHER_METADATA |
| isSmartContract | — | 0 | 5 | BOOLEAN | NULLABLE | Whether the account is a smart contract. | 是否 · smart · 合约（BOOLEAN）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| shardID | — | 0 | 6 | NUMERIC | NULLABLE | The shard of the account. | 分片 · 标识 <br>PUBLISHER_METADATA |
| timestamp | — | 0 | 7 | TIMESTAMP | NULLABLE | The timestamp when the address balance was changed. | 时间戳 <br>PUBLISHER_METADATA |
| timestampMs | — | 0 | 8 | INTEGER | NULLABLE | The timestamp when the address balance was changed, in milliseconds. | 毫秒级时间戳 <br>PUBLISHER_METADATA |

#### blocks

<!-- atlas-table "bigquery-public-data.crypto_multiversx_mainnet_eu.blocks" -->

`TABLE` · 粒度 区块（按表名语义推定，未验证唯一键）。

原始表说明 Blocks.。

分区 — / — / —。 分区过滤 —。 聚簇 timestamp。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| _id | — | 0 | 1 | STRING | NULLABLE | The block hash. | 标识 <br>PUBLISHER_METADATA |
| accumulatedFees | — | 0 | 2 | STRING | NULLABLE | The accumulated fees that were payed in the block. | accumulated · 手续费（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| chainID | — | 0 | 35 | STRING | NULLABLE | The chain ID. | 链 · 标识 <br>PUBLISHER_METADATA |
| developerFees | — | 0 | 3 | STRING | NULLABLE | The developer fees that were accumulated in the block. | developer · 手续费（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| epoch | — | 0 | 4 | NUMERIC | NULLABLE | The epoch when the block was proposed and executed. | 纪元 <br>PUBLISHER_METADATA |
| epochStartBlock | — | 0 | 5 | BOOLEAN | NULLABLE | Whether the current block is an epoch-start block. | 纪元 · start · 区块（BOOLEAN）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| epochStartInfo | — | 0 | 6 | RECORD | NULLABLE | A structure with information about the new epoch. | 纪元 · start · info（RECORD）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| epochStartInfo.nodePrice | epochStartInfo | 1 | 1 | STRING | NULLABLE | EGLD amount required to run a validator. | node · 价格（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| epochStartInfo.prevEpochStartHash | epochStartInfo | 1 | 2 | STRING | NULLABLE | The hash of the previous epoch start block. | 前一项 · 纪元 · start · 哈希值（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| epochStartInfo.prevEpochStartRound | epochStartInfo | 1 | 3 | NUMERIC | NULLABLE | The round of the previous epoch start block. | 前一项 · 纪元 · start · 轮次（NUMERIC）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| epochStartInfo.rewardsForProtocolSustainability | epochStartInfo | 1 | 4 | STRING | NULLABLE | The amount of rewards for the protocol sustainability address. | 奖励 · for · 协议 · sustainability（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| epochStartInfo.rewardsPerBlock | epochStartInfo | 1 | 5 | STRING | NULLABLE | The amount of EGLD rewards per block. | 奖励 · 每 · 区块 <br>PUBLISHER_METADATA |
| epochStartInfo.totalNewlyMinted | epochStartInfo | 1 | 6 | STRING | NULLABLE | The amount of the newly minted EGLD. | 总计 · newly · minted（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| epochStartInfo.totalSupply | epochStartInfo | 1 | 7 | STRING | NULLABLE | The EGLD supply. | 总供应量 <br>PUBLISHER_METADATA |
| epochStartInfo.totalToDistribute | epochStartInfo | 1 | 8 | STRING | NULLABLE | The amount of EGLD that will be distributed to validators/delegators. | 总计 · 接收方 · distribute（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| epochStartShardsData | — | 0 | 39 | RECORD | REPEATED | An array of structures with information about the epoch start. | 纪元 · start · shards · 数据（RECORD）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| epochStartShardsData.epoch | epochStartShardsData | 1 | 1 | NUMERIC | NULLABLE | The epoch number. | 纪元 <br>PUBLISHER_METADATA |
| epochStartShardsData.firstPendingMetaBlock | epochStartShardsData | 1 | 2 | STRING | NULLABLE | The first pending metablock hash. | first · pending · meta · 区块（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| epochStartShardsData.headerHash | epochStartShardsData | 1 | 3 | STRING | NULLABLE | The hash of the epoch start block. | header · 哈希值（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| epochStartShardsData.lastFinishedMetaBlock | epochStartShardsData | 1 | 4 | STRING | NULLABLE | The last finished metablock hash. | 最近一次 · finished · meta · 区块（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| epochStartShardsData.nonce | epochStartShardsData | 1 | 5 | NUMERIC | NULLABLE | The sequence number (block height) of the epoch start block. | 随机数或序号 <br>PUBLISHER_METADATA |
| epochStartShardsData.pendingMiniBlockHeaders | epochStartShardsData | 1 | 6 | RECORD | REPEATED | An array of structures with information about the pending miniblocks. | pending · mini · 区块 · headers（RECORD）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| epochStartShardsData.pendingMiniBlockHeaders.hash | epochStartShardsData.pendingMiniBlockHeaders | 2 | 1 | STRING | NULLABLE | The miniblock hash. | 哈希值 <br>PUBLISHER_METADATA |
| epochStartShardsData.pendingMiniBlockHeaders.receiverShard | epochStartShardsData.pendingMiniBlockHeaders | 2 | 2 | NUMERIC | NULLABLE | The receiver shard. | 接收方 · 分片 <br>PUBLISHER_METADATA |
| epochStartShardsData.pendingMiniBlockHeaders.senderShard | epochStartShardsData.pendingMiniBlockHeaders | 2 | 3 | NUMERIC | NULLABLE | The sender shard. | 发送方 · 分片 <br>PUBLISHER_METADATA |
| epochStartShardsData.pendingMiniBlockHeaders.timestamp | epochStartShardsData.pendingMiniBlockHeaders | 2 | 4 | TIMESTAMP | NULLABLE | The timestamp of the miniblock. | 时间戳 <br>PUBLISHER_METADATA |
| epochStartShardsData.pendingMiniBlockHeaders.timestampMs | epochStartShardsData.pendingMiniBlockHeaders | 2 | 6 | INTEGER | NULLABLE | The timestamp of the miniblock, in milliseconds. | 毫秒级时间戳 <br>PUBLISHER_METADATA |
| epochStartShardsData.pendingMiniBlockHeaders.type | epochStartShardsData.pendingMiniBlockHeaders | 2 | 5 | STRING | NULLABLE | The type of the miniblock. | 类型 <br>PUBLISHER_METADATA |
| epochStartShardsData.rootHash | epochStartShardsData | 1 | 7 | STRING | NULLABLE | The root hash of the epoch start block. | 根 · 哈希值 <br>PUBLISHER_METADATA |
| epochStartShardsData.round | epochStartShardsData | 1 | 8 | NUMERIC | NULLABLE | The first round of the epoch. | 轮次 <br>PUBLISHER_METADATA |
| epochStartShardsData.scheduledRootHash | epochStartShardsData | 1 | 9 | STRING | NULLABLE | The 'scheduled' root hash of the epoch start block. | scheduled · 根 · 哈希值（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| epochStartShardsData.shardID | epochStartShardsData | 1 | 10 | NUMERIC | NULLABLE | The shard ID. | 分片 · 标识 <br>PUBLISHER_METADATA |
| executionResultBlockHashes | — | 0 | 41 | STRING | REPEATED | The hashes (hexadecimal encoded) of the execution result headers carried by the block. | 执行 · 结果 · 区块 · hashes（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| gasPenalized | — | 0 | 7 | FLOAT | NULLABLE | The total gas that was penalized in the block. | Gas · penalized（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| gasProvided | — | 0 | 8 | FLOAT | NULLABLE | The total gas that was provided in the block. | Gas · provided（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| gasRefunded | — | 0 | 9 | FLOAT | NULLABLE | The total gas that was refunded in the block. | Gas · refunded（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| lastExecutionResultHash | — | 0 | 42 | STRING | NULLABLE | The hash (hexadecimal encoded) of the last execution result header referenced by the block. | 最近一次 · 执行 · 结果 · 哈希值 <br>PUBLISHER_METADATA |
| lastExecutionResultNonce | — | 0 | 43 | NUMERIC | NULLABLE | The nonce (block height) of the last execution result header referenced by the block. | 最近一次 · 执行 · 结果 · 随机数或序号 <br>PUBLISHER_METADATA |
| leaderSignature | — | 0 | 30 | STRING | NULLABLE | The leader signature. | 领导节点 · 签名 <br>PUBLISHER_METADATA |
| maxGasLimit | — | 0 | 10 | FLOAT | NULLABLE | The total gas that can be provided in the block. | 最大 · Gas · 上限 <br>PUBLISHER_METADATA |
| miniBlocksDetails | — | 0 | 11 | RECORD | REPEATED | An array of structures with information about the miniblocks within the block. | mini · 区块 · details（RECORD）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| miniBlocksDetails.executionOrderTxsIndices | miniBlocksDetails | 1 | 9 | NUMERIC | REPEATED | 未提供 | 执行 · order · txs · indices（NUMERIC）；部分术语和业务口径待核验。 <br>INFERRED |
| miniBlocksDetails.firstProcessedTx | miniBlocksDetails | 1 | 1 | NUMERIC | NULLABLE | The index of the first transaction that was processed in the miniblock. | first · processed · 交易（NUMERIC）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| miniBlocksDetails.lastProcessedTx | miniBlocksDetails | 1 | 2 | NUMERIC | NULLABLE | The index of the last transaction that was processed in the miniblock. | 最近一次 · processed · 交易（NUMERIC）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| miniBlocksDetails.mbIndex | miniBlocksDetails | 1 | 5 | NUMERIC | NULLABLE | The index of the miniblock. | mb · 索引（NUMERIC）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| miniBlocksDetails.procType | miniBlocksDetails | 1 | 7 | STRING | NULLABLE | The processing type of the miniblock. | proc · 类型（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| miniBlocksDetails.receiverShard | miniBlocksDetails | 1 | 4 | NUMERIC | NULLABLE | The receiver shard. | 接收方 · 分片 <br>PUBLISHER_METADATA |
| miniBlocksDetails.senderShard | miniBlocksDetails | 1 | 3 | NUMERIC | NULLABLE | The sender shard. | 发送方 · 分片 <br>PUBLISHER_METADATA |
| miniBlocksDetails.txsHashes | miniBlocksDetails | 1 | 8 | STRING | REPEATED | The hashes of the transactions that were included in the miniblock. | `txsHashes` 字段（STRING，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| miniBlocksDetails.type | miniBlocksDetails | 1 | 6 | STRING | NULLABLE | The type of the miniblock. | 类型 <br>PUBLISHER_METADATA |
| miniBlocksHashes | — | 0 | 12 | STRING | REPEATED | An array of the miniblock hashes (hexadecimal encoded) that were included in the block. | mini · 区块 · hashes（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| nonce | — | 0 | 13 | NUMERIC | NULLABLE | The sequence number of the block (block height). | 随机数或序号 <br>PUBLISHER_METADATA |
| notarizedBlocksHashes | — | 0 | 14 | STRING | REPEATED | The hashes of the blocks that were notarized in the current block. | notarized · 区块 · hashes（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| notarizedTxsCount | — | 0 | 15 | NUMERIC | NULLABLE | The number of transactions that were notarized in the block. | notarized · txs · 数量（NUMERIC）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| prevHash | — | 0 | 16 | STRING | NULLABLE | The hash of the previous block. | 前一项 · 哈希值 <br>PUBLISHER_METADATA |
| prevRandSeed | — | 0 | 32 | STRING | NULLABLE | The random seed of the previous block. | 前一项 · rand · seed（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| proof | — | 0 | 38 | RECORD | NULLABLE | A structure containing the header proof. | 证明 <br>PUBLISHER_METADATA |
| proof.aggregatedSignature | proof | 1 | 2 | STRING | NULLABLE | Aggregated signature of the header. | aggregated · 签名（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| proof.headerEpoch | proof | 1 | 4 | NUMERIC | NULLABLE | Epoch number of the header. | header · 纪元（NUMERIC）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| proof.headerHash | proof | 1 | 3 | STRING | NULLABLE | Hash of the header. | header · 哈希值（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| proof.headerNonce | proof | 1 | 5 | NUMERIC | NULLABLE | Nonce (block height) of the header. | header · 随机数或序号（NUMERIC）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| proof.headerRound | proof | 1 | 7 | NUMERIC | NULLABLE | Round of the header. | header · 轮次（NUMERIC）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| proof.headerShardId | proof | 1 | 6 | NUMERIC | NULLABLE | Shard ID of the header. | header · 分片 · 标识（NUMERIC）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| proof.isStartOfEpoch | proof | 1 | 8 | BOOLEAN | NULLABLE | Indicates if the header is the start of an epoch. | 是否 · start · 的 · 纪元（BOOLEAN）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| proof.pubKeysBitmap | proof | 1 | 1 | STRING | NULLABLE | Bitmap of public keys that signed the header. | pub · 键 · bitmap（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| proposer | — | 0 | 17 | NUMERIC | NULLABLE | The index of the validator that proposed the block. | 提议者 <br>PUBLISHER_METADATA |
| proposerBlsKey | — | 0 | 37 | STRING | NULLABLE | The BlsKey of the proposer. | 提议者 · bls · 键（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| pubKeyBitmap | — | 0 | 18 | STRING | NULLABLE | The pub key bitmap. | pub · 键 · bitmap（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| randSeed | — | 0 | 31 | STRING | NULLABLE | The random seed. | `randSeed` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| receiptsHash | — | 0 | 33 | STRING | NULLABLE | The receipts hash. | 回执 · 哈希值 <br>PUBLISHER_METADATA |
| round | — | 0 | 19 | NUMERIC | NULLABLE | The round when the block was proposed and executed. | 轮次 <br>PUBLISHER_METADATA |
| scheduledData | — | 0 | 20 | RECORD | NULLABLE | A structure that contains data about the scheduled execution. | scheduled · 数据（RECORD）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| scheduledData.accumulatedFees | scheduledData | 1 | 1 | STRING | NULLABLE | 未提供 | accumulated · 手续费（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| scheduledData.developerFees | scheduledData | 1 | 2 | STRING | NULLABLE | 未提供 | developer · 手续费（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| scheduledData.gasProvided | scheduledData | 1 | 3 | FLOAT | NULLABLE | 未提供 | Gas · provided（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| scheduledData.gasRefunded | scheduledData | 1 | 4 | FLOAT | NULLABLE | 未提供 | Gas · refunded（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| scheduledData.penalized | scheduledData | 1 | 5 | FLOAT | NULLABLE | 未提供 | `penalized` 字段（FLOAT，单值）；中文业务含义待核验。 <br>UNKNOWN |
| scheduledData.rootHash | scheduledData | 1 | 6 | STRING | NULLABLE | 未提供 | 根 · 哈希值 <br>INFERRED |
| searchOrder | — | 0 | 21 | NUMERIC | NULLABLE | 未提供 | `searchOrder` 字段（NUMERIC，单值）；中文业务含义待核验。 <br>UNKNOWN |
| shardId | — | 0 | 22 | NUMERIC | NULLABLE | The shard this block belongs to. | 分片 · 标识 <br>PUBLISHER_METADATA |
| signature | — | 0 | 29 | STRING | NULLABLE | The block signature. | 签名 <br>PUBLISHER_METADATA |
| size | — | 0 | 23 | NUMERIC | NULLABLE | The size of the block in bytes. | 大小 <br>PUBLISHER_METADATA |
| sizeTxs | — | 0 | 24 | NUMERIC | NULLABLE | The size of the block's transactions in bytes. | 大小 · txs（NUMERIC）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| softwareVersion | — | 0 | 34 | STRING | NULLABLE | The software version. | software · 版本（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| stateRootHash | — | 0 | 25 | STRING | NULLABLE | The trie's state root hash when the block was proposed and executed. | 状态 · 根 · 哈希值 <br>PUBLISHER_METADATA |
| timestamp | — | 0 | 26 | TIMESTAMP | NULLABLE | The timestamp when the block was proposed and executed. | 时间戳 <br>PUBLISHER_METADATA |
| timestampMs | — | 0 | 40 | INTEGER | NULLABLE | The timestamp when the block was proposed and executed, in milliseconds. | 毫秒级时间戳 <br>PUBLISHER_METADATA |
| txCount | — | 0 | 27 | NUMERIC | NULLABLE | The number of transactions that were executed in the block. | 交易 · 数量 <br>PUBLISHER_METADATA |
| uuid | — | 0 | 36 | STRING | NULLABLE | Unique identifier used for ES queries. | 通用唯一标识符 <br>PUBLISHER_METADATA |
| validators | — | 0 | 28 | NUMERIC | REPEATED | An array that contains the indices of the validators that signed the block. | `validators` 字段（NUMERIC，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |

#### delegators

<!-- atlas-table "bigquery-public-data.crypto_multiversx_mainnet_eu.delegators" -->

`TABLE` · 粒度 包含 address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 Delegators.。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| _id | — | 0 | 1 | STRING | NULLABLE | A unique identifier (opaque). | 标识 <br>PUBLISHER_METADATA |
| activeStake | — | 0 | 2 | STRING | NULLABLE | The EGLD amount of the active stake (not undelegated nor unbondable). | active · 质押（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| activeStakeNum | — | 0 | 3 | FLOAT | NULLABLE | The EGLD amount of the active stake (not undelegated nor unbondable), in a numeric format. Example: 1.5. | active · 质押 · 数量或编号（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| address | — | 0 | 5 | STRING | NULLABLE | The address in bech32 encoding of the delegator. | 地址 <br>PUBLISHER_METADATA |
| contract | — | 0 | 6 | STRING | NULLABLE | The bech32 encoded address of the staking provider contract to whom it was delegated to. | 合约 <br>PUBLISHER_METADATA |
| timestamp | — | 0 | 4 | TIMESTAMP | NULLABLE | The last moment of an interaction with the delegation contract. | 时间戳 <br>PUBLISHER_METADATA |
| timestampMs | — | 0 | 8 | INTEGER | NULLABLE | The last moment of an interaction with the delegation contract, in milliseconds. | 毫秒级时间戳 <br>PUBLISHER_METADATA |
| unDelegateInfo | — | 0 | 7 | RECORD | REPEATED | The unDelegateInfo contains a list with data about the unDelegated values. | un · 受托方 · info（RECORD）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| unDelegateInfo.id | unDelegateInfo | 1 | 1 | STRING | NULLABLE | 未提供 | 标识 <br>INFERRED |
| unDelegateInfo.timestamp | unDelegateInfo | 1 | 2 | TIMESTAMP | NULLABLE | The timestamp when the unDelegation operation was done. | 时间戳 <br>PUBLISHER_METADATA |
| unDelegateInfo.timestampMs | unDelegateInfo | 1 | 5 | INTEGER | NULLABLE | The timestamp when the unDelegation operation was done, in milliseconds. | 毫秒级时间戳 <br>PUBLISHER_METADATA |
| unDelegateInfo.value | unDelegateInfo | 1 | 3 | STRING | NULLABLE | The EGLD amount that was undelegated. | 值 <br>PUBLISHER_METADATA |
| unDelegateInfo.valueNum | unDelegateInfo | 1 | 4 | FLOAT | NULLABLE | The EGLD amount that was undelegated, in a numeric format (example: 1.5). | 值 · 数量或编号 <br>PUBLISHER_METADATA |

#### epochinfo

<!-- atlas-table "bigquery-public-data.crypto_multiversx_mainnet_eu.epochinfo" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 Epoch info.。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| _id | — | 0 | 1 | STRING | NULLABLE | The epoch number. | 标识 <br>PUBLISHER_METADATA |
| accumulatedFees | — | 0 | 2 | STRING | NULLABLE | The accumulated fees that were payed in the epoch. | accumulated · 手续费（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| developerFees | — | 0 | 3 | STRING | NULLABLE | The developer fees that were accumulated in the epoch. | developer · 手续费（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |

#### events

<!-- atlas-table "bigquery-public-data.crypto_multiversx_mainnet_eu.events" -->

`TABLE` · 粒度 事件（按表名语义推定，未验证唯一键）。

原始表说明 Transaction events.。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| _id | — | 0 | 1 | STRING | NULLABLE | The unique identifier of the object that generated the log (transaction, smart contract result). | 标识 <br>PUBLISHER_METADATA |
| additionalData | — | 0 | 10 | STRING | REPEATED | Additional data captured by the event. | additional · 数据（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| address | — | 0 | 7 | STRING | NULLABLE | The address in bech32 encoding. It can be the address of the smart contract that generated the event or the address of the transaction's receiver. | 地址 <br>PUBLISHER_METADATA |
| data | — | 0 | 9 | STRING | NULLABLE | The data field can contain information added by the smart contract that generated the event. | 数据 <br>PUBLISHER_METADATA |
| identifier | — | 0 | 8 | STRING | NULLABLE | The identifier of the event. | `identifier` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| logAddress | — | 0 | 6 | STRING | NULLABLE | The address in bech32 encoding. It can be the address of the smart contract that generated the log or the address of the transaction's receiver. | 日志 · 地址 <br>PUBLISHER_METADATA |
| order | — | 0 | 12 | NUMERIC | NULLABLE | Ordering index. | `order` 字段（NUMERIC，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| originalTxHash | — | 0 | 4 | STRING | NULLABLE | The hash of the initial transaction. | original · 交易 · 哈希值（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| shardID | — | 0 | 2 | NUMERIC | NULLABLE | 未提供 | 分片 · 标识 <br>INFERRED |
| timestamp | — | 0 | 5 | TIMESTAMP | NULLABLE | The timestamp of the block in which the log was generated. | 时间戳 <br>PUBLISHER_METADATA |
| timestampMs | — | 0 | 15 | INTEGER | NULLABLE | The timestamp of the block in which the log was generated, in milliseconds. | 毫秒级时间戳 <br>PUBLISHER_METADATA |
| topics | — | 0 | 11 | STRING | REPEATED | A list with extra information. They don't have a specific order because the smart contract is free to log anything that could be helpful. | 主题 <br>PUBLISHER_METADATA |
| txHash | — | 0 | 3 | STRING | NULLABLE | The hash of the transaction. | 交易 · 哈希值 <br>PUBLISHER_METADATA |
| txOrder | — | 0 | 13 | NUMERIC | NULLABLE | Ordering index. | 交易 · order（NUMERIC）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| uuid | — | 0 | 14 | STRING | NULLABLE | Unique identifier used for ES queries. | 通用唯一标识符 <br>PUBLISHER_METADATA |

#### executionresults

<!-- atlas-table "bigquery-public-data.crypto_multiversx_mainnet_eu.executionresults" -->

`TABLE` · 粒度 包含 epoch 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 Execution results (notarized in blocks).。

分区 TIME_UNIT_COLUMN / timestamp / DAY。 分区过滤 —。 聚簇 timestamp。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| _id | — | 0 | 1 | STRING | NULLABLE | The execution result header hash. | 标识 <br>PUBLISHER_METADATA |
| accumulatedFees | — | 0 | 2 | STRING | NULLABLE | The accumulated fees that were payed in the execution result. | accumulated · 手续费（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| developerFees | — | 0 | 3 | STRING | NULLABLE | The developer fees that were accumulated in the execution result. | developer · 手续费（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| epoch | — | 0 | 4 | NUMERIC | NULLABLE | The epoch when the execution result was produced. | 纪元 <br>PUBLISHER_METADATA |
| gasPenalized | — | 0 | 5 | NUMERIC | NULLABLE | The total gas penalized in the execution result. | Gas · penalized（NUMERIC）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| gasProvided | — | 0 | 6 | NUMERIC | NULLABLE | The total gas provided in the execution result. | Gas · provided（NUMERIC）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| gasRefunded | — | 0 | 7 | NUMERIC | NULLABLE | The total gas refunded in the execution result. | Gas · refunded（NUMERIC）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| gasUsed | — | 0 | 8 | NUMERIC | NULLABLE | The total gas used in the execution result. | 已消耗的 Gas <br>PUBLISHER_METADATA |
| maxGasLimit | — | 0 | 9 | NUMERIC | NULLABLE | The maximum gas limit allowed for the execution result. | 最大 · Gas · 上限 <br>PUBLISHER_METADATA |
| miniBlocksDetails | — | 0 | 10 | RECORD | REPEATED | An array of structures with information about the miniblocks within the execution result. | mini · 区块 · details（RECORD）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| miniBlocksDetails.executionOrderTxsIndices | miniBlocksDetails | 1 | 9 | NUMERIC | REPEATED | 未提供 | 执行 · order · txs · indices（NUMERIC）；部分术语和业务口径待核验。 <br>INFERRED |
| miniBlocksDetails.firstProcessedTx | miniBlocksDetails | 1 | 1 | NUMERIC | NULLABLE | The index of the first transaction that was processed in the miniblock. | first · processed · 交易（NUMERIC）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| miniBlocksDetails.lastProcessedTx | miniBlocksDetails | 1 | 2 | NUMERIC | NULLABLE | The index of the last transaction that was processed in the miniblock. | 最近一次 · processed · 交易（NUMERIC）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| miniBlocksDetails.mbIndex | miniBlocksDetails | 1 | 5 | NUMERIC | NULLABLE | The index of the miniblock. | mb · 索引（NUMERIC）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| miniBlocksDetails.procType | miniBlocksDetails | 1 | 7 | STRING | NULLABLE | The processing type of the miniblock. | proc · 类型（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| miniBlocksDetails.receiverShard | miniBlocksDetails | 1 | 4 | NUMERIC | NULLABLE | The receiver shard. | 接收方 · 分片 <br>PUBLISHER_METADATA |
| miniBlocksDetails.senderShard | miniBlocksDetails | 1 | 3 | NUMERIC | NULLABLE | The sender shard. | 发送方 · 分片 <br>PUBLISHER_METADATA |
| miniBlocksDetails.txsHashes | miniBlocksDetails | 1 | 8 | STRING | REPEATED | The hashes of the transactions that were included in the miniblock. | `txsHashes` 字段（STRING，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| miniBlocksDetails.type | miniBlocksDetails | 1 | 6 | STRING | NULLABLE | The type of the miniblock. | 类型 <br>PUBLISHER_METADATA |
| miniBlocksHashes | — | 0 | 11 | STRING | REPEATED | An array of the miniblock hashes (hexadecimal encoded) that were included in the execution result. | mini · 区块 · hashes（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| nonce | — | 0 | 12 | NUMERIC | NULLABLE | The sequence number of the execution result header. | 随机数或序号 <br>PUBLISHER_METADATA |
| notarizedInBlockHash | — | 0 | 13 | STRING | NULLABLE | The hash of the block in which the execution result was notarized. | notarized · in · 区块 · 哈希值（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| rootHash | — | 0 | 14 | STRING | NULLABLE | The state root hash after applying the execution result. | 根 · 哈希值 <br>PUBLISHER_METADATA |
| round | — | 0 | 15 | NUMERIC | NULLABLE | The round when the execution result was produced. | 轮次 <br>PUBLISHER_METADATA |
| shardId | — | 0 | 16 | NUMERIC | NULLABLE | The shard this execution result belongs to. | 分片 · 标识 <br>PUBLISHER_METADATA |
| timestamp | — | 0 | 17 | TIMESTAMP | NULLABLE | The timestamp when the execution result was produced. Derived from `timestampMs`, which is the only timestamp provided by the indexer for this index. | 时间戳 <br>PUBLISHER_METADATA |
| timestampMs | — | 0 | 18 | INTEGER | NULLABLE | The timestamp when the execution result was produced, in milliseconds. | 毫秒级时间戳 <br>PUBLISHER_METADATA |
| txCount | — | 0 | 19 | NUMERIC | NULLABLE | The number of transactions that were executed in the execution result. | 交易 · 数量 <br>PUBLISHER_METADATA |
| uuid | — | 0 | 20 | STRING | NULLABLE | Unique identifier used for ES queries. | 通用唯一标识符 <br>PUBLISHER_METADATA |

#### miniblocks

<!-- atlas-table "bigquery-public-data.crypto_multiversx_mainnet_eu.miniblocks" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 Miniblocks (sub-components of blocks).。

分区 — / — / —。 分区过滤 —。 聚簇 timestamp。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| _id | — | 0 | 1 | STRING | NULLABLE | The miniblock hash. | 标识 <br>PUBLISHER_METADATA |
| procTypeD | — | 0 | 2 | STRING | NULLABLE | The processing type at the destination shard. It can be `Normal` or `Scheduled`. | proc · 类型 · d（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| procTypeS | — | 0 | 3 | STRING | NULLABLE | The processing type at the source shard. It can be `Normal` or `Scheduled`. | proc · 类型 · 签名的 s 分量或协议专用字段，见原文（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| receiverBlockHash | — | 0 | 4 | STRING | NULLABLE | The hash (hex encoded) of the destination block in which the miniblock was included. | 接收方 · 区块 · 哈希值 <br>PUBLISHER_METADATA |
| receiverShard | — | 0 | 5 | NUMERIC | NULLABLE | The shard ID of the destination block. | 接收方 · 分片 <br>PUBLISHER_METADATA |
| reserved | — | 0 | 6 | STRING | NULLABLE | 未提供 | `reserved` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| senderBlockHash | — | 0 | 7 | STRING | NULLABLE | The hash (hex encoded) of the source block in which the miniblock was included. | 发送方 · 区块 · 哈希值 <br>PUBLISHER_METADATA |
| senderShard | — | 0 | 8 | NUMERIC | NULLABLE | The shard ID of the source block. | 发送方 · 分片 <br>PUBLISHER_METADATA |
| timestamp | — | 0 | 9 | TIMESTAMP | NULLABLE | The timestamp of the block in which the miniblock was executed. | 时间戳 <br>PUBLISHER_METADATA |
| timestampMs | — | 0 | 11 | INTEGER | NULLABLE | The timestamp of the block in which the miniblock was executed, in milliseconds. | 毫秒级时间戳 <br>PUBLISHER_METADATA |
| type | — | 0 | 10 | STRING | NULLABLE | The type of the miniblock. It can be `TxBlock` (if it contains transactions) or `SmartContractResultBlock` (if it contains smart contracts results). | 类型 <br>PUBLISHER_METADATA |

#### operations

<!-- atlas-table "bigquery-public-data.crypto_multiversx_mainnet_eu.operations" -->

`TABLE` · 粒度 操作记录（按表名语义推定，未验证唯一键）。

原始表说明 Operations (transactions and transactions results).。

分区 — / — / —。 分区过滤 —。 聚簇 timestamp。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| _id | — | 0 | 1 | STRING | NULLABLE | The transaction or smart contract result hash. | 标识 <br>PUBLISHER_METADATA |
| callType | — | 0 | 2 | STRING | NULLABLE | Call type (for smart contract results). | 调用 · 类型 <br>PUBLISHER_METADATA |
| canBeIgnored | — | 0 | 3 | BOOLEAN | NULLABLE | 未提供 | `canBeIgnored` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>UNKNOWN |
| code | — | 0 | 4 | STRING | NULLABLE | The contract code (for smart contract deployments and upgrades). | 代码 <br>PUBLISHER_METADATA |
| completedEvent | — | 0 | 50 | BOOLEAN | NULLABLE | Whether the transaction has an event that indicates completion. | completed · 事件（BOOLEAN）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| data | — | 0 | 5 | STRING | NULLABLE | Additional information for a transaction. It can contain a simple message, a function call, an ESDT transfer payload, and so on. | 数据 <br>PUBLISHER_METADATA |
| epoch | — | 0 | 55 | NUMERIC | NULLABLE | The epoch the operation belongs to. | 纪元 <br>PUBLISHER_METADATA |
| errorEvent | — | 0 | 49 | BOOLEAN | NULLABLE | Whether the transaction has an event that indicates an error. | 错误 · 事件 <br>PUBLISHER_METADATA |
| esdtValues | — | 0 | 6 | STRING | REPEATED | A list of ESDT values that are transferred. Values are expressed in atomic units. | `esdtValues` 字段（STRING，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| esdtValuesNum | — | 0 | 46 | FLOAT | REPEATED | See `esdtValues` field. | esdt · values · 数量或编号（FLOAT）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| fee | — | 0 | 7 | STRING | NULLABLE | The amount of EGLD the sender paid for the transaction, expressed in atomic units. | 手续费 <br>PUBLISHER_METADATA |
| feeNum | — | 0 | 8 | FLOAT | NULLABLE | See `fee` field. | 手续费 · 数量或编号 <br>PUBLISHER_METADATA |
| function | — | 0 | 9 | STRING | NULLABLE | The name of the function that is called in case of a smart contract call. | 函数 <br>PUBLISHER_METADATA |
| gasLimit | — | 0 | 10 | FLOAT | NULLABLE | The maximum gas units the sender is willing to pay for. | Gas · 上限 <br>PUBLISHER_METADATA |
| gasPrice | — | 0 | 11 | FLOAT | NULLABLE | The amount to be paid for each gas unit. | Gas 单价 <br>PUBLISHER_METADATA |
| gasUsed | — | 0 | 12 | FLOAT | NULLABLE | The amount of gas used by the transaction. | 已消耗的 Gas <br>PUBLISHER_METADATA |
| guardian | — | 0 | 47 | STRING | NULLABLE | The guardian address, if the sender has a guardian. | `guardian` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| guardianSignature | — | 0 | 48 | STRING | NULLABLE | The signature of the guardian. | guardian · 签名（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| hadRefund | — | 0 | 51 | BOOLEAN | NULLABLE | Whether the transaction has a refund. | `hadRefund` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| hasLogs | — | 0 | 15 | BOOLEAN | NULLABLE | Whether the transaction has event logs. | 是否具有 · 日志 <br>PUBLISHER_METADATA |
| hasOperations | — | 0 | 13 | BOOLEAN | NULLABLE | Whether the transaction has smart contract results. | 是否具有 · 操作 <br>PUBLISHER_METADATA |
| hasScResults | — | 0 | 14 | BOOLEAN | NULLABLE | Whether the transaction has smart contract results. | 是否具有 · sc · results（BOOLEAN）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| initialPaidFee | — | 0 | 16 | STRING | NULLABLE | The initial amount of EGLD the sender paid for the transaction, before the refund. | 初始 · paid · 手续费（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| isRelayed | — | 0 | 17 | BOOLEAN | NULLABLE | Whether the transaction is a relayed transaction. | 是否 · relayed（BOOLEAN）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| isScCall | — | 0 | 18 | BOOLEAN | NULLABLE | Whether the transaction is a smart contract call. | 是否 · sc · 调用（BOOLEAN）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| miniBlockHash | — | 0 | 19 | STRING | NULLABLE | The hash of the miniblock in which the transaction was included. | mini · 区块 · 哈希值（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| nonce | — | 0 | 20 | NUMERIC | NULLABLE | The transaction sequence number of the sender. | 随机数或序号 <br>PUBLISHER_METADATA |
| operation | — | 0 | 21 | STRING | NULLABLE | The operation of the transaction, given the data field. | 操作 <br>PUBLISHER_METADATA |
| originalSender | — | 0 | 22 | STRING | NULLABLE | The sender of the original transaction. | original · 发送方（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| originalTxHash | — | 0 | 23 | STRING | NULLABLE | The hash of the original transaction. | original · 交易 · 哈希值（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| prevTxHash | — | 0 | 24 | STRING | NULLABLE | The hash of the previous transaction (for smart contract results). | 前一项 · 交易 · 哈希值 <br>PUBLISHER_METADATA |
| receiver | — | 0 | 25 | STRING | NULLABLE | The receiver address. | 接收方 <br>PUBLISHER_METADATA |
| receiverShard | — | 0 | 26 | NUMERIC | NULLABLE | The shard of the receiver address. | 接收方 · 分片 <br>PUBLISHER_METADATA |
| receiverUserName | — | 0 | 29 | STRING | NULLABLE | The username of the receiver address. | 接收方 · user · 名称（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| receivers | — | 0 | 27 | STRING | REPEATED | A list of receiver addresses (one element for now). | `receivers` 字段（STRING，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| receiversShardIDs | — | 0 | 28 | NUMERIC | REPEATED | A list of receiver addresses shard IDs (one element for now). | receivers · 分片 · ids（NUMERIC）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| relayedValue | — | 0 | 30 | STRING | NULLABLE | 未提供 | relayed · 值（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| relayer | — | 0 | 52 | STRING | NULLABLE | The address of the relayer. | `relayer` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| relayerAddr | — | 0 | 31 | STRING | NULLABLE | The address of the relayer. | relayer · 地址（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| relayerSignature | — | 0 | 53 | STRING | NULLABLE | The signature of the relayer. | relayer · 签名（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| returnMessage | — | 0 | 32 | STRING | NULLABLE | The return message (for smart contract calls). | return · 消息（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| round | — | 0 | 33 | NUMERIC | NULLABLE | The round of the block when the transaction was executed. | 轮次 <br>PUBLISHER_METADATA |
| searchOrder | — | 0 | 34 | NUMERIC | NULLABLE | 未提供 | `searchOrder` 字段（NUMERIC，单值）；中文业务含义待核验。 <br>UNKNOWN |
| sender | — | 0 | 35 | STRING | NULLABLE | The address of the transaction sender. | 发送方 <br>PUBLISHER_METADATA |
| senderShard | — | 0 | 36 | NUMERIC | NULLABLE | The shard of the sender address. | 发送方 · 分片 <br>PUBLISHER_METADATA |
| senderUserName | — | 0 | 37 | STRING | NULLABLE | The username of the sender address. | 发送方 · user · 名称（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| signature | — | 0 | 38 | STRING | NULLABLE | The signature of the transaction, hex-encoded. | 签名 <br>PUBLISHER_METADATA |
| status | — | 0 | 39 | STRING | NULLABLE | The status of the transaction. | 状态码 <br>PUBLISHER_METADATA |
| timestamp | — | 0 | 40 | TIMESTAMP | NULLABLE | The timestamp of the block in which the transaction was executed. | 时间戳 <br>PUBLISHER_METADATA |
| timestampMs | — | 0 | 56 | INTEGER | NULLABLE | The timestamp of the block in which the transaction was executed, in milliseconds. | 毫秒级时间戳 <br>PUBLISHER_METADATA |
| tokens | — | 0 | 41 | STRING | REPEATED | A list of ESDT tokens that are transferred by the transaction. | 代币 <br>PUBLISHER_METADATA |
| type | — | 0 | 42 | STRING | NULLABLE | The operation type: `normal` in case of a user-signed transaction and `unsigned` in case of a smart contract result. | 类型 <br>PUBLISHER_METADATA |
| uuid | — | 0 | 54 | STRING | NULLABLE | Unique identifier used for ES queries. | 通用唯一标识符 <br>PUBLISHER_METADATA |
| value | — | 0 | 43 | STRING | NULLABLE | The amount of EGLD transferred, in atomic units. E.g. '1500000000000000000' means 1.5 EGLD. | 值 <br>PUBLISHER_METADATA |
| valueNum | — | 0 | 45 | FLOAT | NULLABLE | See `value` field. This value is expressed in EGLD. | 值 · 数量或编号 <br>PUBLISHER_METADATA |
| version | — | 0 | 44 | NUMERIC | NULLABLE | The version (for `normal` transactions). | 版本 <br>PUBLISHER_METADATA |

#### receipts

<!-- atlas-table "bigquery-public-data.crypto_multiversx_mainnet_eu.receipts" -->

`TABLE` · 粒度 交易回执（按表名语义推定，未验证唯一键）。

原始表说明 Transaction receipts.。

分区 — / — / —。 分区过滤 —。 聚簇 timestamp。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| _id | — | 0 | 1 | STRING | NULLABLE | The receipt hash. | 标识 <br>PUBLISHER_METADATA |
| data | — | 0 | 2 | STRING | NULLABLE | A message with the reason why the receipt was generated. | 数据 <br>PUBLISHER_METADATA |
| sender | — | 0 | 3 | STRING | NULLABLE | The sender of the transaction that generated the receipt. | 发送方 <br>PUBLISHER_METADATA |
| timestamp | — | 0 | 4 | TIMESTAMP | NULLABLE | The timestamp of the block in which the receipt was generated. | 时间戳 <br>PUBLISHER_METADATA |
| timestampMs | — | 0 | 7 | INTEGER | NULLABLE | The timestamp of the block in which the receipt was generated, in milliseconds. | 毫秒级时间戳 <br>PUBLISHER_METADATA |
| txHash | — | 0 | 5 | STRING | NULLABLE | The hash of the transaction that generated the receipt. | 交易 · 哈希值 <br>PUBLISHER_METADATA |
| value | — | 0 | 6 | STRING | NULLABLE | The amount of EGLD that was refunded/penalized from the transaction fee. | 值 <br>PUBLISHER_METADATA |

#### rounds

<!-- atlas-table "bigquery-public-data.crypto_multiversx_mainnet_eu.rounds" -->

`TABLE` · 粒度 包含 epoch 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 Rounds info.。

分区 — / — / —。 分区过滤 —。 聚簇 timestamp。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| _id | — | 0 | 1 | STRING | NULLABLE | A unique identifier (opaque). Round number is kept in the `round` field. | 标识 <br>PUBLISHER_METADATA |
| blockWasProposed | — | 0 | 2 | BOOLEAN | NULLABLE | Whether a block was proposed and executed in this round. | 区块 · was · proposed（BOOLEAN）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| epoch | — | 0 | 3 | NUMERIC | NULLABLE | The epoch the round belongs to. | 纪元 <br>PUBLISHER_METADATA |
| round | — | 0 | 4 | NUMERIC | NULLABLE | The number of the round. | 轮次 <br>PUBLISHER_METADATA |
| shardId | — | 0 | 5 | NUMERIC | NULLABLE | The shard ID of the round entry. Each round will ideally produce 4 entries in this index. | 分片 · 标识 <br>PUBLISHER_METADATA |
| signersIndexes | — | 0 | 6 | NUMERIC | REPEATED | An array that contains the indices of the validators that should sign the block from this round. | `signersIndexes` 字段（NUMERIC，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| timestamp | — | 0 | 7 | TIMESTAMP | NULLABLE | The timestamp of the round. | 时间戳 <br>PUBLISHER_METADATA |
| timestampMs | — | 0 | 8 | INTEGER | NULLABLE | The timestamp of the round, in milliseconds. | 毫秒级时间戳 <br>PUBLISHER_METADATA |

#### scdeploys

<!-- atlas-table "bigquery-public-data.crypto_multiversx_mainnet_eu.scdeploys" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 Smart contract deploys.。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| _id | — | 0 | 1 | STRING | NULLABLE | The address of the smart contract. | 标识 <br>PUBLISHER_METADATA |
| codeHash | — | 0 | 7 | STRING | NULLABLE | The current code hash of the smart contract. | 代码 · 哈希值 <br>PUBLISHER_METADATA |
| currentOwner | — | 0 | 5 | STRING | NULLABLE | The current owner of the smart contract. | current · 所有者（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| deployTxHash | — | 0 | 2 | STRING | NULLABLE | The deployTxHash holds the hex encoded hash of the transaction that deployed the smart contract. | deploy · 交易 · 哈希值（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| deployer | — | 0 | 3 | STRING | NULLABLE | The address in bech32 encoding of the smart contract deployer. | `deployer` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| initialCodeHash | — | 0 | 6 | STRING | NULLABLE | The initial code hash of the smart contract. | 初始 · 代码 · 哈希值 <br>PUBLISHER_METADATA |
| owners | — | 0 | 9 | RECORD | REPEATED | An array of smart contract owners, as they changed over time. | `owners` 字段（RECORD，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| owners.address | owners | 1 | 3 | STRING | NULLABLE | The address of the owner. | 地址 <br>PUBLISHER_METADATA |
| owners.timestamp | owners | 1 | 2 | TIMESTAMP | NULLABLE | The timestamp of the 'change owner' transaction. | 时间戳 <br>PUBLISHER_METADATA |
| owners.timestampMs | owners | 1 | 4 | INTEGER | NULLABLE | The timestamp of the 'change owner' transaction, in milliseconds. | 毫秒级时间戳 <br>PUBLISHER_METADATA |
| owners.txHash | owners | 1 | 1 | STRING | NULLABLE | The 'change owner' transaction. | 交易 · 哈希值 <br>PUBLISHER_METADATA |
| timestamp | — | 0 | 4 | TIMESTAMP | NULLABLE | The timestamp of the block in which the smart contract was deployed. | 时间戳 <br>PUBLISHER_METADATA |
| timestampMs | — | 0 | 10 | INTEGER | NULLABLE | The timestamp of the block in which the smart contract was deployed, in milliseconds. | 毫秒级时间戳 <br>PUBLISHER_METADATA |
| upgrades | — | 0 | 8 | RECORD | REPEATED | A list with details about the upgrades of the smart contract. | `upgrades` 字段（RECORD，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| upgrades.codeHash | upgrades | 1 | 4 | STRING | NULLABLE | The new code hash of the smart contract. | 代码 · 哈希值 <br>PUBLISHER_METADATA |
| upgrades.timestamp | upgrades | 1 | 1 | TIMESTAMP | NULLABLE | The timestamp of the block in which the smart contract was upgraded. | 时间戳 <br>PUBLISHER_METADATA |
| upgrades.timestampMs | upgrades | 1 | 5 | INTEGER | NULLABLE | The timestamp of the block in which the smart contract was upgraded, in milliseconds. | 毫秒级时间戳 <br>PUBLISHER_METADATA |
| upgrades.upgradeTxHash | upgrades | 1 | 2 | STRING | NULLABLE | The hex encoded hash of the contract upgrade transaction. | upgrade · 交易 · 哈希值（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| upgrades.upgrader | upgrades | 1 | 3 | STRING | NULLABLE | The bech32 encoded address of the sender of the contract upgrade transaction. | `upgrader` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |

#### tokens

<!-- atlas-table "bigquery-public-data.crypto_multiversx_mainnet_eu.tokens" -->

`TABLE` · 粒度 代币、铸币记录或代币观测记录（按表名语义推定，未验证唯一键）。

原始表说明 ESDT tokens.。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| _id | — | 0 | 1 | STRING | NULLABLE | The token identifier. | 标识 <br>PUBLISHER_METADATA |
| changedToDynamicTimestamp | — | 0 | 17 | TIMESTAMP | NULLABLE | The timestamp of the block in which the token has been changed to dynamic. | changed · 接收方 · dynamic · 时间戳（TIMESTAMP）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| changedToDynamicTimestampMs | — | 0 | 20 | INTEGER | NULLABLE | The timestamp of the block in which the token has been changed to dynamic, in milliseconds. | changed · 接收方 · dynamic · 时间戳 · 毫秒（INTEGER）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| currentOwner | — | 0 | 2 | STRING | NULLABLE | The address in a bech32 format of the current owner of the token. | current · 所有者（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| data | — | 0 | 3 | RECORD | NULLABLE | A structure that contains additional information about a token. | 数据 <br>PUBLISHER_METADATA |
| data.attributes | data | 1 | 1 | STRING | NULLABLE | The attributes of the token. | 属性 <br>PUBLISHER_METADATA |
| data.creator | data | 1 | 2 | STRING | NULLABLE | The creator of the token (address). | `creator` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| data.hash | data | 1 | 3 | STRING | NULLABLE | Arbitrary field that should contain the hash of the NFT metadata. | 哈希值 <br>PUBLISHER_METADATA |
| data.metadata | data | 1 | 4 | STRING | NULLABLE | Token metadata. | 元数据 <br>PUBLISHER_METADATA |
| data.name | data | 1 | 5 | STRING | NULLABLE | Token name. | 名称 <br>PUBLISHER_METADATA |
| data.nonEmptyURIs | data | 1 | 6 | BOOLEAN | NULLABLE | Whether the token has non empty uris. | `nonEmptyURIs` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| data.royalties | data | 1 | 7 | NUMERIC | NULLABLE | NFT royalties. Numeric value between 0 and 10000 (0 meaning 0% and 10000 meaning 100%). | `royalties` 字段（NUMERIC，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| data.tags | data | 1 | 8 | STRING | REPEATED | 未提供 | `tags` 字段（STRING，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| data.uris | data | 1 | 9 | STRING | REPEATED | A list of URIs. | `uris` 字段（STRING，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| data.whiteListedStorage | data | 1 | 10 | BOOLEAN | NULLABLE | Whether the token has whitelisted storage. An NFT/SFT has whitelisted storage if the URI belongs to one of the allowed decentralized storage services, such as IPFS or Pinata. | white · listed · 存储（BOOLEAN）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| frozen | — | 0 | 15 | BOOLEAN | NULLABLE | 未提供 | `frozen` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>UNKNOWN |
| identifier | — | 0 | 4 | STRING | NULLABLE | The extended identifier. E.g. `TOKEN-01abdc-01`. | `identifier` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| issuer | — | 0 | 5 | STRING | NULLABLE | The issuer of the token (address). | 发行者 <br>PUBLISHER_METADATA |
| name | — | 0 | 6 | STRING | NULLABLE | The name of the token. It contains alphanumeric characters only. | 名称 <br>PUBLISHER_METADATA |
| nonce | — | 0 | 7 | FLOAT | NULLABLE | The sequence number of the token. This field is empty in the case of `FungibleESDT`. | 随机数或序号 <br>PUBLISHER_METADATA |
| numDecimals | — | 0 | 8 | NUMERIC | NULLABLE | The number of decimals. | 数量或编号 · 小数位数 <br>PUBLISHER_METADATA |
| ownersHistory | — | 0 | 18 | RECORD | REPEATED | A list of all the owners of a token. | `ownersHistory` 字段（RECORD，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| ownersHistory.address | ownersHistory | 1 | 1 | STRING | NULLABLE | Address of (historical) owner. | 地址 <br>PUBLISHER_METADATA |
| ownersHistory.timestamp | ownersHistory | 1 | 2 | TIMESTAMP | NULLABLE | 未提供 | 时间戳 <br>INFERRED |
| ownersHistory.timestampMs | ownersHistory | 1 | 3 | INTEGER | NULLABLE | 未提供 | 毫秒级时间戳 <br>INFERRED |
| paused | — | 0 | 16 | BOOLEAN | NULLABLE | Whether the token is 'paused'. | `paused` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| properties | — | 0 | 9 | RECORD | NULLABLE | 未提供 | `properties` 字段（RECORD，单值）；中文业务含义待核验。 <br>UNKNOWN |
| properties.canAddSpecialRoles | properties | 1 | 1 | BOOLEAN | NULLABLE | 未提供 | `canAddSpecialRoles` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>UNKNOWN |
| properties.canBurn | properties | 1 | 2 | BOOLEAN | NULLABLE | 未提供 | can · 销毁（BOOLEAN）；部分术语和业务口径待核验。 <br>INFERRED |
| properties.canChangeOwner | properties | 1 | 3 | BOOLEAN | NULLABLE | 未提供 | can · 变动 · 所有者（BOOLEAN）；部分术语和业务口径待核验。 <br>INFERRED |
| properties.canCreateMultiShard | properties | 1 | 4 | BOOLEAN | NULLABLE | 未提供 | can · create · multi · 分片（BOOLEAN）；部分术语和业务口径待核验。 <br>INFERRED |
| properties.canFreeze | properties | 1 | 5 | BOOLEAN | NULLABLE | 未提供 | `canFreeze` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>UNKNOWN |
| properties.canMint | properties | 1 | 6 | BOOLEAN | NULLABLE | 未提供 | can · 铸造（BOOLEAN）；部分术语和业务口径待核验。 <br>INFERRED |
| properties.canPause | properties | 1 | 7 | BOOLEAN | NULLABLE | 未提供 | `canPause` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>UNKNOWN |
| properties.canTransferNFTCreateRole | properties | 1 | 8 | BOOLEAN | NULLABLE | 未提供 | can · 转账 · nftcreate · role（BOOLEAN）；部分术语和业务口径待核验。 <br>INFERRED |
| properties.canUpgrade | properties | 1 | 9 | BOOLEAN | NULLABLE | 未提供 | `canUpgrade` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>UNKNOWN |
| properties.canWipe | properties | 1 | 10 | BOOLEAN | NULLABLE | 未提供 | `canWipe` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>UNKNOWN |
| roles | — | 0 | 10 | RECORD | NULLABLE | A structure with information about the addresses that have certain roles for the token. | `roles` 字段（RECORD，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| roles.ESDTRoleBurnForAll | roles | 1 | 11 | STRING | REPEATED | List of addresses with the role in question (see name of column). | esdtrole · 销毁 · for · all（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| roles.ESDTRoleLocalBurn | roles | 1 | 1 | STRING | REPEATED | List of addresses with the role in question (see name of column). | esdtrole · local · 销毁（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| roles.ESDTRoleLocalMint | roles | 1 | 2 | STRING | REPEATED | List of addresses with the role in question (see name of column). | esdtrole · local · 铸造（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| roles.ESDTRoleLocalNFTCreate | roles | 1 | 10 | STRING | REPEATED | List of addresses with the role in question (see name of column). | `ESDTRoleLocalNFTCreate` 字段（STRING，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| roles.ESDTRoleModifyCreator | roles | 1 | 16 | STRING | REPEATED | List of addresses with the role in question (see name of column). | `ESDTRoleModifyCreator` 字段（STRING，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| roles.ESDTRoleModifyRoyalties | roles | 1 | 14 | STRING | REPEATED | List of addresses with the role in question (see name of column). | `ESDTRoleModifyRoyalties` 字段（STRING，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| roles.ESDTRoleNFTAddQuantity | roles | 1 | 3 | STRING | REPEATED | List of addresses with the role in question (see name of column). | `ESDTRoleNFTAddQuantity` 字段（STRING，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| roles.ESDTRoleNFTAddURI | roles | 1 | 4 | STRING | REPEATED | List of addresses with the role in question (see name of column). | `ESDTRoleNFTAddURI` 字段（STRING，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| roles.ESDTRoleNFTBurn | roles | 1 | 5 | STRING | REPEATED | List of addresses with the role in question (see name of column). | `ESDTRoleNFTBurn` 字段（STRING，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| roles.ESDTRoleNFTCreate | roles | 1 | 6 | STRING | REPEATED | List of addresses with the role in question (see name of column). | `ESDTRoleNFTCreate` 字段（STRING，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| roles.ESDTRoleNFTCreateMultiShard | roles | 1 | 9 | STRING | REPEATED | List of addresses with the role in question (see name of column). | esdtrole · nftcreate · multi · 分片（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| roles.ESDTRoleNFTRecreate | roles | 1 | 13 | STRING | REPEATED | List of addresses with the role in question (see name of column). | `ESDTRoleNFTRecreate` 字段（STRING，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| roles.ESDTRoleNFTUpdate | roles | 1 | 12 | STRING | REPEATED | List of addresses with the role in question (see name of column). | `ESDTRoleNFTUpdate` 字段（STRING，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| roles.ESDTRoleNFTUpdateAttributes | roles | 1 | 7 | STRING | REPEATED | List of addresses with the role in question (see name of column). | esdtrole · nftupdate · 属性（STRING）；部分术语和业务口径待核验。 <br>PUBLISHER_METADATA |
| roles.ESDTRoleSetNewURI | roles | 1 | 15 | STRING | REPEATED | List of addresses with the role in question (see name of column). | `ESDTRoleSetNewURI` 字段（STRING，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| roles.ESDTTransferRole | roles | 1 | 8 | STRING | REPEATED | List of addresses with the role in question (see name of column). | `ESDTTransferRole` 字段（STRING，可重复）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| ticker | — | 0 | 11 | STRING | NULLABLE | The token's ticker (uppercase alphanumeric characters). | `ticker` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| timestamp | — | 0 | 12 | TIMESTAMP | NULLABLE | The timestamp of the block in which the token was created. | 时间戳 <br>PUBLISHER_METADATA |
| timestampMs | — | 0 | 19 | INTEGER | NULLABLE | The timestamp of the block in which the token was created, in milliseconds. | 毫秒级时间戳 <br>PUBLISHER_METADATA |
| token | — | 0 | 13 | STRING | NULLABLE | The token field is composed of the `ticker` field and a random sequence generated when the token is created(e.g. `ABCD-012345`). | 代币 <br>PUBLISHER_METADATA |
| type | — | 0 | 14 | STRING | NULLABLE | The type of the token. It can be `FungibleESDT`, `NonFungibleESDT`, `SemiFungibleESDT`, or `MetaESDT`. | 类型 <br>PUBLISHER_METADATA |

#### validators

<!-- atlas-table "bigquery-public-data.crypto_multiversx_mainnet_eu.validators" -->

`TABLE` · 粒度 验证者或验证者观测记录（按表名语义推定，未验证唯一键）。

原始表说明 Validators.。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| _id | — | 0 | 1 | STRING | NULLABLE | A unique identifier (somehow opaque). Composed as `{shard}_{epoch}`. | 标识 <br>PUBLISHER_METADATA |
| publicKeys | — | 0 | 2 | STRING | REPEATED | A list of all validators' public keys from an epoch and a shard. | 公开 · 键 <br>PUBLISHER_METADATA |

#### view_scresults

<!-- atlas-table "bigquery-public-data.crypto_multiversx_mainnet_eu.view_scresults" -->

`VIEW` · 粒度 包含 epoch 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| _id | — | 0 | 1 | STRING | NULLABLE | 未提供 | 标识 <br>INFERRED |
| callType | — | 0 | 2 | STRING | NULLABLE | 未提供 | 调用 · 类型 <br>INFERRED |
| canBeIgnored | — | 0 | 3 | BOOLEAN | NULLABLE | 未提供 | `canBeIgnored` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>UNKNOWN |
| code | — | 0 | 4 | STRING | NULLABLE | 未提供 | 代码 <br>INFERRED |
| completedEvent | — | 0 | 50 | BOOLEAN | NULLABLE | 未提供 | completed · 事件（BOOLEAN）；部分术语和业务口径待核验。 <br>INFERRED |
| data | — | 0 | 5 | STRING | NULLABLE | 未提供 | 数据 <br>INFERRED |
| epoch | — | 0 | 55 | NUMERIC | NULLABLE | 未提供 | 纪元 <br>INFERRED |
| errorEvent | — | 0 | 49 | BOOLEAN | NULLABLE | 未提供 | 错误 · 事件 <br>INFERRED |
| esdtValues | — | 0 | 6 | STRING | REPEATED | 未提供 | `esdtValues` 字段（STRING，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| esdtValuesNum | — | 0 | 46 | FLOAT | REPEATED | 未提供 | esdt · values · 数量或编号（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| fee | — | 0 | 7 | STRING | NULLABLE | 未提供 | 手续费 <br>INFERRED |
| feeNum | — | 0 | 8 | FLOAT | NULLABLE | 未提供 | 手续费 · 数量或编号 <br>INFERRED |
| function | — | 0 | 9 | STRING | NULLABLE | 未提供 | 函数 <br>INFERRED |
| gasLimit | — | 0 | 10 | FLOAT | NULLABLE | 未提供 | Gas · 上限 <br>INFERRED |
| gasPrice | — | 0 | 11 | FLOAT | NULLABLE | 未提供 | Gas 单价 <br>INFERRED |
| gasUsed | — | 0 | 12 | FLOAT | NULLABLE | 未提供 | 已消耗的 Gas <br>INFERRED |
| guardian | — | 0 | 47 | STRING | NULLABLE | 未提供 | `guardian` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| guardianSignature | — | 0 | 48 | STRING | NULLABLE | 未提供 | guardian · 签名（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| hadRefund | — | 0 | 51 | BOOLEAN | NULLABLE | 未提供 | `hadRefund` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>UNKNOWN |
| hasLogs | — | 0 | 15 | BOOLEAN | NULLABLE | 未提供 | 是否具有 · 日志 <br>INFERRED |
| hasOperations | — | 0 | 13 | BOOLEAN | NULLABLE | 未提供 | 是否具有 · 操作 <br>INFERRED |
| hasScResults | — | 0 | 14 | BOOLEAN | NULLABLE | 未提供 | 是否具有 · sc · results（BOOLEAN）；部分术语和业务口径待核验。 <br>INFERRED |
| initialPaidFee | — | 0 | 16 | STRING | NULLABLE | 未提供 | 初始 · paid · 手续费（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| isRelayed | — | 0 | 17 | BOOLEAN | NULLABLE | 未提供 | 是否 · relayed（BOOLEAN）；部分术语和业务口径待核验。 <br>INFERRED |
| isScCall | — | 0 | 18 | BOOLEAN | NULLABLE | 未提供 | 是否 · sc · 调用（BOOLEAN）；部分术语和业务口径待核验。 <br>INFERRED |
| miniBlockHash | — | 0 | 19 | STRING | NULLABLE | 未提供 | mini · 区块 · 哈希值（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| nonce | — | 0 | 20 | NUMERIC | NULLABLE | 未提供 | 随机数或序号 <br>INFERRED |
| operation | — | 0 | 21 | STRING | NULLABLE | 未提供 | 操作 <br>INFERRED |
| originalSender | — | 0 | 22 | STRING | NULLABLE | 未提供 | original · 发送方（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| originalTxHash | — | 0 | 23 | STRING | NULLABLE | 未提供 | original · 交易 · 哈希值（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| prevTxHash | — | 0 | 24 | STRING | NULLABLE | 未提供 | 前一项 · 交易 · 哈希值 <br>INFERRED |
| receiver | — | 0 | 25 | STRING | NULLABLE | 未提供 | 接收方 <br>INFERRED |
| receiverShard | — | 0 | 26 | NUMERIC | NULLABLE | 未提供 | 接收方 · 分片 <br>INFERRED |
| receiverUserName | — | 0 | 29 | STRING | NULLABLE | 未提供 | 接收方 · user · 名称（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| receivers | — | 0 | 27 | STRING | REPEATED | 未提供 | `receivers` 字段（STRING，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| receiversShardIDs | — | 0 | 28 | NUMERIC | REPEATED | 未提供 | receivers · 分片 · ids（NUMERIC）；部分术语和业务口径待核验。 <br>INFERRED |
| relayedValue | — | 0 | 30 | STRING | NULLABLE | 未提供 | relayed · 值（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| relayer | — | 0 | 52 | STRING | NULLABLE | 未提供 | `relayer` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| relayerAddr | — | 0 | 31 | STRING | NULLABLE | 未提供 | relayer · 地址（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| relayerSignature | — | 0 | 53 | STRING | NULLABLE | 未提供 | relayer · 签名（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| returnMessage | — | 0 | 32 | STRING | NULLABLE | 未提供 | return · 消息（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| round | — | 0 | 33 | NUMERIC | NULLABLE | 未提供 | 轮次 <br>INFERRED |
| searchOrder | — | 0 | 34 | NUMERIC | NULLABLE | 未提供 | `searchOrder` 字段（NUMERIC，单值）；中文业务含义待核验。 <br>UNKNOWN |
| sender | — | 0 | 35 | STRING | NULLABLE | 未提供 | 发送方 <br>INFERRED |
| senderShard | — | 0 | 36 | NUMERIC | NULLABLE | 未提供 | 发送方 · 分片 <br>INFERRED |
| senderUserName | — | 0 | 37 | STRING | NULLABLE | 未提供 | 发送方 · user · 名称（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| signature | — | 0 | 38 | STRING | NULLABLE | 未提供 | 签名 <br>INFERRED |
| status | — | 0 | 39 | STRING | NULLABLE | 未提供 | 状态码 <br>INFERRED |
| timestamp | — | 0 | 40 | TIMESTAMP | NULLABLE | 未提供 | 时间戳 <br>INFERRED |
| tokens | — | 0 | 41 | STRING | REPEATED | 未提供 | 代币 <br>INFERRED |
| type | — | 0 | 42 | STRING | NULLABLE | 未提供 | 类型 <br>INFERRED |
| uuid | — | 0 | 54 | STRING | NULLABLE | 未提供 | 通用唯一标识符 <br>INFERRED |
| value | — | 0 | 43 | STRING | NULLABLE | 未提供 | 值 <br>INFERRED |
| valueNum | — | 0 | 45 | FLOAT | NULLABLE | 未提供 | 值 · 数量或编号 <br>INFERRED |
| version | — | 0 | 44 | NUMERIC | NULLABLE | 未提供 | 版本 <br>INFERRED |

#### view_transactions

<!-- atlas-table "bigquery-public-data.crypto_multiversx_mainnet_eu.view_transactions" -->

`VIEW` · 粒度 包含 epoch 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| _id | — | 0 | 1 | STRING | NULLABLE | 未提供 | 标识 <br>INFERRED |
| callType | — | 0 | 2 | STRING | NULLABLE | 未提供 | 调用 · 类型 <br>INFERRED |
| canBeIgnored | — | 0 | 3 | BOOLEAN | NULLABLE | 未提供 | `canBeIgnored` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>UNKNOWN |
| code | — | 0 | 4 | STRING | NULLABLE | 未提供 | 代码 <br>INFERRED |
| completedEvent | — | 0 | 50 | BOOLEAN | NULLABLE | 未提供 | completed · 事件（BOOLEAN）；部分术语和业务口径待核验。 <br>INFERRED |
| data | — | 0 | 5 | STRING | NULLABLE | 未提供 | 数据 <br>INFERRED |
| epoch | — | 0 | 55 | NUMERIC | NULLABLE | 未提供 | 纪元 <br>INFERRED |
| errorEvent | — | 0 | 49 | BOOLEAN | NULLABLE | 未提供 | 错误 · 事件 <br>INFERRED |
| esdtValues | — | 0 | 6 | STRING | REPEATED | 未提供 | `esdtValues` 字段（STRING，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| esdtValuesNum | — | 0 | 46 | FLOAT | REPEATED | 未提供 | esdt · values · 数量或编号（FLOAT）；部分术语和业务口径待核验。 <br>INFERRED |
| fee | — | 0 | 7 | STRING | NULLABLE | 未提供 | 手续费 <br>INFERRED |
| feeNum | — | 0 | 8 | FLOAT | NULLABLE | 未提供 | 手续费 · 数量或编号 <br>INFERRED |
| function | — | 0 | 9 | STRING | NULLABLE | 未提供 | 函数 <br>INFERRED |
| gasLimit | — | 0 | 10 | FLOAT | NULLABLE | 未提供 | Gas · 上限 <br>INFERRED |
| gasPrice | — | 0 | 11 | FLOAT | NULLABLE | 未提供 | Gas 单价 <br>INFERRED |
| gasUsed | — | 0 | 12 | FLOAT | NULLABLE | 未提供 | 已消耗的 Gas <br>INFERRED |
| guardian | — | 0 | 47 | STRING | NULLABLE | 未提供 | `guardian` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| guardianSignature | — | 0 | 48 | STRING | NULLABLE | 未提供 | guardian · 签名（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| hadRefund | — | 0 | 51 | BOOLEAN | NULLABLE | 未提供 | `hadRefund` 字段（BOOLEAN，单值）；中文业务含义待核验。 <br>UNKNOWN |
| hasLogs | — | 0 | 15 | BOOLEAN | NULLABLE | 未提供 | 是否具有 · 日志 <br>INFERRED |
| hasOperations | — | 0 | 13 | BOOLEAN | NULLABLE | 未提供 | 是否具有 · 操作 <br>INFERRED |
| hasScResults | — | 0 | 14 | BOOLEAN | NULLABLE | 未提供 | 是否具有 · sc · results（BOOLEAN）；部分术语和业务口径待核验。 <br>INFERRED |
| initialPaidFee | — | 0 | 16 | STRING | NULLABLE | 未提供 | 初始 · paid · 手续费（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| isRelayed | — | 0 | 17 | BOOLEAN | NULLABLE | 未提供 | 是否 · relayed（BOOLEAN）；部分术语和业务口径待核验。 <br>INFERRED |
| isScCall | — | 0 | 18 | BOOLEAN | NULLABLE | 未提供 | 是否 · sc · 调用（BOOLEAN）；部分术语和业务口径待核验。 <br>INFERRED |
| miniBlockHash | — | 0 | 19 | STRING | NULLABLE | 未提供 | mini · 区块 · 哈希值（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| nonce | — | 0 | 20 | NUMERIC | NULLABLE | 未提供 | 随机数或序号 <br>INFERRED |
| operation | — | 0 | 21 | STRING | NULLABLE | 未提供 | 操作 <br>INFERRED |
| originalSender | — | 0 | 22 | STRING | NULLABLE | 未提供 | original · 发送方（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| originalTxHash | — | 0 | 23 | STRING | NULLABLE | 未提供 | original · 交易 · 哈希值（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| prevTxHash | — | 0 | 24 | STRING | NULLABLE | 未提供 | 前一项 · 交易 · 哈希值 <br>INFERRED |
| receiver | — | 0 | 25 | STRING | NULLABLE | 未提供 | 接收方 <br>INFERRED |
| receiverShard | — | 0 | 26 | NUMERIC | NULLABLE | 未提供 | 接收方 · 分片 <br>INFERRED |
| receiverUserName | — | 0 | 29 | STRING | NULLABLE | 未提供 | 接收方 · user · 名称（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| receivers | — | 0 | 27 | STRING | REPEATED | 未提供 | `receivers` 字段（STRING，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| receiversShardIDs | — | 0 | 28 | NUMERIC | REPEATED | 未提供 | receivers · 分片 · ids（NUMERIC）；部分术语和业务口径待核验。 <br>INFERRED |
| relayedValue | — | 0 | 30 | STRING | NULLABLE | 未提供 | relayed · 值（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| relayer | — | 0 | 52 | STRING | NULLABLE | 未提供 | `relayer` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| relayerAddr | — | 0 | 31 | STRING | NULLABLE | 未提供 | relayer · 地址（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| relayerSignature | — | 0 | 53 | STRING | NULLABLE | 未提供 | relayer · 签名（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| returnMessage | — | 0 | 32 | STRING | NULLABLE | 未提供 | return · 消息（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| round | — | 0 | 33 | NUMERIC | NULLABLE | 未提供 | 轮次 <br>INFERRED |
| searchOrder | — | 0 | 34 | NUMERIC | NULLABLE | 未提供 | `searchOrder` 字段（NUMERIC，单值）；中文业务含义待核验。 <br>UNKNOWN |
| sender | — | 0 | 35 | STRING | NULLABLE | 未提供 | 发送方 <br>INFERRED |
| senderShard | — | 0 | 36 | NUMERIC | NULLABLE | 未提供 | 发送方 · 分片 <br>INFERRED |
| senderUserName | — | 0 | 37 | STRING | NULLABLE | 未提供 | 发送方 · user · 名称（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| signature | — | 0 | 38 | STRING | NULLABLE | 未提供 | 签名 <br>INFERRED |
| status | — | 0 | 39 | STRING | NULLABLE | 未提供 | 状态码 <br>INFERRED |
| timestamp | — | 0 | 40 | TIMESTAMP | NULLABLE | 未提供 | 时间戳 <br>INFERRED |
| tokens | — | 0 | 41 | STRING | REPEATED | 未提供 | 代币 <br>INFERRED |
| type | — | 0 | 42 | STRING | NULLABLE | 未提供 | 类型 <br>INFERRED |
| uuid | — | 0 | 54 | STRING | NULLABLE | 未提供 | 通用唯一标识符 <br>INFERRED |
| value | — | 0 | 43 | STRING | NULLABLE | 未提供 | 值 <br>INFERRED |
| valueNum | — | 0 | 45 | FLOAT | NULLABLE | 未提供 | 值 · 数量或编号 <br>INFERRED |
| version | — | 0 | 44 | NUMERIC | NULLABLE | 未提供 | 版本 <br>INFERRED |

## 同链版本与跨链对照


当前同链版本或跨链数据集未达到比较条件。

## 已知限制

中文说明为 Atlas 术语解释。业务含义待核验的字段保留 API 类型与模式。同名字段可能具有不同业务语义。逻辑关联未用链上数据验证唯一性、引用完整性或基数。
