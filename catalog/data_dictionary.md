# Atlas 数据字典与主键

所有 DWD/DWS 在 UTC 快照下交付 JSON、CSV、Parquet。json 列在 JSON 中为对象或数组，在 Parquet 中为规范 JSON 字符串。strings 在 Parquet 中为字符串数组。CSV 的空值使用 `\N`，字面反斜杠字符串添加一个反斜杠，数组和对象用规范 JSON。

字段序号为同父级 1 起算。深度为顶层 0 起算。BigQuery 原始类型与 mode 都保留。mode 缺省取 NULLABLE。REPEATED 按 ARRAY 解释。分区过期使用毫秒。

ACCESSIBLE 表示完整表列表可读且所有表元数据读取成功。PARTIAL 表示部分失败。METADATA_ONLY 表示仅数据集属性可读。UNAVAILABLE 表示未取得可用元数据。候选的 0 表表示本次采到 0 表。

## Schema 指纹与相似度

严格指纹按父子序号排列，哈希路径、API 类型、mode、精度、小数位及长度。结构指纹排序后哈希同样的属性并统一 BigQuery 类型别名。分区和聚簇独立比对。

表名相似度是规范化表名集合的 Jaccard。同类表依次比较字段路径、路径与规范类型、父子路径与模式、分区及带顺序的聚簇设计。数据集的后四项为共同表的均值。两个空特征集合计 1，无法比较计空。匹配依赖名称，字段名称相同不代表业务语义相同。

## dwd_blockchains

粒度为公链。主键为 `blockchain`。

| 字段名 | 存储类型 | 定义 |
| --- | --- | --- |
| `blockchain` | str | blockchain |
| `display_name` | str | display · 名称 |
| `blockchain_family` | strings | blockchain · family |
| `classification_basis` | str | Atlas 人工分类的依据 |
| `collected_at` | str | 采集或形成分类的 UTC 时间 |

## dwd_datasets

粒度为数据集标识含未验证候选。主键为 `project_id`, `dataset_id`。

| 字段名 | 存储类型 | 定义 |
| --- | --- | --- |
| `project_id` | str | 项目 · 标识 |
| `dataset_id` | str | 数据集 · 标识 |
| `friendly_name` | str | friendly · 名称 |
| `description` | str | API 原始说明 |
| `blockchain` | str | blockchain |
| `network` | str | 网络 |
| `network_type` | str | 网络 · 类型 |
| `blockchain_family` | strings | blockchain · family |
| `scope` | str | scope |
| `provider` | str | provider |
| `provider_class` | str | provider · class |
| `location` | str | location |
| `api_dataset_type` | str | api · 数据集 · 类型 |
| `linked_source_project_id` | str | linked · 来源 · 项目 · 标识 |
| `linked_source_dataset_id` | str | linked · 来源 · 数据集 · 标识 |
| `creation_time` | str | creation · 时间 |
| `last_modified_time` | str | last · modified · 时间 |
| `lifecycle_status` | str | lifecycle · 状态 |
| `generation` | str | generation |
| `accessibility` | str | API 范围内的可访问性及完整性 |
| `verification` | str | API 实证、文档候选或历史标识探测 |
| `source_url` | str | 代表性发现来源或元数据接口 |
| `source_urls` | strings | 来源 · urls |
| `discovery_methods` | strings | discovery · methods |
| `classification_basis` | json | Atlas 人工分类的依据 |
| `collected_at` | str | 采集或形成分类的 UTC 时间 |
| `list_complete` | bool | list · complete |
| `listed_tables` | int | listed · tables |
| `collected_tables` | int | collected · tables |
| `failed_tables` | int | failed · tables |
| `unavailable_reasons` | strings | unavailable · reasons |
| `latest_table_modified_time` | str | latest · 表 · modified · 时间 |
| `null_reasons` | json | 可空字段未填充的原因 |

## dwd_tables

粒度为已返回表元数据。主键为 `project_id`, `dataset_id`, `table_id`。

