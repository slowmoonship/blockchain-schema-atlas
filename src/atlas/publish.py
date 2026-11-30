import re
from collections import Counter, defaultdict
from html import escape

from .analyze import CONCEPTS, group, identifier
from .common import ROOT, canonical, digest, output, read, rows
from .definitions import DEFINITIONS
from .identity import identity_counts

COLORS = {"NATIVE": "#147c77", "DERIVABLE": "#e9a23b", "NOT_DISCOVERED": "#cbd5e1",
          "NOT_APPLICABLE": "#f5f5f5", "UNVERIFIABLE": "#a779ad"}
MARK = chr(96)


def code(value):
    return MARK + md(value) + MARK


def md(value):
    if value is None or value == "":
        return "—"
    return escape(str(value), quote=False).replace("|", "&#124;").replace("[", "&#91;").replace("]", "&#93;").replace("\n", "<br>").replace("\r", "")


def markdown_table(headers, entries):
    return ["| " + " | ".join(headers) + " |", "| " + " | ".join(["---"] * len(headers)) + " |",
            *("| " + " | ".join(str(field) for field in entry) + " |" for entry in entries)]


def linefile(path, lines):
    output(path, "\n".join(lines).rstrip() + "\n")


def diagram_id(value):
    return "n" + digest(value)[:12]


def label(value):
    return str(value).replace('"', "#quot;").replace("\n", " ").replace("<", "&lt;").replace(">", "&gt;")


def tree(fq, cols):
    root = diagram_id(fq)
    result = ["flowchart LR", f'  {root}["{label(fq)}"]']
    for c in cols:
        field = c["field_path"]
        node = diagram_id(field)
        parent = root if c["parent_field_path"] is None else diagram_id(c["parent_field_path"])
        result.extend([f'  {node}["{label(c["column_name"])} · {c["data_type"]} · {c["mode"]}"]',
                       f"  {parent} --> {node}"])
    return result


def endpoints(r):
    return tuple(".".join(r[f"{side}_{k}"] for k in ("project_id", "dataset_id", "table_id"))
                 for side in ("from", "to"))


def er_part(fq, tables, relationships, status):
    # A Mermaid flowchart carries ER evidence and field pairs without implying cardinality.
    if not tables:
        return ["flowchart LR", f'  empty["{label(fq)} · {status}"]']
    ids = {t["fully_qualified_name"] for t in tables}
    lines = ["flowchart LR"]
    for t in tables:
        key = t["fully_qualified_name"]
        lines.append(f'  {diagram_id(key)}["{label(t["table_id"])} · {t["table_type"]}"]')
    external = set()
    for r in relationships:
        a, b = endpoints(r)
        if a not in ids:
            continue
        if b not in ids and b not in external:
            external.add(b)
            lines.append(f'  {diagram_id(b)}["{label(b)}"]')
        keys = ", ".join(r["from_fields"]) + " → " + ", ".join(r["to_fields"])
        arrow = "-.->" if r["evidence_class"] == "INFERRED" else "-->"
        lines.append(f'  {diagram_id(a)} {arrow}|"{label(r["evidence_class"] + " · " + keys)}"| {diagram_id(b)}')
    return lines


def best_pairs(similarity, chain=None):
    active = [s for s in similarity if s["comparison_type"] == "DATASET" and s["shared_tables"] >= 4
              and s["left_blockchain"] != s["right_blockchain"] and s["field_types"] is not None
              and (chain is None or chain in (s["left_blockchain"], s["right_blockchain"]))]
    return sorted(active, key=lambda s: (-s["table_names"], -s["field_types"], -s["nesting"],
                                         -s["physical_design"], -s["shared_tables"], s["left_dataset"], s["right_dataset"]))


def pair_line(r):
    return (md(r["left_dataset"]), md(r["right_dataset"]), r["shared_tables"],
            *(f"{r[k]:.3f}" if r[k] is not None else "—" for k in ("table_names", "field_types", "nesting", "physical_design")))


def version_line(v):
    def names(items):
        return ", ".join(code(x) for x in items) or "—"
    return (f"- **{v['left_dataset']}** ↔ **{v['right_dataset']}**。"
            f"仅左 {names(v['left_only_tables'])}，仅右 {names(v['right_only_tables'])}，"
            f"同名结构有变 {names(v['changed_schema_tables'])}，物理设计有变 {names(v['changed_design_tables'])}。")


