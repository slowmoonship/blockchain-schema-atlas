# Dune v0.2.0 public release inventory

Final content review dated **2026-12-01**. The independent review assigned 36 entries to PUBLIC, 1 to PUBLIC_WITH_ATTRIBUTION, 25 to INTERNAL_ONLY, and 61 to REVIEW_REQUIRED. Those counts refer to the internal review inventory. The table below describes the final public artifacts, including newly authored replacements. See the [publication review](dune_publication_review.md) for excluded material and attribution details.

| Final disposition | Public paths | Content checked |
| --- | --- | --- |
| PUBLIC | [English README](../README.md), [Chinese README](../README.zh-CN.md), [changelog](../CHANGELOG.md), [package metadata](../pyproject.toml), [platform index](../catalog/platforms.md), [data index](../data/README.md), [methodology](../METHODOLOGY.md) | Platform scope, correct units, test boundaries, and version |
| PUBLIC_WITH_ATTRIBUTION | [Data sources](../DATA_SOURCES.md), [license scope](../LICENSE), [publication review](dune_publication_review.md) | Dune Analytics AS and BSL 1.1 terms and provenance |
| PUBLIC_WITH_ATTRIBUTION | [Dune architecture report](dune_data_architecture.md), [access report](dune_accessibility_2026-12-01.md), [minimal aggregate](../data/dune/summary.json) | Original analysis, twelve counts, public upstream references, and dated plan conditions |
| PUBLIC | This inventory | Public artifact paths and grouped review totals |
| PUBLIC | [Parser package](../src/atlas/dune/__init__.py), [static Jinja parser](../src/atlas/dune/jinja_static.py), [SQL text parser](../src/atlas/dune/sql_static.py), [synthetic tests](../tests/test_dune.py), [optional input checker](../scripts/check_dune_input.py) | Local input only. Code does not fetch documents, contact an API, render Jinja, or execute SQL |
| PUBLIC_WITH_ATTRIBUTION | [Overview](../assets/social/dune/01-dune-overview.png), [architecture](../assets/social/dune/02-dune-architecture.png), [conceptual dependencies](../assets/social/dune/03-spellbook-lineage.png), [Dune access](../assets/social/dune/04-open-data-access.png), [platform comparison](../assets/social/dune/05-bigquery-dune-access.png), [renderer](../scripts/render_dune_social.py) | Aggregate counts, original concepts and dated access summaries. The dependency card depicts fictional entities and no extracted graph |

The internal decision labels and underlying artifact names remain with the sealed research. Changes to originally PUBLIC material include a local-only parser scope, synthetic tests, the new conceptual dependency card, and this narrower inventory.
