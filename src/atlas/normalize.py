import gzip
import re
from collections import defaultdict
from datetime import datetime
from html import unescape
from urllib.parse import quote

from .common import CONFIG, digest, export, read, timestamp
from .definitions import DEFINITIONS

TYPES = {"INTEGER": "INT64", "FLOAT": "FLOAT64", "BOOLEAN": "BOOL", "STRUCT": "RECORD"}
GRAINS = {
    "blocks": "区块", "beacon_blocks": "信标链区块", "checkpoints": "检查点", "ledgers": "账本版本",
    "transactions": "交易", "receipts": "交易回执", "logs": "日志条目", "traces": "执行轨迹条目",
    "inputs": "交易输入项", "outputs": "交易输出项", "decoded_events": "已解码事件",
    "events": "事件", "instructions": "指令", "accounts": "账户或账户观测记录",
    "accounts_state": "指定区块高度的账户状态记录", "accounts_state_by_address": "指定区块高度的账户状态记录",
    "tokens": "代币、铸币记录或代币观测记录", "token_transfers": "代币转账条目",
    "block_rewards": "区块奖励记录", "validators": "验证者或验证者观测记录", "objects": "对象或对象版本",
    "transaction_objects": "交易与对象关联条目", "move_calls": "Move 调用",
    "move_packages": "Move 包或版本", "contracts": "合约或部署记录", "chunks": "分片块",
    "transaction_actions": "交易动作条目", "balance_updates": "余额变更记录",
    "operations": "操作记录", "effects": "操作产生的影响", "assets": "资产条目",
    "resources": "资源或资源变更记录", "table_items": "表项或表项变更记录", "modules": "模块或模块变更记录",
    "messages": "消息", "errors": "处理异常条目", "exceptions": "处理异常条目",
}


def semantic_name(name):
    name = re.sub(r"[^a-z0-9]+", "_", name.lower()).strip("_")
    if name in {"history_ledgers", "history_transactions", "history_operations", "history_effects", "history_accounts", "history_assets"}:
        name = name.removeprefix("history_")
    for singular in ("block", "checkpoint", "transaction", "transaction_object", "event", "object", "move_call", "move_package"):
        if name == singular:
            return name + "s"
    return name


def chain_id(fq, config, chains):
    project, ds = fq.split(".")
    if fq in config["candidates"]:
        return config["candidates"][fq][1], "发现来源中的链名称与数据集标识对照"
    if project in {"hedera-etl", "xrpledgerdata", "nodely-data-pub"}:
        return {"hedera-etl": "hedera", "xrpledgerdata": "xrp", "nodely-data-pub": "algorand"}[project], "发布方目录或项目标识"
    if project == "crypto-stellar":
        return "stellar", "Stellar Development Foundation Hubble 项目"
    cleaned = re.sub(r"^(goog_blockchain_|blockchain_analytics_|crypto_)", "", ds)
    for chain in sorted(chains, key=len, reverse=True):
        if cleaned == chain or cleaned.startswith(chain + "_") or (chain == "ethereum" and cleaned.startswith("ethereum2")):
            return chain, "数据集标识与链名称映射"
    return "unknown", "数据集标识尚未匹配受控链名"


