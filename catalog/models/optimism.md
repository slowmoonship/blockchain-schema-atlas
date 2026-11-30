# Optimism 数据模型

[模型目录](index.md) · [渲染 SVG](../../diagrams/modeling/optimism.svg) · [DOT](../../diagrams/modeling/optimism.dot)

以可读发布对象组织交易或操作、从属数据与状态。图中分区为观察角度，候选键不保证可连接或唯一。

代表入口 `bigquery-public-data.goog_blockchain_optimism_mainnet_us`。共 1 个可读入口参加链级观察。

协议标签 EVM、ACCOUNT_BASED，证据等级 V0_1_TAXONOMY_NOT_REVALIDATED。

发布方建模标签 BLOCK_CONSENSUS、TRANSACTION、EXECUTION_RESULT、EVENT_LOG。

图以有据可查的子集解释实体，节点并列时保持关系未知。P 为协议关系，D 为声明关系，I 为推测关联，W 为仓库结构，L 为发布方文档关系。D 与 I 均未验证链上行级基数。

| 节点 | 基准 ODS | 节点口径 |
| --- | --- | --- |
| `blocks` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.goog_blockchain_optimism_mainnet_us/blocks.json) | 区块与共识 |
| `transactions` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.goog_blockchain_optimism_mainnet_us/transactions.json) | 交易 |
| `receipts` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.goog_blockchain_optimism_mainnet_us/receipts.json) | 执行结果 |
| `logs` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.goog_blockchain_optimism_mainnet_us/logs.json) | 事件与日志 |
| `blocks#difficulty` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.goog_blockchain_optimism_mainnet_us/blocks.json) | RECORD NULLABLE |
| `blocks#total_difficulty` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.goog_blockchain_optimism_mainnet_us/blocks.json) | RECORD NULLABLE |
| `transactions#access_list` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.goog_blockchain_optimism_mainnet_us/transactions.json) | RECORD REPEATED |
| `transactions#gas_price` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.goog_blockchain_optimism_mainnet_us/transactions.json) | RECORD NULLABLE |

## 关系与证据

| 起点 | 终点 | 证据类别 | 说明 | 键或来源 |
| --- | --- | --- | --- | --- |
| `blocks` | `blocks#difficulty` | 仓库结构或发布设计 | 同一对象中的字段结构 | V0.1 DWD 字段 |
| `blocks` | `blocks#total_difficulty` | 仓库结构或发布设计 | 同一对象中的字段结构 | V0.1 DWD 字段 |
| `transactions` | `transactions#access_list` | 仓库结构或发布设计 | 同一对象中的字段结构 | V0.1 DWD 字段 |
| `transactions` | `transactions#gas_price` | 仓库结构或发布设计 | 同一对象中的字段结构 | V0.1 DWD 字段 |
| `receipts` | `transactions` | 推测关联 | 候选键 transaction_hash | transaction_hash ↔ transaction_hash |
| `transactions` | `blocks` | 推测关联 | 候选键 block_hash | block_hash ↔ block_hash |
| `logs` | `blocks` | 推测关联 | 候选键 block_hash | block_hash ↔ block_hash |
| `receipts` | `blocks` | 推测关联 | 候选键 block_hash | block_hash ↔ block_hash |
| `logs` | `transactions` | 推测关联 | 候选键 transaction_hash | transaction_hash ↔ transaction_hash |
