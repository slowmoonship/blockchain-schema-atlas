# Stellar 数据模型

[模型目录](index.md) · [渲染 SVG](../../diagrams/modeling/stellar.svg) · [DOT](../../diagrams/modeling/stellar.dot)

账本、交易、操作和操作效果有独立入口。账户状态和操作历史服务不同查询，v2 改用 closed_at 分区。

代表入口 `crypto-stellar.crypto_stellar`。共 4 个可读入口参加链级观察。

协议标签 ACCOUNT_BASED、OPERATION_BASED，证据等级 DOCUMENTED。 [来源 1](https://stellar.org/blog/developers/try-our-new-analytics-dataset) · [来源 2](https://developers.stellar.org/docs/data/analytics/hubble/analyst-guide)

发布方建模标签 BLOCK_CONSENSUS、TRANSACTION、OPERATION、EXECUTION_RESULT、EVENT_LOG、ASSET_TRANSFER、ACCOUNT_STATE、RESOURCE_STATE、CONTRACT、BALANCE_STATE。

图以有据可查的子集解释实体，节点并列时保持关系未知。P 为协议关系，D 为声明关系，I 为推测关联，W 为仓库结构，L 为发布方文档关系。D 与 I 均未验证链上行级基数。

| 节点 | 基准 ODS | 节点口径 |
| --- | --- | --- |
| `history_ledgers` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/crypto-stellar.crypto_stellar/history_ledgers.json) | 区块与共识 |
| `history_transactions` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/crypto-stellar.crypto_stellar/history_transactions.json) | 交易 |
| `history_operations` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/crypto-stellar.crypto_stellar/history_operations.json) | 交易操作 |
| `history_operations_v2` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/crypto-stellar.crypto_stellar/history_operations_v2.json) | 交易操作 |
| `history_effects` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/crypto-stellar.crypto_stellar/history_effects.json) | 执行结果 |
| `accounts` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/crypto-stellar.crypto_stellar/accounts.json) | 账户状态 |

## 关系与证据

| 起点 | 终点 | 证据类别 | 说明 | 键或来源 |
| --- | --- | --- | --- | --- |
| `history_ledgers` | `history_transactions` | 发布方文档关系 | 发布方描述账本和交易 | [文档](https://stellar.org/blog/developers/try-our-new-analytics-dataset) |
| `history_transactions` | `history_operations` | 发布方文档关系 | 交易拥有操作 | [文档](https://stellar.org/blog/developers/try-our-new-analytics-dataset) |
| `history_operations` | `history_effects` | 发布方文档关系 | 操作效果的数据关系 | [文档](https://stellar.org/blog/developers/try-our-new-analytics-dataset) |
| `history_operations` | `history_operations_v2` | 仓库结构或发布设计 | 并行版本；物理设计变化 | V0.1 DWD 表与字段 |
