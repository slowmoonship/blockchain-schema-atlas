"""Headline figures for the public release, computed from the published tables."""

import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SNAPSHOT = "2026-11-26-review"
NULL = r"\N"
SCORE_FIELDS = ("table_names", "field_types", "nesting", "physical_design")
BITCOIN_LIKE = ("bitcoin_cash", "dash", "dogecoin", "litecoin", "zcash")
BITCOIN_LIKE_DATASETS = {
    "bitcoin_cash": "bigquery-public-data.crypto_bitcoin_cash",
    "dash": "bigquery-public-data.crypto_dash",
    "dogecoin": "bigquery-public-data.crypto_dogecoin",
    "litecoin": "bigquery-public-data.crypto_litecoin",
    "zcash": "bigquery-public-data.crypto_zcash",
}


def rows(path):
    with Path(path).open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def number(value):
    if value in (None, "", NULL):
        return None
    return float(value)


def snapshot_dir(root=ROOT):
    return Path(root) / "data" / "snapshots" / SNAPSHOT


def modeling_dir(root=ROOT):
    return Path(root) / "data" / "modeling" / "v0.2"


def comma(value):
    return f"{value:,}"


def statistics(root=ROOT):
    root = Path(root)
    snap = snapshot_dir(root)
    model = modeling_dir(root)
    blockchains = rows(snap / "dwd" / "dwd_blockchains.csv")
    datasets = rows(snap / "dwd" / "dwd_datasets.csv")
    tables = rows(snap / "dwd" / "dwd_tables.csv")
    columns = rows(snap / "dwd" / "dwd_columns.csv")
    objects = rows(snap / "dws" / "dws_object_identity.csv")
    models = rows(model / "dwd" / "dwd_chain_models.csv")
    patterns = rows(model / "dwd" / "dwd_schema_design_patterns.csv")
    examples = rows(model / "dwd" / "dwd_schema_pattern_examples.csv")
    names = {row["blockchain"]: row["display_name"] for row in blockchains}
    modeled = {row["blockchain"] for row in models}
    strict = {
        row["strict_fingerprint"]
        for row in tables
        if row.get("strict_fingerprint") not in (None, "", NULL)
    }
    return {
        "snapshot": SNAPSHOT,
        "snapshot_date": "2026-11-26",
        "registered_blockchains": len(blockchains),
        "modeled_blockchains": len(modeled),
        "unmodeled_blockchains": sorted(names[key] for key in names if key not in modeled),
        "dataset_identifiers": len(datasets),
        "accessible_datasets": sum(row["accessibility"] == "ACCESSIBLE" for row in datasets),
        "unavailable_datasets": sum(row["accessibility"] == "UNAVAILABLE" for row in datasets),
        "metadata_only_datasets": sum(row["accessibility"] == "METADATA_ONLY" for row in datasets),
        "table_entries": len(tables),
        "logical_objects": len({row["resource_identity"] for row in objects}),
        "field_paths": len(columns),
        "strict_schemas": len(strict),
        "data_models": len(models),
        "design_patterns": len(patterns),
        "pattern_examples": len(examples),
        "accessible_providers": sorted({
            row["provider"]
            for row in datasets
            if row["accessibility"] == "ACCESSIBLE" and row["provider"] not in ("", NULL)
        }),
    }


def phrases(stats):
    """Exact strings the public READMEs use for the sealed figures."""
    return {
        "registered_blockchains": f"{stats['registered_blockchains']} registered blockchains",
        "modeled_blockchains": f"{stats['modeled_blockchains']} modeled blockchains",
        "dataset_identifiers": f"{stats['dataset_identifiers']} dataset identifiers",
        "accessible_datasets": f"{stats['accessible_datasets']} accessible dataset entries",
        "table_entries": f"{stats['table_entries']} table and view entries",
        "logical_objects": f"{stats['logical_objects']} logical objects",
        "field_paths": f"{comma(stats['field_paths'])} field paths",
        "strict_schemas": f"{stats['strict_schemas']} strict schemas",
        "data_models": f"{stats['data_models']} blockchain data models",
        "design_patterns": f"{stats['design_patterns']} warehouse design patterns",
        "pattern_examples": f"{stats['pattern_examples']} empirical pattern examples",
    }


def identical_pairs(root=ROOT):
    found = []
    for row in rows(snapshot_dir(root) / "dws" / "dws_schema_similarity.csv"):
        if row["comparison_type"] != "DATASET":
            continue
        scores = [number(row[key]) for key in SCORE_FIELDS]
        if scores == [1.0, 1.0, 1.0, 1.0]:
            found.append(row)
    return found


def _pair(root, left, right):
    for row in rows(snapshot_dir(root) / "dws" / "dws_schema_similarity.csv"):
        if row["comparison_type"] != "DATASET":
            continue
        if {row["left_dataset"], row["right_dataset"]} == {left, right}:
            return row
    raise KeyError((left, right))


def highlights(root=ROOT):
    root = Path(root)
    names = {row["blockchain"]: row["display_name"] for row in rows(snapshot_dir(root) / "dwd" / "dwd_blockchains.csv")}
    pairs = identical_pairs(root)
    like_ids = set(BITCOIN_LIKE_DATASETS.values())
    like_hits = [
        row for row in pairs
        if {row["left_dataset"], row["right_dataset"]} <= like_ids
    ]
    expected_like = len(like_ids) * (len(like_ids) - 1) // 2
    if len(like_hits) != expected_like:
        raise ValueError(f"bitcoin-like identical pairs: {len(like_hits)} != {expected_like}")
    analytics = []
    for row in pairs:
        both = row["left_dataset"].startswith("bigquery-public-data.goog_blockchain_") and row[
            "right_dataset"
        ].startswith("bigquery-public-data.goog_blockchain_")
        if both and row["left_blockchain"] != row["right_blockchain"]:
            analytics.append(row)
    parent = {}

    def find(key):
        parent.setdefault(key, key)
        while parent[key] != key:
            parent[key] = parent[parent[key]]
            key = parent[key]
        return key

    def union(left, right):
        left, right = find(left), find(right)
        if left != right:
            parent[right] = left

    for row in analytics:
        union(row["left_blockchain"], row["right_blockchain"])
    groups = {}
    for row in analytics:
        groups.setdefault(find(row["left_blockchain"]), set()).update(
            (row["left_blockchain"], row["right_blockchain"])
        )
    analytics_groups = [sorted(names[key] for key in group) for group in groups.values()]
    gap = _pair(
        root,
        "bigquery-public-data.crypto_polygon",
        "bigquery-public-data.goog_blockchain_polygon_mainnet_us",
    )
    bitcoin_zcash = _pair(root, "bigquery-public-data.crypto_bitcoin", "bigquery-public-data.crypto_zcash")
    return {
        "identical_pair_count": len(pairs),
        "bitcoin_like": [names[key] for key in BITCOIN_LIKE],
        "analytics_groups": analytics_groups,
        "polygon_table_names": f"{number(gap['table_names']):.3f}",
        "polygon_field_types": f"{number(gap['field_types']):.3f}",
        "bitcoin_zcash_nesting": f"{number(bitcoin_zcash['nesting']):.3f}",
        "bitcoin_zcash_physical_design": f"{number(bitcoin_zcash['physical_design']):.3f}",
    }


def main():
    import json
    stats = statistics()
    print(json.dumps({"statistics": stats, "phrases": phrases(stats), "highlights": highlights()}, indent=2))


if __name__ == "__main__":
    main()
