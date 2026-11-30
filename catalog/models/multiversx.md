# MultiversX 数据模型

[模型目录](index.md) · [渲染 SVG](../../diagrams/modeling/multiversx.svg) · [DOT](../../diagrams/modeling/multiversx.dot)

协议有块、miniblock 和异步执行。公开仓库有交易视图、executionresults、回执和事件入口。字段候选需数据验证。

代表入口 `bigquery-public-data.crypto_multiversx_mainnet_eu`。共 1 个可读入口参加链级观察。

协议标签 ACCOUNT_BASED、SHARDED_ASYNC，证据等级 DOCUMENTED。 [来源 1](https://docs.multiversx.com/learn/transactions/) · [来源 2](https://docs.multiversx.com/sdk-and-tools/google-bigquery/)

发布方建模标签 BLOCK_CONSENSUS、TRANSACTION、OPERATION、EXECUTION_RESULT、EVENT_LOG、ACCOUNT_STATE、VALIDATOR、CONTRACT、BALANCE_STATE。

图以有据可查的子集解释实体，节点并列时保持关系未知。P 为协议关系，D 为声明关系，I 为推测关联，W 为仓库结构，L 为发布方文档关系。D 与 I 均未验证链上行级基数。

| 节点 | 基准 ODS | 节点口径 |
| --- | --- | --- |
| `blocks` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_multiversx_mainnet_eu/blocks.json) | 区块与共识 |
| `miniblocks` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_multiversx_mainnet_eu/miniblocks.json) | 区块与共识 |
| `view_transactions` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_multiversx_mainnet_eu/view_transactions.json) | 交易 |
| `executionresults` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_multiversx_mainnet_eu/executionresults.json) | 执行结果 |
| `events` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_multiversx_mainnet_eu/events.json) | 事件与日志 |
| `receipts` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_multiversx_mainnet_eu/receipts.json) | 执行结果 |

## 关系与证据

| 起点 | 终点 | 证据类别 | 说明 | 键或来源 |
| --- | --- | --- | --- | --- |
| `blocks` | `miniblocks` | 协议关系 | 区块组织 miniblock | [文档](https://docs.multiversx.com/learn/transactions/) |
| `miniblocks` | `view_transactions` | 协议关系 | miniblock 包含交易 | [文档](https://docs.multiversx.com/learn/transactions/) |
| `blocks` | `executionresults` | 推测关联 | 候选执行结果哈希 | lastExecutionResultHash ↔ _id |
| `view_transactions` | `receipts` | 推测关联 | 候选交易哈希 | _id ↔ txHash |
| `view_transactions` | `events` | 推测关联 | 候选原交易哈希 | _id ↔ originalTxHash |
