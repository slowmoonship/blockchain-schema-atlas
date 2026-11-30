# NEAR 数据模型

[模型目录](index.md) · [渲染 SVG](../../diagrams/modeling/near.svg) · [DOT](../../diagrams/modeling/near.dot)

原始交易可转换成回执，执行回执能继续产生回执。数据仓库提供来源映射和独立执行结果，不能将 NEAR 回执套用单一 EVM 回执粒度。

代表入口 `bigquery-public-data.crypto_near_mainnet_us`。共 1 个可读入口参加链级观察。

协议标签 ACCOUNT_BASED、ASYNCHRONOUS_RECEIPTS，证据等级 DOCUMENTED。 [来源 1](https://github.com/near/nearcore/blob/master/docs/RuntimeSpec/Receipts.md)

发布方建模标签 BLOCK_CONSENSUS、TRANSACTION、OPERATION、EXECUTION_RESULT、EVENT_LOG、ACCOUNT_STATE、STATE_CHANGE、BALANCE_STATE。

图以有据可查的子集解释实体，节点并列时保持关系未知。P 为协议关系，D 为声明关系，I 为推测关联，W 为仓库结构，L 为发布方文档关系。D 与 I 均未验证链上行级基数。

| 节点 | 基准 ODS | 节点口径 |
| --- | --- | --- |
| `transactions` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_near_mainnet_us/transactions.json) | 交易 |
| `transaction_actions` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_near_mainnet_us/transaction_actions.json) | 交易操作 |
| `receipt_origin_transaction` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_near_mainnet_us/receipt_origin_transaction.json) | 回执来源与动作 |
| `receipt_details` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_near_mainnet_us/receipt_details.json) | 执行结果 |
| `execution_outcomes` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_near_mainnet_us/execution_outcomes.json) | 执行结果 |
| `account_changes` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_near_mainnet_us/account_changes.json) | 状态变化 |

## 关系与证据

| 起点 | 终点 | 证据类别 | 说明 | 键或来源 |
| --- | --- | --- | --- | --- |
| `transactions` | `receipt_details` | 协议关系 | 交易和执行可产生回执 | [文档](https://github.com/near/nearcore/blob/master/docs/RuntimeSpec/Receipts.md) |
| `receipt_details` | `execution_outcomes` | 协议关系 | 以回执为执行单位 | [文档](https://github.com/near/nearcore/blob/master/docs/RuntimeSpec/Receipts.md) |
| `transaction_actions` | `receipt_details` | 推测关联 | 候选转换回执 | converted_into_receipt_id ↔ receipt_id |
| `receipt_origin_transaction` | `receipt_details` | 推测关联 | 候选回执标识 | receipt_id ↔ receipt_id |
| `account_changes` | `receipt_details` | 推测关联 | 候选触发回执 | caused_by_receipt_id ↔ receipt_id |
