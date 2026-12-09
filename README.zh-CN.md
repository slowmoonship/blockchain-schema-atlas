[English](README.md)

[研究 v0.5.0：独立代币转移与资产流动](reports/token_transfer_modeling_v0.5.md) · [模型合约](catalog/token_movements/README.md)

[研究 v0.4.0：独立 DEX 数据建模](reports/independent_dex_modeling_v0.4.md) · [模型合约](catalog/dex_modeling/README.md)

# Blockchain Schema Atlas

**[访问网站](https://slowmoonship.github.io/blockchain-schema-atlas/zh-CN/)** · [Schema 浏览器](https://slowmoonship.github.io/blockchain-schema-atlas/zh-CN/explorer/) · [English website](https://slowmoonship.github.io/blockchain-schema-atlas/)

面向多个数据平台的独立研究项目，关注区块链数据架构、数据模型与数仓设计。

**当前版本 [v0.5.0](https://github.com/slowmoonship/blockchain-schema-atlas/releases/tag/v0.5.0)** · 独立代币转移与资产流动

| 平台 | 研究内容 |
| --- | --- |
| Google BigQuery | 元数据目录与公链数据模型 |
| Dune | 基于文档与源码的数据架构研究 |

浏览[平台索引](catalog/platforms.md)与[数据下载](data/README.md)。三个阶段的证据与统计口径分别列出。业务计算不依赖 Dune 生产环境或 Spellbook。

## V0.1 — Discover｜发现

[v0.1.0 BigQuery 发行](https://github.com/slowmoonship/blockchain-schema-atlas/releases/tag/v0.1.0)基于 **2026-11-26** 的元数据快照，采集时间为 `2026-11-26T11:47:30+00:00`。可运行 [`python -m atlas.public_stats`](src/atlas/public_stats.py) 复算下表。

| | |
| --- | ---: |
| 37 条已登记公链 | 30 条已建模公链 |
| 104 个数据集标识 | 53 个可读取的数据集入口 |
| 523 个表和视图入口 | 506 个逻辑对象 |
| 11,911 条字段路径 | 316 种严格 Schema |
| 30 个公链数据模型 | 12 个数仓设计模式 |
| 19 个实证案例 | |

已登记不等于已覆盖。本快照中有 7 条公链没有可读的表级元数据：0G、Aleo、Base、Celo、Kusama、MANTRA、Polkadot。另有 49 个数据集标识不可读取，2 个只有元数据登记。

### BigQuery 目录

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

## V0.2 — Understand｜理解

**2026-12-01** 快照发现 **98 个链标识**。按本次身份归一化方法确认 **79 条公链**、**81 个网络**。另有 **837 个文档关系**、**7,449 个 SQL 模型文件**及 **22,913 条静态依赖**，生产核验表为 **0**。[架构报告](reports/dune_data_architecture.md)给出十二项指标及口径，[JSON 汇总](data/dune/summary.json)可下载。

- Raw 保存链上执行对象，Decoded 解释合约事件和调用，Curated 将各协议的记录对齐为业务事实。
- 共享宏与链级模型支持跨链复用，增量合并与视图服务于不同的更新和访问需求。
- 外部 source 会影响业务覆盖范围。静态依赖描述源码关系，生产血缘仍待核验。

## V0.3 — Build｜建模

![独立链上数据建模总览](assets/social/cross_platform/01-cross-platform-overview.png)

Bitcoin、Ethereum、Solana 共建模 **13 个原生模型、5 个公共模型和 3 项业务产品**。21 个模型及产品中，**18 个具备真实样本或真实输入衍生证据**。本轮审查 **27 条表级映射、55 条字段级映射**，证实整表等价的关系为 **0**。

- **Network Activity** 保留交易纳入和执行计数的定义差异。
- **Transaction Fee Model** 验证 BTC 输入输出差额、ETH 执行费和 SOL 原生费。ETH Blob Fee 在本次验证范围外。
- **Native Asset Movement** 分别记录 BTC 输出、成功外部 ETH value 和 SOL 账户余额变化证据。

三项产品已在 BigQuery 与 DuckDB 上实际执行，同一输入、逻辑和输出字段下**观察差异为 0**。本次在未绑定计费账户的 Sandbox 完成 **14 个作业**，报告计费字节 **555 MiB**。该指标仅表示查询字节统计。本次验证为少量历史样本，不能用于整日网络指标或跨链资产流量比较。

[研究报告](reports/independent_onchain_modeling.md) · [模型目录及离线复现](catalog/cross_platform/README.md#offline-reproduction) · [脱敏汇总](data/cross_platform/evidence/review_summary.json) · [四张研究图](assets/social/cross_platform/)

## BigQuery 精选发现

除另行注明外，分数来自 `dws_schema_similarity.csv`。

- 29 对数据集在表名、字段类型、嵌套和物理设计上的分数均为 1.000。
- Bitcoin Cash、Dash、Dogecoin、Litecoin 与 Zcash 在这四项上彼此一致。Bitcoin 与 Zcash 并不一致：嵌套分数 0.952，物理设计分数 0.500。
- Google Analytics 数据集中，Arbitrum、Avalanche、Cronos、Optimism 与 Polygon 跨链一致。另一对是 Ethereum Goerli 的 analytics 数据集与 Fantom Opera，不能据此认为全部 Ethereum 发布物相同。
- Polygon 同时有 `crypto_polygon` 与 `goog_blockchain_polygon_mainnet_us`。表名分数 0.300，字段类型分数 0.496。
- `dws_object_identity.csv` 将 523 个表和视图入口归为 506 个逻辑对象。表文件上的严格指纹为 316 种。
- 12 个模式由 19 个实证案例核对。聚类切值与四种特征口径见 [METHODOLOGY.md](METHODOLOGY.md)。

## 数仓设计模式

BigQuery 的[模式目录](catalog/patterns/index.md)整理了嵌套和扁平入口、事件解码、分区与聚簇等设计。Dune 的[架构报告](reports/dune_data_architecture.md#from-execution-records-to-business-facts)讨论分层变换、跨链复用和增量物化。

## 原创研究图表

![Dune 数据架构总览](assets/social/dune/01-dune-overview.png)

[架构分层](assets/social/dune/02-dune-architecture.png) · [静态依赖概念图](assets/social/dune/03-spellbook-lineage.png) · [Dune 访问](assets/social/dune/04-open-data-access.png) · [跨平台访问比较](assets/social/dune/05-bigquery-dune-access.png)

### BigQuery 图表

[BigQuery v0.1 封面](assets/cover.png)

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

## 平台访问条件

按 2026-12-01 核验的官方文档，BigQuery Sandbox 可在每月 1 TiB 查询处理量内查询公开数据。Dune 免费档在试用结束后可浏览，执行 SQL 或访问 API 需要有效试用或付费套餐。两平台没有共同的单次查询计价单位。套餐条件及来源见[访问比较](reports/dune_accessibility_2026-12-01.md)。

## 使用数据

运行 `python scripts/cross_platform/reproduce.py` 可离线复现三个 V0.3 产品，依赖及步骤见[模型目录](catalog/cross_platform/README.md#offline-reproduction)。

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -e .
python -m unittest discover -s tests -v
python -m atlas.public_stats
```

默认测试使用已发布的 BigQuery 快照和原创 Dune 合成样例。下载与格式见[数据索引](data/README.md)，Dune 的离线测试和合法输入检查见[复现边界](METHODOLOGY.md#dune-tests-and-reproduction)。

重新采集 BigQuery 元数据需要你自己的 Application Default Credentials。已发布的快照可离线阅读。

```bash
./scripts/atlas run --date "$(date -u +%F)"
```

该命令只读取元数据。不要提交凭据。

## 方法与许可

方法说明见 [METHODOLOGY.md](METHODOLOGY.md)。来源、采集时间与再分发边界见 [DATA_SOURCES.md](DATA_SOURCES.md)。代码使用 MIT，原创文字与原创图使用 CC BY 4.0。Spellbook 归属 Dune Analytics AS，适用 BSL 1.1。见[许可](LICENSE)和[公开发行审查](reports/dune_publication_review.md)。

This project is an independent research initiative and is not affiliated with or endorsed by Google Cloud or the blockchain projects included in the atlas.

本项目是一项独立研究，与 Google Cloud、Dune Analytics AS 以及图谱中的公链项目没有从属或背书关系。

## 路线图

- [x] Google BigQuery blockchain schema catalog
- [x] Cross-chain schema comparison
- [x] Blockchain data models
- [x] Data warehouse design patterns
- [x] Dune 文档与 Spellbook 架构研究
- [ ] Cross-platform schema comparison
- [ ] Historical schema evolution tracking
- [ ] Interactive schema explorer

未勾选项是方向，不是排期。
