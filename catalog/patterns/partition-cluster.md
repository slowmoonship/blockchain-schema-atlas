# 时间分区与聚簇

[模式目录](index.md)

## 设计目的

按常见过滤维度裁剪扫描，按常查键组织页。

## 取舍

- 优点。在窗口和谓词正确时提高局部性。
- 代价。分区过细、地址倾斜和表达式隐式转换可能削弱效果。
- 适用条件。负载有可识别的过滤窗口/键，需回填和保留期限。
- 不适用条件。查询几乎全历史扫描且无稳定过滤字段。

## 在其他数仓中的用法

清楚区分协议顺序、事件时间与 ingest_time，先按负载选分区，对照整数范围方案。

## 快照证据

Solana Instructions 按区块时间分区、program_id 聚簇。

- `bigquery-public-data.crypto_solana_mainnet_us.Instructions` · `object_type` `"TABLE"`；`partition_type` `"TIME_UNIT_COLUMN"`；`partition_field` `"block_timestamp"`；`clustering_fields` `&#91;"program_id"&#93;`；`program_id` `STRING/NULLABLE`。 [ODS](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_solana_mainnet_us/Instructions.json)

Aptos transactions 用 block_height 整数范围分区，区块时间、交易版本为聚簇前缀。

- `bigquery-public-data.crypto_aptos_mainnet_us.transactions` · `object_type` `"TABLE"`；`partition_type` `"INTEGER_RANGE"`；`partition_field` `"block_height"`；`clustering_fields` `&#91;"block_timestamp","tx_version","sender","sequence_number"&#93;`；`tx_version` `INTEGER/REQUIRED`。 [ODS](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_aptos_mainnet_us/transactions.json)
