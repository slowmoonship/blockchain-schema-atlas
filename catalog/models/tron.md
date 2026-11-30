# TRON 数据模型

[模型目录](index.md) · [渲染 SVG](../../diagrams/modeling/tron.svg) · [DOT](../../diagrams/modeling/tron.dot)

TRON 内部执行记录包含调用和转移，粒度不同于用户提交的链上交易。

代表入口 `bigquery-public-data.goog_blockchain_tron_mainnet_us`。共 1 个可读入口参加链级观察。

协议标签 TVM、EVM_COMPATIBLE、ACCOUNT_BASED，证据等级 DOCUMENTED。 [来源 1](https://developers.tron.network/docs/tron-protocol-transaction) · [来源 2](https://docs.cloud.google.com/blockchain-analytics/docs/schema)

发布方建模标签 BLOCK_CONSENSUS、TRANSACTION、EXECUTION_RESULT、EVENT_LOG、INTERNAL_CALL。

图以有据可查的子集解释实体，节点并列时保持关系未知。P 为协议关系，D 为声明关系，I 为推测关联，W 为仓库结构，L 为发布方文档关系。D 与 I 均未验证链上行级基数。

| 节点 | 基准 ODS | 节点口径 |
| --- | --- | --- |
| `blocks` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.goog_blockchain_tron_mainnet_us/blocks.json) | 区块与共识 |
| `transactions` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.goog_blockchain_tron_mainnet_us/transactions.json) | 交易 |
| `receipts` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.goog_blockchain_tron_mainnet_us/receipts.json) | 执行结果 |
| `logs` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.goog_blockchain_tron_mainnet_us/logs.json) | 事件与日志 |
| `decoded_events` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.goog_blockchain_tron_mainnet_us/decoded_events.json) | 事件与日志 |
| `tron_internal_transactions` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.goog_blockchain_tron_mainnet_us/tron_internal_transactions.json) | 内部调用与指令 |

## 关系与证据

| 起点 | 终点 | 证据类别 | 说明 | 键或来源 |
| --- | --- | --- | --- | --- |
| `blocks` | `transactions` | 协议关系 | 在区块执行交易 | [文档](https://developers.tron.network/docs/tron-protocol-transaction) |
| `transactions` | `receipts` | 协议关系 | 执行产生结果 | [文档](https://developers.tron.network/docs/tron-protocol-transaction) |
| `receipts` | `logs` | 协议关系 | 智能合约执行可含日志 | [文档](https://developers.tron.network/docs/tron-protocol-transaction) |
| `receipts` | `tron_internal_transactions` | 协议关系 | 合约执行可记录内部操作 | [文档](https://developers.tron.network/docs/tron-protocol-transaction) |
| `logs` | `decoded_events` | 仓库结构或发布设计 | 原始日志和解码事件分开发布 | [文档](https://docs.cloud.google.com/blockchain-analytics/docs/schema) |
