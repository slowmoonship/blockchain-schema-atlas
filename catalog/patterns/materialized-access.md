# 物化视图与加速访问

[模式目录](index.md)

## 设计目的

把已有热点子集或投影暴露为可重复利用的物化对象。

## 取舍

- 优点。减少重复计算并为常见消费视角提供固定接口。
- 代价。需管理刷新规则、存储及复杂查询限制。
- 适用条件。过滤或聚合可复用并有可接受的新鲜度窗口。
- 不适用条件。必须严格读实时源，或热点查询形态变化过快。

## 在其他数仓中的用法

对可见物化对象单列类型，不以命名证明加速或到账成本。

## 快照证据

Sui 按代币对象公开 sui_token_objects 物化对象，保留 object_id 与 version。

- `bigquery-public-data.crypto_sui_mainnet_us.sui_token_objects` · `object_type` `"MATERIALIZED_VIEW"`；`table_type` `"MATERIALIZED_VIEW"`；`object_id` `STRING/NULLABLE`；`version` `INTEGER/NULLABLE`。 [ODS](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_sui_mainnet_us/sui_token_objects.json)
- `bigquery-public-data.crypto_sui_mainnet_us.OBJECT` · `object_type` `"TABLE"`；`object_id` `STRING/REQUIRED`；`version` `INTEGER/REQUIRED`。 [ODS](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_sui_mainnet_us/OBJECT.json)

NEAR 按账户提供代币事件的物化访问入口，快照只证明对象存在与类型。

- `bigquery-public-data.crypto_near_mainnet_us.ft_events` · `object_type` `"TABLE"`。 [ODS](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_near_mainnet_us/ft_events.json)
- `bigquery-public-data.crypto_near_mainnet_us.ft_events_contracts_by_account` · `object_type` `"MATERIALIZED_VIEW"`；`table_type` `"MATERIALIZED_VIEW"`。 [ODS](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_near_mainnet_us/ft_events_contracts_by_account.json)
