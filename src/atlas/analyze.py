from collections import Counter, defaultdict
from itertools import combinations

from .common import canonical, export, rows
from .definitions import DEFINITIONS
from .normalize import TYPES, semantic_name

CONCEPTS = {
    "Blocks": {"blocks", "beacon_blocks", "tx_blocks", "ds_blocks", "ledgers", "checkpoints"},
    "Transactions": {"transactions"},
    "Inputs": {"inputs"}, "Outputs": {"outputs"}, "Receipts": {"receipts"},
    "Logs": {"logs", "event_logs", "transaction_logs"}, "Events": {"events", "decoded_events", "block_events"},
    "Traces": {"traces", "tron_internal_transactions"}, "Instructions": {"instructions"},
    "Accounts": {"accounts", "accountshistory", "accounts_state", "accounts_state_by_address"},
    "Balances": {"balances", "initial_balances", "balance_updates", "accountsesdt", "accountsesdthistory"},
    "Tokens": {"tokens", "tokens_latest", "amended_tokens", "token_supply_latest"},
    "Transfers": {"transfers", "token_transfers"}, "Contracts": {"contracts", "scdeploys", "contract_code"},
    "Objects": {"objects", "transaction_objects"}, "Validators": {"validators", "beacon_validators", "beacon_validators_latest"},
    "Rewards": {"rewards", "block_rewards"}, "Staking": {"staking", "delegators", "delegation_operations"},
    "State changes": {"state_changes", "changes", "account_changes"},
}
DERIVED = {"Inputs": {"inputs"}, "Outputs": {"outputs"}, "Logs": {"log_messages", "logs"},
           "Balances": {"balance", "balance_changes", "pre_token_balances", "post_token_balances"},
           "Instructions": {"instructions", "inner_instructions"}, "State changes": {"changes", "state_changes"},
           "Events": {"events"}, "Rewards": {"rewards", "leader_reward"}, "Accounts": {"accounts"}}
KEYS = ("project_id", "dataset_id", "table_id")


def identifier(row, parts=2):
    return ".".join(row[k] for k in KEYS[:parts])


def measures(tables, columns):
    top = sum(c["nesting_depth"] == 0 for c in columns)
    return dict(tables=len(tables), top_level_fields=top, field_paths=len(columns), nested_fields=len(columns) - top,
                partitioned=sum(bool(t["partition_type"]) for t in tables),
                clustered=sum(bool(t["clustering_fields"]) for t in tables),
                materialized_views=sum(t["table_type"] == "MATERIALIZED_VIEW" for t in tables))


def group(entries, key):
    result = defaultdict(list)
    for row in entries:
        result[key(row)].append(row)
    return result


def cross_matrix(datasets, chain_tables, table_columns):
    for chain, ds in group(datasets, lambda d: d["blockchain"]).items():
        covered = [identifier(d) for d in ds if d["accessibility"] == "ACCESSIBLE"]
        tables = chain_tables[chain]
        only_utxo = all("UTXO" in d["blockchain_family"] for d in ds)
        incomplete = [d for d in ds if d["accessibility"] != "ACCESSIBLE"]
        full_schema = all(t["schema_available"] for t in tables)
        for concept, names in CONCEPTS.items():
            actual = [identifier(t, 3) for t in tables if semantic_name(t["table_id"]) in names
                      and identifier(t) != "web3-publicgoods.mempool_dumpster"]
            derived = []
            for t in tables:
                if semantic_name(t["table_id"]) not in {"transactions", "blocks", "accounts", "accounts_state", "receipts"}:
                    continue
                for c in table_columns[identifier(t, 3)]:
                    if semantic_name(c["column_name"]) in DERIVED.get(concept, ()):
                        if concept in {"Inputs", "Outputs", "Accounts", "Instructions"} and c["mode"] != "REPEATED":
                            continue
                        derived.append(identifier(t, 3) + "." + c["field_path"])
            if actual:
                status, evidence = "NATIVE", "实际表或视图标识与概念映射；表类型见 DWD"
            elif derived:
                status, evidence = "DERIVABLE", "实测输入字段支持展开或投影；未运行派生查询"
            elif not covered:
                status, evidence = "UNVERIFIABLE", "没有完整采集的数据集"
            elif only_utxo and concept in {"Receipts", "Instructions", "Objects"}:
                status, evidence = "NOT_APPLICABLE", "本研究采用的 EVM 回执、Solana 指令、对象账本概念不适用于已核验的 UTXO schema"
            elif incomplete or not full_schema:
                status, evidence = "UNVERIFIABLE", "部分入口或 Schema 无法核验；可读部分未发现"
            else:
                status, evidence = "NOT_DISCOVERED", "在已采集 Schema 中未匹配同名或已知别名；未覆盖范围不作判断"
            yield dict(blockchain=chain, concept=concept, status=status, native_tables=sorted(actual),
                       derived_from=sorted(set(derived)), dataset_ids=covered, evidence=evidence)


