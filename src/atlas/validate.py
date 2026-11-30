import csv
import hashlib
import gzip
import json
import re
import xml.etree.ElementTree as ET
from urllib.parse import unquote, urlsplit

import pyarrow.parquet as pq

from .analyze import analyze, group, identifier, measures
from .common import NULL, ROOT, VERSION, arrow_schema, code_info, read, rows, write
from .definitions import DEFINITIONS
from .normalize import fingerprints
from .publish import code, field_lines, linefile

# Detect recognizable credential material without logging any matched values.
CREDENTIAL = re.compile(
    rb"-----BEGIN (?:RSA |EC |OPENSSH |ENCRYPTED )?PRIVATE KEY-----"
    rb"|\bya29\.[A-Za-z0-9_-]{20,}"
    rb'|"(?:refresh_token|client_secret|secretAccessKey)"\s*:\s*"[A-Za-z0-9_/.+=~-]{20,}"'
)


def credential_paths(root):
    matches = []
    for path in sorted((root / "ods").rglob("*")):
        if path.suffix not in {".json", ".gz"} or not path.is_file():
            continue
        body = path.read_bytes()
        if path.suffix == ".gz":
            body = gzip.decompress(body)
        if CREDENTIAL.search(body) or path.suffix == ".json" and re.search(rb"\bAIza[A-Za-z0-9_-]{35}\b", body):
            matches.append(str(path.relative_to(root)))
    return matches


def from_csv(val, kind):
    if val == NULL:
        return None
    if kind == "str":
        return val[1:] if val.startswith("\\\\") else val
    return json.loads(val)


def raw_paths(fields, parent=None):
    for ordinal, entry in enumerate(fields, 1):
        name = entry["name"]
        path = parent + "." + name if parent else name
        yield path, (parent, ordinal, entry["type"], entry.get("mode") or "NULLABLE", entry.get("description"))
        yield from raw_paths(entry.get("fields", []), path)


