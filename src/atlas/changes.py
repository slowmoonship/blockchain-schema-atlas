from .analyze import group, identifier
from .common import read, rows


def diff(before, after):
    result = []

    def emit(change, key, old=None, new=None, basis=None):
        result.append(dict(change=change, identifier=key, before=old, after=new, basis=basis))

    left = {identifier(d): d for d in rows(before, "dwd_datasets")}
    right = {identifier(d): d for d in rows(after, "dwd_datasets")}
    left_chains = {d["blockchain"] for d in left.values()}
    right_chains = {d["blockchain"] for d in right.values()}
    for chain in sorted(right_chains - left_chains):
        emit("CHAIN_DISCOVERED", chain, basis="新快照的发现范围")
    for key in sorted(right.keys() - left.keys()):
        emit("DATASET_DISCOVERED", key, new=right[key]["verification"], basis="首次进入注册表")
    for key in sorted(left.keys() - right.keys()):
        emit("DATASET_UNOBSERVED", key, old=left[key]["verification"], basis="后一次发现未观察到标识；原因待核验")

    observations = [read(root / "ods/collection.json")["datasets"] for root in (before, after)]
    table_sets = [{identifier(t, 3): t for t in rows(root, "dwd_tables")} for root in (before, after)]
    field_sets = [group(rows(root, "dwd_columns"), lambda r: identifier(r, 3)) for root in (before, after)]
    for key in sorted(left.keys() & right.keys()):
        for col in ("accessibility", "lifecycle_status", "verification"):
            if left[key][col] != right[key][col]:
                emit("DATASET_" + col.upper() + "_CHANGED", key, left[key][col], right[key][col])
        old_source = (left[key].get("linked_source_project_id"), left[key].get("linked_source_dataset_id"))
        new_source = (right[key].get("linked_source_project_id"), right[key].get("linked_source_dataset_id"))
        if all(old_source) and all(new_source) and old_source != new_source:
            emit("DATASET_LINK_TARGET_CHANGED", key, old_source, new_source, "两次 API 均披露源数据集")
        a, b = (o[key] for o in observations)
        an, bn = (set(v["listed_ids"]) for v in (a, b))
        for name in sorted(an - bn):
            emit("TABLE_REMOVED_FROM_LIST" if b["list_complete"] and b["get_dataset"] else "TABLE_UNOBSERVED",
                 key + "." + name,
                 basis="完整新表列表中缺失；可见性变化仍可能影响列表" if b["list_complete"] and b["get_dataset"]
                 else "后一次采集不完整")
        for name in sorted(bn - an):
            emit("TABLE_ADDED_TO_LIST" if a["list_complete"] and a["get_dataset"] else "TABLE_NEWLY_OBSERVED",
                 key + "." + name,
                 basis="完整旧表列表中缺失" if a["list_complete"] and a["get_dataset"] else "旧快照表列表不完整")
        for name in sorted(an & bn):
            fq = key + "." + name
            ta, tb = (m.get(fq) for m in table_sets)
            if ta is None and tb is None:
                continue
            if ta is None or tb is None:
                emit("TABLE_METADATA_UNVERIFIABLE", fq, ta is not None, tb is not None)
                continue
            partition = ("partition_type", "partition_field", "partition_granularity",
                         "partition_range", "partition_expiration", "require_partition_filter")
            if any(ta[k] != tb[k] for k in partition):
                emit("PARTITION_CHANGED", fq, {k: ta[k] for k in partition}, {k: tb[k] for k in partition})
            if ta["clustering_fields"] != tb["clustering_fields"]:
                emit("CLUSTERING_CHANGED", fq, ta["clustering_fields"], tb["clustering_fields"])
            if not (ta["schema_available"] and tb["schema_available"]):
                if ta["schema_available"] != tb["schema_available"]:
                    emit("SCHEMA_UNVERIFIABLE", fq, ta["schema_available"], tb["schema_available"])
                continue
            for col in ("strict_fingerprint", "structural_fingerprint"):
                if ta[col] != tb[col]:
                    emit(col.upper() + "_CHANGED", fq, ta[col], tb[col])
            ca, cb = ({c["field_path"]: c for c in m[fq]} for m in field_sets)
            for name in sorted(ca.keys() - cb.keys()):
                emit("FIELD_REMOVED", fq + "." + name, old=ca[name]["data_type"])
            for name in sorted(cb.keys() - ca.keys()):
                emit("FIELD_ADDED", fq + "." + name, new=cb[name]["data_type"])
            for name in sorted(ca.keys() & cb.keys()):
                for col in ("data_type", "mode", "description", "precision", "scale", "max_length", "default_value_expression"):
                    if ca[name][col] != cb[name][col]:
                        emit(f"FIELD_{col.upper()}_CHANGED", fq + "." + name, ca[name][col], cb[name][col])
    return result