def classify(fq, raw, methods, config, chains, observed):
    project, name = fq.split(".")
    chain, basis = chain_id(fq, config, chains)
    family = chains.get(chain, ("Unknown", ["Other"]))[1]
    version, network_type = "mainnet", "Mainnet"
    network_basis = "公开目录上下文与数据集命名；未单列网络的链历史数据默认主网"
    for label, category in [("goerli", "Testnet"), ("medalla", "Testnet"), ("kovan", "Testnet"),
                            ("mumbai", "Testnet"), ("testnet", "Testnet"), ("devnet", "Devnet"),
                            ("sepolia", "Testnet"), ("amoy", "Testnet"), ("one", "Mainnet"),
                            ("contract_chain", "Mainnet"), ("opera", "Mainnet")]:
        if re.search(r"(?:^|_)" + label + r"(?:_|$)", name):
            version, network_type = label, category
            network_basis = "数据集网络后缀"
            break
    if chain == "kusama":
        version, network_type = "canary", "Other"
        network_basis = "BigQuery 数据集说明标为 canary relay chain"
    if chain == "unknown":
        version, network_type = "unknown", "Other"
        network_basis = "网络信息未知"
    scope = None
    if fq == "web3-publicgoods.ens":
        scope = "ENS protocol data derived from Ethereum"
    elif fq == "web3-publicgoods.mempool_dumpster":
        scope = "Ethereum mempool observations; inclusion is not guaranteed"
    elif name == "tektonic_x402" and project in {"web3-publicgoods", "1035301635708"}:
        scope = "x402 payments on Base and Solana; registered under Base"
    elif name.startswith("crypto_ethereum2"):
        scope = "Beacon chain (consensus)"
    elif chain in {"polkadot", "kusama"}:
        scope = "Relay chain and indexed parachains"
    elif chain == "avalanche":
        scope = "C-Chain"
    elif chain == "polygon":
        scope = "Polygon PoS"
    description = (raw.get("description") or "").lower()
    third_party = {"nansen-public-data": "Nansen", "public-data-finance": "Blockchain ETL / community",
                   "hedera-etl": "Hedera ETL", "xrpledgerdata": "XRP Ledger community",
                   "solana-data-sandbox": "Solana community", "nodely-data-pub": "Nodely",
                   "base-data-pdp": "Base", "crypto-stellar": "Stellar Development Foundation",
                   "classix-etc-data": "Classix", "871317139806": "Aleo / Google Cloud", "1035301635708": "Tektonic Labs"}
    web3_provider = {"ens": "ENS Labs", "mempool_dumpster": "Flashbots", "tektonic_x402": "Tektonic Labs"}
    if project == "web3-publicgoods" and name in web3_provider:
        third_party[project] = web3_provider[name]
    provider_basis = "项目所有者与发现来源"
    if project in third_party:
        provider, provider_class = third_party[project], "THIRD_PARTY"
    elif project == "goog-blockchain" or name.startswith(("goog_blockchain_", "blockchain_analytics_")):
        provider, provider_class = "Google Cloud", "GOOGLE_MANAGED"
        provider_basis = "Google Blockchain Analytics 官方文档及命名"
    elif "maintained by google" in description:
        provider, provider_class = "Google Cloud", "GOOGLE_MANAGED"
        provider_basis = "BigQuery 数据集原始维护说明；历史生产者可能是社区"
    elif project == "lakehouse-public-data":
        provider, provider_class = "Google Cloud", "GOOGLE_CATALOG"
        provider_basis = "Borderless Lakehouse 公共目录"
    elif "community" in description or chain in {"polkadot", "kusama"}:
        provider = "Colorful Notion" if chain in {"polkadot", "kusama"} else "Community (Google public catalog)"
        provider_class = "THIRD_PARTY_GOOGLE_HOSTED"
        provider_basis = "BigQuery 原始说明中的社区或生产者署名"
    elif project == "bigquery-public-data":
        provider, provider_class = "Google Public Dataset Program", "GOOGLE_CATALOG"
        provider_basis = "Google 公共目录所有者；维护方未独立确认"
    else:
        provider, provider_class = None, "UNKNOWN"

    lifecycle, generation = "UNKNOWN", "PUBLIC_DATA"
    lifecycle_basis = "仅据 API 可访问性、结构与修订时间，生命周期待确认"
    day = observed[:10]
    if project == "goog-blockchain" or project == "938420344946" and "locations:sharing_api" in methods:
        lifecycle = "DEPRECATED_STOPPED" if day > "2026-10-31" else "DEPRECATED"
        generation = "LEGACY_SHARING"
        lifecycle_basis = "Google locations 公告；区域 ID 候选仍以探测验证状态为准"
    elif name.endswith("_goerli_us") or name == "goog_blockchain_fantom_opera_us":
        lifecycle, generation = "DEPRECATED_NO_REPLACEMENT", "LEGACY_ANALYTICS"
        lifecycle_basis = "Google schema / locations 弃用公告"
    elif name.startswith("goog_blockchain_") and "locations" in methods:
        lifecycle, generation = "ACTIVE_DOCUMENTED", "ANALYTICS_REPLACEMENT"
        lifecycle_basis = "Google locations 明确列为继续维护的替代数据集"
    elif name.startswith("blockchain_analytics_"):
        generation = "ANALYTICS_ALIAS"
        lifecycle_basis = "API 可见；与 replacement 的源引用及 Schema 可比较"
    elif "dataset has been migrated" in description:
        lifecycle, generation = "MIGRATED_LEGACY", "LEGACY_PUBLIC"
        lifecycle_basis = "BigQuery 原始说明明确给出迁移"
    elif "this dataset is no longer" in description or "deprecated" in description:
        lifecycle, generation = "DEPRECATED", "LEGACY_PUBLIC"
        lifecycle_basis = "BigQuery 原始说明注明弃用"
    elif project == "lakehouse-public-data":
        generation = "LAKEHOUSE"
    elif project in third_party:
        generation = "THIRD_PARTY_RELEASE"
    elif name.startswith("crypto_"):
        generation = "PUBLIC_CRYPTO"
    return dict(blockchain=chain, network=version, network_type=network_type, blockchain_family=family,
                scope=scope, provider=provider, provider_class=provider_class, lifecycle_status=lifecycle,
                generation=generation, classification_basis=dict(blockchain=basis, network=network_basis,
                blockchain_family="Atlas 架构分类；侧链或执行子网按已采集范围标注",
                provider=provider_basis, lifecycle_status=lifecycle_basis))


