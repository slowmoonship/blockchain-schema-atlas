[English](README.md)

# Blockchain Schema Atlas

区块链数据结构、数据模型与数仓设计模式的公开图谱。

![封面：37 条已登记公链，30 条已建模，523 个表和视图，316 种严格 Schema](assets/cover.png)

**v0.1.0** · 元数据快照 **2026-11-26**（`2026-11-26-review`，采集时间 `2026-11-26T11:47:30+00:00`）

本仓库保存的是仓库结构元数据，不包含链上交易历史。

下列数字由已发布的 CSV 计算，入口是 [`python -m atlas.public_stats`](src/atlas/public_stats.py)。

## 研究结果

| | |
| --- | ---: |
| 37 条已登记公链 | 30 条已建模公链 |
| 104 个数据集标识 | 53 个可读取的数据集入口 |
| 523 个表和视图入口 | 506 个逻辑对象 |
| 11,911 条字段路径 | 316 种严格 Schema |
| 30 个公链数据模型 | 12 个数仓设计模式 |
| 19 个实证案例 | |

已登记不等于已覆盖。本快照中有 7 条公链没有可读的表级元数据：0G、Aleo、Base、Celo、Kusama、MANTRA、Polkadot。另有 49 个数据集标识不可读取，2 个只有元数据登记。

## 公链

已建模公链：Algorand、Aptos、Arbitrum、Avalanche、Band Protocol、Bitcoin、Bitcoin Cash、Cronos、Dash、Dogecoin、Ethereum、Ethereum Classic、Fantom、Hedera、IoTeX、Klaytn / Kaia、Litecoin、MultiversX、NEAR、Optimism、Polygon、Solana、Stellar、Sui、Tezos、Theta、TRON、XRP Ledger、Zcash、Zilliqa。

含未能读取的标识在内，完整目录见 [catalog/index.md](catalog/index.md)。

## 目录

| | |
| --- | --- |
| 公链目录与分链字典 | [catalog/index.md](catalog/index.md) |
| 字段字典 | [catalog/data_dictionary.md](catalog/data_dictionary.md) |
| 数据模型 | [catalog/models/index.md](catalog/models/index.md) |
| 数仓模式 | [catalog/patterns/index.md](catalog/patterns/index.md) |
| 图表索引 | [diagrams/index.md](diagrams/index.md) |
| Schema 目录报告 | [reports/schema_atlas_v0.1.md](reports/schema_atlas_v0.1.md) |
| 建模笔记 | [reports/blockchain_data_modeling_v0.2.md](reports/blockchain_data_modeling_v0.2.md) |

生成的研究报告为中文。英文入口是 [README.md](README.md)。

## 图

![跨链表覆盖](assets/preview/coverage.png)

[SVG](diagrams/core_table_matrix.svg) · [覆盖表](data/snapshots/2026-11-26-review/dws/dws_cross_chain_table_matrix.csv)

![Schema 相似度](assets/preview/similarity.png)

[SVG](diagrams/schema_similarity.svg) · [相似度表](data/snapshots/2026-11-26-review/dws/dws_schema_similarity.csv)

| Bitcoin · UTXO | Ethereum · 执行 |
| --- | --- |
| ![Bitcoin 数据模型](assets/preview/bitcoin.png) | ![Ethereum 数据模型](assets/preview/ethereum.png) |
| Solana · 指令 | Sui · 对象 |
| ![Solana 数据模型](assets/preview/solana.png) | ![Sui 数据模型](assets/preview/sui.png) |

未放在首页的模型：[Aptos](diagrams/modeling/aptos.svg)、[Stellar](diagrams/modeling/stellar.svg)。其余模型见 [diagrams/modeling/index.md](diagrams/modeling/index.md)。

预览 PNG 使用白色背景。可编辑的 SVG 与 DOT 保存在同一目录。

## 发现

除另行注明外，分数来自 `dws_schema_similarity.csv`。

