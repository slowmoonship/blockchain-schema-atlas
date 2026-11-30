"""Conservative resource grouping using publication metadata and exact projections."""
import re
from collections import Counter, defaultdict

SELECT_ALL = re.compile(
    r"\s*SELECT\s+\*\s+FROM\s+(?:`([A-Za-z0-9_-]+\.[A-Za-z0-9_]+\.[^`]+)`"
    r"|([A-Za-z0-9_-]+\.[A-Za-z0-9_]+\.[A-Za-z0-9_]+))\s*;?\s*", re.I)
ID_KEYS = ("project_id", "dataset_id", "table_id")


def fq(row, size=2):
    return ".".join(row[k] for k in ID_KEYS[:size])


def identify(datasets, tables):
    groups = {}
    dataset_rows = []
    for d in datasets:
        identifier = fq(d)
        project, name = d["linked_source_project_id"], d["linked_source_dataset_id"]
        source = project + "." + name if project and name else None
        groups[identifier] = source or identifier
        dataset_rows.append({"project_id": d["project_id"], "dataset_id": d["dataset_id"],
                             "resource_identity": groups[identifier], "evidence": "LINKED_SOURCE" if source else "REGISTERED_ID",
                             "location": d["location"], "accessibility": d["accessibility"]})
    by_id = {fq(t, 3): t for t in tables}
    shared = defaultdict(list)
    identities = {}
    for t in tables:
        ds = fq(t)
        name = t["table_id"]
        signature = t["strict_fingerprint"]
        physical_type = t["table_type"]
        if signature:
            shared[(groups[ds], name, signature, physical_type)].append(fq(t, 3))
        identities[fq(t, 3)] = (fq(t, 3), "REGISTERED_OBJECT")
    variants = Counter(key[:2] for key in shared)
    for key, members in shared.items():
        if len(members) > 1:
            identity = key[0] + "." + key[1]
            # Different observed schema variants are never collapsed with each other.
            if variants[key[:2]] > 1:
                continue
            for name in members:
                identities[name] = (identity, "SAME_LINKED_SOURCE_AND_OBJECT")
    for name, t in by_id.items():
        query = t["view_definition"] or ""
        match = SELECT_ALL.fullmatch(query) if t["table_type"] == "VIEW" else None
        target_name = (match[1] or match[2]) if match else None
        target = by_id.get(target_name)
        if (target and target_name != name and t["strict_fingerprint"]
                and target["strict_fingerprint"] == t["strict_fingerprint"] and identities[name][1] == "REGISTERED_OBJECT"):
            identities[name] = (target_name, "EXACT_VIEW_PROJECTION")
    object_rows = []
    for name, (identity, basis) in identities.items():
        t = by_id[name]
        visited = {name}
        while basis == "EXACT_VIEW_PROJECTION" and identity in identities:
            if identity in visited:
                identity, basis = name, "REGISTERED_OBJECT"
                break
            visited.add(identity)
            linked, link_type = identities[identity]
            if linked == identity:
                break
            identity = linked
            if link_type == "SAME_LINKED_SOURCE_AND_OBJECT":
                break
        object_rows.append({**{k: t[k] for k in ID_KEYS}, "resource_identity": identity, "evidence": basis,
                            "strict_fingerprint": t["strict_fingerprint"], "structural_fingerprint": t["structural_fingerprint"]})
    return {"dws_dataset_identity": dataset_rows, "dws_object_identity": object_rows}


def identity_counts(datasets, tables, product=None):
    data = product if product is not None else identify(datasets, tables)
    dataset_rows = data["dws_dataset_identity"]
    object_rows = data["dws_object_identity"]
    verified = [d for d in dataset_rows if d["accessibility"] == "ACCESSIBLE"]
    strict = Counter(t["strict_fingerprint"] for t in object_rows if t["strict_fingerprint"])
    structural = Counter(t["structural_fingerprint"] for t in object_rows if t["structural_fingerprint"])
    return dict(accessible_resources=len({d["resource_identity"] for d in verified}),
                object_access_points=len(object_rows), object_resources=len({t["resource_identity"] for t in object_rows}),
                strict_schemas=len(strict), structural_schemas=len(structural),
                repeated_strict_schemas=sum(v > 1 for v in strict.values()),
                repeated_structural_schemas=sum(v > 1 for v in structural.values()),
                without_schema=len(object_rows) - sum(strict.values()))