def jaccard(a, b):
    union = a | b
    return len(a & b) / len(union) if union else 1.0


def physical_design(t):
    features = set()
    if t["partition_type"]:
        features.add(("partition", t["partition_type"], t["partition_field"], t["partition_granularity"],
                      canonical(t["partition_range"]), t["partition_expiration"]))
    if t["require_partition_filter"]:
        features.add(("partition_filter", True))
    for index, field in enumerate(t["clustering_fields"] or [], 1):
        features.add(("cluster", index, field))
    return features


def schema_features(fields):
    return (
        {c["field_path"] for c in fields},
        {(c["field_path"], TYPES.get(c["data_type"], c["data_type"])) for c in fields},
        {(c["parent_field_path"], c["field_path"], c["mode"]) for c in fields
         if c["nesting_depth"] or c["mode"] == "REPEATED" or c["data_type"] in {"RECORD", "STRUCT"}},
    )


def similarities(datasets, tables, cols):
    by_dataset = defaultdict(dict)
    features = {}
    for table in tables:
        fq = identifier(table, 3)
        dataset = identifier(table)
        # Name equality is case-insensitive and whitespace/punctuation-normalized.
        # Preserve collisions as distinct names so no schema is overwritten.
        key = semantic_name(table["table_id"])
        if key in by_dataset[dataset]:
            key += " [exact:" + table["table_id"] + "]"
        by_dataset[dataset][key] = table
        features[fq] = schema_features(cols[fq]) + (physical_design(table),)
    complete = {identifier(d): d for d in datasets if d["accessibility"] == "ACCESSIBLE" and by_dataset[identifier(d)]}
    columns = ("field_names", "field_types", "nesting", "physical_design")
    for left, right in combinations(sorted(complete), 2):
        a, b = by_dataset[left], by_dataset[right]
        both = sorted(set(a) & set(b))
        base = dict(left_dataset=left, right_dataset=right, left_blockchain=complete[left]["blockchain"],
                    right_blockchain=complete[right]["blockchain"], shared_tables=len(both))
        table_rows = []
        for name in both:
            u, v = a[name], b[name]
            f, g = features[identifier(u, 3)], features[identifier(v, 3)]
            scores = {k: jaccard(p, q) for k, p, q in zip(columns, f, g, strict=True)
                      if k == "physical_design" or u["schema_available"] and v["schema_available"]}
            table_rows.append(scores)
            yield dict(**base, comparison_type="TABLE", table_name=name, **scores,
                       strict_match=u["strict_fingerprint"] == v["strict_fingerprint"] if u["schema_available"] and v["schema_available"] else None,
                       structural_match=u["structural_fingerprint"] == v["structural_fingerprint"] if u["schema_available"] and v["schema_available"] else None)
        averages = {}
        for k in columns:
            scores = [s[k] for s in table_rows if k in s]
            averages[k] = sum(scores) / len(scores) if scores else None
        yield dict(**base, comparison_type="DATASET", table_name="", table_names=jaccard(set(a), set(b)), **averages)