- 29 对数据集在表名、字段类型、嵌套和物理设计上的分数均为 1.000。
- Bitcoin Cash、Dash、Dogecoin、Litecoin 与 Zcash 在这四项上彼此一致。Bitcoin 与 Zcash 并不一致：嵌套分数 0.952，物理设计分数 0.500。
- Google Analytics 数据集中，Arbitrum、Avalanche、Cronos、Optimism 与 Polygon 跨链一致。另一对是 Ethereum Goerli 的 analytics 数据集与 Fantom Opera，不能据此认为全部 Ethereum 发布物相同。
- Polygon 同时有 `crypto_polygon` 与 `goog_blockchain_polygon_mainnet_us`。表名分数 0.300，字段类型分数 0.496。
- `dws_object_identity.csv` 将 523 个表和视图入口归为 506 个逻辑对象。表文件上的严格指纹为 316 种。
- 12 个模式由 19 个实证案例核对。聚类切值与四种特征口径见 [METHODOLOGY.md](METHODOLOGY.md)。

## 数仓模式

| 模式 | 处理的结构 |
| --- | --- |
| [parent-child](catalog/patterns/parent-child.md) | 父交易与子记录 |
| [nested-array](catalog/patterns/nested-array.md) | 重复 ARRAY 与 STRUCT |
| [nested-flat](catalog/patterns/nested-flat.md) | 嵌套存储与扁平入口 |
| [execution-separation](catalog/patterns/execution-separation.md) | 交易与执行结果 |
| [decode-events](catalog/patterns/decode-events.md) | 原始日志与解码事件 |
| [state-changes](catalog/patterns/state-changes.md) | 当前状态与变更 |
| [versions](catalog/patterns/versions.md) | 并行版本 |
| [address-access](catalog/patterns/address-access.md) | 面向地址的访问表 |
| [partition-cluster](catalog/patterns/partition-cluster.md) | 时间分区与聚簇 |
| [materialized-access](catalog/patterns/materialized-access.md) | 物化访问路径 |
| [precise-amount](catalog/patterns/precise-amount.md) | 精确整数金额与可读刻度 |
| [shared-schema](catalog/patterns/shared-schema.md) | 跨链复用的同一套发布结构 |

## 使用数据

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -e .
python -m unittest discover -s tests -v
python -m atlas.public_stats
```

表格式与未公开文件见 [data/README.md](data/README.md)。同一张规范化表的 CSV、JSON 与 Parquet 行内容一致。

重新采集需要你自己的 Application Default Credentials，阅读本快照不需要凭据。

```bash
./scripts/atlas run --date "$(date -u +%F)"
```

该命令只读取元数据。不要提交凭据。

## 方法与许可

方法说明见 [METHODOLOGY.md](METHODOLOGY.md)。来源、采集时间与再分发边界见 [DATA_SOURCES.md](DATA_SOURCES.md)。代码使用 MIT，原创文字与原创图使用 CC BY 4.0。发布方字段描述、数据集描述和视图 SQL 不属于 SlowMoonShip。见 [LICENSE](LICENSE)。

This project is an independent research initiative and is not affiliated with or endorsed by Google Cloud or the blockchain projects included in the atlas.

本项目是一项独立研究，与 Google Cloud 以及图谱中的公链项目没有从属或背书关系。

## 路线图

- [x] Google BigQuery blockchain schema catalog
- [x] Cross-chain schema comparison
- [x] Blockchain data models
- [x] Data warehouse design patterns
- [ ] Additional blockchain data providers
- [ ] Cross-platform schema comparison
- [ ] Historical schema evolution tracking
- [ ] Interactive schema explorer

未勾选项是方向，不是排期。

## SlowMoonShip

SlowMoonShip 发布独立的数据研究。Blockchain Schema Atlas 是其中一项。核对快照不需要 SlowMoonShip 账号。勘误请给出公开的数据集标识。