def field_lines(entries):
    return markdown_table(("字段路径", "父级路径", "深度", "位置", "API 类型", "模式", "Google 原文", "中文解释"),
                          ((md(c["field_path"]), md(c["parent_field_path"]), c["nesting_depth"],
                            c["ordinal_position"], c["data_type"], c["mode"],
                            md(c["description"]) if c["description"] else "未提供", md(c["explanation_zh"]) + (f" <br>{md(c['semantic_status'])} · {md(c['semantic_note'])}"
                                                  f" [依据]({c['semantic_source_url']})" if c.get("semantic_source_url") else
                                                  f" <br>{md(c.get('semantic_status'))}" if c.get("semantic_status") else ""))
                           for c in sorted(entries, key=lambda c: c["field_path"]))) if entries else []


def make_catalog(root, out=ROOT):
    ds, tables, columns, chains, rel = (rows(root, n) for n in ("dwd_datasets", "dwd_tables",
                                        "dwd_columns", "dwd_blockchains", "dwd_table_relationships"))
    versions = rows(root, "dws_dataset_version_comparison")
    similarity = rows(root, "dws_schema_similarity")
    sums = {identifier(row): row for row in rows(root, "dws_dataset_schema_summary")}
    chain_datasets = group(ds, lambda r: r["blockchain"])
    ds_tables = group(tables, identifier)
    cols = group(columns, lambda r: identifier(r, 3))
    ds_rel = group(rel, lambda r: endpoints(r)[0].rsplit(".", 1)[0])
    discovery = read(root / "ods/discovery/registry.json")
    index = ["# SlowMoonShip 区块链数据结构图谱 V0.1", "",
             f"元数据快照 UTC **{root.name}**。数量按完整 BigQuery 标识计算，候选与别名单列。", "",
             "[研究报告](../reports/schema_atlas_v0.1.md) · [数据字典与主键](data_dictionary.md) · [图表索引](../diagrams/index.md)", ""]
    for chain in chains:
        key, display = chain["blockchain"], chain["display_name"]
        index += [f"## {display}", "", f"[{display} 数据字典](chains/{key}.md)", ""]
        entries = []
        content = [f"# {display} · BigQuery 数据字典", "", f"快照 UTC **{root.name}**。", "",
                   f"架构标签 {'、'.join(chain['blockchain_family'])}。{chain['classification_basis']}。", "",
                   "[返回全局目录](../index.md) · [分析口径](../data_dictionary.md)", "", "## 数据集与表", ""]
        for d in chain_datasets[key]:
            fq, count = identifier(d), sums[identifier(d)]
            counts = (count["tables"], count["top_level_fields"], count["field_paths"])
            entries.append((code(fq), d["network_type"] + " / " + d["network"], d["provider_class"],
                            d["lifecycle_status"], d["accessibility"], d["verification"], *counts))
            content += [f"### {fq}", "", f"<!-- atlas-dataset {fq} {counts[0]} {counts[1]} {counts[2]} -->", "",
                        f"**{d['network_type']} / {d['network']}** · {d['provider_class']} · {d['lifecycle_status']} · {d['accessibility']}",
                        "", f"采集于 {d['collected_at']}。位置 {md(d['location'])}。覆盖范围 {md(d['scope'])}。", "",
                        f"用途与来源说明 {md(d['description'])}。 [发现来源]({d['source_url']})", "",
                        f"分类依据 {md('；'.join(d['classification_basis'].values()))}。", "",
                        f"[逻辑 ER 图源](../../diagrams/er/{fq}.mmd) · 已采集 {counts[0]} 表、{counts[2]} 字段路径。", ""]
            if d["unavailable_reasons"]:
                content += ["采集反馈 " + "；".join(md(e) for e in d["unavailable_reasons"]) + "。", ""]
            if ds_rel[fq]:
                content += ["#### 逻辑关联", ""]
                content += markdown_table(("起始表和字段", "目标表和字段", "证据", "说明"),
                                          ((md(a + " " + ", ".join(x["from_fields"])), md(b + " " + ", ".join(x["to_fields"])),
                                            x["evidence_class"], md(x["evidence"]) +
                                            (f" [文档]({x['source_url']})" if x["source_url"] else ""))
                                           for x in ds_rel[fq] for a, b in [endpoints(x)]))
                content += [""]
            for t in ds_tables[fq]:
                name, tkey = t["table_id"], identifier(t, 3)
                content += [f"#### {md(name)}", "", f"<!-- atlas-table {canonical(tkey)} -->", "",
                            f"{code(t['table_type'])} · 粒度 {md(t['table_grain'])}（{t['grain_basis']}）。", "",
                            f"原始表说明 {md(t['description'])}。", "",
                            f"分区 {md(t['partition_type'])} / {md(t['partition_field'])} / {md(t['partition_granularity'])}。"
                            f" 分区过滤 {md(t['require_partition_filter'])}。"
                            f" 聚簇 {md(', '.join(t['clustering_fields'] or []))}。", ""]
                content += field_lines(cols[tkey]) + [""]
        index += markdown_table(("BigQuery 数据集", "网络", "维护分类", "生命周期", "可访问性", "验证", "表", "顶层字段", "字段路径"), entries)
        index += [""]
        content += ["## 同链版本与跨链对照", ""]
        cross = best_pairs(similarity, key)[:4]
        if cross:
            content += markdown_table(("数据集 A", "数据集 B", "同名表", "表名", "字段类型", "嵌套", "物理设计"),
                                      (pair_line(x) for x in cross)) + [""]
        same = [v for v in versions if v["blockchain"] == key and v["comparison_status"] == "COMPARED"]
        content += [version_line(v) for v in same] + [""]
        if not cross and not same:
            content += ["当前同链版本或跨链数据集未达到比较条件。", ""]
        for item in discovery["network_announcements"]:
            if item["blockchain"] == key:
                content += [f"- {item['network']} ({item['network_type']})。{item['note']} [{item['source']}]({discovery['sources'][item['source']]['url']})", ""]
        content += ["## 已知限制", "", "中文说明为 Atlas 术语解释。业务含义待核验的字段保留 API 类型与模式。"
                    "同名字段可能具有不同业务语义。逻辑关联未用链上数据验证唯一性、引用完整性或基数。", ""]
        linefile(out / "catalog/chains" / f"{key}.md", content)
    linefile(out / "catalog/index.md", index)
    make_dictionary(out)
    diagrams(root, out, chains, ds, ds_tables, cols, ds_rel, similarity)