def explanation(field, terms):
    name = field["name"]
    words = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", name).lower().strip("_").split("_")
    direct = terms.get("_".join(words))
    if direct:
        return direct, "术语和字段名整理"
    if len(words) > 1 and all(word in terms for word in words):
        return " · ".join(terms[word] for word in words), "字段名分词解释；业务单位见英文原文"
    kind = field.get("type", "未知类型")
    mode = field.get("mode") or "NULLABLE"
    gloss = [terms.get(word, word) for word in words]
    if any(word in terms for word in words):
        return " · ".join(gloss) + f"（{kind}）；部分术语和业务口径待核验。", "字段名部分分词；业务含义待核验"
    return f"`{name}` 字段（{kind}，{'可重复' if mode == 'REPEATED' else '单值'}）；中文业务含义待核验。", "仅解释 API 字段结构"


def columns(schema, identifiers, collected_at, partition, cluster, terms, parent=None, depth=0):
    for pos, field in enumerate(schema, 1):
        name = field["name"]
        path = f"{parent}.{name}" if parent else name
        mode = field.get("mode") or "NULLABLE"
        zh, basis = explanation(field, terms)
        yield dict(**identifiers, field_path=path, column_name=name, parent_field_path=parent,
                   ordinal_position=pos, nesting_depth=depth, data_type=field["type"], mode=mode,
                   mode_reported=field.get("mode"), is_nullable=mode == "NULLABLE", is_repeated=mode == "REPEATED",
                   description=field.get("description"), explanation_zh=zh, explanation_basis=basis,
                   precision=integer(field.get("precision")), scale=integer(field.get("scale")),
                   max_length=integer(field.get("maxLength")), default_value_expression=field.get("defaultValueExpression"),
                   is_partitioning_column=depth == 0 and name == partition,
                   clustering_ordinal_position=(cluster.index(name) + 1 if depth == 0 and name in cluster else None),
                   collected_at=collected_at)
        yield from columns(field.get("fields", []), identifiers, collected_at, partition, cluster, terms, path, depth + 1)


def integer(value):
    return int(value) if value is not None else None


def fingerprints(entries):
    lookup = {row["field_path"]: row for row in entries}

    def positions(row):
        order = [row["ordinal_position"]]
        parent = row["parent_field_path"]
        while parent is not None:
            item = lookup[parent]
            order.append(item["ordinal_position"])
            parent = item["parent_field_path"]
        return tuple(reversed(order))

    def signature(row, aliases=False):
        kind = row["data_type"]
        if aliases:
            kind = TYPES.get(kind, kind)
        return (row["field_path"], kind, row["mode"], row["precision"], row["scale"], row["max_length"])

    return (digest([signature(r) for r in sorted(entries, key=positions)]),
            digest(sorted(signature(r, aliases=True) for r in entries)))


