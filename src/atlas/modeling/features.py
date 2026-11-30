"""Deterministic schema vectors and blind average-linkage clustering."""

from collections import Counter, defaultdict
from itertools import combinations
import re

from ..common import digest

VARIANTS = ("RAW", "DEDUP", "CORE", "STANDARDIZED")
TYPE_ALIASES = {"INTEGER": "INT64", "FLOAT": "FLOAT64", "BOOLEAN": "BOOL", "STRUCT": "RECORD"}
FIELD_ALIASES = {"tx_hash": "transaction_hash", "txn_hash": "transaction_hash",
                 "tx_index": "transaction_index", "txn_index": "transaction_index"}
SHAPES = {
    "address": r"(?:^|_)(?:address|addresses|addr|addr_id|pubkey)(?:_|$)",
    "inputs_outputs": r"^(?:inputs?|outputs?)(?:_|$)|(?:^|_)(?:spent_output|spent_transaction)(?:_|$)",
    "logs": r"(?:^|_)(?:logs?|topics?|log_messages)(?:_|$)",
    "traces": r"(?:^|_)(?:traces?|subtraces?|trace_address|internal_transactions?)(?:_|$)",
    "state_changes": r"(?:^|_)(?:state_changes?|account_changes?|balance_changes?|change_index|change_type|state_key_hash|object_status)(?:_|$)",
}
WEIGHTS = {"table_names": .22, "field_names": .28, "types": .15,
           "shape": .15, "design": .12, "object_mix": .08}
CUT = .32
DERIVED_LABELS = {"QUERY_OPTIMIZATION", "DERIVED_METRICS"}
SCRUB = {"eth", "btc", "sol", "trx", "doge", "avax", "xlm", "stx", "sdf", "google",
         "nodely", "classix", "flashbots", "near", "tron", "sui", "bch", "etc"}


def slug(text):
    text = re.sub(r"([A-Z]+)([A-Z][a-z])", r"\1_\2", text)
    text = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", text)
    return re.sub(r"[^a-z0-9]+", "_", text.lower()).strip("_")


def field_name(path, standardized):
    if not standardized:
        return path
    return ".".join(FIELD_ALIASES.get(slug(x), slug(x)) for x in path.split("."))


def blind(text, names):
    # Mask labels on token boundaries without harmonizing case or spelling in RAW.
    return names.sub("_CHAIN_", text)


def by_key(entries, key):
    groups = defaultdict(list)
    for row in entries:
        groups[key(row)].append(row)
    return groups


def key(row):
    return row["project_id"], row["dataset_id"]


def object_key(row):
    return (*key(row), row["table_id"])


def ratio(n, d):
    return n / d if d else None


def vector(tables, fields, variant, names):
    standard = variant == "STANDARDIZED"
    table_names = set()
    field_paths = set()
    qualified = set()
    descriptors = set()
    kinds = Counter()
    types = Counter()
    partitions = Counter()
    designs = {}
    clusters = Counter()
    shapes = Counter()
    nested = repeated = depth = total = 0
    for t in tables:
        name = slug(t["table_id"]) if standard else t["table_id"]
        table_names.add(name)
        kinds[t["table_type"]] += 1
        partition = [t["partition_type"], t["partition_granularity"], field_name(t["partition_field"], standard)
                     if t["partition_field"] else None, t["partition_range"], t["require_partition_filter"]]
        design = digest(partition)
        partitions[design] += 1
        designs[design] = partition
        descriptors.add(("partition", tuple(str(x) if x is not None else "" for x in partition[:3])))
        cls = tuple(field_name(x, standard) for x in (t["clustering_fields"] or []))
        clusters[cls] += 1
        descriptors.add(("cluster", cls))
        for shape, pattern in SHAPES.items():
            if re.search(pattern, slug(t["table_id"])):
                shapes[shape + "_tables"] += 1
        for c in fields.get(object_key(t), ()):
            total += 1
            depth = max(depth, c["nesting_depth"])
            nested += c["nesting_depth"] > 0
            repeated += c["mode"] == "REPEATED"
            path = field_name(c["field_path"], standard)
            field_paths.add(path)
            qualified.add(name + "." + path)
            kind = c["data_type"]
            types[TYPE_ALIASES.get(kind, kind) if standard else kind] += 1
            for shape, pattern in SHAPES.items():
                if any(re.search(pattern, slug(segment)) for segment in c["field_path"].split(".")):
                    shapes[shape + "_fields"] += 1
    count = len(tables)
    shape_counts = {k + suffix: shapes[k + suffix] for k in SHAPES for suffix in ("_fields", "_tables")}
    scalars = [ratio(nested, total), min(depth / 8, 1) if total else None, ratio(repeated, total)]
    scalars += [ratio(v, total if k.endswith("_fields") else count) for k, v in shape_counts.items()]
    cluster_payload = dict(
        table_names=sorted({blind(w, names) for w in table_names}),
        field_names=sorted({blind(w, names) for w in qualified}),
        types=dict(types), shape=scalars,
        design=sorted({blind(str(d), names) for d in descriptors}),
        object_mix=dict(kinds),
    )
    return dict(table_count=count, field_count=total, table_names=sorted(table_names), field_paths=sorted(field_paths),
                qualified_fields=sorted(qualified), type_counts=dict(types), object_type_counts=dict(kinds),
                nested_ratio=ratio(nested, total), max_depth=depth if total else None, repeated_ratio=ratio(repeated, total),
                shape_counts=shape_counts, partition_strategies=[dict(design=designs[k], count=v) for k, v in sorted(partitions.items())],
                clustering_strategies=[dict(fields=list(k), count=v) for k, v in sorted(clusters.items())],
                view_ratio=ratio(kinds["VIEW"], count), materialized_view_ratio=ratio(kinds["MATERIALIZED_VIEW"], count),
                blind_payload=cluster_payload, structure_fingerprint=digest(cluster_payload))


