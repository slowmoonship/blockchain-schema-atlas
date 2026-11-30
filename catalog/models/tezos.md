# Tezos 数据模型

[模型目录](index.md) · [渲染 SVG](../../diagrams/modeling/tezos.svg) · [DOT](../../diagrams/modeling/tezos.dot)

Tezos 的操作组和操作项比单一交易更通用。发布方按交易、委托、背书等类型组织表，操作序号字段属于发布契约。

代表入口 `bigquery-public-data.crypto_tezos`。共 2 个可读入口参加链级观察。

协议标签 ACCOUNT_BASED、OPERATION_BASED，证据等级 DOCUMENTED。 [来源 1](https://octez.tezos.com/docs/active/blocks_ops.html)

发布方建模标签 BLOCK_CONSENSUS、OPERATION、STATE_CHANGE、BALANCE_CHANGE、VALIDATOR、CONTRACT。

图以有据可查的子集解释实体，节点并列时保持关系未知。P 为协议关系，D 为声明关系，I 为推测关联，W 为仓库结构，L 为发布方文档关系。D 与 I 均未验证链上行级基数。

| 节点 | 基准 ODS | 节点口径 |
| --- | --- | --- |
| `blocks` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_tezos/blocks.json) | 区块与共识 |
| `transaction_operations` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_tezos/transaction_operations.json) | 交易操作 |
| `delegation_operations` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_tezos/delegation_operations.json) | 交易操作、质押与委托 |
| `endorsement_operations` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_tezos/endorsement_operations.json) | 交易操作、验证者 |
| `balance_updates` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_tezos/balance_updates.json) | 状态变化、余额变化 |
| `origination_operations` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_tezos/origination_operations.json) | 交易操作、合约与模块 |

## 关系与证据

| 起点 | 终点 | 证据类别 | 说明 | 键或来源 |
| --- | --- | --- | --- | --- |
| `blocks` | `transaction_operations` | 协议关系 | 块包含操作 | [文档](https://octez.tezos.com/docs/active/blocks_ops.html) |
| `blocks` | `delegation_operations` | 协议关系 | 委托是操作类型 | [文档](https://octez.tezos.com/docs/active/blocks_ops.html) |
| `blocks` | `endorsement_operations` | 协议关系 | 区块记录共识操作 | [文档](https://octez.tezos.com/docs/active/blocks_ops.html) |
| `blocks` | `origination_operations` | 协议关系 | 合约起源是操作类型 | [文档](https://octez.tezos.com/docs/active/blocks_ops.html) |
