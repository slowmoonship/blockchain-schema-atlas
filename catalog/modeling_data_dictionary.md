# V0.2 数据字典

输入快照 2026-11-26-review。输出见 data/modeling/v0.2。

三个导出格式逐值一致。CSV 的空值写为字面量 `\N`；实际以反斜线开头的字符串多写一个反斜线。对象和数组用规范 JSON，Parquet 的 strings 列为数组，json 列为 JSON 文本。

口径由 variant 区分。距离权重依次为表名 .22、表限定字段 .28、类型 .15、形态 .15、设计 .12、表型 .08。集合使用 Jaccard 距离，类型与对象类型计数先归一化再计算总变差，形态标量用平均绝对差。形态包括嵌套率、重复率、以 8 为上限归一化的深度和五类命名形态的字段与表比例。样本空时比例为 NULL。物理设计比较分区类型、粒度、字段及有序的聚簇字段集合，完整范围和分区过滤属性仍保存在输出。两边均空的集合距离为 0。匿名 ID 的字典序确定并列处理。

## dwd_table_semantic_labels

一条 BigQuery 对象和一个语义标签。主键为 `project_id`、`dataset_id`、`table_id`、`label`。

| 字段 | 物理类型约定 | 语义 |
| --- | --- | --- |
| `project_id` | str | 原始发布对象所属 BigQuery 项目 |
| `dataset_id` | str | 项目内数据集标识 |
| `table_id` | str | 大小写和空格均按 BigQuery 回包保留的对象标识 |
| `label` | str | 可多选的分类代码 |
| `label_zh` | str | 分类名称 |
| `method` | str | 产生该行的方法和证据出处类型 |
| `confidence` | str | HIGH、MEDIUM 或 UNKNOWN；表示此标签的证据等级 |
| `evidence` | str | 原始属性、字段模式与真实对象指纹或标签证据 |
| `source_url` | str | 出版方直接证实的外部链接，缺省时沿 evidence_path 核查 |
| `evidence_path` | str | V0.1 ODS 相对仓库路径 |
| `snapshot` | str | 全部实证引用的封版快照 |

## dwd_schema_design_patterns

一个经证据核验的设计模式。主键为 `pattern_id`。

| 字段 | 物理类型约定 | 语义 |
| --- | --- | --- |
| `pattern_id` | str | 模式的稳定短标识 |
| `name` | str | 模式名称 |
| `purpose` | str | 模式针对的仓库使用场景 |
| `advantages` | str | 可能受益的查询或维护路径 |
| `tradeoffs` | str | 实现和查询引入的代价 |
| `applicable` | str | 适用条件 |
| `unsuitable` | str | 不适用条件 |
| `warehouse_guidance` | str | 向其他数仓迁移时的具体实现要点 |
| `method` | str | 产生该行的方法和证据出处类型 |
| `snapshot` | str | 全部实证引用的封版快照 |

## dwd_schema_pattern_examples

一个模式所引用的一组真实对象及核验结果。主键为 `pattern_id`、`example_id`。

| 字段 | 物理类型约定 | 语义 |
| --- | --- | --- |
| `pattern_id` | str | 模式的稳定短标识 |
| `example_id` | str | 在模式内稳定的案例编号 |
| `tables` | strings | 有证据的全限定对象标识 |
| `evidence` | json | 原始属性、字段模式与真实对象指纹或标签证据 |
| `note` | str | 案例口径与解释界限 |
| `method` | str | 产生该行的方法和证据出处类型 |
| `source_urls` | strings | 案例所用发布或协议参考链接 |
| `snapshot` | str | 全部实证引用的封版快照 |

## dwd_chain_models

一条具备可读元数据的链及其有范围的模型图。主键为 `blockchain`。

