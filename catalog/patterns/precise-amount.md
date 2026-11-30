# 高精度金额与无损表示

[模式目录](index.md)

## 设计目的

同一金额保留无损十进制表示与便于 SQL 运算的数值列。

## 取舍

- 优点。支持精确对账，同时简化数值过滤和常用聚合。
- 代价。需要声明取舍、单位和数值列超范围处理；不可用字符串排序替代数值排序。
- 适用条件。原生计量可能超过通用整数精度，或同时服务分析和对账。
- 不适用条件。所有值已被类型无损覆盖且只有一个消费规范。

## 在其他数仓中的用法

金额按资产及最小单位存储，保留 lossless 字段，明确近似列可用区间。

## 快照证据

Ethereum transactions 同时披露 value 为 BIGNUMERIC、value_lossless 为 STRING，API 描述单位为 Wei。 [来源 1](https://docs.cloud.google.com/blockchain-analytics/docs/dataset-ethereum)

- `bigquery-public-data.goog_blockchain_ethereum_mainnet_us.transactions` · `object_type` `"VIEW"`；`value` `BIGNUMERIC/NULLABLE`；`value_lossless` `STRING/NULLABLE`。 [ODS](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.goog_blockchain_ethereum_mainnet_us/transactions.json)
