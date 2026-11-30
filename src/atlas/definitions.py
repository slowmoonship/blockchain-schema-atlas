"""Published storage columns and their logical keys."""

T = "project_id dataset_id table_id"
D = "project_id dataset_id"
MEASURES = "tables:int top_level_fields:int field_paths:int nested_fields:int partitioned:int clustered:int materialized_views:int"
PAIR = "left_dataset right_dataset"
SIM = "table_names:float field_names:float field_types:float nesting:float physical_design:float"

DEFINITIONS = {}


def define(name, keys, spec, grain):
    fields = {}
    for field in (keys + " " + spec).split():
        key, _, kind = field.partition(":")
        fields[key] = kind or "str"
    DEFINITIONS[name] = dict(fields=fields, primary_key=keys.split(), grain=grain)


define("dwd_blockchains", "blockchain", "display_name blockchain_family:strings classification_basis collected_at", "公链")
define("dwd_datasets", D, """
    friendly_name description blockchain network network_type blockchain_family:strings scope provider provider_class
    location api_dataset_type linked_source_project_id linked_source_dataset_id creation_time last_modified_time lifecycle_status generation accessibility verification
    source_url source_urls:strings discovery_methods:strings classification_basis:json
    collected_at list_complete:bool listed_tables:int collected_tables:int failed_tables:int unavailable_reasons:strings
    latest_table_modified_time null_reasons:json
""", "数据集标识含未验证候选")
define("dwd_tables", T, """
    fully_qualified_name table_type api_table_type sql_table_type description creation_time last_modified_time
    num_rows:int num_bytes:int partition_type partition_field partition_granularity
    partition_expiration:int require_partition_filter:bool partition_range:json clustering_fields:strings
    primary_key:strings foreign_keys:json base_table_reference:json view_definition ddl collected_at schema_available:bool
    table_grain grain_basis strict_fingerprint structural_fingerprint null_reasons:json
""", "已返回表元数据")
define("dwd_columns", T + " field_path", """
    column_name parent_field_path ordinal_position:int nesting_depth:int data_type mode mode_reported is_nullable:bool
    is_repeated:bool description explanation_zh explanation_basis semantic_status semantic_source_url semantic_note precision:int scale:int max_length:int
    default_value_expression is_partitioning_column:bool clustering_ordinal_position:int collected_at
""", "表中单个字段路径")
define("dwd_table_constraints", T + " constraint_id", """
    constraint_type column_paths:strings referenced_project_id referenced_dataset_id referenced_table_id
    referenced_column_paths:strings enforced:bool evidence_class evidence collected_at
""", "API 声明约束")
define("dwd_table_relationships", "relationship_id", """
    from_project_id from_dataset_id from_table_id from_fields:strings
    to_project_id to_dataset_id to_table_id to_fields:strings
    evidence_class evidence source_url collected_at
""", "具有类型与字段映射的逻辑关联")
define("dwd_collection_errors", "error_id", "operation target reason http_status:int collected_at", "一次采集异常")
define("dws_blockchain_schema_summary", "blockchain", "networks:int datasets:int accessible_datasets:int " + MEASURES, "公链")
define("dws_dataset_schema_summary", D, "blockchain network network_type accessibility " + MEASURES, "数据集")
define("dws_table_type_distribution", D + " table_type", "table_count:int", "数据集及表型")
define("dws_field_type_distribution", D + " data_type mode", "field_count:int top_level_count:int nested_count:int", "数据集及字段类型、模式")
define("dws_cross_chain_table_matrix", "blockchain concept", "status native_tables:strings derived_from:strings dataset_ids:strings evidence", "公链及概念")
define("dws_schema_similarity", "comparison_type " + PAIR + " table_name", "left_blockchain right_blockchain shared_tables:int strict_match:bool structural_match:bool " + SIM, "可比较数据集对或同名表对")
define("dws_partition_clustering_summary", D + " partition_type partition_granularity clustering_signature", "table_count:int require_partition_filter_count:int", "数据集及分区聚簇设计")
define("dws_dataset_version_comparison", PAIR, """
    blockchain network left_generation right_generation comparison_status
    left_only_tables:strings right_only_tables:strings shared_tables:strings changed_schema_tables:strings
    changed_design_tables:strings left_accessibility right_accessibility
""", "同链同网络数据集对")

define("dws_dataset_identity", D, "resource_identity evidence location accessibility", "数据集访问入口及已证实资源标识")
define("dws_object_identity", T, "resource_identity evidence strict_fingerprint structural_fingerprint", "表或视图入口及等价证据")
