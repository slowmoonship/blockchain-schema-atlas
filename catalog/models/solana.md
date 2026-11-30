# Solana 数据模型

[模型目录](index.md) · [渲染 SVG](../../diagrams/modeling/solana.svg) · [DOT](../../diagrams/modeling/solana.dot)

带签名的交易按序执行指令；仓库拆出指令及账户入口，并在交易表保留账户、日志和余额变化子结构。

代表入口 `bigquery-public-data.crypto_solana_mainnet_us`。共 2 个可读入口参加链级观察。

协议标签 INSTRUCTION_BASED、ACCOUNT_BASED，证据等级 DOCUMENTED。 [来源 1](https://solana.com/developers/docs/core)

发布方建模标签 BLOCK_CONSENSUS、TRANSACTION、INTERNAL_CALL、ASSET_TRANSFER、ACCOUNT_STATE、BALANCE_CHANGE、VALIDATOR。

图以有据可查的子集解释实体，节点并列时保持关系未知。P 为协议关系，D 为声明关系，I 为推测关联，W 为仓库结构，L 为发布方文档关系。D 与 I 均未验证链上行级基数。

| 节点 | 基准 ODS | 节点口径 |
| --- | --- | --- |
| `Blocks` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_solana_mainnet_us/Blocks.json) | 区块与共识 |
| `Transactions` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_solana_mainnet_us/Transactions.json) | 交易、余额变化 |
| `Instructions` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_solana_mainnet_us/Instructions.json) | 内部调用与指令 |
| `Transactions#accounts` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_solana_mainnet_us/Transactions.json) | RECORD REPEATED |
| `Transactions#balance_changes` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_solana_mainnet_us/Transactions.json) | RECORD REPEATED |
| `Accounts` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_solana_mainnet_us/Accounts.json) | 账户状态 |
| `Token Transfers` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_solana_mainnet_us/Token%20Transfers.json) | 资产转移 |

## 关系与证据

| 起点 | 终点 | 证据类别 | 说明 | 键或来源 |
| --- | --- | --- | --- | --- |
| `Blocks` | `Transactions` | 协议关系 | 区块内交易 | [文档](https://solana.com/developers/docs/core) |
| `Transactions` | `Instructions` | 协议关系 | 一笔交易包含有序指令 | [文档](https://solana.com/developers/docs/core) |
| `Transactions` | `Transactions#accounts` | 仓库结构或发布设计 | 嵌套账户引用 | V0.1 DWD 表与字段 |
| `Transactions` | `Transactions#balance_changes` | 仓库结构或发布设计 | 嵌套余额变化 | V0.1 DWD 表与字段 |
