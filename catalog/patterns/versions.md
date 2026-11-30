# 并行版本与访问兼容

[模式目录](index.md)

## 设计目的

保留新旧契约并明确切换时点及可见变化。

## 取舍

- 优点。允许回放、迁移与版本差异检查。
- 代价。派生历史对象与重叠版本会重复计数。
- 适用条件。有可信迁移映射和代码/数据版本发布计划。
- 不适用条件。消费者无法固定版本且访问入口完全同名。

## 在其他数仓中的用法

将粒度、物理布局、字段和数据窗口迁移分开验收。

## 快照证据

Stellar history_operations 与 v2 字段列表相近，但实测时间分区字段不同。 [来源 1](https://developers.stellar.org/docs/data/analytics/hubble/analyst-guide)

- `crypto-stellar.crypto_stellar.history_operations` · `object_type` `"TABLE"`；`partition_field` `"batch_run_date"`；`transaction_id` `INTEGER/NULLABLE`。 [ODS](../../data/snapshots/2026-11-26-review/ods/tables/crypto-stellar.crypto_stellar/history_operations.json)
- `crypto-stellar.crypto_stellar.history_operations_v2` · `object_type` `"TABLE"`；`partition_field` `"closed_at"`；`transaction_id` `INTEGER/NULLABLE`。 [ODS](../../data/snapshots/2026-11-26-review/ods/tables/crypto-stellar.crypto_stellar/history_operations_v2.json)

Sui MOVE_CALL 拥有 cmd_idx，旧表在本快照仍可见，当前入口类型为 CLONE。 [来源 1](https://docs.sui.io/develop/sui-architecture/object-model)

- `bigquery-public-data.crypto_sui_mainnet_us.MOVE_CALL` · `object_type` `"CLONE"`；`table_type` `"CLONE"`；`cmd_idx` `INTEGER/NULLABLE`。 [ODS](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_sui_mainnet_us/MOVE_CALL.json)
- `bigquery-public-data.crypto_sui_mainnet_us.MOVE_CALL_OLD` · `object_type` `"TABLE"`；`transaction_digest` `STRING/REQUIRED`。 [ODS](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_sui_mainnet_us/MOVE_CALL_OLD.json)