def table_type(raw, sql):
    for key, kind in [("cloneDefinition", "CLONE"), ("snapshotDefinition", "SNAPSHOT"),
                      ("materializedView", "MATERIALIZED_VIEW"), ("externalDataConfiguration", "EXTERNAL")]:
        if key in raw:
            return kind
    value = sql.get("table_type")
    if value in {"CLONE", "SNAPSHOT", "EXTERNAL"}:
        return value
    return raw.get("type") or value or "UNKNOWN"


def build_table(fq, name, raw, sql, observed, terms):
    project, dataset = fq.split(".")
    ids = dict(project_id=project, dataset_id=dataset, table_id=name)
    time = raw.get("timePartitioning", {})
    rng = raw.get("rangePartitioning", {})
    ptype = ("TIME_UNIT_COLUMN" if time.get("field") else "INGESTION_TIME") if time else ("INTEGER_RANGE" if rng else None)
    field = (time or rng).get("field")
    cluster = raw.get("clustering", {}).get("fields")
    constraints = raw.get("tableConstraints", {})
    has_schema = isinstance(raw.get("schema", {}).get("fields"), list)
    entries = list(columns(raw.get("schema", {}).get("fields", []), ids, observed, field, cluster or [], terms))
    strict, structure = fingerprints(entries) if has_schema else (None, None)
    kind = table_type(raw, sql)
    simple_name = re.sub(r"_v[0-9]+$", "", semantic_name(name).removeprefix("live_"))
    grain = GRAINS.get(simple_name)
    desc = raw.get("description")
    if not grain and re.match(r"^(?:live_)?transactions(?:_by_|$)", name):
        grain = "交易"
    if not grain:
        top = {r["field_path"] for r in entries if not r["nesting_depth"]}
        key_names = ("ledger_sequence", "operation_id", "transaction_hash", "tx_hash", "block_number",
                     "block_height", "transaction_digest", "object_id", "address", "account_id", "epoch", "slot")
        matching = [x for x in key_names if x in top]
        if matching:
            grain = "包含 " + "、".join(matching[:3]) + " 的记录；业务粒度待核验"
            grain_basis = "表的已采集顶层标识字段"
        else:
            grain_basis = "粒度待原始说明或业务验证"
    else:
        grain_basis = "按表名语义推定，未验证唯一键"
    viewdef = (raw.get("view") or raw.get("materializedView") or {}).get("query")
    primary = constraints.get("primaryKey", {}).get("columns")
    foreign = constraints.get("foreignKeys")
    record = dict(**ids, fully_qualified_name=f"{fq}.{name}", table_type=kind,
                  api_table_type=raw.get("type"), sql_table_type=sql.get("table_type"), description=desc,
                  creation_time=timestamp(raw.get("creationTime")), last_modified_time=timestamp(raw.get("lastModifiedTime")),
                  num_rows=integer(raw.get("numRows")), num_bytes=integer(raw.get("numBytes")),
                  partition_type=ptype, partition_field=field, partition_granularity=time.get("type"),
                  partition_expiration=integer(time.get("expirationMs")),
                  require_partition_filter=raw.get("requirePartitionFilter", time.get("requirePartitionFilter")),
                  partition_range=rng.get("range"), clustering_fields=cluster,
                  primary_key=primary, foreign_keys=foreign, view_definition=viewdef,
                  base_table_reference=(raw.get("cloneDefinition") or raw.get("snapshotDefinition") or {}).get("baseTableReference"),
                  ddl=sql.get("ddl"), schema_available=has_schema, table_grain=grain,
                  grain_basis=grain_basis,
                  collected_at=observed, strict_fingerprint=strict, structural_fingerprint=structure)
    reasons = {}
    for k, v in record.items():
        if v is not None:
            continue
        if k == "ddl":
            reasons[k] = "INFORMATION_SCHEMA 返回 NULL" if sql else "超出 INFORMATION_SCHEMA 抽检范围"
        elif k == "sql_table_type":
            reasons[k] = "超出 SQL 抽检范围"
        elif k == "view_definition":
            reasons[k] = "当前身份未收到查询定义" if kind in {"VIEW", "MATERIALIZED_VIEW"} else "非视图"
        elif k in {"primary_key", "foreign_keys"}:
            reasons[k] = "API 未声明"
        elif k.startswith("partition_") or k == "require_partition_filter":
            reasons[k] = "未配置、默认值或不适用"
        elif k == "clustering_fields":
            reasons[k] = "API 未报告聚簇字段"
        else:
            reasons[k] = "API 未返回、不适用或待核验"
    record["null_reasons"] = reasons
    declared = []
    for index, fk in enumerate(foreign or [], 1):
        ref = fk.get("referencedTable", {})
        pairs = fk.get("columnReferences", [])
        declared.append(dict(**ids, constraint_id=fk.get("name") or f"FK_{index}", constraint_type="FOREIGN_KEY",
                             column_paths=[p["referencingColumn"] for p in pairs],
                             referenced_project_id=ref.get("projectId"), referenced_dataset_id=ref.get("datasetId"),
                             referenced_table_id=ref.get("tableId"), referenced_column_paths=[p["referencedColumn"] for p in pairs],
                             enforced=False, evidence_class="DECLARED", evidence="tables.get.tableConstraints.foreignKeys",
                             collected_at=observed))
    if primary:
        declared.append(dict(**ids, constraint_id="PRIMARY_KEY", constraint_type="PRIMARY_KEY", column_paths=primary,
                             enforced=False, evidence_class="DECLARED", evidence="tables.get.tableConstraints.primaryKey",
                             collected_at=observed))
    return record, entries, declared