def glossary(k):
    definitions = {
        "ordinal_position": "字段在当前父级下自 1 起算的序号",
        "nesting_depth": "字段祖先节点数",
        "field_path": "从表根字段开始以点连接的完整路径",
        "parent_field_path": "直接父字段路径，顶层为空",
        "collected_at": "采集或形成分类的 UTC 时间",
        "table_names": "规范化表名集合 Jaccard",
        "field_names": "字段路径集合 Jaccard",
        "field_types": "字段路径与标准化类型对的集合 Jaccard",
        "nesting": "嵌套结构特征的 Jaccard",
        "physical_design": "分区与排序后的聚簇特征 Jaccard",
        "accessibility": "API 范围内的可访问性及完整性",
        "classification_basis": "Atlas 人工分类的依据",
        "num_rows": "API 行数统计元数据",
        "num_bytes": "API 存储字节数统计元数据",
        "partition_expiration": "API 分区到期相对时间，毫秒",
        "explanation_zh": "独立中文解释",
        "description": "API 原始说明",
        "verification": "API 实证、文档候选或历史标识探测",
        "schema_available": "API 返回字段列表",
        "strict_fingerprint": "基于有序字段路径的 SHA-256",
        "structural_fingerprint": "基于排序路径与类型别名归一的 SHA-256",
        "left_dataset": "左侧完整项目.数据集标识",
        "right_dataset": "右侧完整项目.数据集标识",
        "source_url": "代表性发现来源或元数据接口",
        "evidence_class": "DECLARED、DOCUMENTED 或 INFERRED",
        "null_reasons": "可空字段未填充的原因",
    }
    words = {"project": "项目", "dataset": "数据集", "table": "表", "column": "列", "field": "字段",
             "id": "标识", "network": "网络", "time": "时间", "status": "状态", "type": "类型",
             "count": "数量", "source": "来源", "name": "名称", "key": "键", "from": "起始",
             "to": "目标", "top": "顶层", "nested": "嵌套", "partition": "分区", "clustering": "聚簇"}
    return definitions.get(k, " · ".join(words.get(x, x) for x in k.split("_")))


