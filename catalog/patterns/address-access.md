# 地址导向的访问入口

[模式目录](index.md)

## 设计目的

给按发送方、接收方或账户地址过滤的消费者独立路径。

## 取舍

- 优点。匹配常用过滤方向，避免每次组合两列条件。
- 代价。增加发布、治理和视图维护复杂度；可能重复扫描。
- 适用条件。地址查询比例高且很少跨全域。
- 不适用条件。主负载是区块时间聚合或地址角色定义不明确。

## 在其他数仓中的用法

元数据视图与底层聚簇是不同证据；先用真实负载评估。

## 快照证据

Google 文档描述地址优化入口，公开链接的 BigQuery 类型实测为 VIEW。不能由该链接断言物理聚簇。 [来源 1](https://docs.cloud.google.com/blockchain-analytics/docs/schema)

- `bigquery-public-data.goog_blockchain_ethereum_mainnet_us.transactions` · `object_type` `"VIEW"`；`to_address` `STRING/NULLABLE`。 [ODS](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.goog_blockchain_ethereum_mainnet_us/transactions.json)
- `bigquery-public-data.goog_blockchain_ethereum_mainnet_us.transactions_by_to_address` · `object_type` `"VIEW"`；`table_type` `"VIEW"`；`to_address` `STRING/NULLABLE`。 [ODS](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.goog_blockchain_ethereum_mainnet_us/transactions_by_to_address.json)