def relationships(root, tables, cols, constraints, config, registry, observed):
    fields = defaultdict(dict)
    for row in cols:
        fq = ".".join(row[k] for k in ("project_id", "dataset_id", "table_id"))
        fields[fq][row["field_path"]] = (TYPES.get(row["data_type"], row["data_type"]), row["mode"])
    by_dataset = defaultdict(lambda: defaultdict(list))
    for table in tables:
        fq = table["fully_qualified_name"]
        by_dataset[fq.rsplit(".", 1)[0]][semantic_name(table["table_id"])].append(fq)
    pending = {}
    inferred_rules = {
        "blocks": [(["block_hash"], ["block_hash", "hash"]), (["block_number"], ["block_number", "number", "height"]),
                   (["block_slot"], ["slot", "block_slot"])],
        "transactions": [(["transaction_hash"], ["transaction_hash", "hash", "tx_hash"]),
                         (["tx_hash"], ["tx_hash", "transaction_hash", "hash"]),
                         (["tx_signature"], ["signature", "tx_signature"]),
                         (["transaction_version"], ["version", "transaction_version"]),
                         (["transaction_digest"], ["transaction_digest", "digest"])],
        "tokens": [(["token_address"], ["address", "token_address"]), (["mint"], ["mint"])],
    }

    def add(left, right, a, b, kind, evidence, url=None, verify=True):
        if left == right and kind != "DECLARED":
            return False
        if verify and (not a or len(a) != len(b)):
            return False
        if verify and not all(fields[left].get(x, ("",))[0] == fields[right].get(y, ("?",))[0]
                              and fields[left][x][1] != "REPEATED" and fields[right][y][1] != "REPEATED"
                              for x, y in zip(a, b, strict=True)):
            return False
        source, target = left.split(".", 2), right.split(".", 2)
        identifier = digest([left, a, right, b, kind])
        pending[identifier] = dict(relationship_id=identifier, from_project_id=source[0],
                                   from_dataset_id=source[1], from_table_id=source[2], from_fields=a,
                                   to_project_id=target[0], to_dataset_id=target[1], to_table_id=target[2],
                                   to_fields=b, evidence_class=kind, evidence=evidence, source_url=url, collected_at=observed)
        return True

    for row in constraints:
        if row["constraint_type"] == "FOREIGN_KEY" and all(row.get("referenced_" + k) for k in ("project_id", "dataset_id", "table_id")):
            left = ".".join(row[k] for k in ("project_id", "dataset_id", "table_id"))
            right = ".".join(row["referenced_" + k] for k in ("project_id", "dataset_id", "table_id"))
            add(left, right, row["column_paths"], row["referenced_column_paths"], "DECLARED", row["evidence"], verify=False)
    for spec in read(CONFIG / "relationships.json"):
        key = spec["source"]
        raw = root / "ods/discovery" / f"{key}.gz"
        if raw.exists() and registry["sources"][key].get("http_status") == 200:
            page = gzip.decompress(raw.read_bytes()).decode(errors="replace")
            text = unescape(re.sub(r"<[^>]*>", "", page))
            evidence = spec["source_excerpt"]
            if " ".join(evidence.split()) in " ".join(text.split()) and spec["dataset"] in text:
                add(spec["dataset"] + "." + spec["from_table"], spec["dataset"] + "." + spec["to_table"],
                    spec["from_fields"], spec["to_fields"], "DOCUMENTED", spec["evidence"], config["sources"][key])
    for dataset_tables in by_dataset.values():
        for objects in dataset_tables.values():
            for src in objects:
                source_concept = semantic_name(re.sub(r"_v[0-9]+$", "", src.rsplit(".", 1)[1], flags=re.I))
                for concept, candidates in inferred_rules.items():
                    targets = dataset_tables.get(concept, [])
                    if len(targets) != 1 or source_concept == concept:
                        continue
                    dest = targets[0]
                    options = ((left, right) for left, choices in candidates if left[0] in fields[src]
                               for right in choices if right in fields[dest])
                    for left, right in options:
                        if add(src, dest, left, [right], "INFERRED", "字段名与类型支持候选关联；基数、唯一性和语义仍待核验"):
                            break
        if all(len(dataset_tables.get(k, [])) == 1 for k in ("inputs", "outputs")):
            add(dataset_tables["inputs"][0], dataset_tables["outputs"][0],
                ["spent_transaction_hash", "spent_output_index"], ["transaction_hash", "index"], "INFERRED",
                "UTXO 引用的复合字段名和类型兼容；未验证唯一性")
    return list(pending.values())