def make_dictionary(out):
    lines = ["# Atlas 数据字典与主键", "",
             "所有 DWD/DWS 在 UTC 快照下交付 JSON、CSV、Parquet。json 列在 JSON 中为对象或数组，在 Parquet 中为规范 JSON 字符串。"
             "strings 在 Parquet 中为字符串数组。CSV 的空值使用 " + code(r"\N") + "，字面反斜杠字符串添加一个反斜杠，数组和对象用规范 JSON。", "",
             "字段序号为同父级 1 起算。深度为顶层 0 起算。BigQuery 原始类型与 mode 都保留。"
             "mode 缺省取 NULLABLE。REPEATED 按 ARRAY 解释。分区过期使用毫秒。", "",
             "ACCESSIBLE 表示完整表列表可读且所有表元数据读取成功。PARTIAL 表示部分失败。METADATA_ONLY 表示仅数据集属性可读。"
             "UNAVAILABLE 表示未取得可用元数据。候选的 0 表表示本次采到 0 表。", "",
             "## Schema 指纹与相似度", "",
             "严格指纹按父子序号排列，哈希路径、API 类型、mode、精度、小数位及长度。"
             "结构指纹排序后哈希同样的属性并统一 BigQuery 类型别名。分区和聚簇独立比对。", "",
             "表名相似度是规范化表名集合的 Jaccard。同类表依次比较字段路径、路径与规范类型、"
             "父子路径与模式、分区及带顺序的聚簇设计。数据集的后四项为共同表的均值。"
             "两个空特征集合计 1，无法比较计空。匹配依赖名称，字段名称相同不代表业务语义相同。", ""]
    for name, defn in DEFINITIONS.items():
        lines += [f"## {name}", "", "粒度为" + defn["grain"] + "。主键为 " +
                  ", ".join(code(k) for k in defn["primary_key"]) + "。", ""]
        lines += markdown_table(("字段名", "存储类型", "定义"),
                                ((code(k), v, glossary(k)) for k, v in defn["fields"].items())) + [""]
    linefile(out / "catalog/data_dictionary.md", lines)


def svg_grid(path, title, xnames, ynames, cells, legend, cell=22):
    x0, y0 = 155, 176
    width, height = x0 + cell * len(xnames) + 25, y0 + cell * len(ynames) + 44
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
             '<rect width="100%" height="100%" fill="#fff"/>',
             f'<text x="15" y="26" font-size="19" font-weight="600">{escape(title)}</text>',
             '<g font-family="sans-serif" font-size="11" fill="#172432">']
    for i, name in enumerate(xnames):
        x = x0 + i * cell + cell * .55
        parts.append(f'<text transform="translate({x},{y0 - 8}) rotate(-60)">{escape(name)}</text>')
    for i, name in enumerate(ynames):
        y = y0 + i * cell
        parts.append(f'<text x="{x0 - 7}" y="{y + cell * .65:.1f}" text-anchor="end">{escape(name)}</text>')
        for j, xname in enumerate(xnames):
            fill, hint = cells.get((name, xname), ("#f1f5f9", "Unavailable"))
            parts.append(f'<rect x="{x0 + j * cell}" y="{y}" width="{cell - 1}" height="{cell - 1}" fill="{fill}"><title>{escape(hint)}</title></rect>')
            if hint in COLORS:
                glyph = {"NATIVE": "N", "DERIVABLE": "D", "NOT_DISCOVERED": "·", "NOT_APPLICABLE": "–", "UNVERIFIABLE": "?"}[hint]
                ink = "#fff" if hint == "NATIVE" else "#172432"
                parts.append(f'<text x="{x0 + j * cell + cell / 2}" y="{y + cell * .67}" text-anchor="middle" fill="{ink}">{glyph}</text>')
    parts.append(f'<text x="15" y="{height - 15}">{escape(legend)}</text></g></svg>')
    linefile(path, parts)


