from collections import Counter
from itertools import combinations

from ..common import ROOT, canonical
from ..publish import code, diagram_id, linefile, markdown_table, md
from .evidence import SNAPSHOT, source_pointer
from .features import CUT, VARIANTS, by_key, distance
from .models import EDGE_CLASSES
from .products import SCHEMAS

DIAGRAMS = ROOT / "diagrams/modeling"
MODELS = ROOT / "catalog/models"
PATTERNS = ROOT / "catalog/patterns"
REPORT = ROOT / "reports/blockchain_data_modeling_v0.2.md"


def sources_line(urls):
    return " · ".join(f"[来源 {i}]({url})" for i, url in enumerate(dict.fromkeys(urls), 1))


def model_diagrams(models):
    index = ["# V0.2 公链数据模型图", "",
             "每图选一个可读发布入口。节点为实测对象或字段。实线是协议、发布或数据库声明关系，虚线是候选关联。"
             "每条边的类别、键与证据可在配套卡片中核对。SVG 可用于印刷，Graphviz DOT 源可编辑。", ""]
    colors = {"P": "#245f64", "D": "#254e84", "I": "#876320", "W": "#6a4977", "L": "#465a70"}
    for m in models:
        chain = m["blockchain"]
        ids = {n["id"]: diagram_id(n["id"]) for n in m["nodes"]}
        graph_title = canonical(m["display_name"] + " · 数据仓库模型\nP 协议   D 声明   I 推测   W 仓库   L 文档")
        order = {n["id"]: i for i, n in enumerate(m["nodes"])}
        only_hypotheses = not any(e["class"] != "I" for e in m["edges"])
        lines = ['digraph model {',
                 '  graph [rankdir=LR, bgcolor="#ffffff", pad=0.25, nodesep=0.33, ranksep=0.65,'
                 ' labelloc=t, labeljust=l, fontname="Noto Sans CJK SC", fontsize=16];',
                 f'  label={graph_title};',
                 '  node [shape=box, style="rounded,filled", color="#335a76", fillcolor="#eef4f8",'
                 ' fontcolor="#17324a", fontname="Noto Sans CJK SC", fontsize=12, margin="0.18,0.10"];',
                 '  edge [fontname="Noto Sans CJK SC", fontsize=10, arrowsize=0.66];']
        for n in m["nodes"]:
            title = n["field"] or n["id"]
            details = " · ".join(n["details"])
            text = canonical(title + "\n" + details)
            style = ', fillcolor="#fff4dc", color="#9a651c"' if n["field"] else ""
            lines.append(f'  {ids[n["id"]]} [label={text}{style}];')
        for e in m["edges"]:
            cls = e["class"]
            color = colors[cls]
            style = "dashed" if cls == "I" else "bold" if cls == "D" else "solid"
            text = canonical(cls + " · " + e["summary"])
            forward = order[e["from"]] < order[e["to"]]
            weight = ", constraint=false" if cls == "I" and not (only_hypotheses and forward) else ""
            lines.append(f'  {ids[e["from"]]} -> {ids[e["to"]]} [label={text}, color="{color}", fontcolor="{color}", style={style}{weight}];')
        lines.append("}")
        linefile(DIAGRAMS / f"{chain}.dot", lines)
        index.append(f"- [{m['display_name']} SVG]({chain}.svg) · [DOT]({chain}.dot) · [模型卡片](../../catalog/models/{chain}.md)")
    linefile(DIAGRAMS / "index.md", index)


