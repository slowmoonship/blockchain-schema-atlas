# 状态与变更分层

[模式目录](index.md)

## 设计目的

将状态查询接口与引发变化的交易、操作或回执记录分别组织。

## 取舍

- 优点。既能读取某一状态，又能按因果路径与历史追踪。
- 代价。缺少起始快照或撤回语义时不能安全重放全部状态。
- 适用条件。存在版本、水位或账本顺序，并可声明采样覆盖。
- 不适用条件。只采稀疏状态却需要保证任意时点余额。

## 在其他数仓中的用法

为观测时间、事件时间、版本和删除标记分别建字段。

## 快照证据

NEAR accounts 与 account_changes 并存，后者暴露受影响账户和触发回执。 [来源 1](https://github.com/near/nearcore/blob/master/docs/RuntimeSpec/Receipts.md)

- `bigquery-public-data.crypto_near_mainnet_us.accounts` · `object_type` `"VIEW"`。 [ODS](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_near_mainnet_us/accounts.json)
- `bigquery-public-data.crypto_near_mainnet_us.account_changes` · `object_type` `"TABLE"`；`affected_account_id` `STRING/NULLABLE`；`caused_by_receipt_id` `STRING/NULLABLE`；`update_reason` `STRING/NULLABLE`。 [ODS](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_near_mainnet_us/account_changes.json)

Stellar 同时发布账户状态入口和操作历史。操作历史本身不等于可直接重放的完整状态差分。 [来源 1](https://developers.stellar.org/docs/data/analytics/hubble/analyst-guide)

- `crypto-stellar.crypto_stellar.accounts` · `object_type` `"TABLE"`；`ledger_sequence` `INTEGER/NULLABLE`；`deleted` `BOOLEAN/NULLABLE`。 [ODS](../../data/snapshots/2026-11-26-review/ods/tables/crypto-stellar.crypto_stellar/accounts.json)
- `crypto-stellar.crypto_stellar.history_operations` · `object_type` `"TABLE"`；`ledger_sequence` `INTEGER/NULLABLE`；`transaction_id` `INTEGER/NULLABLE`。 [ODS](../../data/snapshots/2026-11-26-review/ods/tables/crypto-stellar.crypto_stellar/history_operations.json)
