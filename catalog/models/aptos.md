# Aptos 数据模型

[模型目录](index.md) · [渲染 SVG](../../diagrams/modeling/aptos.svg) · [DOT](../../diagrams/modeling/aptos.dot)

资源与模块存在于地址下。公开表用 tx_version 和 change_index 披露交易及变更粒度。资源表与事件、模块、表项分别发布。

代表入口 `bigquery-public-data.crypto_aptos_mainnet_us`。共 2 个可读入口参加链级观察。

协议标签 MOVE_BASED、RESOURCE_BASED、ACCOUNT_BASED，证据等级 DOCUMENTED。 [来源 1](https://aptos.dev/network/blockchain/resources)

发布方建模标签 BLOCK_CONSENSUS、TRANSACTION、EVENT_LOG、RESOURCE_STATE、STATE_CHANGE、CONTRACT。

图以有据可查的子集解释实体，节点并列时保持关系未知。P 为协议关系，D 为声明关系，I 为推测关联，W 为仓库结构，L 为发布方文档关系。D 与 I 均未验证链上行级基数。

| 节点 | 基准 ODS | 节点口径 |
| --- | --- | --- |
| `blocks` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_aptos_mainnet_us/blocks.json) | 区块与共识 |
| `transactions` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_aptos_mainnet_us/transactions.json) | 交易 |
| `changes` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_aptos_mainnet_us/changes.json) | 状态变化 |
| `resources` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_aptos_mainnet_us/resources.json) | 资源与表项 |
| `modules` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_aptos_mainnet_us/modules.json) | 合约与模块 |
| `table_items` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_aptos_mainnet_us/table_items.json) | 资源与表项 |
| `events` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_aptos_mainnet_us/events.json) | 事件与日志 |

## 关系与证据

| 起点 | 终点 | 证据类别 | 说明 | 键或来源 |
| --- | --- | --- | --- | --- |
| `blocks` | `transactions` | 推测关联 | 候选区块高度 | block_height ↔ block_height |
| `transactions` | `changes` | 推测关联 | 候选交易版本 | tx_version ↔ tx_version |
| `changes` | `resources` | 推测关联 | 候选版本及项序号 | tx_version + change_index ↔ tx_version + change_index |
| `transactions` | `events` | 推测关联 | 候选交易版本 | tx_version ↔ tx_version |
| `transactions` | `modules` | 推测关联 | 候选交易版本 | tx_version ↔ tx_version |
| `transactions` | `table_items` | 推测关联 | 候选交易版本 | tx_version ↔ tx_version |