def vectors(inputs, labels):
    datasets, tables, columns, ds_ids, object_ids = (inputs[x] for x in ("datasets", "tables", "columns", "dataset_identity", "object_identity"))
    ds = {key(d): d for d in datasets if d["accessibility"] == "ACCESSIBLE"}
    names = set(SCRUB)
    # Mask chain names (including multi-token names) while keeping expressions auditable.
    for d in datasets:
        names.add(d["blockchain"].replace("_", r"[_ -]"))
    mask = re.compile(r"(?<![A-Za-z0-9])(?:" + "|".join(sorted(names, key=lambda x: (-len(x), x))) + r")(?![A-Za-z0-9])", re.I)
    ds_groups = by_key((r for r in ds_ids if key(r) in ds), lambda x: x["resource_identity"])
    primary = {}
    for members in ds_groups.values():
        representative = min((key(d) for d in members),
                             key=lambda k: (ds[k]["generation"] != "ANALYTICS_REPLACEMENT", k))
        for row in members:
            primary[key(row)] = representative
    all_tables = by_key(tables, key)
    columns_by = by_key(columns, object_key)
    ident = {object_key(r): r for r in object_ids}
    categorized = by_key(labels, object_key)

    def derived(t):
        return (t["table_type"] == "MATERIALIZED_VIEW" or
                any(row["label"] in DERIVED_LABELS for row in categorized[object_key(t)]))

    blind_ids = {k: "d-" + digest(list(k))[:16] for k in ds}
    assert len(set(blind_ids.values())) == len(ds)
    for variant in VARIANTS:
        for k, d in sorted(ds.items()):
            rep = k if variant == "RAW" else primary[k]
            source = all_tables[rep]
            selected = source
            if variant != "RAW":
                selected = [t for t in selected if ident[object_key(t)]["evidence"] != "EXACT_VIEW_PROJECTION"]
            if variant in {"CORE", "STANDARDIZED"}:
                selected = [t for t in selected if not derived(t)]
            eligible = k == rep and bool(selected)
            yield dict(project_id=k[0], dataset_id=k[1], variant=variant,
                       blind_id=blind_ids[k], blockchain=d["blockchain"], provider=d["provider"],
                       representative=".".join(rep), eligible=eligible, method="AUTOMATIC",
                       selection_reason=("INCLUDED" if eligible else "ALIAS" if k != rep else "EMPTY_AFTER_FILTER"),
                       excluded_objects=sorted(t["table_id"] for t in source if t not in selected),
                       **vector(selected, columns_by, variant, mask))


def jaccard_distance(a, b):
    a, b = set(a), set(b)
    return 1 - len(a & b) / len(a | b) if a or b else 0.0


def total_variation(a, b):
    na, nb = sum(a.values()), sum(b.values())
    if not na or not nb:
        return float(bool(na) != bool(nb))
    return sum(abs(a.get(k, 0) / na - b.get(k, 0) / nb) for k in sorted(a.keys() | b.keys())) / 2


def distance(a, b):
    differences = {}
    for k in ("table_names", "field_names", "design"):
        differences[k] = jaccard_distance(a[k], b[k])
    for k in ("types", "object_mix"):
        differences[k] = total_variation(a[k], b[k])
    pairs = [(x, y) for x, y in zip(a["shape"], b["shape"], strict=True) if x is not None and y is not None]
    differences["shape"] = sum(abs(x - y) for x, y in pairs) / len(pairs) if pairs else 0
    return min(1.0, round(sum(w * differences[k] for k, w in WEIGHTS.items()), 12))


def linkage(blind_vectors, cut=CUT):
    """Consume only anonymous IDs and numeric/structural inputs."""
    sizes = {k: 1 for k in blind_vectors}
    active = sorted(sizes)
    components = {k: [k] for k in active}
    distances = {pair: distance(*(blind_vectors[k] for k in pair)) for pair in combinations(active, 2)}
    merges = []

    def ordered(x, y):
        return tuple(sorted((x, y)))

    while len(active) > 1:
        height, left, right = min((distances[a, b], a, b) for a, b in combinations(active, 2))
        node = f"m-{len(merges) + 1:03}"
        count = sizes[left] + sizes[right]
        remaining = sorted(set(active) - {left, right})
        for other in remaining:
            distances[ordered(node, other)] = (
                distances[ordered(left, other)] * sizes[left] + distances[ordered(right, other)] * sizes[right]
            ) / count
        sizes[node] = count
        merges.append((node, left, right, round(height, 12), count))
        active = sorted(remaining + [node])
        if height <= cut:
            components[node] = components.pop(left) + components.pop(right)
    membership = {leaf: name for name, leaves in components.items() for leaf in leaves}
    return merges, membership


def clusters(features):
    for variant in VARIANTS:
        pre = {f["blind_id"]: f for f in features if f["variant"] == variant and f["eligible"]}
        merges, assignments = linkage({k: f["blind_payload"] for k, f in pre.items()})
        for node, left, right, height, size in merges:
            yield dict(variant=variant, row_kind="MERGE", node_id=node, left_node=left,
                       right_node=right, distance=height, members=size, cut=CUT)
        for node, f in sorted(pre.items()):
            yield dict(variant=variant, row_kind="MEMBER", node_id=node, members=1,
                       cluster_id=assignments[node], cut=CUT,
                       project_id=f["project_id"], dataset_id=f["dataset_id"], blockchain=f["blockchain"])