def inspect(root, out=ROOT):
    findings = []

    def check(title, passed, evidence):
        findings.append(dict(check=title, status="PASS" if passed else "FAIL", evidence=evidence))

    shape_errors = []
    content_errors = []
    key_errors = []
    products = {}
    for name, spec in DEFINITIONS.items():
        r = products[name] = rows(root, name)
        fields, key = spec["fields"], spec["primary_key"]
        ids = [tuple(x[k] for k in key) for x in r]
        if len(set(ids)) != len(r) or any(None in k for k in ids):
            key_errors.append(name)
        path = root / name[:3] / name
        arrow = pq.read_table(path.with_suffix(".parquet"))
        with path.with_suffix(".csv").open(newline="", encoding="utf-8") as f:
            csv_reader = csv.DictReader(f)
            if list(fields) != csv_reader.fieldnames or arrow.schema != arrow_schema(fields) or any(set(x) != set(fields) for x in r):
                shape_errors.append(name)
            c = [{k: from_csv(v, fields[k]) for k, v in row.items()} for row in csv_reader]
        p = [{k: json.loads(v) if v is not None and fields[k] == "json" else v for k, v in row.items()}
             for row in arrow.to_pylist()]
        if not r == c == p:
            content_errors.append(name)
    check("数据集、表、字段路径与其余产品主键唯一性", not key_errors, key_errors or f"{len(products)} 个 DWD/DWS 产品")
    check("固定字段结构与跨格式一致性", not shape_errors and not content_errors,
          shape_errors + content_errors or "JSON、CSV、Parquet 的字段与值逐条比对")
    ds = products["dwd_datasets"]
    tables = products["dwd_tables"]
    columns = products["dwd_columns"]
    collection = read(root / "ods/collection.json")
    registry = read(root / "ods/discovery/registry.json")
    by_ds = group(tables, identifier)
    by_table = group(columns, lambda x: identifier(x, 3))
    tables_by_fq = {identifier(t, 3): t for t in tables}
    registry_keys = set(registry["candidates"])
    ds_keys = {identifier(d) for d in ds}
    check("ODS → DWD 数据集核对", registry_keys == ds_keys == collection["datasets"].keys(),
          f"发现 {len(registry_keys)}，DWD {len(ds_keys)}，采集状态 {len(collection['datasets'])}")
    credentials = credential_paths(root)
    check("归档凭据模式审查", not credentials, credentials or "检查 ODS JSON 和解压后的原始文档，审查未输出匹配值")
    raw_files = set((root / "ods/tables").rglob("*.json"))
    raw_tables = {f"{p.parent.name}.{p.stem}": p for p in raw_files}
    lists_ok = True
    list_errors = []
    for name, status in collection["datasets"].items():
        listed = {x["tableReference"]["tableId"]
                  for p in (root / "ods/datasets" / name / "list").glob("*.json") for x in read(p).get("tables", [])}
        dwd = {t["table_id"] for t in by_ds[name]}
        if listed != set(status["listed_ids"]) or dwd != set(status.get("collected_ids", [])) or listed != dwd | set(status.get("failed_ids", [])):
            lists_ok = False
            list_errors.append(name)
    check("ODS → DWD 表及列表核对", tables_by_fq.keys() == raw_tables.keys() and lists_ok,
          list_errors or f"列表、原始回包与 DWD 对齐，共 {len(raw_tables)} 个原始回包")
    parent_errors, path_errors, fingerprint_errors = [], [], []
    raw_field_count = 0
    for fq, path in raw_tables.items():
        if fq not in tables_by_fq:
            continue
        raw = read(path)
        r = dict(raw_paths(raw.get("schema", {}).get("fields", [])))
        raw_field_count += len(r)
        observed = {c["field_path"]: c for c in by_table[fq]}
        vals = {k:(x["parent_field_path"], x["ordinal_position"], x["data_type"], x["mode"], x["description"])
                for k,x in observed.items()}
        if r != vals:
            path_errors.append(fq)
        for k, x in observed.items():
            parent, depth = x["parent_field_path"], x["nesting_depth"]
            if (parent is None and depth != 0) or (parent is not None and
                (parent not in observed or observed[parent]["nesting_depth"] + 1 != depth
                 or k != parent + "." + x["column_name"])):
                parent_errors.append(fq + "." + k)
        table = tables_by_fq[fq]
        if table["schema_available"] and not any(x.startswith(fq + ".") for x in parent_errors):
            strict, structural = fingerprints(list(reversed(by_table[fq])))
            if (strict, structural) != (table["strict_fingerprint"], table["structural_fingerprint"]):
                fingerprint_errors.append(fq)
    check("ODS → DWD 字段及原始英文对齐", not path_errors and raw_field_count == len(columns),
          path_errors or f"原始与标准层各 {raw_field_count} 条字段路径")
    check("嵌套父级与深度完整性", not parent_errors, parent_errors or "逐项检查父级存在、路径和深度")
    check("严格与结构指纹可复现", not fingerprint_errors,
          fingerprint_errors or f"反序重读字段复算 {sum(t['schema_available'] for t in tables)} 张表")
    recomputed = analyze(root, persist=False)
    dws_errors = []
    for name, computed in recomputed.items():
        fields = DEFINITIONS[name]["fields"]
        without_order = lambda rs: sorted(({k: r.get(k) for k in fields} for r in rs),
                                         key=lambda x: tuple(str(x[k]) for k in DEFINITIONS[name]["primary_key"]))
        if without_order(computed) != products[name]:
            dws_errors.append(name)
    counts = measures(tables, columns)
    sums = products["dws_dataset_schema_summary"]
    independent = all(sum(d[k] for d in sums) == v for k,v in counts.items())
    independent &= sum(d["table_count"] for d in products["dws_table_type_distribution"]) == len(tables)
    independent &= sum(d["field_count"] for d in products["dws_field_type_distribution"]) == len(columns)
    check("DWD → DWS 统计核对", not dws_errors and independent,
          dws_errors or f"复算 {len(recomputed)} 个 DWS 产品，独立汇总 {len(tables)} 表与 {len(columns)} 字段")
    api_derived = {fq for fq, methods in registry["candidates"].items() if any(x.startswith("api:") for x in methods)}
    doc_derived = {fq for info in registry["sources"].values() for fq in info["dataset_ids"]}
    api_files = set()
    for project in registry["project_listing"]:
        for p in (root / "ods/discovery/projects" / project).glob("*.json"):
            for d in read(p).get("datasets", []):
                ref = d["datasetReference"]
                name = ref["datasetId"]
                api_files.add(name if "." in name else ref["projectId"] + "." + name)
    check("文档与 API 发现结果交叉核验", api_derived <= api_files and doc_derived <= ds_keys,
          f"API 候选 {len(api_derived)}，文档直接提取 {len(doc_derived)}，共同 {len(api_derived & doc_derived)}，"
          f"仅 API {len(api_derived - doc_derived)}，仅文档 {len(doc_derived - api_derived)}。明细见 discovery registry。")
    sql = collection["sql"]
    sql_errors = []
    sql_rows = 0
    for verification in sql["checks"]:
        fq = verification["dataset"]
        src = root / "ods/sql" / f"{fq}.json"
        if "rows" not in verification:
            continue
        for metadata in read(src):
            name = metadata["table_name"]
            sql_rows += 1
            mapped = {"BASE TABLE": "TABLE", "MATERIALIZED VIEW": "MATERIALIZED_VIEW"}.get(metadata["table_type"], metadata["table_type"])
            if fq + "." + name not in tables_by_fq or tables_by_fq[fq + "." + name]["table_type"] != mapped:
                sql_errors.append(f"{fq}.{name}")
        if verification["api_only"] or verification["sql_only"]:
            sql_errors.append(fq + " list mismatch")
    check("API 与 INFORMATION_SCHEMA 抽检", not sql_errors,
          sql_errors or (f"{sql_rows} 张表的表名和表型一致" if sql_rows else "本次无成功 SQL 抽检，使用 REST 元数据"))
    guarded = (all(0 < c["cap"] <= sql["max_query_bytes"] and
                   (c.get("total_bytes_billed") is None or c["total_bytes_billed"] <= c["cap"])
                   for c in sql["checks"]) and sql["total_bytes_billed"] <= sql["max_total_bytes"])
    if sql["billed_totals_complete"]:
        guarded &= sql["total_bytes_billed"] == sum(c.get("total_bytes_billed") or 0 for c in sql["checks"])
    check("SQL 扫描预算与作业日志", guarded, f"总字节 {sql['total_bytes_billed']}，提交 {sql['submitted']}，dry run {sql['dry_runs']}")
    errors = products["dwd_collection_errors"]
    error_fqs = {(e["operation"], e["target"]) for e in errors}
    required_errors = set()
    for fq, s in collection["datasets"].items():
        if not s["get_dataset"]:
            required_errors.add(("get_dataset", fq))
        if not s["list_complete"]:
            required_errors.add(("list_tables", fq))
        required_errors.update(("get_table", fq + "." + name) for name in s.get("failed_ids", []))
    check("失败与权限记录完整", required_errors <= error_fqs and len(errors) == len(collection["errors"]),
          f"{len(errors)} 条异常均保留，失败数据集或表必须匹配错误证据")
    catalog = out / "catalog"
    index = (catalog / "index.md").read_text()
    catalog_errors = []
    marker_count = 0
    for file in sorted((catalog / "chains").glob("*.md")):
        text = file.read_text()
        for fq, expected in {identifier(x): x for x in sums if x["blockchain"] == file.stem}.items():
            counts = [expected[k] for k in ("tables", "top_level_fields", "field_paths")]
            if f"<!-- atlas-dataset {fq} {' '.join(map(str, counts))} -->" not in text or f"| {code(fq)} |" not in index:
                catalog_errors.append(fq)
        matches = list(re.finditer(r"<!-- atlas-table (.+) -->", text))
        marker_count += len(matches)
        for index_number, match in enumerate(matches):
            fq = json.loads(match.group(1))
            end = matches[index_number+1].start() if index_number+1 < len(matches) else len(text)
            field_table = field_lines(by_table[fq])
            if fq not in tables_by_fq or field_table and "\n".join(field_table) not in text[match.end():end]:
                catalog_errors.append(fq)
    chain_files = {p.stem for p in (catalog / "chains").glob("*.md")}
    chain_keys = {c["blockchain"] for c in products["dwd_blockchains"]}
    check("目录与 DWD/DWS 一致", not catalog_errors and marker_count == len(tables) and chain_keys == chain_files,
          catalog_errors or f"{len(chain_files)} 链、{len(ds_keys)} 数据集、{marker_count} 表与完整字段行")
    errors = []
    links = 0
    markdown = [out / "README.md", *[p for sub in ("catalog", "reports", "diagrams") for p in (out / sub).rglob("*.md")]]
    for p in markdown:
        if not p.exists():
            continue
        for match in re.finditer(r"\]\(([^\s)]+)\)", p.read_text()):
            dest = urlsplit(match.group(1))
            if dest.scheme or dest.netloc:
                continue
            links += 1
            target = p.parent / unquote(dest.path) if dest.path else p
            if not target.exists() and target.name != "acceptance_v0.1.md":
                errors.append(str(p.relative_to(out)) + " ↔ " + match.group(1))
    check("Markdown 内部链接", not errors, errors or f"检查 {links} 个相对链接")
    invalid_diagrams = []
    for path in (out / "diagrams").rglob("*.svg"):
        try:
            ET.parse(path)
        except ET.ParseError:
            invalid_diagrams.append(path.name)
    for pq_path in (out / "diagrams" / "er").glob("*.mmd"):
        if not pq_path.read_text().startswith("flowchart LR\n"):
            invalid_diagrams.append(pq_path.name)
    check("图源覆盖与基本语法", not invalid_diagrams and all(
        (out / "diagrams/er" / (fq + ".mmd")).exists() for fq in ds_keys),
          invalid_diagrams or f"{len(ds_keys)} 个数据集 ER 入口及可解析 SVG")
    return findings


