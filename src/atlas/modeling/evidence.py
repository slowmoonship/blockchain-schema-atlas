"""Classification policies and typed evidence validation."""

from ..common import CONFIG, read
from .features import by_key, object_key, slug

CONFIG_DIR = CONFIG / "modeling"
SNAPSHOT = "2026-11-26-review"
BASE_COMMIT = "1d978c771030ff6d4f846e5e0d44cb13b6ca9f53"


def fq(row):
    return ".".join(object_key(row))


def source_pointer(table):
    return f"data/snapshots/{SNAPSHOT}/ods/tables/{table.rsplit('.', 1)[0]}/{table.rsplit('.', 1)[1]}.json"


def sem_labels(inputs, sources):
    import re

    rules = [(i, title, re.compile(pattern)) for i, title, pattern in read(CONFIG_DIR / "labels.json") if pattern]
    fields = by_key(inputs["columns"], object_key)
    exact = {
        "web3-publicgoods.mempool_dumpster": ("MEMPOOL", "内存池观测", "flashbots_publisher", "发布方区分待处理交易与已入块历史"),
        "web3-publicgoods.ens": ("PUBLISHER_PROTOCOL", "应用协议", "ens_publisher", "ENS Labs 为 Ethereum 命名服务发布的派生数据"),
    }
    for t in inputs["tables"]:
        key = object_key(t)
        name = slug(key[2])
        full = fq(t)
        ds = ".".join(key[:2])
        cols = {c["field_path"] for c in fields[key]}
        prefix = dict(project_id=key[0], dataset_id=key[1], table_id=key[2], snapshot=SNAPSHOT,
                      evidence_path=source_pointer(full))
        matches = []
        if ds in exact:
            label, title, src, reason = exact[ds]
            matches.append((label, title, "CURATED_DOCUMENTED", "HIGH", reason, sources[src]))
        if ds != "web3-publicgoods.mempool_dumpster":
            for label, title, pattern in rules:
                if pattern.fullmatch(name):
                    matches.append((label, title, "CURATED_RULE", "MEDIUM", f"表名规则匹配 {key[2]}，未验证行粒度", None))
        if t["table_type"] == "MATERIALIZED_VIEW":
            # Physical type alone does not establish a particular business purpose.
            matches.append(("MATERIALIZED_ACCESS", "物化访问对象", "AUTOMATIC", "HIGH",
                            "V0.1 BigQuery 对象类型 MATERIALIZED_VIEW", None))
        if name in {"transactions", "transaction", "blocks_and_transactions"} and {"inputs", "outputs"} <= cols:
            matches.append(("UTXO_NESTED", "嵌套输入输出", "AUTOMATIC", "HIGH", "同表同时披露 inputs 和 outputs", None))
        if name == "transactions" and "balance_changes" in cols:
            matches.append(("BALANCE_CHANGE", "余额变化", "CURATED_RULE", "MEDIUM", "交易表暴露 balance_changes 子结构", None))
        if not matches:
            matches.append(("UNKNOWN", "待核验", "UNRESOLVED", "UNKNOWN", "没有满足有意义的结构或发布证据规则", None))
        for label, title, method, confidence, reason, url in matches:
            yield dict(**prefix, label=label, label_zh=title, method=method, confidence=confidence, evidence=reason,
                       source_url=url)


def pattern_rows(inputs, sources):
    specs = read(CONFIG_DIR / "patterns.json")
    tables = {fq(t): t for t in inputs["tables"]}
    fields = {(fq(c), c["field_path"]): c for c in inputs["columns"]}
    patterns, examples = [], []
    for spec in specs:
        pattern = {k: v for k, v in spec.items() if k != "examples"}
        patterns.append(dict(**pattern, method="CURATED_SYNTHESIS", snapshot=SNAPSHOT))
        for index, item in enumerate(spec["examples"], 1):
            matched, facts = [], []
            for ref in item["tables"]:
                name = ref["id"]
                if name not in tables:
                    raise ValueError(f"{spec['pattern_id']}: missing table {name}")
                table = tables[name]
                matched.append(name)
                item_facts = {"table": name, "object_type": table["table_type"], "fields": {}}
                for k, expected in ref.get("properties", {}).items():
                    if table[k] != expected:
                        raise ValueError(f"{name}.{k}: {table[k]!r} differs from {expected!r}")
                    item_facts[k] = table[k]
                for field, expected in ref.get("fields", {}).items():
                    c = fields[name, field]
                    tag = c["data_type"] + "/" + c["mode"]
                    if expected and tag != expected:
                        raise ValueError(f"{name}.{field}: {tag} differs from {expected}")
                    item_facts["fields"][field] = tag
                if item.get("same_schema"):
                    item_facts["strict_fingerprint"] = table["strict_fingerprint"]
                facts.append(item_facts)
            if item.get("same_schema") and len({tables[t]["strict_fingerprint"] for t in matched}) != 1:
                raise ValueError(f"{spec['pattern_id']}: schemas no longer match")
            examples.append(dict(pattern_id=spec["pattern_id"], example_id=f"{index:02}", tables=matched,
                                 evidence=facts, note=item["note"], method="CURATED_VERIFIED_METADATA",
                                 source_urls=[sources[k] for k in item.get("sources", [])], snapshot=SNAPSHOT))
    return patterns, examples
