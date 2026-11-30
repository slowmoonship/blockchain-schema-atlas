# Bitcoin Cash 数据模型

[模型目录](index.md) · [渲染 SVG](../../diagrams/modeling/bitcoin_cash.svg) · [DOT](../../diagrams/modeling/bitcoin_cash.dot)

以可读发布对象组织交易或操作、从属数据与状态。图中分区为观察角度，候选键不保证可连接或唯一。

代表入口 `bigquery-public-data.crypto_bitcoin_cash`。共 1 个可读入口参加链级观察。

协议标签 BITCOIN_LIKE、UTXO，证据等级 V0_1_TAXONOMY_NOT_REVALIDATED。

发布方建模标签 BLOCK_CONSENSUS、TRANSACTION、UTXO_INPUT、UTXO_OUTPUT。

图以有据可查的子集解释实体，节点并列时保持关系未知。P 为协议关系，D 为声明关系，I 为推测关联，W 为仓库结构，L 为发布方文档关系。D 与 I 均未验证链上行级基数。

| 节点 | 基准 ODS | 节点口径 |
| --- | --- | --- |
| `blocks` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_bitcoin_cash/blocks.json) | 区块与共识 |
| `transactions` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_bitcoin_cash/transactions.json) | 交易、嵌套输入输出 |
| `inputs` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_bitcoin_cash/inputs.json) | UTXO 输入 |
| `outputs` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_bitcoin_cash/outputs.json) | UTXO 输出 |
| `transactions#inputs` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_bitcoin_cash/transactions.json) | RECORD REPEATED |
| `transactions#outputs` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.crypto_bitcoin_cash/transactions.json) | RECORD REPEATED |

## 关系与证据

| 起点 | 终点 | 证据类别 | 说明 | 键或来源 |
| --- | --- | --- | --- | --- |
| `transactions` | `transactions#inputs` | 仓库结构或发布设计 | 同一对象中的字段结构 | V0.1 DWD 字段 |
| `transactions` | `transactions#outputs` | 仓库结构或发布设计 | 同一对象中的字段结构 | V0.1 DWD 字段 |
| `inputs` | `blocks` | 推测关联 | 候选键 block_hash | block_hash ↔ hash |
| `outputs` | `blocks` | 推测关联 | 候选键 block_hash | block_hash ↔ hash |
| `outputs` | `transactions` | 推测关联 | 候选键 transaction_hash | transaction_hash ↔ hash |
| `inputs` | `outputs` | 推测关联 | 候选键 spent_transaction_hash + spent_output_index | spent_transaction_hash + spent_output_index ↔ transaction_hash + index |
| `inputs` | `transactions` | 推测关联 | 候选键 transaction_hash | transaction_hash ↔ hash |
| `transactions` | `blocks` | 推测关联 | 候选键 block_hash | block_hash ↔ hash |