def diagrams(root, out, chains, datasets, ds_tables, cols, ds_rel, similarity):
    directory = out / "diagrams"
    ds_chain = group(datasets, lambda d: d["blockchain"])
    overview = ["flowchart LR", '  atlas["BigQuery · Blockchain Schema Atlas"]']
    architecture = ["flowchart LR"]
    families, all_nested = defaultdict(list), defaultdict(list)
    index = ["# 数据结构图", "", "[全局数据目录](../catalog/index.md)", "",
             "- [全球公链数据集总览](overview.mmd)",
             "- [多标签架构横向对比](architectures.mmd)",
             "- [Schema 相似度热力图](schema_similarity.svg)",
             "- [跨链核心表覆盖矩阵](core_table_matrix.svg)", "", "## 数据集 ER 源文件", "",
             "边标明证据与字段映射。虚线表示待验证关联。基数留待独立研究。表较多时拆图。", ""]
    display = {c["blockchain"]: c["display_name"] for c in chains}
    for c in chains:
        key = c["blockchain"]
        node = diagram_id(key)
        overview += [f'  {node}["{label(c["display_name"])}"]', f"  atlas --> {node}"]
        for family in c["blockchain_family"]:
            families[family].append(key)
        for d in ds_chain[key]:
            fq = identifier(d)
            dsnode = diagram_id(fq)
            overview.append(f'  {node} --> {dsnode}["{label(fq)} · {d["collected_tables"]} · {d["accessibility"]}"]')
            ts, r = ds_tables[fq], ds_rel[fq]
            if len(ts) > 18:
                tags = []
                for i in range(0, len(ts), 14):
                    suffix = f"{fq}.{i // 14 + 1}.mmd"
                    linefile(directory / "er" / suffix, er_part(fq, ts[i:i+14], r, d["accessibility"]))
                    tags.append(suffix)
                linefile(directory / "er" / f"{fq}.mmd", ["flowchart LR"] + [
                    f'  s{i}["{label(fq)} · part {i}"]' for i, _ in enumerate(tags, 1)])
                index += [f"- {code(fq)} " + " · ".join(f"[{i}](er/{tag})" for i, tag in enumerate(tags, 1))]
            else:
                linefile(directory / "er" / f"{fq}.mmd", er_part(fq, ts, r, d["accessibility"]))
                index += [f"- [{fq}](er/{fq}.mmd)"]
            for t in ts:
                tfq = identifier(t, 3)
                paths = cols[tfq]
                nested = sum(col["nesting_depth"] > 0 for col in paths)
                if nested:
                    for family in c["blockchain_family"]:
                        all_nested[family].append((nested, tfq, paths))
    for family, members in sorted(families.items()):
        node = diagram_id(family)
        architecture += [f'  {node}["{label(family)} · {len(members)} chains"]']
        for key in members:
            count = sum(len(ds_tables[identifier(d)]) for d in ds_chain[key])
            architecture += [f'  {node} --> {diagram_id(key)}["{label(display[key])} · {count} tables"]']
    linefile(directory / "overview.mmd", overview)
    linefile(directory / "architectures.mmd", architecture)
    index += ["", "## 各架构嵌套字段示例", "", "每类选取嵌套字段路径最多的表，保留每个嵌套根的全部子路径。", ""]
    for family, chosen in sorted(all_nested.items()):
        _, fq, paths = max(chosen, key=lambda t: (t[0], t[1]))
        roots = {c["field_path"].split(".")[0] for c in paths if c["nesting_depth"]}
        name = re.sub(r"[^a-z0-9]+", "_", family.lower())
        linefile(directory / "nested" / f"{name}.mmd", tree(fq, [c for c in paths if c["field_path"].split(".")[0] in roots]))
        index += [f"- [{family}](nested/{name}.mmd) · {code(fq)}"]
    for family in sorted(families.keys() - all_nested.keys()):
        index += [f"- {family} · 已采数据缺少嵌套示例。"]
    linefile(directory / "index.md", index)
    keys = [display[c["blockchain"]] for c in chains]
    matrix = rows(root, "dws_cross_chain_table_matrix")
    cells = {(display[x["blockchain"]], x["concept"]): (COLORS[x["status"]], x["status"]) for x in matrix}
    svg_grid(directory / "core_table_matrix.svg", "Core table coverage by blockchain", list(CONCEPTS), keys, cells,
             "N = native    D = derivable    · = not observed    – = not applicable    ? = unverifiable")
    scores = {}
    for row in similarity:
        if row["comparison_type"] != "DATASET" or row["shared_tables"] < 4 or row["field_types"] is None:
            continue
        a, b = display[row["left_blockchain"]], display[row["right_blockchain"]]
        if a == b:
            continue
        score = (row["table_names"] + row["field_types"]) * .5
        for pair in ((a, b), (b, a)):
            if pair not in scores or score > scores[pair][0]:
                scores[pair] = (score, row["left_dataset"] + " ↔ " + row["right_dataset"])
    cells = {}
    for pair, (score, detail) in scores.items():
        fill = f"#{int(236 - 210 * score):02x}{int(247 - 135 * score):02x}{int(253 - 106 * score):02x}"
        cells[pair] = fill, f"{score:.3f} · {detail}"
    svg_grid(directory / "schema_similarity.svg", "Best cross-chain schema similarity", keys, keys, cells,
             "Max mean(table names, field types), ≥4 shared tables. Darker = closer. Untested and diagonal cells are gray.")


