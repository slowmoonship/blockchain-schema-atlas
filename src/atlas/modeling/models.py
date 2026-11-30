"""Chain diagrams grounded in snapshot objects and explicitly typed relationship evidence."""

from collections import Counter
import re

from ..common import read
from .evidence import CONFIG_DIR, SNAPSHOT, fq
from .features import TYPE_ALIASES, by_key, key, object_key

EDGE_CLASSES = {
    "P": "协议关系", "D": "数据库声明（未验证数据）", "I": "推测关联", "W": "仓库结构或发布设计", "L": "发布方文档关系",
}
ROLE_PRIORITY = (
    "BLOCK_CONSENSUS", "TRANSACTION", "OPERATION", "EXECUTION_RESULT", "UTXO_INPUT", "UTXO_OUTPUT",
    "EVENT_LOG", "INTERNAL_CALL", "ASSET_TRANSFER", "ACCOUNT_STATE", "OBJECT_STATE", "RESOURCE_STATE",
    "STATE_CHANGE", "BALANCE_CHANGE", "VALIDATOR", "CONTRACT", "BALANCE_STATE",
)


def metadata_parts(inputs):
    by_fq = {fq(t): t for t in inputs["tables"]}
    columns = by_key(inputs["columns"], fq)
    fields = {table: {c["field_path"]: c for c in members} for table, members in columns.items()}
    return by_fq, fields


def compatible(a, b):
    return a["mode"] != "REPEATED" and b["mode"] != "REPEATED" and (
        TYPE_ALIASES.get(a["data_type"], a["data_type"]) == TYPE_ALIASES.get(b["data_type"], b["data_type"])
    )


