# 跨链 Schema 复用

[模式目录](index.md)

## 设计目的

以共同结构服务相似协议族或统一 ETL 产品。

## 取舍

- 优点。复用适配器和查询模板，减少跨链接入成本。
- 代价。隐藏同名字段单位、枚举、隐私覆盖和协议特例。
- 适用条件。能够逐链登记字段映射与差异，有版本控制和侧重范围。
- 不适用条件。指标要求强协议等价，或把转账、日志和执行记录混成一个口径。

## 在其他数仓中的用法

共享结构使投影可复用，单位、序号与状态必须保留协议专用说明。

## 快照证据

Bitcoin Cash 和 Dogecoin 的 transactions 严格指纹一致，Google 明确记录共同 Bitcoin-like ETL 基础。 [来源 1](https://cloud.google.com/blog/products/data-analytics/introducing-six-new-cryptocurrencies-in-bigquery-public-datasets) · [来源 2](https://github.com/blockchain-etl/bitcoin-etl)

- `bigquery-public-data.crypto_bitcoin_cash.transactions` · `object_type` `"TABLE"`；`inputs` `RECORD/REPEATED`；`outputs` `RECORD/REPEATED`。 [ODS](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_bitcoin_cash/transactions.json)
- `bigquery-public-data.crypto_dogecoin.transactions` · `object_type` `"TABLE"`；`inputs` `RECORD/REPEATED`；`outputs` `RECORD/REPEATED`。 [ODS](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_dogecoin/transactions.json)

Arbitrum 与 Avalanche C-Chain 的 receipts 严格指纹一致。共同发布产品和 EVM 兼容性均有证据。 [来源 1](https://docs.cloud.google.com/blockchain-analytics/docs/schema) · [来源 2](https://build.avax.network/docs/primary-network/virtual-machines)

- `bigquery-public-data.goog_blockchain_arbitrum_one_us.receipts` · `object_type` `"VIEW"`；`transaction_hash` `STRING/NULLABLE`。 [ODS](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.goog_blockchain_arbitrum_one_us/receipts.json)
- `bigquery-public-data.goog_blockchain_avalanche_contract_chain_us.receipts` · `object_type` `"VIEW"`；`transaction_hash` `STRING/NULLABLE`。 [ODS](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.goog_blockchain_avalanche_contract_chain_us/receipts.json)