def model_catalog(models):
    home = ["# 公链协议模型与数仓结构", "",
            "协议标签与数仓观察分列。具备真实表 Schema 的链进入建模；协议没有在 V0.2 独立核验时保留 V0.1 标签和证据级别。"
            "同一链可以同时属于多个模型类别。", "",
            "[返回综合报告](../../reports/blockchain_data_modeling_v0.2.md) · [图谱索引](../../diagrams/modeling/index.md)", ""]
    names = []
    for m in models:
        chain = m["blockchain"]
        title = m["display_name"]
        names.append((f"[{title}]({chain}.md)", "、".join(m["protocol_labels"]), m["protocol_basis"],
                      "、".join(m["warehouse_labels"]), code(m["representative"])))
        content = [f"# {title} 数据模型", "", "[模型目录](index.md) · "
                   f"[渲染 SVG](../../diagrams/modeling/{chain}.svg) · [DOT](../../diagrams/modeling/{chain}.dot)", "",
                   m["summary"], "", f"代表入口 {code(m['representative'])}。共 {m['dataset_count']} 个可读入口参加链级观察。",
                   "", f"协议标签 {'、'.join(m['protocol_labels'])}，证据等级 {m['protocol_basis']}。"
                   + (" " + sources_line(m["protocol_sources"]) if m["protocol_sources"] else ""), "",
                   f"发布方建模标签 {'、'.join(m['warehouse_labels']) or '未知'}。"
                   + (f" 数据集已登记范围 {md(m['source_scope'])}。" if m["source_scope"] else ""), "",
                   "图以有据可查的子集解释实体，节点并列时保持关系未知。P 为协议关系，D 为声明关系，"
                   "I 为推测关联，W 为仓库结构，L 为发布方文档关系。D 与 I 均未验证链上行级基数。", ""]
        content += markdown_table(("节点", "基准 ODS", "节点口径"),
                                  ((code(n["id"]), f"[表元数据](../../{source_pointer(n['table']).replace(' ', '%20')})",
                                    "、".join(n["details"])) for n in m["nodes"]))
        content += ["", "## 关系与证据", ""]
        if m["edges"]:
            content += markdown_table(("起点", "终点", "证据类别", "说明", "键或来源"),
                                      ((code(e["from"]), code(e["to"]), EDGE_CLASSES[e["class"]], md(e["summary"]),
                                        " ↔ ".join(" + ".join(x) for x in (e["from_fields"], e["to_fields"]))
                                        if e["from_fields"] else f"[文档]({e['source']})" if e["source"].startswith("https://") else e["source"])
                                       for e in m["edges"]))
        else:
            content.append("该入口没有足够依据数仓发布任何关系。")
        linefile(MODELS / f"{chain}.md", content)
    home += markdown_table(("链", "协议标签", "协议证据", "代表入口的发布结构标签", "代表入口"), names)
    linefile(MODELS / "index.md", home)


def pattern_catalog(patterns, examples):
    lookup = by_key(examples, lambda x: x["pattern_id"])
    index = ["# 区块链数仓设计模式", "",
             f"从封版快照 {SNAPSHOT} 归纳 {len(patterns)} 个模式及 {len(examples)} 组实证案例。"
             "优缺点及适用条件是研究判断。对象与字段证据在生成时逐项比对基准 DWD。", "",
             "[研究报告](../../reports/blockchain_data_modeling_v0.2.md)", ""]
    for pattern in patterns:
        pid = pattern["pattern_id"]
        index.append(f"- [{pattern['name']}]({pid}.md) · {len(lookup[pid])} 组案例")
        content = [f"# {pattern['name']}", "", "[模式目录](index.md)", "",
                   "## 设计目的", "", pattern["purpose"], "", "## 取舍", "",
                   f"- 优点。{pattern['advantages']}", f"- 代价。{pattern['tradeoffs']}",
                   f"- 适用条件。{pattern['applicable']}", f"- 不适用条件。{pattern['unsuitable']}", "",
                   "## 在其他数仓中的用法", "", pattern["warehouse_guidance"], "", "## 快照证据", ""]
        for ex in lookup[pid]:
            content.append(ex["note"] + (" " + sources_line(ex["source_urls"]) if ex["source_urls"] else ""))
            content.append("")
            for fact in ex["evidence"]:
                attrs = [f"{code(k)} {code(canonical(v))}" for k, v in fact.items() if k not in ("table", "fields", "strict_fingerprint")]
                attrs.extend(f"{code(k)} {code(v)}" for k, v in fact["fields"].items())
                content.append(f"- {code(fact['table'])} · {'；'.join(attrs)}。 "
                               f"[ODS](../../{source_pointer(fact['table']).replace(' ', '%20')})")
            content.append("")
        linefile(PATTERNS / f"{pid}.md", content)
    linefile(PATTERNS / "index.md", index)