def make_report(root, out=ROOT):
    ds, chains, tables, columns, rel, constraints = (rows(root, n) for n in
        ("dwd_datasets", "dws_blockchain_schema_summary", "dwd_tables", "dwd_columns",
         "dwd_table_relationships", "dwd_table_constraints"))
    summaries = rows(root, "dws_dataset_schema_summary")
    unique = identity_counts(ds, tables)
    similarity = rows(root, "dws_schema_similarity")
    versions = rows(root, "dws_dataset_version_comparison")
    matrix = rows(root, "dws_cross_chain_table_matrix")
    access = Counter(x["accessibility"] for x in ds)
    visibility = Counter(x["verification"] for x in ds)
    providers = Counter(x["provider_class"] for x in ds)
    network_scope = {(d["blockchain"], d["network"], d["network_type"]) for d in ds}
    nets = Counter(n[2] for n in network_scope)
    kinds = Counter(t["table_type"] for t in tables)
    column_types = Counter(c["data_type"] for c in columns)
    nesting = sorted(summaries, key=lambda x: (-x["nested_fields"], identifier(x)))
    numbers = {k: sum(s[k] for s in summaries) for k in ("top_level_fields", "nested_fields", "partitioned", "clustered", "materialized_views")}
    discovery = read(root / "ods/discovery/registry.json")
    coll = read(root / "ods/collection.json")
    sql = coll["sql"]
    evidence = Counter(x["evidence_class"] for x in rel)
    zh_gaps = Counter(c["explanation_basis"] for c in columns)
    source = discovery["sources"]
    dictionary = {x["blockchain"]: x["display_name"] for x in rows(root, "dwd_blockchains")}
    batch = ", ".join(f"{k} {v}" for k, v in access.most_common())
    exact = sum(r["strict_match"] is True for r in similarity)
    structure = sum(r["structural_match"] is True and r["strict_match"] is False for r in similarity)
    similar = sum((r["field_types"] or 0) >= .90 and r["strict_match"] is False for r in similarity
                  if r["comparison_type"] == "TABLE")
    sql_tables = sum(r.get("rows", 0) for r in sql["checks"])
    lines = ["# SlowMoonShip Blockchain Schema Atlas V0.1", "",
             f"采集完成于 {coll['collected_at']}。数据时点按 UTC 快照日 {root.name} 登记。", "",
             f"**发现 {len(chains)} 条公链、{len(network_scope)} 个链与网络组合，登记 {len(ds)} 个数据集标识。**"
             f" {visibility['API_CONFIRMED']} 个经 API 确证，{access['ACCESSIBLE']} 个完整读取。"
             f" 取得 **{len(tables)} 张表和视图、{len(columns)} 条字段路径**，"
             f"其中顶层 {numbers['top_level_fields']}、嵌套 {numbers['nested_fields']}，最深 {max((c['nesting_depth'] for c in columns), default=0)} 层（顶层 0）。", "",
             f"网络分类 {'、'.join(f'{k} {v}' for k,v in sorted(nets.items()))}。"
             f"具备表证据的公链 {sum(c['tables'] > 0 for c in chains)} 条。"
             f"可访问性 {batch}。管理分类 {'、'.join(f'{k} {v}' for k,v in providers.most_common())}。"
             "已发现数量取样本范围，包含第三方和历史候选，数据集别名独立计数。", "",
             f"同一来源只在得到明确关联证据时合并。可读数据集入口对应 {unique['accessible_resources']} 个已识别资源，"
             f"{unique['object_access_points']} 个表和视图入口归为 {unique['object_resources']} 个对象。"
             f"严格 Schema {unique['strict_schemas']} 种，结构 Schema {unique['structural_schemas']} 种。", "",
             "[全局目录](../catalog/index.md) · [跨链覆盖矩阵](../diagrams/core_table_matrix.svg) · "
             "[相似度热力图](../diagrams/schema_similarity.svg) · [数据字典](../catalog/data_dictionary.md) · [验收报告](acceptance_v0.1.md)", "",
             "## 公链与覆盖", ""]
    lines += markdown_table(("公链", "网络", "注册标识", "完整可读", "表和视图", "字段路径"),
                            ((f"[{dictionary[c['blockchain']]}](../catalog/chains/{c['blockchain']}.md)", c["networks"],
                              c["datasets"], c["accessible_datasets"], c["tables"], c["field_paths"]) for c in chains))
    lines += ["", "## 建模策略与结构观察", ""]
    patterns = [
        ("bigquery-public-data", "crypto_bitcoin", "transactions", ("inputs", "outputs"),
         "Bitcoin 交易嵌入输入和输出结构，同时提供独立的 inputs、outputs 入口"),
        ("bigquery-public-data", "goog_blockchain_ethereum_mainnet_us", "transactions",
         ("block_number", "transaction_hash"), "Ethereum Analytics 将 transactions、receipts、logs、traces 与 decoded_events 分开暴露"),
        ("bigquery-public-data", "crypto_solana_mainnet_us", "Transactions", ("accounts", "balance_changes"),
         "Solana 交易保留账户及余额变动结构，同时暴露单独的 Instructions 表"),
        ("bigquery-public-data", "crypto_aptos_mainnet_us", "transactions", ("tx_version",),
         "Aptos 通过独立的 changes、modules、resources、table_items 和 signatures 表表达 Move 状态"),
        ("crypto-stellar", "crypto_stellar", "history_operations", ("details.claimants.predicate.and.or.or.abs_before",),
         "Stellar Hubble 将 claimable balance 条件树展开为可寻址字段路径，达到本次最深层级"),
        ("bigquery-public-data", "crypto_sui_mainnet_us", "TRANSACTION_OBJECT", (),
         "Sui 将 TRANSACTION、OBJECT 和 TRANSACTION_OBJECT 分开，并暴露按对象查询的派生表"),
    ]
    tb = {identifier(t, 3): t for t in tables}
    cb = group(columns, lambda c: identifier(c, 3))
    for p, d, t, paths, takeaway in patterns:
        fq = ".".join((p, d, t))
        available = {c["field_path"]: c for c in cb[fq]}
        if fq in tb and all(f in available for f in paths):
            details = "、".join(f"{code(f)} ({available[f]['data_type']} {available[f]['mode']})" for f in paths)
            lines += [f"- {takeaway}。证据 {code(fq)}" + (f" 的 {details}。" if details else "。")]
    lines += ["", f"核心概念映射 {'、'.join(f'{k} {v}' for k,v in Counter(m['status'] for m in matrix).most_common())}。"
              "原生代表实际暴露对象，表型仍由 API 区分。派生概念基于可展开或投影的字段，未运行派生查询。", "",
              "## 跨链相似与 Schema 指纹", "",
              f"同类表比较中，{exact} 对严格指纹相同，{structure} 对仅结构指纹相同。"
              f"在严格指纹不同的比较中，{similar} 对字段路径与类型 Jaccard 不低于 0.90。"
              "下面按表名、字段类型、嵌套、物理设计依次排序，至少有四张同类表。", ""]
    lines += markdown_table(("数据集 A", "数据集 B", "同名表", "表名", "字段类型", "嵌套", "物理设计"),
                            (pair_line(x) for x in best_pairs(similarity)[:14]))
    differs = [s for s in best_pairs(similarity) if s["table_names"] == s["field_types"] == 1 and s["physical_design"] < 1]
    if differs:
        p = differs[0]
        lines += ["", f"{code(p['left_dataset'])} 与 {code(p['right_dataset'])} 的表名及类型得分均为 1.000，"
                  f"物理设计均值为 {p['physical_design']:.3f}。结构相似便于复用投影，分区与聚簇需要独立评估。"]
    lines += ["", "同名字段可能拥有不同单位、枚举、状态语义或更新时间。当前只检查 Schema 与元数据。"
              "空嵌套或空物理配置的集合对得分为 1，需结合覆盖表一同读取。", "",
              "## 嵌套、分区、聚簇与物化视图", "",
              f"表型 {'、'.join(f'{k} {v}' for k,v in kinds.most_common())}。字段类型 "
              f"{'、'.join(f'{k} {v}' for k,v in column_types.most_common())}。"
              f"有分区 {numbers['partitioned']} 张，聚簇 {numbers['clustered']} 张，物化视图 {numbers['materialized_views']} 张。", "",
              "嵌套字段路径数最多的数据集。不同项目暴露的镜像分别列出。", ""]
    lines += markdown_table(("数据集", "嵌套路径", "全部路径", "嵌套占比"),
                            ((code(identifier(x)), x["nested_fields"], x["field_paths"],
                              f"{x['nested_fields'] / x['field_paths']:.1%}") for x in nesting[:12] if x["field_paths"]))
    lines += ["", "以下数据集至少暴露一张带分区、聚簇或物化的表。", ""]
    lines += markdown_table(("数据集", "分区", "聚簇", "物化视图"),
                            ((code(identifier(x)), x["partitioned"], x["clustered"], x["materialized_views"])
                             for x in summaries if any(x[k] for k in ("partitioned", "clustered", "materialized_views"))))
    lines += ["", "Google Ethereum Schema 文档描述用于地址检索的聚簇物化视图。公开链接上的同名对象以当前 API 暴露表型为准。"
              f" [Google Dataset Schemas]({source['schema']['url']})", "", "## 同链版本差异与关系证据", ""]
    lines += [version_line(v) for v in versions if v["comparison_status"] == "COMPARED"]
    lines += ["", f"同链同网络可比较 {sum(v['comparison_status'] == 'COMPARED' for v in versions)} 对，"
              f"证据不完整 {sum(v['comparison_status'] != 'COMPARED' for v in versions)} 对。"
              "同网络的共识层与执行层仍可能是不同数据范围。", "",
              f"API 声明约束 {len(constraints)} 项。逻辑关联中 DECLARED {evidence['DECLARED']}，"
              f"DOCUMENTED {evidence['DOCUMENTED']}，INFERRED {evidence['INFERRED']}。"
              "示例 SQL 作为文档证据，仅做文本校核。关系唯一性、基数与引用完整性未验证。", "",
              "## SlowMoonShip 数据建模可借鉴的结构", "",
              "- Bitcoin 式的交易嵌套与 inputs/outputs 双入口适合同时服务交易级浏览和单输入输出级关联。保留父子序号与 UTXO 复合键。",
              "- 同一执行层可复用 EVM 的区块、交易、回执、日志、已解码事件分层。对相同 Schema 的链仍逐链登记金额单位、时区和各层覆盖。",
              "- 保留 Solana 指令和 Sui 对象版本等原生粒度，以跨链概念矩阵统一入口。对 EVM 地址查询参考按发送方、接收方分别提供访问路径的做法。",
              "", "## 覆盖与可验证范围", "",
              f"完整记录 {len(discovery['project_listing'])} 个已知项目的枚举结果和 {len(source)} 个源页面请求。"
              "Google 公共目录、Blockchain Analytics 清单、历史发布材料、社区及提供者目录存在交集。"
              "Marketplace 的网页外壳不提供完整可枚举清单，需以精确 ID 与 API 核验。"
              "未订阅 Analytics Hub，只有当前身份可见的项目、表型和 Schema。无法保证覆盖不公开列出、地区隔离、招募试用和商业数据。", "",
              "停更分类采用官方弃用或原始迁移说明，超 365 天静默单列。表修改时间用于观察元数据，无法据此断言链上新鲜度。"
              "跨链汇总包含社区数据和可读旧版。0G、Aleo、MANTRA、Base、Celo 等候选的实际结果详见注册表；"
              "区域旧标识探测失败不作为删除依据。", "",
              f"{sql_tables} 张表进入表名及类型 SQL 抽检，"
              f"其中 {sum(t['ddl'] is not None for t in tables)} 张取得 DDL。"
              "原始英文说明按 API 回包保留。中文字段解释来自术语及结构映射。"
              f" {zh_gaps['仅解释 API 字段结构']} 条仅提供结构解释，{zh_gaps['字段名部分分词；业务含义待核验']} 条仅能部分解释字段名。", "",
              "## 资源用量", "",
              f"流水线 BigQuery REST 元数据请求 {sum(coll['metadata_api_calls'].values())} 次。"
              f"SQL dry run {sql['dry_runs']} 次，提交 {sql['submitted']} 次。"
              f"统计字段 total_bytes_processed 为 {sql['total_bytes_processed']:,} 字节，"
              f"total_bytes_billed 为 {sql['total_bytes_billed']:,} 字节。实际账单金额未查询。"]
    if coll.get("auxiliary_probes"):
        a = coll["auxiliary_probes"]
        lines += ["", f"环境预检另有 SDK 逻辑调用 {a['preflight_sdk_operations']} 次、直接 REST {a['preflight_direct_rest_requests']} 次。"
                  "SDK 内部请求数未计量，流水线计数包含采集后 ODS 登记的补充探测。"]
    lines += ["", "## 发现来源", ""]
    lines += [f"- [{key}]({item['url']}) · {item['collected_at']} · HTTP {item.get('http_status', '未知')}"
              for key, item in sorted(source.items())]
    linefile(out / "reports/schema_atlas_v0.1.md", lines)
