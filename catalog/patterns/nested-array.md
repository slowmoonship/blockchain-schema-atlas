# ARRAY 与 STRUCT 嵌套

[模式目录](index.md)

## 设计目的

用同一行表达从属项与其局部层次。

## 取舍

- 优点。保留数组局部顺序、结构和父粒度。
- 代价。UNNEST 会改变分母，连续展开多个数组会引入乘积。
- 适用条件。从属项边界清楚并常随父记录读取。
- 不适用条件。子结构过大或独立增量更新是主要需求。

## 在其他数仓中的用法

保留数组索引以及父行标识，对多数组分别展开和对齐。

## 快照证据

Bitcoin 交易输入和输出为重复 RECORD；GoogleSQL 中可作为 ARRAY<STRUCT> 访问。 [来源 1](https://github.com/blockchain-etl/bitcoin-etl)

- `bigquery-public-data.crypto_bitcoin.transactions` · `object_type` `"VIEW"`；`inputs` `RECORD/REPEATED`；`outputs` `RECORD/REPEATED`；`inputs.spent_transaction_hash` `STRING/NULLABLE`。 [ODS](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_bitcoin/transactions.json)
