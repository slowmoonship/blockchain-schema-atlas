# Published data

| Platform | Data downloads |
| --- | --- |
| BigQuery | [Metadata and modeling tables](#bigquery-metadata) |
| Dune | [Reviewed aggregate](dune/summary.json) · [Counting methodology](../reports/dune_data_architecture.md#reviewed-measurements) |

The Dune JSON is the complete set of public Dune statistics for snapshot
`2026-12-01T08:16:04Z`. The [publication review](../reports/dune_publication_review.md)
records the inputs and detailed data kept out of the public release.

## BigQuery metadata

The readable snapshot is `snapshots/2026-11-26-review`. Collection finished at `2026-11-26T11:47:30+00:00`.

| Path | Contents |
| --- | --- |
| `snapshots/2026-11-26-review/dwd/` | Normalized datasets, tables, field paths, constraints, and relationships |
| `snapshots/2026-11-26-review/dws/` | Identity, similarity, coverage, and physical-design summaries |
| `snapshots/2026-11-26-review/ods/` | Table schema responses, table lists, the collection journal, and the discovery registry |
| `modeling/v0.2/` | Semantic labels, design patterns, chain models, feature vectors, and clusters |
| `snapshots/2026-11-26-review/manifest.json` | SHA-256 list for the files published under that snapshot |

Each normalized table is stored as CSV, JSON, and Parquet with the same rows. CSV uses `\N` for null and keeps the line endings recorded in `.gitattributes`.

`data/modeling/v0.2` is the internal directory name of the modeling study. The public release that contains it is v0.1.0. Its manifest records the hash of the internal snapshot manifest from before public withholding. Use `snapshots/2026-11-26-review/manifest.json` as the checksum list for this repository.

## Not included

- `datasets.get` responses. They contain dataset ACL entries, including personal and service-account emails.
- Scraped documentation and Marketplace HTML under `ods/discovery/*.gz`.
- The earlier working snapshot `data/snapshots/2026-11-26`, including its SQL job journal.
- The duplicate `publication/` tree. The same catalog, diagram, and report bytes are at the repository root. `publication_files_sha256` in the snapshot manifest checks those root paths.

## Read a table

```python
import csv
from pathlib import Path

path = Path("data/snapshots/2026-11-26-review/dwd/dwd_datasets.csv")
with path.open(newline="", encoding="utf-8") as handle:
    rows = list(csv.DictReader(handle))
print(sum(row["accessibility"] == "ACCESSIBLE" for row in rows))
```

Parquet readers need PyArrow, which is declared in `pyproject.toml`. The headline script uses only the CSV files:

```bash
python -m atlas.public_stats
```

## V0.3 independent modeling

[Original synthetic inputs and expected results](cross_platform/samples/) · [Synthetic JSON, CSV and Parquet products](cross_platform/products/) · [Aggregate validation evidence](cross_platform/evidence/). These downloads omit transaction records from the historical sample and complete query logs. [Local reproduction](../catalog/cross_platform/README.md#offline-reproduction)