def deliverables(out):
    return [p for name in ("catalog", "reports", "diagrams")
            for p in (out / name).rglob("*") if p.is_file()]


def manifest(root, out, checks):
    collection = read(root / "ods/collection.json")
    registry = read(root / "ods/discovery/registry.json")
    datasets, tables, fields = [rows(root, name) for name in ("dwd_datasets", "dwd_tables", "dwd_columns")]
    files = [p for d in ("ods", "dwd", "dws") for p in (root / d).rglob("*") if p.is_file()]
    files_signed = {str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).hexdigest() for p in files}
    publication = {str(p.relative_to(out)): hashlib.sha256(p.read_bytes()).hexdigest() for p in deliverables(out)}
    return dict(version=VERSION, snapshot_date=root.name, collected_at=collection["collected_at"],
                code_version=code_info(), data_files_sha256=files_signed, publication_files_sha256=publication,
                sources=registry["sources"], scope=registry["project_listing"], sharing_listings=registry.get("sharing_listings"), quality=checks,
                counts=dict(datasets=len(datasets), tables=len(tables), fields=len(fields),
                            success=sum(d["accessibility"] == "ACCESSIBLE" for d in datasets),
                            incomplete=sum(d["accessibility"] != "ACCESSIBLE" for d in datasets),
                            failed_table_requests=sum(d["failed_tables"] for d in datasets)),
                metadata_api_calls=collection["metadata_api_calls"], data_schema=DEFINITIONS,
                auxiliary_probes=collection.get("auxiliary_probes"),
                sql=collection["sql"], limits=["未知项目与非公开链接不在可枚举范围", "未验证链上数据、关系完整性与新鲜度",
                                              "受权限和发布策略限制的 DDL、视图与数据集分别登记", "实际账单未查询"])


def validate(root, out=ROOT):
    acceptance = out / "reports/acceptance_v0.1.md"
    if not acceptance.exists():
        linefile(acceptance, ["# V0.1 验收报告"])
    checks = inspect(root, out)
    failures = [c for c in checks if c["status"] == "FAIL"]
    lines = ["# V0.1 验收报告", "", f"UTC 快照 {root.name}。本次运行 **{len(checks)-len(failures)}/{len(checks)}** 项通过。", ""]
    for c in checks:
        lines.append(f"- **{c['status']}** {c['check']}。{c['evidence']}")
    lines += ["", "验收以已发现和可访问范围为准。权限异常和未验证标识保留在 ODS 与注册表。"]
    linefile(acceptance, lines)
    result = manifest(root, out, checks)
    write(root / "manifest.json", result)
    return result


def verify_hashes(root, out=ROOT):
    recorded = read(root / "manifest.json")
    mismatches = []
    archive = root / "publication"
    for label, directory in (("data_files_sha256", root), ("publication_files_sha256", archive if archive.is_dir() else out)):
        for relative, expected in recorded[label].items():
            path = directory / relative
            if not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest() != expected:
                mismatches.append(relative)
    return mismatches