def partitions_agreement(a, b):
    common = sorted(a.keys() & b.keys())
    pairs = list(combinations(common, 2))
    both = sum(a[x] == a[y] and b[x] == b[y] for x, y in pairs)
    only_a = sum(a[x] == a[y] and b[x] != b[y] for x, y in pairs)
    only_b = sum(a[x] != a[y] and b[x] == b[y] for x, y in pairs)
    union = both + only_a + only_b
    return len(common), both, only_a, only_b, both / union if union else None


def analysis(features, clusters):
    members = {v: {r["node_id"]: r["cluster_id"] for r in clusters if r["variant"] == v and r["row_kind"] == "MEMBER"}
               for v in VARIANTS}
    by_variant = by_key(features, lambda r: r["variant"])
    sample_names = [
        ("bigquery-public-data.blockchain_analytics_ethereum_mainnet_us", "bigquery-public-data.goog_blockchain_ethereum_mainnet_us", "同一底层 Analytics 的入口"),
        ("bigquery-public-data.crypto_bitcoin_cash", "bigquery-public-data.crypto_dogecoin", "共同 Bitcoin ETL"),
        ("bigquery-public-data.crypto_bitcoin", "bigquery-public-data.crypto_zcash", "相似导出结构与隐私差异"),
        ("bigquery-public-data.goog_blockchain_arbitrum_one_us", "bigquery-public-data.goog_blockchain_avalanche_contract_chain_us", "同一发布模板与 EVM 兼容切片"),
        ("bigquery-public-data.goog_blockchain_polygon_mainnet_us", "bigquery-public-data.crypto_polygon", "同链不同发布实现"),
        ("bigquery-public-data.crypto_aptos_mainnet_us", "bigquery-public-data.crypto_sui_mainnet_us", "Move 共同语言与不同状态模型"),
        ("bigquery-public-data.crypto_aptos_mainnet_us", "bigquery-public-data.crypto_aptos_testnet_us", "同一发布模板的不同网络"),
    ]
    pairs = []
    for a, b, reason in sample_names:
        row = []
        for v in VARIANTS:
            lookup = {f["project_id"] + "." + f["dataset_id"]: f for f in by_variant[v]}
            p, q = lookup[a], lookup[b]
            row.append(distance(p["blind_payload"], q["blind_payload"]) if p["eligible"] and q["eligible"] else None)
        pairs.append((a, b, reason, row))
    return members, by_variant, pairs