| 字段名 | 存储类型 | 定义 |
| --- | --- | --- |
| `project_id` | str | 项目 · 标识 |
| `dataset_id` | str | 数据集 · 标识 |
| `table_id` | str | 表 · 标识 |
| `fully_qualified_name` | str | fully · qualified · 名称 |
| `table_type` | str | 表 · 类型 |
| `api_table_type` | str | api · 表 · 类型 |
| `sql_table_type` | str | sql · 表 · 类型 |
| `description` | str | API 原始说明 |
| `creation_time` | str | creation · 时间 |
| `last_modified_time` | str | last · modified · 时间 |
| `num_rows` | int | API 行数统计元数据 |
| `num_bytes` | int | API 存储字节数统计元数据 |
| `partition_type` | str | 分区 · 类型 |
| `partition_field` | str | 分区 · 字段 |
| `partition_granularity` | str | 分区 · granularity |
| `partition_expiration` | int | API 分区到期相对时间，毫秒 |
| `require_partition_filter` | bool | require · 分区 · filter |
| `partition_range` | json | 分区 · range |
| `clustering_fields` | strings | 聚簇 · fields |
| `primary_key` | strings | primary · 键 |
| `foreign_keys` | json | foreign · keys |
| `base_table_reference` | json | base · 表 · reference |
| `view_definition` | str | view · definition |
| `ddl` | str | ddl |
| `collected_at` | str | 采集或形成分类的 UTC 时间 |
| `schema_available` | bool | API 返回字段列表 |
| `table_grain` | str | 表 · grain |
| `grain_basis` | str | grain · basis |
| `strict_fingerprint` | str | 基于有序字段路径的 SHA-256 |
| `structural_fingerprint` | str | 基于排序路径与类型别名归一的 SHA-256 |
| `null_reasons` | json | 可空字段未填充的原因 |

## dwd_columns

粒度为表中单个字段路径。主键为 `project_id`, `dataset_id`, `table_id`, `field_path`。

| 字段名 | 存储类型 | 定义 |
| --- | --- | --- |
| `project_id` | str | 项目 · 标识 |
| `dataset_id` | str | 数据集 · 标识 |
| `table_id` | str | 表 · 标识 |
| `field_path` | str | 从表根字段开始以点连接的完整路径 |
| `column_name` | str | 列 · 名称 |
| `parent_field_path` | str | 直接父字段路径，顶层为空 |
| `ordinal_position` | int | 字段在当前父级下自 1 起算的序号 |
| `nesting_depth` | int | 字段祖先节点数 |
| `data_type` | str | data · 类型 |
| `mode` | str | mode |
| `mode_reported` | str | mode · reported |
| `is_nullable` | bool | is · nullable |
| `is_repeated` | bool | is · repeated |
| `description` | str | API 原始说明 |
| `explanation_zh` | str | 独立中文解释 |
| `explanation_basis` | str | explanation · basis |
| `semantic_status` | str | semantic · 状态 |
| `semantic_source_url` | str | semantic · 来源 · url |
| `semantic_note` | str | semantic · note |
| `precision` | int | precision |
| `scale` | int | scale |
| `max_length` | int | max · length |
| `default_value_expression` | str | default · value · expression |
| `is_partitioning_column` | bool | is · partitioning · 列 |
| `clustering_ordinal_position` | int | 聚簇 · ordinal · position |
| `collected_at` | str | 采集或形成分类的 UTC 时间 |

## dwd_table_constraints

粒度为API 声明约束。主键为 `project_id`, `dataset_id`, `table_id`, `constraint_id`。

| 字段名 | 存储类型 | 定义 |
| --- | --- | --- |
| `project_id` | str | 项目 · 标识 |
| `dataset_id` | str | 数据集 · 标识 |
| `table_id` | str | 表 · 标识 |
| `constraint_id` | str | constraint · 标识 |
| `constraint_type` | str | constraint · 类型 |
| `column_paths` | strings | 列 · paths |
| `referenced_project_id` | str | referenced · 项目 · 标识 |
| `referenced_dataset_id` | str | referenced · 数据集 · 标识 |
| `referenced_table_id` | str | referenced · 表 · 标识 |
| `referenced_column_paths` | strings | referenced · 列 · paths |
| `enforced` | bool | enforced |
| `evidence_class` | str | DECLARED、DOCUMENTED 或 INFERRED |
| `evidence` | str | evidence |
| `collected_at` | str | 采集或形成分类的 UTC 时间 |