| 字段 | 物理类型约定 | 语义 |
| --- | --- | --- |
| `blockchain` | str | 快照分类中的链标识 |
| `display_name` | str | 链的展示名称 |
| `representative` | str | 所用代表项目和数据集 |
| `protocol_labels` | strings | 可重叠的协议架构标签 |
| `protocol_basis` | str | 协议标签的来源等级 |
| `protocol_sources` | strings | 独立核验时的原始文档链接 |
| `warehouse_labels` | strings | 代表入口存在实测对象的建模标签 |
| `summary` | str | 模型图的交易分解说明 |
| `source_scope` | str | 封版快照所登记的范围 |
| `dataset_count` | int | 此链完整可读的入口数 |
| `snapshot` | str | 全部实证引用的封版快照 |
| `nodes` | json | 被展示的真实对象或字段及其角色 |
| `edges` | json | 有向、分类型的图边及其来源/键 |

## dws_dataset_feature_vectors

可读数据集入口 × 特征口径（别名也保留）。主键为 `project_id`、`dataset_id`、`variant`。

| 字段 | 物理类型约定 | 语义 |
| --- | --- | --- |
| `project_id` | str | 原始发布对象所属 BigQuery 项目 |
| `dataset_id` | str | 项目内数据集标识 |
| `variant` | str | RAW、DEDUP、CORE 或 STANDARDIZED |
| `representative` | str | 所用代表项目和数据集 |
| `blockchain` | str | 快照分类中的链标识 |
| `provider` | str | 在聚类后用于解释的发布方 |
| `eligible` | bool | 是否实际进入此口径聚类 |
| `selection_reason` | str | INCLUDED、ALIAS 或 EMPTY_AFTER_FILTER |
| `blind_id` | str | 用于层次排序的稳定匿名入口标识 |
| `method` | str | 产生该行的方法和证据出处类型 |
| `table_count` | int | 本口径保留的实际对象数 |
| `field_count` | int | 保留对象的字段路径总数 |
| `table_names` | strings | 对象名集合 |
| `field_paths` | strings | 不限定表名的字段路径集合 |
| `qualified_fields` | strings | 以表名限定的字段路径集合 |
| `type_counts` | json | 字段类型直方图 |
| `object_type_counts` | json | BigQuery 对象类型直方图 |
| `nested_ratio` | float | 非顶层字段占全部字段路径的比例 |
| `max_depth` | int | 最深字段层级，顶层为 0 |
| `repeated_ratio` | float | 模式 REPEATED 的字段占全部字段路径的比例 |
| `shape_counts` | json | 五类命名形态的字段或对象计数 |
| `partition_strategies` | json | 分区策略的可审计属性及表数 |
| `clustering_strategies` | json | 按排序保留的聚簇字段签名及使用对象数 |
| `view_ratio` | float | 普通 VIEW 占对象数的比例 |
| `materialized_view_ratio` | float | 物化视图占对象数的比例 |
| `excluded_objects` | strings | 代表数据集内本口径排除的对象列表 |
| `blind_payload` | json | 实际参与距离的遮蔽结构向量 |
| `structure_fingerprint` | str | blind_payload 规范 JSON 的 SHA-256 |

## dws_schema_clusters

层次聚类的一次合并 MERGE 或一个叶节点 MEMBER。主键为 `variant`、`row_kind`、`node_id`。

| 字段 | 物理类型约定 | 语义 |
| --- | --- | --- |
| `variant` | str | RAW、DEDUP、CORE 或 STANDARDIZED |
| `row_kind` | str | MERGE 为树的内部节点，MEMBER 为实际参与聚类的叶 |
| `node_id` | str | 匿名叶 ID 或当前口径稳定合并节点 ID |
| `left_node` | str | 合并输入节点之一 |
| `right_node` | str | 合并输入的另一个节点 |
| `distance` | float | 平均链接合并高度，范围 0 至 1 |
| `members` | int | 节点的叶数；MEMBER 行恒为 1 |
| `cut` | float | 从完整树读出 MEMBER 簇的距离阈值 |
| `cluster_id` | str | 指定 cut 下该叶归属的层次节点 |
| `project_id` | str | 原始发布对象所属 BigQuery 项目 |
| `dataset_id` | str | 项目内数据集标识 |
| `blockchain` | str | 快照分类中的链标识 |