def apply_semantics(table, entries, specs, registry):
    fq = table["project_id"] + "." + table["dataset_id"]
    name = table["table_id"]
    for field in entries:
        field["semantic_status"] = ("PUBLISHER_METADATA" if field["description"] else
                                    "INFERRED" if not field["explanation_basis"].startswith("仅解释") else "UNKNOWN")
    for rule in specs.get("publisher_glossary", []):
        if fq not in rule["datasets"] or name not in rule["tables"]:
            continue
        for field in entries:
            item = rule["paths"].get(field["field_path"])
            if item and item[0].casefold() in (field["description"] or "").casefold():
                field["semantic_note"] = item[1]
                field["semantic_source_url"] = ("https://bigquery.googleapis.com/bigquery/v2/projects/" + table["project_id"]
                                                + "/datasets/" + table["dataset_id"] + "/tables/" + quote(name, safe=""))
    for mode in ("fields", "grains"):
        for rule in specs[mode]:
            source = registry["sources"].get(rule["source"], {})
            if source.get("http_status") != 200 or fq not in rule["datasets"] or name not in rule["tables"]:
                continue
            if mode == "grains":
                table["table_grain"] = rule["note"]
                table["grain_basis"] = "文档支持 " + source["url"]
                table["null_reasons"].pop("table_grain", None)
                continue
            for field in entries:
                if field["field_path"] in rule["paths"]:
                    field.update(semantic_source_url=source["url"], semantic_note=rule["note"],
                                 semantic_status="INFERRED" if rule.get("inferred") else "DOCUMENTED")