def model_rows(inputs, labels, sources):
    curated = read(CONFIG_DIR / "models.json")
    descriptions = {d["blockchain"]: d["display_name"] for d in inputs["blockchains"]}
    tables, fields = metadata_parts(inputs)
    tables_by_ds = by_key(inputs["tables"], lambda t: ".".join(key(t)))
    ds_index = {".".join(key(d)): d for d in inputs["datasets"] if d["accessibility"] == "ACCESSIBLE"}
    labels_by_table = by_key(labels, fq)
    relations = by_key(inputs["relationships"], lambda r: r["from_project_id"] + "." + r["from_dataset_id"])
    for chain, candidates in sorted(by_key(ds_index.values(), lambda r: r["blockchain"]).items()):
        spec = curated.get(chain)
        if spec:
            ds = spec["dataset"]
        else:
            # Prefer a mainnet with a transaction/operation anchor and richer scope.
            def preference(d):
                k = ".".join(key(d))
                members = tables_by_ds[k]
                labels_present = {l["label"] for t in members for l in labels_by_table[fq(t)]}
                return (d["network_type"] != "Mainnet", not bool(labels_present & {"TRANSACTION", "OPERATION"}),
                        -len(labels_present & set(ROLE_PRIORITY)), -len(members), k)
            ds = ".".join(key(min(candidates, key=preference)))
        rows = tables_by_ds[ds]
        if not rows:
            continue
        role_count = Counter(l["label"] for t in rows for l in labels_by_table[fq(t)])
        selection = []
        for role in ROLE_PRIORITY:
            opts = [t["table_id"] for t in rows if any(l["label"] == role for l in labels_by_table[fq(t)])]
            if opts:
                name = min(opts, key=lambda x: ("_v2" in x or x.startswith("live_"), len(x), x))
                if name not in selection:
                    selection.append(name)
        nodes = list(spec["nodes"]) if spec else selection[:8]
        if not nodes:
            nodes = [rows[0]["table_id"]]
        if not spec:
            # Expand one observed structural facet for sparse/object-embedded exports.
            for name in nodes[:]:
                entry = fields.get(ds + "." + name, {})
                roots = [c for c in entry.values() if c["nesting_depth"] == 0 and c["data_type"] in ("RECORD", "STRUCT")]
                for c in sorted(roots, key=lambda c: (c["mode"] != "REPEATED", c["field_path"]))[:2]:
                    if len(nodes) < 9:
                        nodes.append(name + "#" + c["field_path"])
        mapped_nodes = []
        for entry in nodes:
            name, _, column = entry.partition("#")
            full = ds + "." + name
            t = tables[full]
            if column:
                c = fields[full][column]
                details = [c["data_type"] + " " + c["mode"]]
            else:
                details = [l["label_zh"] for l in labels_by_table[full] if l["label"] != "UNKNOWN"][:2]
                if not details:
                    details = [t["table_type"]]
            mapped_nodes.append(dict(id=entry, table=full, field=column or None, details=details))
        edges = []

        def include(a, b, cls, text, source=None, left=None, right=None):
            if a not in nodes or b not in nodes or a == b:
                raise ValueError(f"invalid diagram edge {ds}: {a} → {b}")
            if left is not None:
                af, bf = fields[ds + "." + a], fields[ds + "." + b]
                pairs = list(zip(left, right, strict=True))
                if cls == "I" and not all(compatible(af[x], bf[y]) for x, y in pairs):
                    raise ValueError(f"incompatible candidate relation {ds}: {a} → {b}")
            if not any(e["from"] == a and e["to"] == b and e["class"] == cls for e in edges):
                edges.append({"from": a, "to": b, "class": cls, "summary": text, "source": source,
                              "from_fields": left, "to_fields": right})

        for a, b, cls, text, *rest in (spec["edges"] if spec else []):
            if cls == "I":
                include(a, b, cls, text, "V0.1 DWD 字段", *rest)
            else:
                include(a, b, cls, text, sources[rest[0]] if rest else "V0.1 DWD 表与字段")
        if not spec:
            for n in nodes:
                if "#" in n:
                    include(n.split("#")[0], n, "W", "同一对象中的字段结构", "V0.1 DWD 字段")

        # Prefer strongest evidence for a displayed relationship and cap clutter.
        weights = {"DECLARED": 0, "DOCUMENTED": 1, "INFERRED": 2}
        for r in sorted(relations.get(ds, []), key=lambda r: (weights[r["evidence_class"]], r["relationship_id"])):
            if spec and r["evidence_class"] == "INFERRED":
                continue
            a, b = r["from_table_id"], r["to_table_id"]
            if (r["to_project_id"] + "." + r["to_dataset_id"] != ds or a not in nodes or b not in nodes or len(edges) >= 12):
                continue
            cls = {"DECLARED": "D", "DOCUMENTED": "L", "INFERRED": "I"}[r["evidence_class"]]
            if any({e["from"], e["to"]} == {a, b} and (cls == "I" or e["class"] == cls) for e in edges):
                continue
            text = ("声明键" if cls == "D" else "文档关系" if cls == "L" else "候选键") + " " + " + ".join(r["from_fields"])
            include(a, b, cls, text, r["source_url"] or "V0.1 DWD 关系", r["from_fields"], r["to_fields"])
        metadata = ds_index[ds]
        yield dict(blockchain=chain, display_name=descriptions[chain], representative=ds,
                   protocol_labels=spec["protocol"] if spec else [re.sub(r"[^A-Z0-9]+", "_", l.upper()) for l in metadata["blockchain_family"]],
                   protocol_basis="DOCUMENTED" if spec else "V0_1_TAXONOMY_NOT_REVALIDATED",
                   protocol_sources=[sources[x] for x in spec["sources"]] if spec else [],
                   warehouse_labels=[x for x in ROLE_PRIORITY if role_count[x]],
                   summary=(spec["summary"] if spec else
                            "以可读发布对象组织交易或操作、从属数据与状态。图中分区为观察角度，候选键不保证可连接或唯一。"),
                   source_scope=metadata.get("scope"), dataset_count=len(candidates),
                   snapshot=SNAPSHOT, nodes=mapped_nodes, edges=edges)
