# Avalanche 数据模型

[模型目录](index.md) · [渲染 SVG](../../diagrams/modeling/avalanche.svg) · [DOT](../../diagrams/modeling/avalanche.dot)

仅限 C-Chain 的 EVM 兼容切片。P-Chain 与 X-Chain 的实体不在此图范围。

代表入口 `bigquery-public-data.goog_blockchain_avalanche_contract_chain_us`。共 1 个可读入口参加链级观察。

协议标签 EVM、ACCOUNT_BASED，证据等级 DOCUMENTED。 [来源 1](https://build.avax.network/docs/primary-network/virtual-machines) · [来源 2](https://docs.cloud.google.com/blockchain-analytics/docs/schema)

发布方建模标签 BLOCK_CONSENSUS、TRANSACTION、EXECUTION_RESULT、EVENT_LOG。 数据集已登记范围 C-Chain。

图以有据可查的子集解释实体，节点并列时保持关系未知。P 为协议关系，D 为声明关系，I 为推测关联，W 为仓库结构，L 为发布方文档关系。D 与 I 均未验证链上行级基数。

| 节点 | 基准 ODS | 节点口径 |
| --- | --- | --- |
| `blocks` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.goog_blockchain_avalanche_contract_chain_us/blocks.json) | 区块与共识 |
| `transactions` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.goog_blockchain_avalanche_contract_chain_us/transactions.json) | 交易 |
| `receipts` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.goog_blockchain_avalanche_contract_chain_us/receipts.json) | 执行结果 |
| `logs` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.goog_blockchain_avalanche_contract_chain_us/logs.json) | 事件与日志 |
| `decoded_events` | [表元数据](../../data/snapshots/2026-11-26-review/ods/tables/bigquery-public-data.goog_blockchain_avalanche_contract_chain_us/decoded_events.json) | 事件与日志 |

## 关系与证据

| 起点 | 终点 | 证据类别 | 说明 | 键或来源 |
| --- | --- | --- | --- | --- |
| `blocks` | `transactions` | 协议关系 | C-Chain 区块包含交易 | [文档](https://build.avax.network/docs/primary-network/virtual-machines) |
| `transactions` | `receipts` | 协议关系 | 执行产生回执 | [文档](https://ethereum.org/developers/docs/apis/json-rpc/) |
| `receipts` | `logs` | 协议关系 | 回执可包含日志 | [文档](https://ethereum.org/developers/docs/apis/json-rpc/) |
| `logs` | `decoded_events` | 仓库结构或发布设计 | 并列发布解码事件 | [文档](https://docs.cloud.google.com/blockchain-analytics/docs/schema) |
