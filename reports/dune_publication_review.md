# Dune publication review

The 2026-12-01 independent publication inventory informed the final content review for v0.2.0. This review identifies technical and licensing risk. It does not constitute legal advice or authorization from any provider.

## Attribution and licensing

The Dune Data Catalog and Spellbook are sources for the original analysis. **Dune Analytics AS** licenses **Spellbook 3.0.0** under the **Business Source License 1.1 (BSL 1.1)**. The pinned license specifies copyright © 2023 Dune Analytics AS, a stated Change Date of **2027-03-03**, and **GPL-3.0-or-later** as the Change License. The transition applies per version under the license's timing terms. Spellbook at this snapshot is source-available under BSL 1.1, which its notice distinguishes from an open source license. The Additional Use Grant excludes use for a Data or Analytics Platform as defined in the license, including services through which third parties access the licensed work's functionality or outputs. [Pinned Spellbook license](https://github.com/duneanalytics/spellbook/blob/7b03f9a6c903374db96e758ede97b3ab6524cfc5/LICENSE) · [Upstream license](https://github.com/duneanalytics/spellbook/blob/main/LICENSE)

Dune's service terms restrict automated collection and mirroring. No separate redistribution permission for the official catalog documentation was identified in the review. The Atlas publishes original prose, conceptual figures, a minimal aggregate, and single-input parser code. Atlas licenses cover its original work. [Dune terms](https://dune.com/terms) · [Application Service Addendum](https://dune.com/application-terms) · [SQL API Service Addendum](https://dune.com/sql-api-terms) · [Atlas license](../LICENSE)

## Final dispositions

The [public release inventory](dune_release_inventory.md) records the published scope. The internal inventory contains restricted artifact names and paths and stays with the review evidence.

| Excluded material | Reason |
| --- | --- |
| Dune documentation cache and Spellbook checkout | Raw third-party inputs with separate terms and license conditions |
| Third-party SQL, complete declarations, fields, models, macros, catalog relations and full dependency records | The combined data could substitute for a third-party directory |
| Internal snapshots, inventories, extraction logs, probes and detailed review outputs | They contain underlying inventories, paths or operational diagnostics |
| Original draft research report, granular chain/business matrices and detailed lineage diagrams | Scope or granularity exceeds the release's minimal summaries, or redistribution remained uncertain |
| Earlier representative lineage card | It named source-derived dependency cases that overlap material held for review. The release includes a new conceptual card with abstract entities |
| Crawlers, collection and snapshot orchestration code, catalog generators and internal integration checks | They include bulk collection routes, full-catalog reconstruction, or dependencies on sealed internal inputs |
| Remaining internal diagrams and logical dictionaries | The release uses an independently reviewed architecture report and five cards as the public entry points |

The selected parser code works on supplied text. Its public tests use original synthetic SQL and Jinja. The release review checked the code paths, reports, aggregate, inventory and figures for embedded third-party bodies, object listings and sensitive information.
