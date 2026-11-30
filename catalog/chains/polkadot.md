# Polkadot · BigQuery 数据字典

快照 UTC **2026-11-26-review**。

架构标签 Account-based。Atlas 研究分类；支持重叠；所覆盖网络与数据范围见 dwd_datasets。

[返回全局目录](../index.md) · [分析口径](../data_dictionary.md)

## 数据集与表

### bigquery-public-data.crypto_polkadot

<!-- atlas-dataset bigquery-public-data.crypto_polkadot 0 0 0 -->

**Mainnet / mainnet** · THIRD_PARTY_GOOGLE_HOSTED · UNKNOWN · METADATA_ONLY

采集于 2026-11-26T11:46:52+00:00。位置 US。覆盖范围 Relay chain and indexed parachains。

用途与来源说明 Polkadot enables interoperability among blockchains through its unique relay chain and parachain architecture.  Leading parachains include Moonbeam, Astar, Nodle, Acala, and over 30 others, which like Polkadot are built with Substrate.<br><br>This dataset is an index of both the Polkadot Relay Chain and most of its parachains, and is based on an index derived from Colorful Notion's Polkaholic.io, a multichain block explorer for the Polkadot ecosystem.<br><br>Source listing: &#91;crypto_polkadot&#93;(/bigquery;cameo=analyticshub;pageName=listing-detail;pageResource=974572213039.us.polkadot_18bca7589e7.polkadot_and_polkadot_parachains_18bca877a0a)。 [发现来源](https://bigquery.googleapis.com/bigquery/v2/projects/bigquery-public-data/datasets/crypto_polkadot)

分类依据 数据集标识与链名称映射；Atlas 架构分类；侧链或执行子网按已采集范围标注；仅据 API 可访问性、结构与修订时间，生命周期待确认；公开目录上下文与数据集命名；未单列网络的链历史数据默认主网；BigQuery 原始说明中的社区或生产者署名。

[逻辑 ER 图源](../../diagrams/er/bigquery-public-data.crypto_polkadot.mmd) · 已采集 0 表、0 字段路径。

采集反馈 list_tables: linked_dataset_unlinked (HTTP 400)。

## 同链版本与跨链对照


当前同链版本或跨链数据集未达到比较条件。

## 已知限制

中文说明为 Atlas 术语解释。业务含义待核验的字段保留 API 类型与模式。同名字段可能具有不同业务语义。逻辑关联未用链上数据验证唯一性、引用完整性或基数。