def normalize(root):
    config, chains = read(CONFIG / "discovery.json"), read(CONFIG / "chains.json")
    registry = read(root / "ods/discovery/registry.json")
    collection = read(root / "ods/collection.json")
    observed = collection["collected_at"]
    specs = read(CONFIG / "semantics.json")
    terms = dict(line.split("=", 1) for line in (CONFIG / "field_terms.txt").read_text().splitlines() if line)
    errors = defaultdict(list)
    for err in collection["errors"]:
        errors[err["target"]].append(f'{err["operation"]}: {err["reason"]}' +
                                     (f' (HTTP {err["http_status"]})' if err.get("http_status") else ""))
    datasets, tables, paths, constraints = [], [], [], []
    for fq, raw_status in collection["datasets"].items():
        project, dataset_id = fq.split(".")
        file = root / "ods/datasets" / fq / "get.json"
        raw = read(file) if raw_status["get_dataset"] else {}
        sqlfile = root / "ods/sql" / f"{fq}.json"
        sql = {r["table_name"]: r for r in read(sqlfile)} if sqlfile.exists() else {}
        modifications = []
        for name in raw_status.get("collected_ids", []):
            table, entries, declarations = build_table(fq, name, read(root / "ods/tables" / fq / f"{name}.json"),
                                                        sql.get(name, {}), raw_status.get("table_collected_at", {}).get(name, raw_status["collected_at"]), terms)
            apply_semantics(table, entries, specs, registry)
            tables.append(table)
            paths.extend(entries)
            constraints.extend(declarations)
            if table["last_modified_time"]:
                modifications.append(table["last_modified_time"])
        methods = registry["candidates"][fq]
        source_keys = [m.split(":")[0] for m in methods if not m.startswith("api:")]
        sources = sorted({config["sources"][m] for m in source_keys})
        endpoint = f"https://bigquery.googleapis.com/bigquery/v2/projects/{project}/datasets/{dataset_id}"
        clazz = classify(fq, raw, methods, config, chains, observed)
        if clazz["lifecycle_status"] == "UNKNOWN" and modifications:
            if (datetime.fromisoformat(observed) - datetime.fromisoformat(max(modifications))).days > 365:
                clazz["lifecycle_status"] = "STALE_METADATA_365D"
                clazz["classification_basis"]["lifecycle_status"] = "最近一张表的 API 最后修改时间超过 365 天；仅为元数据静默信号"
        if raw_status["list_complete"]:
            access = "PARTIAL" if raw_status.get("failed_ids") or not raw else "ACCESSIBLE"
        else:
            access = "METADATA_ONLY" if raw else ("PARTIAL" if raw_status.get("collected_ids") else "UNAVAILABLE")
        reference = (raw.get("linkedDatasetSource") or {}).get("sourceDataset") or {}
        record = dict(project_id=project, dataset_id=dataset_id, friendly_name=raw.get("friendlyName"),
                      description=raw.get("description"), location=raw.get("location"), api_dataset_type=raw.get("type"),
                      linked_source_project_id=reference.get("projectId"), linked_source_dataset_id=reference.get("datasetId"),
                      creation_time=timestamp(raw.get("creationTime")), last_modified_time=timestamp(raw.get("lastModifiedTime")),
                      accessibility=access,
                      verification=("API_CONFIRMED" if raw or raw_status["list_complete"] else
                                    "HISTORICAL_IDENTIFIER_PROBE" if all("identifier_probe" in m for m in methods) else
                                    "DOCUMENT_OR_DISCOVERY_CANDIDATE"),
                      source_url=sources[0] if sources else endpoint, source_urls=sources + [endpoint], discovery_methods=methods,
                      **clazz, collected_at=raw_status["collected_at"], list_complete=raw_status["list_complete"],
                      listed_tables=len(raw_status["listed_ids"]) if raw_status["list_complete"] else None,
                      collected_tables=len(raw_status.get("collected_ids", [])), failed_tables=len(raw_status.get("failed_ids", [])),
                      latest_table_modified_time=max(modifications, default=None), unavailable_reasons=errors[fq])
        record["null_reasons"] = {k: "API 未返回、列表不完整或分类待核验" for k, v in record.items() if v is None}
        datasets.append(record)
    names = sorted({r["blockchain"] for r in datasets})
    blockchains = [dict(blockchain=name, display_name=chains.get(name, [name])[0],
                        blockchain_family=chains.get(name, [name, ["Other"]])[1],
                        classification_basis="Atlas 研究分类；支持重叠；所覆盖网络与数据范围见 dwd_datasets",
                        collected_at=observed) for name in names]
    error_rows = [dict(error_id=f"{index:06}", **e) for index, e in enumerate(collection["errors"], 1)]
    rel = relationships(root, tables, paths, constraints, config, registry, observed)
    products = (blockchains, datasets, tables, paths, constraints, rel, error_rows)
    for name, records in zip([x for x in DEFINITIONS if x.startswith("dwd")], products, strict=True):
        export(root, name, records, DEFINITIONS[name])
