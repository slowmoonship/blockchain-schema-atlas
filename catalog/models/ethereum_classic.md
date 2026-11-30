# Ethereum Classic 数据模型

[模型目录](index.md) · [渲染 SVG](../../diagrams/modeling/ethereum_classic.svg) · [DOT](../../diagrams/modeling/ethereum_classic.dot)

以可读发布对象组织交易或操作、从属数据与状态。图中分区为观察角度，候选键不保证可连接或唯一。

代表入口 `bigquery-public-data.crypto_ethereum_classic`。共 2 个可读入口参加链级观察。

协议标签 EVM、ACCOUNT_BASED，证据等级 V0_1_TAXONOMY_NOT_REVALIDATED。

发布方建模标签 BLOCK_CONSENSUS、TRANSACTION、EVENT_LOG、INTERNAL_CALL、ASSET_TRANSFER、CONTRACT、BALANCE_STATE。

图以有据可查的子集解释实体，节点并列时保持关系未知。P 为协议关系，D 为声明关系，I 为推测关联，W 为仓库结构，L 为发布方文档关系。D 与 I 均未验证链上行级基数。

| 节点 | 基准 ODS | 节点口径 |
| --- | --- | --- |
| `blocks` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_ethereum_classic/blocks.json) | 区块与共识 |
| `transactions` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_ethereum_classic/transactions.json) | 交易 |
| `logs` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_ethereum_classic/logs.json) | 事件与日志 |
| `traces` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_ethereum_classic/traces.json) | 内部调用与指令 |
| `token_transfers` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_ethereum_classic/token_transfers.json) | 资产转移 |
| `contracts` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_ethereum_classic/contracts.json) | 合约与模块 |
| `balances` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_ethereum_classic/balances.json) | 余额状态 |

## 关系与证据

| 起点 | 终点 | 证据类别 | 说明 | 键或来源 |
| --- | --- | --- | --- | --- |
| `logs` | `transactions` | 推测关联 | 候选键 transaction_hash | transaction_hash ↔ hash |
| `traces` | `transactions` | 推测关联 | 候选键 transaction_hash | transaction_hash ↔ hash |
| `token_transfers` | `blocks` | 推测关联 | 候选键 block_hash | block_hash ↔ hash |
| `contracts` | `blocks` | 推测关联 | 候选键 block_hash | block_hash ↔ hash |
| `token_transfers` | `transactions` | 推测关联 | 候选键 transaction_hash | transaction_hash ↔ hash |
| `traces` | `blocks` | 推测关联 | 候选键 block_hash | block_hash ↔ hash |
| `transactions` | `blocks` | 推测关联 | 候选键 block_hash | block_hash ↔ hash |
| `logs` | `blocks` | 推测关联 | 候选键 block_hash | block_hash ↔ hash |
