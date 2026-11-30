# Sui 数据模型

[模型目录](index.md) · [渲染 SVG](../../diagrams/modeling/sui.svg) · [DOT](../../diagrams/modeling/sui.dot)

交易的执行效果可改变带版本的对象并产生事件。仓库保留交易到对象版本的关联对象，checkpoint 是历史批次。

代表入口 `bigquery-public-data.crypto_sui_mainnet_us`。共 1 个可读入口参加链级观察。

协议标签 MOVE_BASED、OBJECT_BASED，证据等级 DOCUMENTED。 [来源 1](https://docs.sui.io/develop/sui-architecture/object-model) · [来源 2](https://docs.sui.io/develop/transactions/transaction-lifecycle)

发布方建模标签 BLOCK_CONSENSUS、TRANSACTION、EVENT_LOG、INTERNAL_CALL、OBJECT_STATE、STATE_CHANGE、CONTRACT。

图以有据可查的子集解释实体，节点并列时保持关系未知。P 为协议关系，D 为声明关系，I 为推测关联，W 为仓库结构，L 为发布方文档关系。D 与 I 均未验证链上行级基数。

| 节点 | 基准 ODS | 节点口径 |
| --- | --- | --- |
| `CHECKPOINT` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_sui_mainnet_us/CHECKPOINT.json) | 区块与共识 |
| `TRANSACTION` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_sui_mainnet_us/TRANSACTION.json) | 交易 |
| `TRANSACTION#effects_json` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_sui_mainnet_us/TRANSACTION.json) | JSON NULLABLE |
| `TRANSACTION_OBJECT` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_sui_mainnet_us/TRANSACTION_OBJECT.json) | 对象状态与关联、状态变化 |
| `OBJECT` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_sui_mainnet_us/OBJECT.json) | 对象状态与关联 |
| `EVENT` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_sui_mainnet_us/EVENT.json) | 事件与日志 |
| `MOVE_CALL` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_sui_mainnet_us/MOVE_CALL.json) | 内部调用与指令 |

## 关系与证据

| 起点 | 终点 | 证据类别 | 说明 | 键或来源 |
| --- | --- | --- | --- | --- |
| `CHECKPOINT` | `TRANSACTION` | 协议关系 | checkpoint 记录执行后的交易 | [文档](https://docs.sui.io/develop/transactions/transaction-lifecycle) |
| `TRANSACTION` | `TRANSACTION#effects_json` | 仓库结构或发布设计 | 保留效果 JSON | V0.1 DWD 表与字段 |
| `TRANSACTION` | `TRANSACTION_OBJECT` | 仓库结构或发布设计 | 另存交易和对象版本关联 | V0.1 DWD 表与字段 |
| `TRANSACTION` | `EVENT` | 协议关系 | 执行可产生事件 | [文档](https://docs.sui.io/develop/transactions/transaction-lifecycle) |
| `TRANSACTION_OBJECT` | `OBJECT` | 推测关联 | 候选复合键 | object_id + version ↔ object_id + version |
| `TRANSACTION` | `MOVE_CALL` | 推测关联 | 候选交易摘要 | transaction_digest ↔ transaction_digest |
