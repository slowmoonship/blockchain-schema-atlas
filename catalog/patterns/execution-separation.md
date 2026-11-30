# 交易与执行结果分离

[模式目录](index.md)

## 设计目的

分开保存交易请求、执行状态及资源消耗。

## 取舍

- 优点。区分提交尝试和执行结果，适合重算费用或失败类型。
- 代价。跨区块执行、复合键及缺失结果会影响 JOIN。
- 适用条件。执行结果有独立生命周期或多个粒度。
- 不适用条件。协议数据没有稳定结果标识且单行已完整表达状态。

## 在其他数仓中的用法

定义每种结果的关联路径，监测执行延迟与一对多边界。

## 快照证据

Ethereum transactions 与 receipts 分开，回执携带 status、gas_used 和 effective_gas_price。 [来源 1](https://ethereum.org/developers/docs/apis/json-rpc/) · [来源 2](https://docs.cloud.google.com/blockchain-analytics/docs/schema)

- `bigquery-public-data.goog_blockchain_ethereum_mainnet_us.transactions` · `object_type` `"VIEW"`；`transaction_hash` `STRING/NULLABLE`；`input` `STRING/NULLABLE`。 [ODS](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.goog_blockchain_ethereum_mainnet_us/transactions.json)
- `bigquery-public-data.goog_blockchain_ethereum_mainnet_us.receipts` · `object_type` `"VIEW"`；`transaction_hash` `STRING/NULLABLE`；`status` `INTEGER/NULLABLE`；`gas_used` `INTEGER/NULLABLE`；`effective_gas_price` `INTEGER/NULLABLE`。 [ODS](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.goog_blockchain_ethereum_mainnet_us/receipts.json)

NEAR 单独暴露交易、回执细节和执行结果。receipt_id 与交易哈希是不同的标识域。 [来源 1](https://github.com/near/nearcore/blob/master/docs/RuntimeSpec/Receipts.md)

- `bigquery-public-data.crypto_near_mainnet_us.transactions` · `object_type` `"TABLE"`。 [ODS](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_near_mainnet_us/transactions.json)
- `bigquery-public-data.crypto_near_mainnet_us.receipt_details` · `object_type` `"TABLE"`；`receipt_id` `STRING/NULLABLE`；`receiver_account_id` `STRING/NULLABLE`。 [ODS](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_near_mainnet_us/receipt_details.json)
- `bigquery-public-data.crypto_near_mainnet_us.execution_outcomes` · `object_type` `"TABLE"`；`receipt_id` `STRING/NULLABLE`；`status` `STRING/NULLABLE`；`outcome_receipt_ids` `RECORD/NULLABLE`。 [ODS](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_near_mainnet_us/execution_outcomes.json)
