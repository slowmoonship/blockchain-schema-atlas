# 事件日志与解码事件分离

[模式目录](index.md)

## 设计目的

保留协议可见的原始事件，并让受支持 ABI 的事件可直接分析。

## 取舍

- 优点。原始记录支持重解码；结构化参数降低使用门槛。
- 代价。ABI 版本、合约升级与未知签名会引起覆盖差异。
- 适用条件。事件可追溯到稳定日志定位信息。
- 不适用条件。没有可信解码定义或缺失日志来源。

## 在其他数仓中的用法

分开标注解码器版本、未知签名、失败记录与原始 topic。

## 快照证据

Ethereum logs 保留 data 和重复 topics，而 decoded_events 暴露 event_signature 与 JSON args。 [来源 1](https://docs.cloud.google.com/blockchain-analytics/docs/schema)

- `bigquery-public-data.goog_blockchain_ethereum_mainnet_us.logs` · `object_type` `"VIEW"`；`log_index` `INTEGER/NULLABLE`；`topics` `STRING/REPEATED`；`data` `STRING/NULLABLE`。 [ODS](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.goog_blockchain_ethereum_mainnet_us/logs.json)
- `bigquery-public-data.goog_blockchain_ethereum_mainnet_us.decoded_events` · `object_type` `"VIEW"`；`log_index` `INTEGER/NULLABLE`；`event_signature` `STRING/NULLABLE`；`args` `JSON/NULLABLE`。 [ODS](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.goog_blockchain_ethereum_mainnet_us/decoded_events.json)
