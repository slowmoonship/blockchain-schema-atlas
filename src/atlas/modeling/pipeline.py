import csv
import hashlib
import json
import re
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET

import pyarrow.parquet as pq

from ..common import ROOT, arrow_schema, code_info, export, read, rows, write
from ..validate import from_csv, verify_hashes
from .evidence import BASE_COMMIT, CONFIG_DIR, SNAPSHOT, pattern_rows, sem_labels
from .features import VARIANTS, clusters, key, object_key, vectors
from .models import model_rows
from .products import BASE, OUT, SCHEMAS
from .publish import DIAGRAMS, MODELS, PATTERNS, REPORT, dictionary, model_catalog, model_diagrams, pattern_catalog, report


def baseline():
    mismatches = verify_hashes(BASE)
    if mismatches:
        raise ValueError(f"archived V0.1 manifest fails: {mismatches[:5]}")
    names = {
        "datasets": "dwd_datasets", "tables": "dwd_tables", "columns": "dwd_columns",
        "blockchains": "dwd_blockchains", "relationships": "dwd_table_relationships",
        "dataset_identity": "dws_dataset_identity", "object_identity": "dws_object_identity",
    }
    return {key: rows(BASE, name) for key, name in names.items()}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def checked_products(inputs, models, features, assignments, data):
    checks = {}
    for name, spec in SCHEMAS.items():
        db = OUT / name[:3] / name
        source = rows(OUT, name)
        names = spec["fields"]
        assert source == sorted(({k: item.get(k) for k in names} for item in data[name]),
                                key=lambda r: tuple(str(r[k]) for k in spec["primary_key"]))
        keys = [tuple(r[k] for k in spec["primary_key"]) for r in source]
        assert len(set(keys)) == len(keys) and all(None not in k for k in keys), name
        parquet = pq.read_table(db.with_suffix(".parquet"))
        assert parquet.schema == arrow_schema(names), name
        output = [{k: json.loads(v) if names[k] == "json" and v is not None else v for k, v in r.items()}
                  for r in parquet.to_pylist()]
        with db.with_suffix(".csv").open(encoding="utf-8", newline="") as file:
            reader = csv.DictReader(file)
            assert reader.fieldnames == list(names), name
            csv_rows = [{k: from_csv(v, names[k]) for k, v in r.items()} for r in reader]
        assert source == csv_rows == output, name
        checks[name] = len(source)
    labels = data["dwd_table_semantic_labels"]
    assert {object_key(t) for t in inputs["tables"]} == {object_key(r) for r in labels}
    assert all((ROOT / row["evidence_path"]).exists() for row in labels)
    ds = {key(d) for d in inputs["datasets"] if d["accessibility"] == "ACCESSIBLE"}
    assert {(key(f), f["variant"]) for f in features} == {(k, v) for k in ds for v in VARIANTS}
    assert {m["blockchain"] for m in models} == {d["blockchain"] for d in inputs["datasets"] if key(d) in ds}
    for v in VARIANTS:
        active = {f["blind_id"]: 1 for f in features if f["variant"] == v and f["eligible"]}
        leaves = [r for r in assignments if r["variant"] == v and r["row_kind"] == "MEMBER"]
        assert set(active) == {r["node_id"] for r in leaves}
        last = 0.0
        for r in assignments:
            if r["variant"] != v or r["row_kind"] != "MERGE":
                continue
            count = active.pop(r["left_node"]) + active.pop(r["right_node"])
            assert count == r["members"] and last <= r["distance"] <= 1
            active[r["node_id"]] = count
            last = r["distance"]
        assert len(active) == 1 and next(iter(active.values())) == len(leaves)
    return checks


def manifest(checks, model_count, rendered=None):
    files = [p for sub in ("dwd", "dws") for p in (OUT / sub).glob("*")]
    files.extend([REPORT, ROOT / "catalog/modeling_data_dictionary.md"])
    for directory in (MODELS, PATTERNS, DIAGRAMS):
        files.extend(p for p in directory.glob("*") if p.is_file() and (rendered is not None or p.suffix not in {".svg", ".json"}))
    write(OUT / "manifest.json", dict(version="V0.2", source_snapshot=SNAPSHOT, source_commit=BASE_COMMIT,
                                    source_manifest_sha256=sha(BASE / "manifest.json"), code=code_info(),
                                    rows_checked=checks, models=model_count, render_verification=rendered,
                                    files_sha256={str(p.relative_to(ROOT)): sha(p) for p in sorted(files)}))


def verify_publications(models):
    expected = {m["blockchain"] for m in models}
    rendered = read(DIAGRAMS / "render_manifest.json")
    actual = {row["file"].removesuffix(".dot") for row in rendered["files"]}
    assert actual == expected == {p.stem for p in DIAGRAMS.glob("*.svg")}
    for row in rendered["files"]:
        file = DIAGRAMS / row["file"]
        svg = file.with_suffix(".svg")
        assert row["source_sha256"] == sha(file) and row["svg_sha256"] == sha(svg)
        root = ET.parse(svg).getroot()
        assert root.tag.endswith("}svg") and root.get("viewBox")
        counts = {len(m["nodes"]) for m in models if m["blockchain"] == file.stem}
        edge_counts = {len(m["edges"]) for m in models if m["blockchain"] == file.stem}
        assert row["node_count"] in counts and row["edge_count"] in edge_counts
        assert row["raster_width"] > 0 and row["raster_height"] > 0
    pages = [REPORT, ROOT / "catalog/modeling_data_dictionary.md", *MODELS.glob("*.md"),
             *PATTERNS.glob("*.md"), *DIAGRAMS.glob("*.md")]
    checked = 0
    for p in pages:
        for link in re.findall(r"\]\(([^\s)]+)\)", p.read_text()):
            url = urlsplit(link)
            if not url.scheme:
                assert (p.parent / unquote(url.path)).exists(), (p.name, link)
                checked += 1
    return dict(renderer=rendered["renderer"], rasterizer=rendered["rasterizer"], diagrams=len(actual), internal_links=checked)


def run(verify=False):
    inputs = baseline()
    sources = read(CONFIG_DIR / "sources.json")
    labels = list(sem_labels(inputs, sources))
    patterns, examples = pattern_rows(inputs, sources)
    models = list(model_rows(inputs, labels, sources))
    features = list(vectors(inputs, labels))
    assignments = list(clusters(features))
    data = dict(zip(SCHEMAS, (labels, patterns, examples, models, features, assignments), strict=True))
    if not verify:
        for name, source in data.items():
            export(OUT, name, source, SCHEMAS[name])
        model_diagrams(models)
        model_catalog(models)
        pattern_catalog(patterns, examples)
        report(inputs, labels, patterns, examples, models, features, assignments, sources)
        dictionary()
    checks = checked_products(inputs, models, features, assignments, data)
    rendered = verify_publications(models) if verify else None
    manifest(checks, len(models), rendered)
    print(json.dumps({"snapshot": SNAPSHOT, "validated_rows": checks, "rendered": rendered}, ensure_ascii=False))
