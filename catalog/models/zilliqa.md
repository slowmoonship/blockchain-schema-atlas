# Zilliqa 数据模型

[模型目录](index.md) · [渲染 SVG](../../diagrams/modeling/zilliqa.svg) · [DOT](../../diagrams/modeling/zilliqa.dot)

Zilliqa RPC 中回执可暴露 Scilla 日志和 transitions。数据仓库以独立表暴露它们；不把该快照推及新版 EVM 日志。

代表入口 `bigquery-public-data.crypto_zilliqa`。共 2 个可读入口参加链级观察。

协议标签 ACCOUNT_BASED、SCILLA_TRANSITIONS，证据等级 DOCUMENTED。 [来源 1](https://dev.zilliqa.com/zilliqa2/api/apis/api/zilliqa/GetTransaction/)

发布方建模标签 BLOCK_CONSENSUS、TRANSACTION、EVENT_LOG、INTERNAL_CALL。

图以有据可查的子集解释实体，节点并列时保持关系未知。P 为协议关系，D 为声明关系，I 为推测关联，W 为仓库结构，L 为发布方文档关系。D 与 I 均未验证链上行级基数。

| 节点 | 基准 ODS | 节点口径 |
| --- | --- | --- |
| `tx_blocks` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_zilliqa/tx_blocks.json) | 区块与共识 |
| `transactions` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_zilliqa/transactions.json) | 交易 |
| `event_logs` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_zilliqa/event_logs.json) | 事件与日志 |
| `transitions` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_zilliqa/transitions.json) | 内部调用与指令 |

## 关系与证据

| 起点 | 终点 | 证据类别 | 说明 | 键或来源 |
| --- | --- | --- | --- | --- |
| `tx_blocks` | `transactions` | 推测关联 | 候选区块序号 | number ↔ block_number |
| `transactions` | `event_logs` | 协议关系 | 执行可产生 Scilla 日志 | [文档](https://dev.zilliqa.com/zilliqa2/api/apis/api/zilliqa/GetTransaction/) |
| `transactions` | `transitions` | 协议关系 | 回执可记录 transitions | [文档](https://dev.zilliqa.com/zilliqa2/api/apis/api/zilliqa/GetTransaction/) |
