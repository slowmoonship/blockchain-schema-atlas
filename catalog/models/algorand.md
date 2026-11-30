# Algorand 数据模型

[模型目录](index.md) · [渲染 SVG](../../diagrams/modeling/algorand.svg) · [DOT](../../diagrams/modeling/algorand.dot)

以可读发布对象组织交易或操作、从属数据与状态。图中分区为观察角度，候选键不保证可连接或唯一。

代表入口 `nodely-data-pub.algorand_mainnet_daily`。共 1 个可读入口参加链级观察。

协议标签 ACCOUNT_BASED，证据等级 V0_1_TAXONOMY_NOT_REVALIDATED。

发布方建模标签 BLOCK_CONSENSUS、TRANSACTION、ACCOUNT_STATE、CONTRACT、BALANCE_STATE。

图以有据可查的子集解释实体，节点并列时保持关系未知。P 为协议关系，D 为声明关系，I 为推测关联，W 为仓库结构，L 为发布方文档关系。D 与 I 均未验证链上行级基数。

| 节点 | 基准 ODS | 节点口径 |
| --- | --- | --- |
| `blocks` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/nodely-data-pub.algorand_mainnet_daily/blocks.json) | 区块与共识 |
| `transactions` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/nodely-data-pub.algorand_mainnet_daily/transactions.json) | 交易 |
| `accounts` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/nodely-data-pub.algorand_mainnet_daily/accounts.json) | 账户状态 |
| `contracts` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/nodely-data-pub.algorand_mainnet_daily/contracts.json) | 合约与模块 |
| `token_holdings` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/nodely-data-pub.algorand_mainnet_daily/token_holdings.json) | 余额状态 |
| `blocks#voter_addr_ids` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/nodely-data-pub.algorand_mainnet_daily/blocks.json) | RECORD REQUIRED |
| `transactions#token_cfg` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/nodely-data-pub.algorand_mainnet_daily/transactions.json) | RECORD REQUIRED |

## 关系与证据

| 起点 | 终点 | 证据类别 | 说明 | 键或来源 |
| --- | --- | --- | --- | --- |
| `blocks` | `blocks#voter_addr_ids` | 仓库结构或发布设计 | 同一对象中的字段结构 | V0.1 DWD 字段 |
| `transactions` | `transactions#token_cfg` | 仓库结构或发布设计 | 同一对象中的字段结构 | V0.1 DWD 字段 |
| `transactions` | `accounts` | 数据库声明（未验证数据） | 声明键 clawback_from_addr_id | clawback_from_addr_id ↔ addr_id |
| `contracts` | `accounts` | 数据库声明（未验证数据） | 声明键 creator_addr_id | creator_addr_id ↔ addr_id |
| `token_holdings` | `accounts` | 数据库声明（未验证数据） | 声明键 addr_id | addr_id ↔ addr_id |
| `contracts` | `blocks` | 推测关联 | 候选键 block_number | block_number ↔ block_number |
| `transactions` | `blocks` | 推测关联 | 候选键 block_number | block_number ↔ block_number |
| `token_holdings` | `blocks` | 推测关联 | 候选键 block_number | block_number ↔ block_number |
| `accounts` | `blocks` | 推测关联 | 候选键 block_number | block_number ↔ block_number |
