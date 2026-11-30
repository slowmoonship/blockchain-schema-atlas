# Ethereum 数据模型

[模型目录](index.md) · [渲染 SVG](../../diagrams/modeling/ethereum.svg) · [DOT](../../diagrams/modeling/ethereum.dot)

执行请求、回执和日志表达不同粒度。Analytics 同时暴露 trace、解码事件、状态与按地址查询的入口。

代表入口 `bigquery-public-data.goog_blockchain_ethereum_mainnet_us`。共 10 个可读入口参加链级观察。

协议标签 EVM、ACCOUNT_BASED，证据等级 DOCUMENTED。 [来源 1](https://ethereum.org/developers/docs/apis/json-rpc/) · [来源 2](https://docs.cloud.google.com/blockchain-analytics/docs/schema)

发布方建模标签 BLOCK_CONSENSUS、TRANSACTION、EXECUTION_RESULT、EVENT_LOG、INTERNAL_CALL、ASSET_TRANSFER、ACCOUNT_STATE。

图以有据可查的子集解释实体，节点并列时保持关系未知。P 为协议关系，D 为声明关系，I 为推测关联，W 为仓库结构，L 为发布方文档关系。D 与 I 均未验证链上行级基数。

| 节点 | 基准 ODS | 节点口径 |
| --- | --- | --- |
| `blocks` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.goog_blockchain_ethereum_mainnet_us/blocks.json) | 区块与共识 |
| `transactions` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.goog_blockchain_ethereum_mainnet_us/transactions.json) | 交易 |
| `receipts` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.goog_blockchain_ethereum_mainnet_us/receipts.json) | 执行结果 |
| `logs` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.goog_blockchain_ethereum_mainnet_us/logs.json) | 事件与日志 |
| `decoded_events` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.goog_blockchain_ethereum_mainnet_us/decoded_events.json) | 事件与日志 |
| `traces` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.goog_blockchain_ethereum_mainnet_us/traces.json) | 内部调用与指令 |
| `accounts_state` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.goog_blockchain_ethereum_mainnet_us/accounts_state.json) | 账户状态 |
| `transactions_by_to_address` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.goog_blockchain_ethereum_mainnet_us/transactions_by_to_address.json) | 查询优化入口 |

## 关系与证据

| 起点 | 终点 | 证据类别 | 说明 | 键或来源 |
| --- | --- | --- | --- | --- |
| `blocks` | `transactions` | 协议关系 | 区块包含交易 | [文档](https://ethereum.org/developers/docs/apis/json-rpc/) |
| `transactions` | `receipts` | 协议关系 | 交易产生回执 | [文档](https://ethereum.org/developers/docs/apis/json-rpc/) |
| `receipts` | `logs` | 协议关系 | 回执记录日志 | [文档](https://ethereum.org/developers/docs/apis/json-rpc/) |
| `logs` | `decoded_events` | 仓库结构或发布设计 | 解码事件另行发布 | [文档](https://docs.cloud.google.com/blockchain-analytics/docs/schema) |
| `transactions` | `traces` | 仓库结构或发布设计 | 另行发布调用轨迹 | [文档](https://docs.cloud.google.com/blockchain-analytics/docs/schema) |
| `transactions` | `transactions_by_to_address` | 仓库结构或发布设计 | 另有地址查询入口 | [文档](https://docs.cloud.google.com/blockchain-analytics/docs/schema) |
| `accounts_state` | `blocks` | 推测关联 | 候选区块哈希 | block_hash ↔ block_hash |
| `transactions` | `blocks` | 发布方文档关系 | 文档关系 block_number | block_number ↔ block_number |
| `receipts` | `transactions` | 发布方文档关系 | 文档关系 block_number + transaction_hash | block_number + transaction_hash ↔ block_number + transaction_hash |