## dwd_table_relationships

粒度为具有类型与字段映射的逻辑关联。主键为 `relationship_id`。

| 字段名 | 存储类型 | 定义 |
| --- | --- | --- |
| `relationship_id` | str | relationship · 标识 |
| `from_project_id` | str | 起始 · 项目 · 标识 |
| `from_dataset_id` | str | 起始 · 数据集 · 标识 |
| `from_table_id` | str | 起始 · 表 · 标识 |
| `from_fields` | strings | 起始 · fields |
| `to_project_id` | str | 目标 · 项目 · 标识 |
| `to_dataset_id` | str | 目标 · 数据集 · 标识 |
| `to_table_id` | str | 目标 · 表 · 标识 |
| `to_fields` | strings | 目标 · fields |
| `evidence_class` | str | DECLARED、DOCUMENTED 或 INFERRED |
| `evidence` | str | evidence |
| `source_url` | str | 代表性发现来源或元数据接口 |
| `collected_at` | str | 采集或形成分类的 UTC 时间 |

## dwd_collection_errors

粒度为一次采集异常。主键为 `error_id`。

| 字段名 | 存储类型 | 定义 |
| --- | --- | --- |
| `error_id` | str | error · 标识 |
| `operation` | str | operation |
| `target` | str | target |
| `reason` | str | reason |
| `http_status` | int | http · 状态 |
| `collected_at` | str | 采集或形成分类的 UTC 时间 |

## dws_blockchain_schema_summary

粒度为公链。主键为 `blockchain`。

| 字段名 | 存储类型 | 定义 |
| --- | --- | --- |
| `blockchain` | str | blockchain |
| `networks` | int | networks |
| `datasets` | int | datasets |
| `accessible_datasets` | int | accessible · datasets |
| `tables` | int | tables |
| `top_level_fields` | int | 顶层 · level · fields |
| `field_paths` | int | 字段 · paths |
| `nested_fields` | int | 嵌套 · fields |
| `partitioned` | int | partitioned |
| `clustered` | int | clustered |
| `materialized_views` | int | materialized · views |

## dws_dataset_schema_summary

粒度为数据集。主键为 `project_id`, `dataset_id`。

| 字段名 | 存储类型 | 定义 |
| --- | --- | --- |
| `project_id` | str | 项目 · 标识 |
| `dataset_id` | str | 数据集 · 标识 |
| `blockchain` | str | blockchain |
| `network` | str | 网络 |
| `network_type` | str | 网络 · 类型 |
| `accessibility` | str | API 范围内的可访问性及完整性 |
| `tables` | int | tables |
| `top_level_fields` | int | 顶层 · level · fields |
| `field_paths` | int | 字段 · paths |
| `nested_fields` | int | 嵌套 · fields |
| `partitioned` | int | partitioned |
| `clustered` | int | clustered |
| `materialized_views` | int | materialized · views |

## dws_table_type_distribution

粒度为数据集及表型。主键为 `project_id`, `dataset_id`, `table_type`。

| 字段名 | 存储类型 | 定义 |
| --- | --- | --- |
| `project_id` | str | 项目 · 标识 |
| `dataset_id` | str | 数据集 · 标识 |
| `table_type` | str | 表 · 类型 |
| `table_count` | int | 表 · 数量 |

## dws_field_type_distribution

粒度为数据集及字段类型、模式。主键为 `project_id`, `dataset_id`, `data_type`, `mode`。

| 字段名 | 存储类型 | 定义 |
| --- | --- | --- |
| `project_id` | str | 项目 · 标识 |
| `dataset_id` | str | 数据集 · 标识 |
| `data_type` | str | data · 类型 |
| `mode` | str | mode |
| `field_count` | int | 字段 · 数量 |
| `top_level_count` | int | 顶层 · level · 数量 |
| `nested_count` | int | 嵌套 · 数量 |

## dws_cross_chain_table_matrix

粒度为公链及概念。主键为 `blockchain`, `concept`。

