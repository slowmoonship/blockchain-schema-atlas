# 嵌套结构与扁平入口并存

[模式目录](index.md)

## 设计目的

同时服务交易级浏览与输入输出级分析。

## 取舍

- 优点。消费者可以显式选择粒度，无须重复实现展开逻辑。
- 代价。两个入口的语义、版本和重复控制需要共同治理。
- 适用条件。大量查询既按父也按子聚合。
- 不适用条件。双入口无法维持同字段和重算策略，或仓库规模极小。

## 在其他数仓中的用法

明确逻辑派生与物理对象的证据边界，不仅凭同名断言 SQL 血缘。

## 快照证据

公开端 transactions 披露嵌套项，同时 inputs、outputs 是独立视图入口。底层定义不可见，不能断言视图具体 SQL。 [来源 1](https://cloud.google.com/blog/products/data-analytics/introducing-six-new-cryptocurrencies-in-bigquery-public-datasets) · [来源 2](https://github.com/blockchain-etl/bitcoin-etl)

- `bigquery-public-data.crypto_bitcoin.transactions` · `object_type` `"VIEW"`；`inputs` `RECORD/REPEATED`；`outputs` `RECORD/REPEATED`。 [ODS](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_bitcoin/transactions.json)
- `bigquery-public-data.crypto_bitcoin.inputs` · `object_type` `"VIEW"`；`table_type` `"VIEW"`；`transaction_hash` `STRING/NULLABLE`；`index` `INTEGER/NULLABLE`。 [ODS](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_bitcoin/inputs.json)
- `bigquery-public-data.crypto_bitcoin.outputs` · `object_type` `"VIEW"`；`table_type` `"VIEW"`；`transaction_hash` `STRING/NULLABLE`；`index` `INTEGER/NULLABLE`。 [ODS](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_bitcoin/outputs.json)