def version_comparison(datasets, tables):
    for _, versions in group(datasets, lambda d: (d["blockchain"], d["network"])).items():
        for left, right in combinations(sorted(versions, key=identifier), 2):
            a, b = identifier(left), identifier(right)
            result = dict(left_dataset=a, right_dataset=b, blockchain=left["blockchain"], network=left["network"],
                          left_generation=left["generation"], right_generation=right["generation"],
                          left_accessibility=left["accessibility"], right_accessibility=right["accessibility"],
                          comparison_status="UNVERIFIABLE")
            if left["accessibility"] == right["accessibility"] == "ACCESSIBLE":
                first = {t["table_id"]: t for t in tables[a]}
                second = {t["table_id"]: t for t in tables[b]}
                shared = sorted(first.keys() & second.keys())
                result.update(comparison_status="COMPARED", left_only_tables=sorted(first.keys() - second.keys()),
                              right_only_tables=sorted(second.keys() - first.keys()), shared_tables=shared,
                              changed_schema_tables=[k for k in shared if first[k]["schema_available"] and second[k]["schema_available"]
                                                     and first[k]["strict_fingerprint"] != second[k]["strict_fingerprint"]],
                              changed_design_tables=[k for k in shared if physical_design(first[k]) != physical_design(second[k])])
            yield result


def analyze(root, persist=True):
    datasets, tables, columns = [rows(root, name) for name in ("dwd_datasets", "dwd_tables", "dwd_columns")]
    ds_tables, ds_columns = group(tables, identifier), group(columns, identifier)
    table_columns = group(columns, lambda c: identifier(c, 3))
    groups = group(datasets, lambda d: d["blockchain"])
    chain_tables, dataset_summary, chain_summary = defaultdict(list), [], []
    for chain, members in groups.items():
        chain_cols = []
        for row in members:
            key = identifier(row)
            t, c = ds_tables[key], ds_columns[key]
            chain_tables[chain].extend(t)
            chain_cols.extend(c)
            dataset_summary.append(dict(project_id=row["project_id"], dataset_id=row["dataset_id"],
                                        blockchain=chain, network=row["network"], network_type=row["network_type"],
                                        accessibility=row["accessibility"], **measures(t, c)))
        chain_summary.append(dict(blockchain=chain, networks=len({(m["network"], m["network_type"]) for m in members}),
                                  datasets=len(members),
                                  accessible_datasets=sum(m["accessibility"] == "ACCESSIBLE" for m in members),
                                  **measures(chain_tables[chain], chain_cols)))
    type_dist, field_dist, design_dist = [], [], []
    for row in datasets:
        ds = identifier(row)
        ids = dict(project_id=row["project_id"], dataset_id=row["dataset_id"])
        for kind, count in Counter(t["table_type"] for t in ds_tables[ds]).items():
            type_dist.append(dict(**ids, table_type=kind, table_count=count))
        for (kind, mode), fields in group(ds_columns[ds], lambda x: (x["data_type"], x["mode"])).items():
            top = sum(c["nesting_depth"] == 0 for c in fields)
            field_dist.append(dict(**ids, data_type=kind, mode=mode, field_count=len(fields), top_level_count=top,
                                   nested_count=len(fields) - top))
        for (kind, grain, cluster), members in group(ds_tables[ds], lambda t: (
                t["partition_type"] or "NONE", t["partition_granularity"] or "NONE",
                canonical(t["clustering_fields"] or []))).items():
            design_dist.append(dict(**ids, partition_type=kind, partition_granularity=grain,
                                    clustering_signature=cluster, table_count=len(members),
                                    require_partition_filter_count=sum(t["require_partition_filter"] is True for t in members)))
    data = dict(zip([n for n in DEFINITIONS if n.startswith("dws") and not n.endswith("_identity")], (
        chain_summary, dataset_summary, type_dist, field_dist,
        list(cross_matrix(datasets, chain_tables, table_columns)), list(similarities(datasets, tables, table_columns)),
        design_dist, list(version_comparison(datasets, ds_tables))), strict=True))
    from .identity import identify
    data.update(identify(datasets, tables))
    if persist:
        for name, records in data.items():
            export(root, name, records, DEFINITIONS[name])
    return data