| 字段名 | 存储类型 | 定义 |
| --- | --- | --- |
| `blockchain` | str | blockchain |
| `concept` | str | concept |
| `status` | str | 状态 |
| `native_tables` | strings | native · tables |
| `derived_from` | strings | derived · 起始 |
| `dataset_ids` | strings | 数据集 · ids |
| `evidence` | str | evidence |

## dws_schema_similarity

粒度为可比较数据集对或同名表对。主键为 `comparison_type`, `left_dataset`, `right_dataset`, `table_name`。

| 字段名 | 存储类型 | 定义 |
| --- | --- | --- |
| `comparison_type` | str | comparison · 类型 |
| `left_dataset` | str | 左侧完整项目.数据集标识 |
| `right_dataset` | str | 右侧完整项目.数据集标识 |
| `table_name` | str | 表 · 名称 |
| `left_blockchain` | str | left · blockchain |
| `right_blockchain` | str | right · blockchain |
| `shared_tables` | int | shared · tables |
| `strict_match` | bool | strict · match |
| `structural_match` | bool | structural · match |
| `table_names` | float | 规范化表名集合 Jaccard |
| `field_names` | float | 字段路径集合 Jaccard |
| `field_types` | float | 字段路径与标准化类型对的集合 Jaccard |
| `nesting` | float | 嵌套结构特征的 Jaccard |
| `physical_design` | float | 分区与排序后的聚簇特征 Jaccard |

## dws_partition_clustering_summary

粒度为数据集及分区聚簇设计。主键为 `project_id`, `dataset_id`, `partition_type`, `partition_granularity`, `clustering_signature`。

| 字段名 | 存储类型 | 定义 |
| --- | --- | --- |
| `project_id` | str | 项目 · 标识 |
| `dataset_id` | str | 数据集 · 标识 |
| `partition_type` | str | 分区 · 类型 |
| `partition_granularity` | str | 分区 · granularity |
| `clustering_signature` | str | 聚簇 · signature |
| `table_count` | int | 表 · 数量 |
| `require_partition_filter_count` | int | require · 分区 · filter · 数量 |

## dws_dataset_version_comparison

粒度为同链同网络数据集对。主键为 `left_dataset`, `right_dataset`。

| 字段名 | 存储类型 | 定义 |
| --- | --- | --- |
| `left_dataset` | str | 左侧完整项目.数据集标识 |
| `right_dataset` | str | 右侧完整项目.数据集标识 |
| `blockchain` | str | blockchain |
| `network` | str | 网络 |
| `left_generation` | str | left · generation |
| `right_generation` | str | right · generation |
| `comparison_status` | str | comparison · 状态 |
| `left_only_tables` | strings | left · only · tables |
| `right_only_tables` | strings | right · only · tables |
| `shared_tables` | strings | shared · tables |
| `changed_schema_tables` | strings | changed · schema · tables |
| `changed_design_tables` | strings | changed · design · tables |
| `left_accessibility` | str | left · accessibility |
| `right_accessibility` | str | right · accessibility |

## dws_dataset_identity

粒度为数据集访问入口及已证实资源标识。主键为 `project_id`, `dataset_id`。

| 字段名 | 存储类型 | 定义 |
| --- | --- | --- |
| `project_id` | str | 项目 · 标识 |
| `dataset_id` | str | 数据集 · 标识 |
| `resource_identity` | str | resource · identity |
| `evidence` | str | evidence |
| `location` | str | location |
| `accessibility` | str | API 范围内的可访问性及完整性 |

## dws_object_identity

粒度为表或视图入口及等价证据。主键为 `project_id`, `dataset_id`, `table_id`。

| 字段名 | 存储类型 | 定义 |
| --- | --- | --- |
| `project_id` | str | 项目 · 标识 |
| `dataset_id` | str | 数据集 · 标识 |
| `table_id` | str | 表 · 标识 |
| `resource_identity` | str | resource · identity |
| `evidence` | str | evidence |
| `strict_fingerprint` | str | 基于有序字段路径的 SHA-256 |
| `structural_fingerprint` | str | 基于排序路径与类型别名归一的 SHA-256 |