def report(inputs, labels, patterns, examples, models, features, clusters, sources):
    members, groups, pairs = analysis(features, clusters)
    table_ids = {(r["project_id"], r["dataset_id"], r["table_id"]) for r in labels}
    unknown = sum(r["label"] == "UNKNOWN" for r in labels)
    published = {m["blockchain"] for m in models}
    no_data = sorted(r["display_name"] for r in inputs["blockchains"] if r["blockchain"] not in published)
    lines = ["# SlowMoonShip 区块链数据建模研究 V0.2", "",
             f"离线证据为 V0.1 封版快照 {SNAPSHOT}。", "", "## 结论", "",
             f"- **协议决定哪些实体有意义，发布方决定怎样暴露和组织它们。** 本次分类覆盖 {len(models)} 条链、"
             f"{len(members['RAW'])} 个可读数据集入口及 {len(table_ids)} 个表或视图。UTXO 输出、NEAR 异步回执、"
             "Solana 指令和 Sui 对象版本分别需要自己的粒度与标识域。",
             "- **Schema 相似性常同时包含协议与发布实现的信号。** Bitcoin-like ETL 与 Google EVM Analytics 是有出处的共享设计；"
             "同一 Polygon 网络的两种发布口径保留在对照中以观察 ETL 效应。",
             f"- **跨链基础模型可以统一标识和血缘。** 事件、资产、状态和金额仍需链特定扩展。"
             f"本次由 {len(examples)} 组已核验对象归纳 {len(patterns)} 个设计模式。", "",
             "[设计模式目录](../catalog/patterns/index.md) · [公链模型与证据](../catalog/models/index.md) · "
             "[模型图](../diagrams/modeling/index.md) · [V0.2 数据字典](../catalog/modeling_data_dictionary.md)", "",
             "## 协议和发布层为何采用不同结构", ""]
    entries = [
        ("Bitcoin / Zcash", "UTXO 引用先前输出。Zcash 加入屏蔽交易能力。",
         "嵌套 inputs、outputs 与独立入口并存；ETL 对部分 shielded 字段做了映射。",
         ["bitcoin_protocol", "zcash_protocol", "bitcoin_etl"]),
        ("Ethereum / Avalanche C-Chain / TRON", "执行过程有回执或结果、日志及内部执行记录；Avalanche 图限 C-Chain。",
         "Google 将 transactions、receipts、logs 和 decoded_events 分层；TRON 另见 tron_internal_transactions。",
         ["ethereum_protocol", "avalanche_protocol", "tron_protocol", "google_schema"]),
        ("Solana", "交易是一组有顺序的指令，执行涉及账户。",
         "Transactions 包含账户与余额变化，Instructions 独立暴露 program_id 和 parent_index。",
         ["solana_protocol"]),
        ("Aptos / Sui", "Aptos 中资源存于地址下；Sui 的对象以 ID、版本和所有权建模。",
         "Aptos 发布 changes、resources、modules、table_items；Sui 发布 TRANSACTION_OBJECT，保留对象版本。",
         ["aptos_protocol", "sui_protocol", "sui_lifecycle"]),
        ("NEAR", "交易可以产生跨合约回执，执行回执可以产生新的回执。",
         "receipt_origin_transaction、receipt_details、execution_outcomes 拆分来源、回执与执行结果。",
         ["near_protocol"]),
        ("Stellar / Tezos", "操作有独立含义。Stellar 交易含多个操作；Tezos 区分多种操作与操作组。",
         "Hubble 暴露 ledger/transaction/operation/effect；Tezos 发布方按操作类型拆表。",
         ["stellar_publisher", "tezos_protocol"]),
    ]
    lines += markdown_table(("模型示例", "协议证据", "本快照的仓库观察", "参考"),
                            ((a, b, c, sources_line([sources[k] for k in s])) for a, b, c, s in entries))
    lines += ["", "按链的模型卡片分别提供协议标签、证据级别与发布结构标签。当前代表入口的多个标签可以并存。"
              "其余能读到元数据的链也进入分类，但部分协议标签沿用 V0.1 的分类层级。"
              "图中的仓库字段可由本地 ODS 复核。", "",
              "未取得表级证据的链为 " + "、".join(no_data) + "。", "",
              "## 四种口径下的盲聚类", "",
              "仅将表名、表限定字段路径、类型直方图、嵌套及命名形态、分区聚簇和对象类型组合送入距离。"
              "聚类前隐去数据集名称、链与提供方列，并在部分结构字符串中屏蔽已知名称词项。"
              "聚类后恢复标签用于解读。表与字段词汇仍可能间接泄露技术族特征，故这只是结构盲测。", ""]
    sizes = []
    for v in VARIANTS:
        hist = Counter(members[v].values())
        sizes.append((v, len(groups[v]), len(members[v]), len(hist), sum(x == 1 for x in hist.values()),
                      ", ".join(map(str, sorted(hist.values(), reverse=True)[:5]))))
    lines += markdown_table(("口径", "向量", "参与聚类", "簇数", "单例簇", "最多五个簇的规模"), sizes)
    lines += ["", f"使用平均链接层次聚类，统一距离切值 {CUT:.2f}。切值是便于对照的研究参数，未用标签拟合。"
              "RAW 保留原始发布入口；DEDUP 仅按 V0.1 已确证的别名和直接投影证据过滤；"
              "CORE 再排除物化对象及匹配派生指标或查询优化规则的对象；STANDARDIZED 在 CORE 上规范化标识符形式及少量命名别名。"
              "普通视图可能是唯一公共入口，因此只在有过滤规则证据时排除。", ""]
    lines += markdown_table(("结构对照", "RAW", "DEDUP", "CORE", "STANDARDIZED"),
                            ((reason + " · " + code(a) + " ↔ " + code(b),
                              *(f"{x:.4f}" if x is not None else "合并或过滤" for x in row))
                             for a, b, reason, row in pairs))
    polygon_dist = pairs[4][3][0]
    evm_dist = pairs[3][3][0]
    move_raw, move_core = pairs[5][3][0], pairs[5][3][2]
    lines += ["", f"RAW 中，Polygon 同链两个发布方入口的距离为 {polygon_dist:.4f}，"
              f"高于同一 Analytics 模板下 Arbitrum One 与 Avalanche C-Chain 的 {evm_dist:.4f}。"
              f"排除派生对象后，Aptos 与 Sui 的距离从 {move_raw:.4f} 降至 {move_core:.4f}，"
              "差异仍明显。数据发布模板和派生层足以改变排序。"]
    lines += ["", "上表是距离，越小越相似。同源入口从 DEDUP 起只允许一个代表参加聚类。"
              "簇的变化使用共同可比入口中的同簇对比较，从而把样本移除与距离变化分开。", ""]
    agreement = []
    for a, b in zip(VARIANTS, VARIANTS[1:]):
        common, both, old, new, rate = partitions_agreement(members[a], members[b])
        agreement.append((f"{a} → {b}", common, both, old, new, f"{rate:.3f}" if rate is not None else "—"))
    lines += markdown_table(("口径对照", "共同入口", "均同簇", "仅左同簇", "仅右同簇", "同簇对 Jaccard"), agreement)
    cuts = (0.28, CUT, 0.36)
    lines += ["", "更换切值会改变簇数。以下统计通过同一棵层次树复算。", ""]
    lines += markdown_table(("簇数敏感性", *(f"{cut:.2f}" for cut in cuts)),
                            ((v, *(len(members[v]) - sum(r["distance"] <= cut for r in clusters
                                                       if r["variant"] == v and r["row_kind"] == "MERGE") for cut in cuts))
                             for v in VARIANTS))
    coverage = Counter(role for model in models for role in model["warehouse_labels"])
    lines += ["", "公开链接可把文档描述的底层物化视图暴露为普通 VIEW；这里采用快照中可见的表型，"
              "将文档底层说明作为补充证据。实体大小、分区布局、V0.1 可见别名和公共视图包装都会改变距离。"
              "Bitcoin-like 协议共享 UTXO 语义，但 Google 有公开证据表明它还复用同一套 ETL。"
              "Arbitrum One、Avalanche C-Chain 和其他 Google Analytics 发布对象的相似处也不等于共识、最终性或 L2 结算完全相同。"
              f" {sources_line([sources[k] for k in ('google_legacy','bitcoin_etl','google_schema','avalanche_protocol')])}", "",
              "## 嵌套与扁平各自解决什么问题", "",
              "交易中的重复 RECORD 保留父级、局部顺序和结构。扁平的 inputs、outputs 或 Instructions 为子项切开检索粒度，"
              "可单独定位脚本、输出或程序。消费层应注明一行是一笔交易还是一个子项。不同数组分别展开，用标识和父内序号相连，"
              "避免未经声明的多对多乘积。嵌套与独立视图并存仅在元数据能复核的程度上记录。", "",
              "## SlowMoonShip 自建数仓的基础模型", "",
              f"在 {len(models)} 个代表入口中，{coverage['BLOCK_CONSENSUS']} 个有独立对象匹配纳入上下文，"
              f"{sum(bool({'TRANSACTION', 'OPERATION'} & set(m['warehouse_labels'])) for m in models)} 个匹配交易或操作对象。"
              "这些是对象级规则证据，字段嵌套、发布缺口及链特定对象仍需查模型卡片。", "",
              "| 层级 | 建议字段或接口 | 保留的协议差异 |", "| --- | --- | --- |",
              "| 链与网络 | chain_id、network、provider、model_version、source_snapshot | 同名网络和发布入口分别编目 |",
              "| 纳入上下文 | inclusion_kind、native_id、parent_id、native_order、event_time、finality_state | slot、height、checkpoint、ledger_sequence 各有自己的顺序语义 |",
              "| 交易或操作 | native_tx_id、parent_inclusion_id、submitter_reference、payload_type、observed_at | 有签名的交易、共识操作和 mempool 观测保持不同状态 |",
              "| 执行与事件 | execution_kind、native_execution_id、parent_tx_id、protocol_local_index、raw_payload | 回执、日志、执行结果、调用树、指令和操作效果保持不同粒度 |",
              "| 资产与状态扩展 | asset_id、raw_amount、decimal_scale、unit_source、subject_kind、subject_id、subject_version | UTXO outpoint、账户状态、资源路径、对象版本和隐私不可观测性独立 |", "",
              "优先启用父子拆分、原始日志与解码分层、高精度双表示。按实测负载选择分区和聚簇，再考虑为查询热点维护物化视图。"
              "保留不可观测或不适用状态，避免把缺失隐私金额填为零，也避免把相同字段名当成统一单位。", "",
              "## 语义分类和适用范围", "",
              f"共 {len(labels)} 条对象标签记录，{unknown} 个对象只保留 UNKNOWN。"
              "自动标签通过物理对象类型或结构存在性得出；其余由研究规则、发布文档或人工/AI 辅助归纳。"
              "每条标签保存证据、方法和置信度。所有关系与图仅解释结构，没有扫描行级数据验证键基数、版本重叠、实际查询加速或费用。"]
    linefile(REPORT, lines)


