# IoTeX · BigQuery 数据字典

快照 UTC **2026-11-26-review**。

架构标签 EVM、Account-based。Atlas 研究分类；支持重叠；所覆盖网络与数据范围见 dwd_datasets。

[返回全局目录](../index.md) · [分析口径](../data_dictionary.md)

## 数据集与表

### bigquery-public-data.crypto_iotex

<!-- atlas-dataset bigquery-public-data.crypto_iotex 6 72 176 -->

**Mainnet / mainnet** · GOOGLE_CATALOG · STALE_METADATA_365D · ACCESSIBLE

采集于 2026-11-26T11:46:51+00:00。位置 US。覆盖范围 —。

用途与来源说明 —。 [发现来源](https://bigquery.googleapis.com/bigquery/v2/projects/bigquery-public-data/datasets/crypto_iotex)

分类依据 数据集标识与链名称映射；Atlas 架构分类；侧链或执行子网按已采集范围标注；最近一张表的 API 最后修改时间超过 365 天；仅为元数据静默信号；公开目录上下文与数据集命名；未单列网络的链历史数据默认主网；Google 公共目录所有者；维护方未独立确认。

[逻辑 ER 图源](../../diagrams/er/bigquery-public-data.crypto_iotex.mmd) · 已采集 6 表、176 字段路径。

#### actions

<!-- atlas-table "bigquery-public-data.crypto_iotex.actions" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| action_type | — | 0 | 12 | STRING | REQUIRED | 未提供 | 动作 · 类型 <br>INFERRED |
| candidate_register | — | 0 | 39 | RECORD | NULLABLE | 未提供 | 候选 · register（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| candidate_register.auto_stake | candidate_register | 1 | 6 | BOOLEAN | REQUIRED | 未提供 | 自动 · 质押 <br>INFERRED |
| candidate_register.name | candidate_register | 1 | 1 | STRING | REQUIRED | 未提供 | 名称 <br>INFERRED |
| candidate_register.operator_address | candidate_register | 1 | 2 | STRING | NULLABLE | 未提供 | 运营者 · 地址 <br>INFERRED |
| candidate_register.owner_address | candidate_register | 1 | 7 | STRING | NULLABLE | 未提供 | 所有者地址 <br>INFERRED |
| candidate_register.payload | candidate_register | 1 | 8 | BYTES | NULLABLE | 未提供 | 载荷 <br>INFERRED |
| candidate_register.reward_address | candidate_register | 1 | 3 | STRING | NULLABLE | 未提供 | 奖励 · 地址 <br>INFERRED |
| candidate_register.staked_amount | candidate_register | 1 | 4 | NUMERIC | REQUIRED | 未提供 | 已质押 · 金额 <br>INFERRED |
| candidate_register.staked_duration | candidate_register | 1 | 5 | INTEGER | REQUIRED | 未提供 | 已质押 · 持续时长 <br>INFERRED |
| candidate_update | — | 0 | 40 | RECORD | NULLABLE | 未提供 | 候选 · update（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| candidate_update.name | candidate_update | 1 | 1 | STRING | REQUIRED | 未提供 | 名称 <br>INFERRED |
| candidate_update.operator_address | candidate_update | 1 | 2 | STRING | NULLABLE | 未提供 | 运营者 · 地址 <br>INFERRED |
| candidate_update.reward_address | candidate_update | 1 | 3 | STRING | NULLABLE | 未提供 | 奖励 · 地址 <br>INFERRED |
| claim_from_rewarding_fund | — | 0 | 30 | RECORD | NULLABLE | 未提供 | 申领 · 发出方 · rewarding · fund（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| claim_from_rewarding_fund.amount | claim_from_rewarding_fund | 1 | 1 | NUMERIC | REQUIRED | 未提供 | 金额 <br>INFERRED |
| claim_from_rewarding_fund.data | claim_from_rewarding_fund | 1 | 2 | BYTES | NULLABLE | 未提供 | 数据 <br>INFERRED |
| contract_address | — | 0 | 11 | STRING | NULLABLE | 未提供 | 合约 · 地址 <br>INFERRED |
| create_deposit | — | 0 | 18 | RECORD | NULLABLE | 未提供 | create · 存入（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| create_deposit.amount | create_deposit | 1 | 2 | NUMERIC | REQUIRED | 未提供 | 金额 <br>INFERRED |
| create_deposit.chain_id | create_deposit | 1 | 1 | INTEGER | REQUIRED | 未提供 | 链 · 标识 <br>INFERRED |
| create_deposit.recipient | create_deposit | 1 | 3 | STRING | NULLABLE | 未提供 | 接收方 <br>INFERRED |
| deposit_to_rewarding_fund | — | 0 | 29 | RECORD | NULLABLE | 未提供 | 存入 · 接收方 · rewarding · fund（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| deposit_to_rewarding_fund.amount | deposit_to_rewarding_fund | 1 | 1 | NUMERIC | REQUIRED | 未提供 | 金额 <br>INFERRED |
| deposit_to_rewarding_fund.data | deposit_to_rewarding_fund | 1 | 2 | BYTES | NULLABLE | 未提供 | 数据 <br>INFERRED |
| execution | — | 0 | 14 | RECORD | NULLABLE | 未提供 | 执行 <br>INFERRED |
| execution.amount | execution | 1 | 1 | NUMERIC | REQUIRED | 未提供 | 金额 <br>INFERRED |
| execution.contract | execution | 1 | 2 | STRING | REQUIRED | 未提供 | 合约 <br>INFERRED |
| execution.data | execution | 1 | 3 | BYTES | NULLABLE | 未提供 | 数据 <br>INFERRED |
| gas_consumed | — | 0 | 10 | NUMERIC | REQUIRED | 未提供 | Gas · 消耗 <br>INFERRED |
| gas_limit | — | 0 | 3 | NUMERIC | REQUIRED | 未提供 | Gas · 上限 <br>INFERRED |
| gas_price | — | 0 | 4 | NUMERIC | REQUIRED | 未提供 | Gas 单价 <br>INFERRED |
| grant_reward | — | 0 | 31 | RECORD | NULLABLE | 未提供 | grant · 奖励（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| grant_reward.height | grant_reward | 1 | 2 | INTEGER | REQUIRED | 未提供 | 高度 <br>INFERRED |
| grant_reward.type | grant_reward | 1 | 1 | INTEGER | REQUIRED | 未提供 | 类型 <br>INFERRED |
| hash | — | 0 | 8 | STRING | REQUIRED | 未提供 | 哈希值 <br>INFERRED |
| height | — | 0 | 7 | INTEGER | REQUIRED | 未提供 | 高度 <br>INFERRED |
| nonce | — | 0 | 2 | INTEGER | REQUIRED | 未提供 | 随机数或序号 <br>INFERRED |
| plum_challenge_exit | — | 0 | 24 | RECORD | NULLABLE | 未提供 | plum · 挑战 · 退出（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| plum_challenge_exit.challenge_transfer | plum_challenge_exit | 1 | 3 | STRING | REQUIRED | 未提供 | 挑战 · 转账 <br>INFERRED |
| plum_challenge_exit.challenge_transfer_block_height | plum_challenge_exit | 1 | 5 | INTEGER | REQUIRED | 未提供 | 挑战 · 转账 · 区块 · 高度 <br>INFERRED |
| plum_challenge_exit.challenge_transfer_block_proof | plum_challenge_exit | 1 | 4 | STRING | REQUIRED | 未提供 | 挑战 · 转账 · 区块 · 证明 <br>INFERRED |
| plum_challenge_exit.coin_id | plum_challenge_exit | 1 | 2 | INTEGER | REQUIRED | 未提供 | 币 · 标识 <br>INFERRED |
| plum_challenge_exit.sub_chain_address | plum_challenge_exit | 1 | 1 | STRING | NULLABLE | 未提供 | 子级 · 链 · 地址 <br>INFERRED |
| plum_create_deposit | — | 0 | 22 | RECORD | NULLABLE | 未提供 | plum · create · 存入（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| plum_create_deposit.amount | plum_create_deposit | 1 | 2 | NUMERIC | REQUIRED | 未提供 | 金额 <br>INFERRED |
| plum_create_deposit.recipient | plum_create_deposit | 1 | 3 | STRING | NULLABLE | 未提供 | 接收方 <br>INFERRED |
| plum_create_deposit.sub_chain_address | plum_create_deposit | 1 | 1 | STRING | NULLABLE | 未提供 | 子级 · 链 · 地址 <br>INFERRED |
| plum_finalize_exit | — | 0 | 26 | RECORD | NULLABLE | 未提供 | plum · finalize · 退出（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| plum_finalize_exit.coin_id | plum_finalize_exit | 1 | 2 | INTEGER | REQUIRED | 未提供 | 币 · 标识 <br>INFERRED |
| plum_finalize_exit.sub_chain_address | plum_finalize_exit | 1 | 1 | STRING | NULLABLE | 未提供 | 子级 · 链 · 地址 <br>INFERRED |
| plum_put_block | — | 0 | 21 | RECORD | NULLABLE | 未提供 | plum · put · 区块（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| plum_put_block.height | plum_put_block | 1 | 2 | INTEGER | REQUIRED | 未提供 | 高度 <br>INFERRED |
| plum_put_block.roots | plum_put_block | 1 | 3 | RECORD | REPEATED | 未提供 | `roots` 字段（RECORD，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| plum_put_block.roots.name | plum_put_block.roots | 2 | 1 | STRING | REQUIRED | 未提供 | 名称 <br>INFERRED |
| plum_put_block.roots.value | plum_put_block.roots | 2 | 2 | STRING | REQUIRED | 未提供 | 值 <br>INFERRED |
| plum_put_block.sub_chain_address | plum_put_block | 1 | 1 | STRING | NULLABLE | 未提供 | 子级 · 链 · 地址 <br>INFERRED |
| plum_response_challenge_exit | — | 0 | 25 | RECORD | NULLABLE | 未提供 | plum · response · 挑战 · 退出（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| plum_response_challenge_exit.challenge_transfer | plum_response_challenge_exit | 1 | 3 | STRING | REQUIRED | 未提供 | 挑战 · 转账 <br>INFERRED |
| plum_response_challenge_exit.coin_id | plum_response_challenge_exit | 1 | 2 | INTEGER | REQUIRED | 未提供 | 币 · 标识 <br>INFERRED |
| plum_response_challenge_exit.previous_transfer_block_height | plum_response_challenge_exit | 1 | 6 | INTEGER | REQUIRED | 未提供 | 前一项 · 转账 · 区块 · 高度 <br>INFERRED |
| plum_response_challenge_exit.response_transfer | plum_response_challenge_exit | 1 | 4 | STRING | REQUIRED | 未提供 | response · 转账（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| plum_response_challenge_exit.response_transfer_block_proof | plum_response_challenge_exit | 1 | 5 | STRING | REQUIRED | 未提供 | response · 转账 · 区块 · 证明（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| plum_response_challenge_exit.sub_chain_address | plum_response_challenge_exit | 1 | 1 | STRING | NULLABLE | 未提供 | 子级 · 链 · 地址 <br>INFERRED |
| plum_settle_deposit | — | 0 | 27 | RECORD | NULLABLE | 未提供 | plum · settle · 存入（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| plum_settle_deposit.coin_id | plum_settle_deposit | 1 | 1 | INTEGER | REQUIRED | 未提供 | 币 · 标识 <br>INFERRED |
| plum_start_exit | — | 0 | 23 | RECORD | NULLABLE | 未提供 | plum · start · 退出（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| plum_start_exit.exit_transfer | plum_start_exit | 1 | 5 | INTEGER | REQUIRED | 未提供 | 退出 · 转账 <br>INFERRED |
| plum_start_exit.exit_transfer_block_height | plum_start_exit | 1 | 7 | INTEGER | REQUIRED | 未提供 | 退出 · 转账 · 区块 · 高度 <br>INFERRED |
| plum_start_exit.exit_transfer_block_proof | plum_start_exit | 1 | 6 | STRING | REQUIRED | 未提供 | 退出 · 转账 · 区块 · 证明 <br>INFERRED |
| plum_start_exit.previous_transfer | plum_start_exit | 1 | 2 | STRING | REQUIRED | 未提供 | 前一项 · 转账 <br>INFERRED |
| plum_start_exit.previous_transfer_block_height | plum_start_exit | 1 | 4 | INTEGER | REQUIRED | 未提供 | 前一项 · 转账 · 区块 · 高度 <br>INFERRED |
| plum_start_exit.previous_transfer_block_proof | plum_start_exit | 1 | 3 | STRING | REQUIRED | 未提供 | 前一项 · 转账 · 区块 · 证明 <br>INFERRED |
| plum_start_exit.sub_chain_address | plum_start_exit | 1 | 1 | STRING | NULLABLE | 未提供 | 子级 · 链 · 地址 <br>INFERRED |
| plum_transfer | — | 0 | 28 | RECORD | NULLABLE | 未提供 | plum · 转账（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| plum_transfer.coin_id | plum_transfer | 1 | 1 | INTEGER | REQUIRED | 未提供 | 币 · 标识 <br>INFERRED |
| plum_transfer.denomination | plum_transfer | 1 | 2 | STRING | REQUIRED | 未提供 | `denomination` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| plum_transfer.owner | plum_transfer | 1 | 3 | STRING | REQUIRED | 未提供 | 所有者 <br>INFERRED |
| plum_transfer.recipient | plum_transfer | 1 | 4 | STRING | NULLABLE | 未提供 | 接收方 <br>INFERRED |
| put_block | — | 0 | 17 | RECORD | NULLABLE | 未提供 | put · 区块（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| put_block.height | put_block | 1 | 2 | INTEGER | REQUIRED | 未提供 | 高度 <br>INFERRED |
| put_block.roots | put_block | 1 | 3 | RECORD | REPEATED | 未提供 | `roots` 字段（RECORD，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| put_block.roots.name | put_block.roots | 2 | 1 | STRING | REQUIRED | 未提供 | 名称 <br>INFERRED |
| put_block.roots.value | put_block.roots | 2 | 2 | STRING | REQUIRED | 未提供 | 值 <br>INFERRED |
| put_block.sub_chain_address | put_block | 1 | 1 | STRING | NULLABLE | 未提供 | 子级 · 链 · 地址 <br>INFERRED |
| put_poll_result | — | 0 | 41 | RECORD | NULLABLE | 未提供 | put · poll · 结果（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| put_poll_result.candidates | put_poll_result | 1 | 2 | RECORD | REPEATED | 未提供 | `candidates` 字段（RECORD，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| put_poll_result.candidates.address | put_poll_result.candidates | 2 | 1 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| put_poll_result.candidates.pub_key | put_poll_result.candidates | 2 | 3 | STRING | NULLABLE | 未提供 | pub · 键（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| put_poll_result.candidates.reward_address | put_poll_result.candidates | 2 | 4 | STRING | NULLABLE | 未提供 | 奖励 · 地址 <br>INFERRED |
| put_poll_result.candidates.votes | put_poll_result.candidates | 2 | 2 | STRING | REQUIRED | 未提供 | 投票 <br>INFERRED |
| put_poll_result.height | put_poll_result | 1 | 1 | INTEGER | REQUIRED | 未提供 | 高度 <br>INFERRED |
| sender | — | 0 | 5 | STRING | REQUIRED | 未提供 | 发送方 <br>INFERRED |
| settle_deposit | — | 0 | 19 | RECORD | NULLABLE | 未提供 | settle · 存入（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| settle_deposit.amount | settle_deposit | 1 | 1 | NUMERIC | REQUIRED | 未提供 | 金额 <br>INFERRED |
| settle_deposit.index | settle_deposit | 1 | 3 | INTEGER | REQUIRED | 未提供 | 索引 <br>INFERRED |
| settle_deposit.recipient | settle_deposit | 1 | 2 | STRING | NULLABLE | 未提供 | 接收方 <br>INFERRED |
| stake_add_deposit | — | 0 | 35 | RECORD | NULLABLE | 未提供 | 质押 · add · 存入（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| stake_add_deposit.amount | stake_add_deposit | 1 | 2 | NUMERIC | REQUIRED | 未提供 | 金额 <br>INFERRED |
| stake_add_deposit.bucket_index | stake_add_deposit | 1 | 1 | INTEGER | REQUIRED | 未提供 | 桶 · 索引 <br>INFERRED |
| stake_add_deposit.payload | stake_add_deposit | 1 | 3 | BYTES | NULLABLE | 未提供 | 载荷 <br>INFERRED |
| stake_change_candidate | — | 0 | 37 | RECORD | NULLABLE | 未提供 | 质押 · 变动 · 候选 <br>INFERRED |
| stake_change_candidate.bucket_index | stake_change_candidate | 1 | 1 | INTEGER | REQUIRED | 未提供 | 桶 · 索引 <br>INFERRED |
| stake_change_candidate.candidate_name | stake_change_candidate | 1 | 2 | STRING | REQUIRED | 未提供 | 候选 · 名称 <br>INFERRED |
| stake_change_candidate.payload | stake_change_candidate | 1 | 3 | BYTES | NULLABLE | 未提供 | 载荷 <br>INFERRED |
| stake_create | — | 0 | 32 | RECORD | NULLABLE | 未提供 | 质押 · create（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| stake_create.auto_stake | stake_create | 1 | 4 | BOOLEAN | REQUIRED | 未提供 | 自动 · 质押 <br>INFERRED |
| stake_create.candidate_name | stake_create | 1 | 1 | STRING | REQUIRED | 未提供 | 候选 · 名称 <br>INFERRED |
| stake_create.payload | stake_create | 1 | 5 | BYTES | NULLABLE | 未提供 | 载荷 <br>INFERRED |
| stake_create.staked_amount | stake_create | 1 | 2 | NUMERIC | REQUIRED | 未提供 | 已质押 · 金额 <br>INFERRED |
| stake_create.staked_duration | stake_create | 1 | 3 | INTEGER | REQUIRED | 未提供 | 已质押 · 持续时长 <br>INFERRED |
| stake_restake | — | 0 | 36 | RECORD | NULLABLE | 未提供 | 质押 · restake（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| stake_restake.auto_stake | stake_restake | 1 | 3 | BOOLEAN | REQUIRED | 未提供 | 自动 · 质押 <br>INFERRED |
| stake_restake.bucket_index | stake_restake | 1 | 1 | INTEGER | REQUIRED | 未提供 | 桶 · 索引 <br>INFERRED |
| stake_restake.payload | stake_restake | 1 | 4 | BYTES | NULLABLE | 未提供 | 载荷 <br>INFERRED |
| stake_restake.staked_duration | stake_restake | 1 | 2 | INTEGER | REQUIRED | 未提供 | 已质押 · 持续时长 <br>INFERRED |
| stake_transfer_ownership | — | 0 | 38 | RECORD | NULLABLE | 未提供 | 质押 · 转账 · ownership（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| stake_transfer_ownership.bucket_index | stake_transfer_ownership | 1 | 1 | INTEGER | REQUIRED | 未提供 | 桶 · 索引 <br>INFERRED |
| stake_transfer_ownership.payload | stake_transfer_ownership | 1 | 3 | BYTES | NULLABLE | 未提供 | 载荷 <br>INFERRED |
| stake_transfer_ownership.voter_address | stake_transfer_ownership | 1 | 2 | STRING | NULLABLE | 未提供 | voter · 地址（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| stake_unstake | — | 0 | 33 | RECORD | NULLABLE | 未提供 | 质押 · unstake（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| stake_unstake.bucket_index | stake_unstake | 1 | 1 | INTEGER | REQUIRED | 未提供 | 桶 · 索引 <br>INFERRED |
| stake_unstake.payload | stake_unstake | 1 | 2 | BYTES | NULLABLE | 未提供 | 载荷 <br>INFERRED |
| stake_withdraw | — | 0 | 34 | RECORD | NULLABLE | 未提供 | 质押 · withdraw（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| stake_withdraw.bucket_index | stake_withdraw | 1 | 1 | INTEGER | REQUIRED | 未提供 | 桶 · 索引 <br>INFERRED |
| stake_withdraw.payload | stake_withdraw | 1 | 2 | BYTES | NULLABLE | 未提供 | 载荷 <br>INFERRED |
| start_sub_chain | — | 0 | 15 | RECORD | NULLABLE | 未提供 | start · 子级 · 链（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| start_sub_chain.chain_id | start_sub_chain | 1 | 1 | INTEGER | REQUIRED | 未提供 | 链 · 标识 <br>INFERRED |
| start_sub_chain.operation_deposit | start_sub_chain | 1 | 3 | STRING | REQUIRED | 未提供 | 操作 · 存入 <br>INFERRED |
| start_sub_chain.parent_height_offset | start_sub_chain | 1 | 5 | STRING | REQUIRED | 未提供 | 父级 · 高度 · offset（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| start_sub_chain.security_deposit | start_sub_chain | 1 | 2 | STRING | REQUIRED | 未提供 | security · 存入（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| start_sub_chain.start_height | start_sub_chain | 1 | 4 | STRING | REQUIRED | 未提供 | start · 高度（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| status | — | 0 | 6 | INTEGER | REQUIRED | 未提供 | 状态码 <br>INFERRED |
| stop_sub_chain | — | 0 | 16 | RECORD | NULLABLE | 未提供 | stop · 子级 · 链（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| stop_sub_chain.chain_id | stop_sub_chain | 1 | 1 | INTEGER | REQUIRED | 未提供 | 链 · 标识 <br>INFERRED |
| stop_sub_chain.stop_height | stop_sub_chain | 1 | 2 | INTEGER | REQUIRED | 未提供 | stop · 高度（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| stop_sub_chain.sub_chain_address | stop_sub_chain | 1 | 3 | STRING | NULLABLE | 未提供 | 子级 · 链 · 地址 <br>INFERRED |
| terminate_plum_chain | — | 0 | 20 | RECORD | NULLABLE | 未提供 | terminate · plum · 链（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| terminate_plum_chain.sub_chain_address | terminate_plum_chain | 1 | 1 | STRING | NULLABLE | 未提供 | 子级 · 链 · 地址 <br>INFERRED |
| timestamp | — | 0 | 9 | TIMESTAMP | REQUIRED | 未提供 | 时间戳 <br>INFERRED |
| transfer | — | 0 | 13 | RECORD | NULLABLE | 未提供 | 转账 <br>INFERRED |
| transfer.amount | transfer | 1 | 1 | NUMERIC | REQUIRED | 未提供 | 金额 <br>INFERRED |
| transfer.payload | transfer | 1 | 3 | STRING | NULLABLE | 未提供 | 载荷 <br>INFERRED |
| transfer.recipient | transfer | 1 | 2 | STRING | NULLABLE | 未提供 | 接收方 <br>INFERRED |
| version | — | 0 | 1 | INTEGER | REQUIRED | 未提供 | 版本 <br>INFERRED |

#### blocks

<!-- atlas-table "bigquery-public-data.crypto_iotex.blocks" -->

`TABLE` · 粒度 区块（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| delta_state_digest | — | 0 | 8 | BYTES | REQUIRED | 未提供 | delta · 状态 · 摘要（BYTES）；部分术语和业务口径待核验。 <br>INFERRED |
| hash | — | 0 | 3 | STRING | REQUIRED | 未提供 | 哈希值 <br>INFERRED |
| height | — | 0 | 2 | INTEGER | REQUIRED | 未提供 | 高度 <br>INFERRED |
| number_of_actions | — | 0 | 11 | INTEGER | REQUIRED | 未提供 | 编号 · 的 · actions（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| prev_block_hash | — | 0 | 5 | STRING | REQUIRED | 未提供 | 前一项 · 区块 · 哈希值 <br>INFERRED |
| producer | — | 0 | 9 | STRING | REQUIRED | 未提供 | `producer` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| receipt_root | — | 0 | 7 | BYTES | REQUIRED | 未提供 | 回执 · 根 <br>INFERRED |
| signature | — | 0 | 10 | BYTES | REQUIRED | 未提供 | 签名 <br>INFERRED |
| timestamp | — | 0 | 4 | TIMESTAMP | REQUIRED | 未提供 | 时间戳 <br>INFERRED |
| tx_root | — | 0 | 6 | BYTES | REQUIRED | 未提供 | 交易 · 根 <br>INFERRED |
| version | — | 0 | 1 | INTEGER | REQUIRED | 未提供 | 版本 <br>INFERRED |

#### errors

<!-- atlas-table "bigquery-public-data.crypto_iotex.errors" -->

`TABLE` · 粒度 处理异常条目（按表名语义推定，未验证唯一键）。

原始表说明 IoTeX ETL Streaming Errors。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| errors | — | 0 | 2 | STRING | NULLABLE | Insert errors serialized to json string | `errors` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| tableRow | — | 0 | 1 | STRING | NULLABLE | Failed TableRow serialized to json string | `tableRow` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |

#### initial_balances

<!-- atlas-table "bigquery-public-data.crypto_iotex.initial_balances" -->

`TABLE` · 粒度 包含 address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 1 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| balance | — | 0 | 2 | NUMERIC | NULLABLE | 未提供 | 余额 <br>INFERRED |

#### logs

<!-- atlas-table "bigquery-public-data.crypto_iotex.logs" -->

`TABLE` · 粒度 日志条目（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| action_hash | — | 0 | 3 | STRING | REQUIRED | 未提供 | 动作 · 哈希值 <br>INFERRED |
| contract_address | — | 0 | 4 | STRING | REQUIRED | 未提供 | 合约 · 地址 <br>INFERRED |
| data | — | 0 | 6 | BYTES | NULLABLE | 未提供 | 数据 <br>INFERRED |
| height | — | 0 | 1 | INTEGER | REQUIRED | 未提供 | 高度 <br>INFERRED |
| index | — | 0 | 7 | INTEGER | REQUIRED | 未提供 | 索引 <br>INFERRED |
| timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | 未提供 | 时间戳 <br>INFERRED |
| topics | — | 0 | 5 | BYTES | REPEATED | 未提供 | 主题 <br>INFERRED |

#### transaction_logs

<!-- atlas-table "bigquery-public-data.crypto_iotex.transaction_logs" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| action_hash | — | 0 | 4 | STRING | REQUIRED | 未提供 | 动作 · 哈希值 <br>INFERRED |
| amount | — | 0 | 7 | NUMERIC | REQUIRED | 未提供 | 金额 <br>INFERRED |
| height | — | 0 | 2 | INTEGER | REQUIRED | 未提供 | 高度 <br>INFERRED |
| index | — | 0 | 5 | INTEGER | REQUIRED | 未提供 | 索引 <br>INFERRED |
| recipient | — | 0 | 9 | STRING | NULLABLE | 未提供 | 接收方 <br>INFERRED |
| sender | — | 0 | 8 | STRING | NULLABLE | 未提供 | 发送方 <br>INFERRED |
| timestamp | — | 0 | 3 | TIMESTAMP | REQUIRED | 未提供 | 时间戳 <br>INFERRED |
| topic | — | 0 | 6 | STRING | NULLABLE | 未提供 | 主题 <br>INFERRED |
| transaction_log_type | — | 0 | 1 | INTEGER | REQUIRED | 未提供 | 交易 · 日志 · 类型 <br>INFERRED |

### public-data-finance.crypto_iotex

<!-- atlas-dataset public-data-finance.crypto_iotex 6 72 176 -->

**Mainnet / mainnet** · THIRD_PARTY · STALE_METADATA_365D · ACCESSIBLE

采集于 2026-11-26T11:46:58+00:00。位置 US。覆盖范围 —。

用途与来源说明 —。 [发现来源](https://raw.githubusercontent.com/blockchain-etl/public-datasets/master/README.md)

分类依据 数据集标识与链名称映射；Atlas 架构分类；侧链或执行子网按已采集范围标注；最近一张表的 API 最后修改时间超过 365 天；仅为元数据静默信号；公开目录上下文与数据集命名；未单列网络的链历史数据默认主网；项目所有者与发现来源。

[逻辑 ER 图源](../../diagrams/er/public-data-finance.crypto_iotex.mmd) · 已采集 6 表、176 字段路径。

#### actions

<!-- atlas-table "public-data-finance.crypto_iotex.actions" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| action_type | — | 0 | 12 | STRING | REQUIRED | 未提供 | 动作 · 类型 <br>INFERRED |
| candidate_register | — | 0 | 39 | RECORD | NULLABLE | 未提供 | 候选 · register（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| candidate_register.auto_stake | candidate_register | 1 | 6 | BOOLEAN | REQUIRED | 未提供 | 自动 · 质押 <br>INFERRED |
| candidate_register.name | candidate_register | 1 | 1 | STRING | REQUIRED | 未提供 | 名称 <br>INFERRED |
| candidate_register.operator_address | candidate_register | 1 | 2 | STRING | NULLABLE | 未提供 | 运营者 · 地址 <br>INFERRED |
| candidate_register.owner_address | candidate_register | 1 | 7 | STRING | NULLABLE | 未提供 | 所有者地址 <br>INFERRED |
| candidate_register.payload | candidate_register | 1 | 8 | BYTES | NULLABLE | 未提供 | 载荷 <br>INFERRED |
| candidate_register.reward_address | candidate_register | 1 | 3 | STRING | NULLABLE | 未提供 | 奖励 · 地址 <br>INFERRED |
| candidate_register.staked_amount | candidate_register | 1 | 4 | NUMERIC | REQUIRED | 未提供 | 已质押 · 金额 <br>INFERRED |
| candidate_register.staked_duration | candidate_register | 1 | 5 | INTEGER | REQUIRED | 未提供 | 已质押 · 持续时长 <br>INFERRED |
| candidate_update | — | 0 | 40 | RECORD | NULLABLE | 未提供 | 候选 · update（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| candidate_update.name | candidate_update | 1 | 1 | STRING | REQUIRED | 未提供 | 名称 <br>INFERRED |
| candidate_update.operator_address | candidate_update | 1 | 2 | STRING | NULLABLE | 未提供 | 运营者 · 地址 <br>INFERRED |
| candidate_update.reward_address | candidate_update | 1 | 3 | STRING | NULLABLE | 未提供 | 奖励 · 地址 <br>INFERRED |
| claim_from_rewarding_fund | — | 0 | 30 | RECORD | NULLABLE | 未提供 | 申领 · 发出方 · rewarding · fund（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| claim_from_rewarding_fund.amount | claim_from_rewarding_fund | 1 | 1 | NUMERIC | REQUIRED | 未提供 | 金额 <br>INFERRED |
| claim_from_rewarding_fund.data | claim_from_rewarding_fund | 1 | 2 | BYTES | NULLABLE | 未提供 | 数据 <br>INFERRED |
| contract_address | — | 0 | 11 | STRING | NULLABLE | 未提供 | 合约 · 地址 <br>INFERRED |
| create_deposit | — | 0 | 18 | RECORD | NULLABLE | 未提供 | create · 存入（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| create_deposit.amount | create_deposit | 1 | 2 | NUMERIC | REQUIRED | 未提供 | 金额 <br>INFERRED |
| create_deposit.chain_id | create_deposit | 1 | 1 | INTEGER | REQUIRED | 未提供 | 链 · 标识 <br>INFERRED |
| create_deposit.recipient | create_deposit | 1 | 3 | STRING | NULLABLE | 未提供 | 接收方 <br>INFERRED |
| deposit_to_rewarding_fund | — | 0 | 29 | RECORD | NULLABLE | 未提供 | 存入 · 接收方 · rewarding · fund（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| deposit_to_rewarding_fund.amount | deposit_to_rewarding_fund | 1 | 1 | NUMERIC | REQUIRED | 未提供 | 金额 <br>INFERRED |
| deposit_to_rewarding_fund.data | deposit_to_rewarding_fund | 1 | 2 | BYTES | NULLABLE | 未提供 | 数据 <br>INFERRED |
| execution | — | 0 | 14 | RECORD | NULLABLE | 未提供 | 执行 <br>INFERRED |
| execution.amount | execution | 1 | 1 | NUMERIC | REQUIRED | 未提供 | 金额 <br>INFERRED |
| execution.contract | execution | 1 | 2 | STRING | REQUIRED | 未提供 | 合约 <br>INFERRED |
| execution.data | execution | 1 | 3 | BYTES | NULLABLE | 未提供 | 数据 <br>INFERRED |
| gas_consumed | — | 0 | 10 | NUMERIC | REQUIRED | 未提供 | Gas · 消耗 <br>INFERRED |
| gas_limit | — | 0 | 3 | NUMERIC | REQUIRED | 未提供 | Gas · 上限 <br>INFERRED |
| gas_price | — | 0 | 4 | NUMERIC | REQUIRED | 未提供 | Gas 单价 <br>INFERRED |
| grant_reward | — | 0 | 31 | RECORD | NULLABLE | 未提供 | grant · 奖励（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| grant_reward.height | grant_reward | 1 | 2 | INTEGER | REQUIRED | 未提供 | 高度 <br>INFERRED |
| grant_reward.type | grant_reward | 1 | 1 | INTEGER | REQUIRED | 未提供 | 类型 <br>INFERRED |
| hash | — | 0 | 8 | STRING | REQUIRED | 未提供 | 哈希值 <br>INFERRED |
| height | — | 0 | 7 | INTEGER | REQUIRED | 未提供 | 高度 <br>INFERRED |
| nonce | — | 0 | 2 | INTEGER | REQUIRED | 未提供 | 随机数或序号 <br>INFERRED |
| plum_challenge_exit | — | 0 | 24 | RECORD | NULLABLE | 未提供 | plum · 挑战 · 退出（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| plum_challenge_exit.challenge_transfer | plum_challenge_exit | 1 | 3 | STRING | REQUIRED | 未提供 | 挑战 · 转账 <br>INFERRED |
| plum_challenge_exit.challenge_transfer_block_height | plum_challenge_exit | 1 | 5 | INTEGER | REQUIRED | 未提供 | 挑战 · 转账 · 区块 · 高度 <br>INFERRED |
| plum_challenge_exit.challenge_transfer_block_proof | plum_challenge_exit | 1 | 4 | STRING | REQUIRED | 未提供 | 挑战 · 转账 · 区块 · 证明 <br>INFERRED |
| plum_challenge_exit.coin_id | plum_challenge_exit | 1 | 2 | INTEGER | REQUIRED | 未提供 | 币 · 标识 <br>INFERRED |
| plum_challenge_exit.sub_chain_address | plum_challenge_exit | 1 | 1 | STRING | NULLABLE | 未提供 | 子级 · 链 · 地址 <br>INFERRED |
| plum_create_deposit | — | 0 | 22 | RECORD | NULLABLE | 未提供 | plum · create · 存入（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| plum_create_deposit.amount | plum_create_deposit | 1 | 2 | NUMERIC | REQUIRED | 未提供 | 金额 <br>INFERRED |
| plum_create_deposit.recipient | plum_create_deposit | 1 | 3 | STRING | NULLABLE | 未提供 | 接收方 <br>INFERRED |
| plum_create_deposit.sub_chain_address | plum_create_deposit | 1 | 1 | STRING | NULLABLE | 未提供 | 子级 · 链 · 地址 <br>INFERRED |
| plum_finalize_exit | — | 0 | 26 | RECORD | NULLABLE | 未提供 | plum · finalize · 退出（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| plum_finalize_exit.coin_id | plum_finalize_exit | 1 | 2 | INTEGER | REQUIRED | 未提供 | 币 · 标识 <br>INFERRED |
| plum_finalize_exit.sub_chain_address | plum_finalize_exit | 1 | 1 | STRING | NULLABLE | 未提供 | 子级 · 链 · 地址 <br>INFERRED |
| plum_put_block | — | 0 | 21 | RECORD | NULLABLE | 未提供 | plum · put · 区块（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| plum_put_block.height | plum_put_block | 1 | 2 | INTEGER | REQUIRED | 未提供 | 高度 <br>INFERRED |
| plum_put_block.roots | plum_put_block | 1 | 3 | RECORD | REPEATED | 未提供 | `roots` 字段（RECORD，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| plum_put_block.roots.name | plum_put_block.roots | 2 | 1 | STRING | REQUIRED | 未提供 | 名称 <br>INFERRED |
| plum_put_block.roots.value | plum_put_block.roots | 2 | 2 | STRING | REQUIRED | 未提供 | 值 <br>INFERRED |
| plum_put_block.sub_chain_address | plum_put_block | 1 | 1 | STRING | NULLABLE | 未提供 | 子级 · 链 · 地址 <br>INFERRED |
| plum_response_challenge_exit | — | 0 | 25 | RECORD | NULLABLE | 未提供 | plum · response · 挑战 · 退出（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| plum_response_challenge_exit.challenge_transfer | plum_response_challenge_exit | 1 | 3 | STRING | REQUIRED | 未提供 | 挑战 · 转账 <br>INFERRED |
| plum_response_challenge_exit.coin_id | plum_response_challenge_exit | 1 | 2 | INTEGER | REQUIRED | 未提供 | 币 · 标识 <br>INFERRED |
| plum_response_challenge_exit.previous_transfer_block_height | plum_response_challenge_exit | 1 | 6 | INTEGER | REQUIRED | 未提供 | 前一项 · 转账 · 区块 · 高度 <br>INFERRED |
| plum_response_challenge_exit.response_transfer | plum_response_challenge_exit | 1 | 4 | STRING | REQUIRED | 未提供 | response · 转账（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| plum_response_challenge_exit.response_transfer_block_proof | plum_response_challenge_exit | 1 | 5 | STRING | REQUIRED | 未提供 | response · 转账 · 区块 · 证明（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| plum_response_challenge_exit.sub_chain_address | plum_response_challenge_exit | 1 | 1 | STRING | NULLABLE | 未提供 | 子级 · 链 · 地址 <br>INFERRED |
| plum_settle_deposit | — | 0 | 27 | RECORD | NULLABLE | 未提供 | plum · settle · 存入（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| plum_settle_deposit.coin_id | plum_settle_deposit | 1 | 1 | INTEGER | REQUIRED | 未提供 | 币 · 标识 <br>INFERRED |
| plum_start_exit | — | 0 | 23 | RECORD | NULLABLE | 未提供 | plum · start · 退出（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| plum_start_exit.exit_transfer | plum_start_exit | 1 | 5 | INTEGER | REQUIRED | 未提供 | 退出 · 转账 <br>INFERRED |
| plum_start_exit.exit_transfer_block_height | plum_start_exit | 1 | 7 | INTEGER | REQUIRED | 未提供 | 退出 · 转账 · 区块 · 高度 <br>INFERRED |
| plum_start_exit.exit_transfer_block_proof | plum_start_exit | 1 | 6 | STRING | REQUIRED | 未提供 | 退出 · 转账 · 区块 · 证明 <br>INFERRED |
| plum_start_exit.previous_transfer | plum_start_exit | 1 | 2 | STRING | REQUIRED | 未提供 | 前一项 · 转账 <br>INFERRED |
| plum_start_exit.previous_transfer_block_height | plum_start_exit | 1 | 4 | INTEGER | REQUIRED | 未提供 | 前一项 · 转账 · 区块 · 高度 <br>INFERRED |
| plum_start_exit.previous_transfer_block_proof | plum_start_exit | 1 | 3 | STRING | REQUIRED | 未提供 | 前一项 · 转账 · 区块 · 证明 <br>INFERRED |
| plum_start_exit.sub_chain_address | plum_start_exit | 1 | 1 | STRING | NULLABLE | 未提供 | 子级 · 链 · 地址 <br>INFERRED |
| plum_transfer | — | 0 | 28 | RECORD | NULLABLE | 未提供 | plum · 转账（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| plum_transfer.coin_id | plum_transfer | 1 | 1 | INTEGER | REQUIRED | 未提供 | 币 · 标识 <br>INFERRED |
| plum_transfer.denomination | plum_transfer | 1 | 2 | STRING | REQUIRED | 未提供 | `denomination` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| plum_transfer.owner | plum_transfer | 1 | 3 | STRING | REQUIRED | 未提供 | 所有者 <br>INFERRED |
| plum_transfer.recipient | plum_transfer | 1 | 4 | STRING | NULLABLE | 未提供 | 接收方 <br>INFERRED |
| put_block | — | 0 | 17 | RECORD | NULLABLE | 未提供 | put · 区块（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| put_block.height | put_block | 1 | 2 | INTEGER | REQUIRED | 未提供 | 高度 <br>INFERRED |
| put_block.roots | put_block | 1 | 3 | RECORD | REPEATED | 未提供 | `roots` 字段（RECORD，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| put_block.roots.name | put_block.roots | 2 | 1 | STRING | REQUIRED | 未提供 | 名称 <br>INFERRED |
| put_block.roots.value | put_block.roots | 2 | 2 | STRING | REQUIRED | 未提供 | 值 <br>INFERRED |
| put_block.sub_chain_address | put_block | 1 | 1 | STRING | NULLABLE | 未提供 | 子级 · 链 · 地址 <br>INFERRED |
| put_poll_result | — | 0 | 41 | RECORD | NULLABLE | 未提供 | put · poll · 结果（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| put_poll_result.candidates | put_poll_result | 1 | 2 | RECORD | REPEATED | 未提供 | `candidates` 字段（RECORD，可重复）；中文业务含义待核验。 <br>UNKNOWN |
| put_poll_result.candidates.address | put_poll_result.candidates | 2 | 1 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| put_poll_result.candidates.pub_key | put_poll_result.candidates | 2 | 3 | STRING | NULLABLE | 未提供 | pub · 键（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| put_poll_result.candidates.reward_address | put_poll_result.candidates | 2 | 4 | STRING | NULLABLE | 未提供 | 奖励 · 地址 <br>INFERRED |
| put_poll_result.candidates.votes | put_poll_result.candidates | 2 | 2 | STRING | REQUIRED | 未提供 | 投票 <br>INFERRED |
| put_poll_result.height | put_poll_result | 1 | 1 | INTEGER | REQUIRED | 未提供 | 高度 <br>INFERRED |
| sender | — | 0 | 5 | STRING | REQUIRED | 未提供 | 发送方 <br>INFERRED |
| settle_deposit | — | 0 | 19 | RECORD | NULLABLE | 未提供 | settle · 存入（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| settle_deposit.amount | settle_deposit | 1 | 1 | NUMERIC | REQUIRED | 未提供 | 金额 <br>INFERRED |
| settle_deposit.index | settle_deposit | 1 | 3 | INTEGER | REQUIRED | 未提供 | 索引 <br>INFERRED |
| settle_deposit.recipient | settle_deposit | 1 | 2 | STRING | NULLABLE | 未提供 | 接收方 <br>INFERRED |
| stake_add_deposit | — | 0 | 35 | RECORD | NULLABLE | 未提供 | 质押 · add · 存入（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| stake_add_deposit.amount | stake_add_deposit | 1 | 2 | NUMERIC | REQUIRED | 未提供 | 金额 <br>INFERRED |
| stake_add_deposit.bucket_index | stake_add_deposit | 1 | 1 | INTEGER | REQUIRED | 未提供 | 桶 · 索引 <br>INFERRED |
| stake_add_deposit.payload | stake_add_deposit | 1 | 3 | BYTES | NULLABLE | 未提供 | 载荷 <br>INFERRED |
| stake_change_candidate | — | 0 | 37 | RECORD | NULLABLE | 未提供 | 质押 · 变动 · 候选 <br>INFERRED |
| stake_change_candidate.bucket_index | stake_change_candidate | 1 | 1 | INTEGER | REQUIRED | 未提供 | 桶 · 索引 <br>INFERRED |
| stake_change_candidate.candidate_name | stake_change_candidate | 1 | 2 | STRING | REQUIRED | 未提供 | 候选 · 名称 <br>INFERRED |
| stake_change_candidate.payload | stake_change_candidate | 1 | 3 | BYTES | NULLABLE | 未提供 | 载荷 <br>INFERRED |
| stake_create | — | 0 | 32 | RECORD | NULLABLE | 未提供 | 质押 · create（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| stake_create.auto_stake | stake_create | 1 | 4 | BOOLEAN | REQUIRED | 未提供 | 自动 · 质押 <br>INFERRED |
| stake_create.candidate_name | stake_create | 1 | 1 | STRING | REQUIRED | 未提供 | 候选 · 名称 <br>INFERRED |
| stake_create.payload | stake_create | 1 | 5 | BYTES | NULLABLE | 未提供 | 载荷 <br>INFERRED |
| stake_create.staked_amount | stake_create | 1 | 2 | NUMERIC | REQUIRED | 未提供 | 已质押 · 金额 <br>INFERRED |
| stake_create.staked_duration | stake_create | 1 | 3 | INTEGER | REQUIRED | 未提供 | 已质押 · 持续时长 <br>INFERRED |
| stake_restake | — | 0 | 36 | RECORD | NULLABLE | 未提供 | 质押 · restake（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| stake_restake.auto_stake | stake_restake | 1 | 3 | BOOLEAN | REQUIRED | 未提供 | 自动 · 质押 <br>INFERRED |
| stake_restake.bucket_index | stake_restake | 1 | 1 | INTEGER | REQUIRED | 未提供 | 桶 · 索引 <br>INFERRED |
| stake_restake.payload | stake_restake | 1 | 4 | BYTES | NULLABLE | 未提供 | 载荷 <br>INFERRED |
| stake_restake.staked_duration | stake_restake | 1 | 2 | INTEGER | REQUIRED | 未提供 | 已质押 · 持续时长 <br>INFERRED |
| stake_transfer_ownership | — | 0 | 38 | RECORD | NULLABLE | 未提供 | 质押 · 转账 · ownership（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| stake_transfer_ownership.bucket_index | stake_transfer_ownership | 1 | 1 | INTEGER | REQUIRED | 未提供 | 桶 · 索引 <br>INFERRED |
| stake_transfer_ownership.payload | stake_transfer_ownership | 1 | 3 | BYTES | NULLABLE | 未提供 | 载荷 <br>INFERRED |
| stake_transfer_ownership.voter_address | stake_transfer_ownership | 1 | 2 | STRING | NULLABLE | 未提供 | voter · 地址（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| stake_unstake | — | 0 | 33 | RECORD | NULLABLE | 未提供 | 质押 · unstake（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| stake_unstake.bucket_index | stake_unstake | 1 | 1 | INTEGER | REQUIRED | 未提供 | 桶 · 索引 <br>INFERRED |
| stake_unstake.payload | stake_unstake | 1 | 2 | BYTES | NULLABLE | 未提供 | 载荷 <br>INFERRED |
| stake_withdraw | — | 0 | 34 | RECORD | NULLABLE | 未提供 | 质押 · withdraw（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| stake_withdraw.bucket_index | stake_withdraw | 1 | 1 | INTEGER | REQUIRED | 未提供 | 桶 · 索引 <br>INFERRED |
| stake_withdraw.payload | stake_withdraw | 1 | 2 | BYTES | NULLABLE | 未提供 | 载荷 <br>INFERRED |
| start_sub_chain | — | 0 | 15 | RECORD | NULLABLE | 未提供 | start · 子级 · 链（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| start_sub_chain.chain_id | start_sub_chain | 1 | 1 | INTEGER | REQUIRED | 未提供 | 链 · 标识 <br>INFERRED |
| start_sub_chain.operation_deposit | start_sub_chain | 1 | 3 | STRING | REQUIRED | 未提供 | 操作 · 存入 <br>INFERRED |
| start_sub_chain.parent_height_offset | start_sub_chain | 1 | 5 | STRING | REQUIRED | 未提供 | 父级 · 高度 · offset（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| start_sub_chain.security_deposit | start_sub_chain | 1 | 2 | STRING | REQUIRED | 未提供 | security · 存入（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| start_sub_chain.start_height | start_sub_chain | 1 | 4 | STRING | REQUIRED | 未提供 | start · 高度（STRING）；部分术语和业务口径待核验。 <br>INFERRED |
| status | — | 0 | 6 | INTEGER | REQUIRED | 未提供 | 状态码 <br>INFERRED |
| stop_sub_chain | — | 0 | 16 | RECORD | NULLABLE | 未提供 | stop · 子级 · 链（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| stop_sub_chain.chain_id | stop_sub_chain | 1 | 1 | INTEGER | REQUIRED | 未提供 | 链 · 标识 <br>INFERRED |
| stop_sub_chain.stop_height | stop_sub_chain | 1 | 2 | INTEGER | REQUIRED | 未提供 | stop · 高度（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| stop_sub_chain.sub_chain_address | stop_sub_chain | 1 | 3 | STRING | NULLABLE | 未提供 | 子级 · 链 · 地址 <br>INFERRED |
| terminate_plum_chain | — | 0 | 20 | RECORD | NULLABLE | 未提供 | terminate · plum · 链（RECORD）；部分术语和业务口径待核验。 <br>INFERRED |
| terminate_plum_chain.sub_chain_address | terminate_plum_chain | 1 | 1 | STRING | NULLABLE | 未提供 | 子级 · 链 · 地址 <br>INFERRED |
| timestamp | — | 0 | 9 | TIMESTAMP | REQUIRED | 未提供 | 时间戳 <br>INFERRED |
| transfer | — | 0 | 13 | RECORD | NULLABLE | 未提供 | 转账 <br>INFERRED |
| transfer.amount | transfer | 1 | 1 | NUMERIC | REQUIRED | 未提供 | 金额 <br>INFERRED |
| transfer.payload | transfer | 1 | 3 | STRING | NULLABLE | 未提供 | 载荷 <br>INFERRED |
| transfer.recipient | transfer | 1 | 2 | STRING | NULLABLE | 未提供 | 接收方 <br>INFERRED |
| version | — | 0 | 1 | INTEGER | REQUIRED | 未提供 | 版本 <br>INFERRED |

#### blocks

<!-- atlas-table "public-data-finance.crypto_iotex.blocks" -->

`TABLE` · 粒度 区块（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| delta_state_digest | — | 0 | 8 | BYTES | REQUIRED | 未提供 | delta · 状态 · 摘要（BYTES）；部分术语和业务口径待核验。 <br>INFERRED |
| hash | — | 0 | 3 | STRING | REQUIRED | 未提供 | 哈希值 <br>INFERRED |
| height | — | 0 | 2 | INTEGER | REQUIRED | 未提供 | 高度 <br>INFERRED |
| number_of_actions | — | 0 | 11 | INTEGER | REQUIRED | 未提供 | 编号 · 的 · actions（INTEGER）；部分术语和业务口径待核验。 <br>INFERRED |
| prev_block_hash | — | 0 | 5 | STRING | REQUIRED | 未提供 | 前一项 · 区块 · 哈希值 <br>INFERRED |
| producer | — | 0 | 9 | STRING | REQUIRED | 未提供 | `producer` 字段（STRING，单值）；中文业务含义待核验。 <br>UNKNOWN |
| receipt_root | — | 0 | 7 | BYTES | REQUIRED | 未提供 | 回执 · 根 <br>INFERRED |
| signature | — | 0 | 10 | BYTES | REQUIRED | 未提供 | 签名 <br>INFERRED |
| timestamp | — | 0 | 4 | TIMESTAMP | REQUIRED | 未提供 | 时间戳 <br>INFERRED |
| tx_root | — | 0 | 6 | BYTES | REQUIRED | 未提供 | 交易 · 根 <br>INFERRED |
| version | — | 0 | 1 | INTEGER | REQUIRED | 未提供 | 版本 <br>INFERRED |

#### errors

<!-- atlas-table "public-data-finance.crypto_iotex.errors" -->

`TABLE` · 粒度 处理异常条目（按表名语义推定，未验证唯一键）。

原始表说明 IoTeX ETL Streaming Errors。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| errors | — | 0 | 2 | STRING | NULLABLE | Insert errors serialized to json string | `errors` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |
| tableRow | — | 0 | 1 | STRING | NULLABLE | Failed TableRow serialized to json string | `tableRow` 字段（STRING，单值）；中文业务含义待核验。 <br>PUBLISHER_METADATA |

#### initial_balances

<!-- atlas-table "public-data-finance.crypto_iotex.initial_balances" -->

`TABLE` · 粒度 包含 address 的记录；业务粒度待核验（表的已采集顶层标识字段）。

原始表说明 —。

分区 — / — / —。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| address | — | 0 | 1 | STRING | NULLABLE | 未提供 | 地址 <br>INFERRED |
| balance | — | 0 | 2 | NUMERIC | NULLABLE | 未提供 | 余额 <br>INFERRED |

#### logs

<!-- atlas-table "public-data-finance.crypto_iotex.logs" -->

`TABLE` · 粒度 日志条目（按表名语义推定，未验证唯一键）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| action_hash | — | 0 | 3 | STRING | REQUIRED | 未提供 | 动作 · 哈希值 <br>INFERRED |
| contract_address | — | 0 | 4 | STRING | REQUIRED | 未提供 | 合约 · 地址 <br>INFERRED |
| data | — | 0 | 6 | BYTES | NULLABLE | 未提供 | 数据 <br>INFERRED |
| height | — | 0 | 1 | INTEGER | REQUIRED | 未提供 | 高度 <br>INFERRED |
| index | — | 0 | 7 | INTEGER | REQUIRED | 未提供 | 索引 <br>INFERRED |
| timestamp | — | 0 | 2 | TIMESTAMP | REQUIRED | 未提供 | 时间戳 <br>INFERRED |
| topics | — | 0 | 5 | BYTES | REPEATED | 未提供 | 主题 <br>INFERRED |

#### transaction_logs

<!-- atlas-table "public-data-finance.crypto_iotex.transaction_logs" -->

`TABLE` · 粒度 —（粒度待原始说明或业务验证）。

原始表说明 —。

分区 TIME_UNIT_COLUMN / timestamp / DAY。 分区过滤 —。 聚簇 —。

| 字段路径 | 父级路径 | 深度 | 位置 | API 类型 | 模式 | Google 原文 | 中文解释 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| action_hash | — | 0 | 4 | STRING | REQUIRED | 未提供 | 动作 · 哈希值 <br>INFERRED |
| amount | — | 0 | 7 | NUMERIC | REQUIRED | 未提供 | 金额 <br>INFERRED |
| height | — | 0 | 2 | INTEGER | REQUIRED | 未提供 | 高度 <br>INFERRED |
| index | — | 0 | 5 | INTEGER | REQUIRED | 未提供 | 索引 <br>INFERRED |
| recipient | — | 0 | 9 | STRING | NULLABLE | 未提供 | 接收方 <br>INFERRED |
| sender | — | 0 | 8 | STRING | NULLABLE | 未提供 | 发送方 <br>INFERRED |
| timestamp | — | 0 | 3 | TIMESTAMP | REQUIRED | 未提供 | 时间戳 <br>INFERRED |
| topic | — | 0 | 6 | STRING | NULLABLE | 未提供 | 主题 <br>INFERRED |
| transaction_log_type | — | 0 | 1 | INTEGER | REQUIRED | 未提供 | 交易 · 日志 · 类型 <br>INFERRED |

## 同链版本与跨链对照

- **bigquery-public-data.crypto_iotex** ↔ **public-data-finance.crypto_iotex**。仅左 —，仅右 —，同名结构有变 —，物理设计有变 —。

## 已知限制

中文说明为 Atlas 术语解释。业务含义待核验的字段保留 API 类型与模式。同名字段可能具有不同业务语义。逻辑关联未用链上数据验证唯一性、引用完整性或基数。
