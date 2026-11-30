from ..common import ROOT
from .evidence import SNAPSHOT

BASE = ROOT / "data/snapshots" / SNAPSHOT
OUT = ROOT / "data/modeling/v0.2"
SCHEMAS = {}


def product(name, keys, spec, grain):
    typed = [s.split(":") if ":" in s else [s, "str"] for s in spec.split()]
    SCHEMAS[name] = dict(primary_key=keys.split(), fields=dict(typed), grain=grain)


product("dwd_table_semantic_labels", "project_id dataset_id table_id label", """
    project_id dataset_id table_id label label_zh method confidence evidence source_url evidence_path snapshot
""", "一条 BigQuery 对象和一个语义标签")
product("dwd_schema_design_patterns", "pattern_id", """
    pattern_id name purpose advantages tradeoffs applicable unsuitable warehouse_guidance method snapshot
""", "一个经证据核验的设计模式")
product("dwd_schema_pattern_examples", "pattern_id example_id", """
    pattern_id example_id tables:strings evidence:json note method source_urls:strings snapshot
""", "一个模式所引用的一组真实对象及核验结果")
product("dwd_chain_models", "blockchain", """
    blockchain display_name representative protocol_labels:strings protocol_basis protocol_sources:strings
    warehouse_labels:strings summary source_scope dataset_count:int snapshot nodes:json edges:json
""", "一条具备可读元数据的链及其有范围的模型图")
product("dws_dataset_feature_vectors", "project_id dataset_id variant", """
    project_id dataset_id variant representative blockchain provider eligible:bool selection_reason blind_id
    method table_count:int field_count:int table_names:strings field_paths:strings qualified_fields:strings
    type_counts:json object_type_counts:json nested_ratio:float max_depth:int repeated_ratio:float
    shape_counts:json partition_strategies:json clustering_strategies:json view_ratio:float
    materialized_view_ratio:float excluded_objects:strings blind_payload:json structure_fingerprint
""", "可读数据集入口 × 特征口径（别名也保留）")
product("dws_schema_clusters", "variant row_kind node_id", """
    variant row_kind node_id left_node right_node distance:float members:int cut:float cluster_id
    project_id dataset_id blockchain
""", "层次聚类的一次合并 MERGE 或一个叶节点 MEMBER")
