# Bitcoin 数据模型

[模型目录](index.md) · [渲染 SVG](../../diagrams/modeling/bitcoin.svg) · [DOT](../../diagrams/modeling/bitcoin.dot)

输入引用先前输出。在公开数据入口中，交易保留嵌套项，输入和输出也作为独立视图可读。

代表入口 `bigquery-public-data.crypto_bitcoin`。共 2 个可读入口参加链级观察。

协议标签 UTXO，证据等级 DOCUMENTED。 [来源 1](https://developer.bitcoin.org/reference/transactions.html) · [来源 2](https://github.com/blockchain-etl/bitcoin-etl)

发布方建模标签 BLOCK_CONSENSUS、TRANSACTION、UTXO_INPUT、UTXO_OUTPUT。

图以有据可查的子集解释实体，节点并列时保持关系未知。P 为协议关系，D 为声明关系，I 为推测关联，W 为仓库结构，L 为发布方文档关系。D 与 I 均未验证链上行级基数。

| 节点 | 基准 ODS | 节点口径 |
| --- | --- | --- |
| `blocks` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_bitcoin/blocks.json) | 区块与共识 |
| `transactions` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_bitcoin/transactions.json) | 交易、嵌套输入输出 |
| `transactions#inputs` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_bitcoin/transactions.json) | RECORD REPEATED |
| `transactions#outputs` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_bitcoin/transactions.json) | RECORD REPEATED |
| `inputs` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_bitcoin/inputs.json) | UTXO 输入 |
| `outputs` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_bitcoin/outputs.json) | UTXO 输出 |

## 关系与证据

| 起点 | 终点 | 证据类别 | 说明 | 键或来源 |
| --- | --- | --- | --- | --- |
| `blocks` | `transactions` | 协议关系 | 区块包含交易 | [文档](https://developer.bitcoin.org/reference/transactions.html) |
| `transactions` | `transactions#inputs` | 仓库结构或发布设计 | 保留重复输入项 | V0.1 DWD 表与字段 |
| `transactions` | `transactions#outputs` | 仓库结构或发布设计 | 保留重复输出项 | V0.1 DWD 表与字段 |
| `transactions#inputs` | `inputs` | 仓库结构或发布设计 | 同时暴露输入粒度 | V0.1 DWD 表与字段 |
| `transactions#outputs` | `outputs` | 仓库结构或发布设计 | 同时暴露输出粒度 | V0.1 DWD 表与字段 |
| `inputs` | `outputs` | 协议关系 | 输入引用先前输出 | [文档](https://developer.bitcoin.org/reference/transactions.html) |