def dictionary():
    descriptors = {
        "project_id": "原始发布对象所属 BigQuery 项目", "dataset_id": "项目内数据集标识",
        "table_id": "大小写和空格均按 BigQuery 回包保留的对象标识",
        "snapshot": "全部实证引用的封版快照", "label": "可多选的分类代码",
        "label_zh": "分类名称", "method": "产生该行的方法和证据出处类型",
        "confidence": "HIGH、MEDIUM 或 UNKNOWN；表示此标签的证据等级",
        "source_url": "出版方直接证实的外部链接，缺省时沿 evidence_path 核查",
        "source_urls": "案例所用发布或协议参考链接", "pattern_id": "模式的稳定短标识",
        "name": "模式名称", "purpose": "模式针对的仓库使用场景", "advantages": "可能受益的查询或维护路径",
        "tradeoffs": "实现和查询引入的代价", "applicable": "适用条件", "unsuitable": "不适用条件",
        "warehouse_guidance": "向其他数仓迁移时的具体实现要点",
        "example_id": "在模式内稳定的案例编号", "tables": "有证据的全限定对象标识",
        "note": "案例口径与解释界限", "blockchain": "快照分类中的链标识",
        "display_name": "链的展示名称", "representative": "所用代表项目和数据集",
        "protocol_labels": "可重叠的协议架构标签", "protocol_sources": "独立核验时的原始文档链接",
        "summary": "模型图的交易分解说明", "source_scope": "封版快照所登记的范围",
        "dataset_count": "此链完整可读的入口数", "nodes": "被展示的真实对象或字段及其角色",
        "variant": "RAW、DEDUP、CORE 或 STANDARDIZED", "provider": "在聚类后用于解释的发布方",
        "selection_reason": "INCLUDED、ALIAS 或 EMPTY_AFTER_FILTER",
        "table_count": "本口径保留的实际对象数", "field_count": "保留对象的字段路径总数",
        "table_names": "对象名集合", "field_paths": "不限定表名的字段路径集合",
        "qualified_fields": "以表名限定的字段路径集合", "type_counts": "字段类型直方图",
        "object_type_counts": "BigQuery 对象类型直方图", "nested_ratio": "非顶层字段占全部字段路径的比例",
        "repeated_ratio": "模式 REPEATED 的字段占全部字段路径的比例",
        "clustering_strategies": "按排序保留的聚簇字段签名及使用对象数",
        "view_ratio": "普通 VIEW 占对象数的比例", "materialized_view_ratio": "物化视图占对象数的比例",
        "row_kind": "MERGE 为树的内部节点，MEMBER 为实际参与聚类的叶",
        "node_id": "匿名叶 ID 或当前口径稳定合并节点 ID",
        "left_node": "合并输入节点之一", "right_node": "合并输入的另一个节点",
        "cut": "从完整树读出 MEMBER 簇的距离阈值",
        "evidence_path": "V0.1 ODS 相对仓库路径", "blind_id": "用于层次排序的稳定匿名入口标识",
        "eligible": "是否实际进入此口径聚类", "excluded_objects": "代表数据集内本口径排除的对象列表",
        "partition_strategies": "分区策略的可审计属性及表数", "shape_counts": "五类命名形态的字段或对象计数",
        "blind_payload": "实际参与距离的遮蔽结构向量", "structure_fingerprint": "blind_payload 规范 JSON 的 SHA-256",
        "max_depth": "最深字段层级，顶层为 0", "distance": "平均链接合并高度，范围 0 至 1",
        "members": "节点的叶数；MEMBER 行恒为 1", "cluster_id": "指定 cut 下该叶归属的层次节点",
        "evidence": "原始属性、字段模式与真实对象指纹或标签证据", "protocol_basis": "协议标签的来源等级",
        "warehouse_labels": "代表入口存在实测对象的建模标签", "edges": "有向、分类型的图边及其来源/键",
    }
    lines = ["# V0.2 数据字典", "", f"输入快照 {SNAPSHOT}。输出见 data/modeling/v0.2。", "",
             "三个导出格式逐值一致。CSV 的空值写为字面量 " + code(r"\N") +
             "；实际以反斜线开头的字符串多写一个反斜线。对象和数组用规范 JSON，Parquet 的 strings 列为数组，json 列为 JSON 文本。", "",
             "口径由 variant 区分。距离权重依次为表名 .22、表限定字段 .28、类型 .15、形态 .15、设计 .12、表型 .08。"
             "集合使用 Jaccard 距离，类型与对象类型计数先归一化再计算总变差，形态标量用平均绝对差。"
             "形态包括嵌套率、重复率、以 8 为上限归一化的深度和五类命名形态的字段与表比例。"
             "样本空时比例为 NULL。物理设计比较分区类型、粒度、字段及有序的聚簇字段集合，完整范围和分区过滤属性仍保存在输出。"
             "两边均空的集合距离为 0。匿名 ID 的字典序确定并列处理。", ""]
    for name, definition in SCHEMAS.items():
        lines += [f"## {name}", "", f"{definition['grain']}。主键为 " +
                  "、".join(code(k) for k in definition["primary_key"]) + "。", ""]
        lines += markdown_table(("字段", "物理类型约定", "语义"),
                                ((code(k), kind, descriptors[k]) for k, kind in definition["fields"].items())) + [""]
    linefile(ROOT / "catalog/modeling_data_dictionary.md", lines)
