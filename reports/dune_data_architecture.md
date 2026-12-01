# Dune data architecture

Blockchain Schema Atlas v0.2.0 studies how Dune describes its blockchain data and how Spellbook organizes transformations. Evidence comes from the Dune Data Catalog snapshot collected at **2026-12-01 08:16:04 UTC**, the pinned Spellbook tree, and the subsequent independent review of those inputs. The production verification count is **0**. The study did not execute DuneSQL. [Dune Data Catalog](https://docs.dune.com/data-catalog/overview) · [Pinned Spellbook source](https://github.com/duneanalytics/spellbook/tree/7b03f9a6c903374db96e758ede97b3ab6524cfc5)

## Reviewed measurements

The [machine-readable summary](../data/dune/summary.json) contains aggregate values for this snapshot. BigQuery uses a different set of units and is reported separately.

| Count | Unit | Source and counting rule |
| ---: | --- | --- |
| 98 | Discovered chain identifiers | Distinct labels found across documented relations, source declarations, and model outputs before identity normalization |
| 79 | Identified blockchains | Distinct chain identities under the review's current normalization method |
| 81 | Identified networks | Distinct network identities after recognizing aliases and preserving confirmed networks within a chain |
| 837 | Documented relations | Relations identified from the official Data Catalog index and its relation pages |
| 160 | Documented relations with column definitions | Subset of catalog relations with extractable column definitions |
| 7,449 | SQL model files | Individual model-file paths in the pinned Spellbook tree. This count includes intermediate and historical models |
| 10,247 | Source declarations | Table declarations parsed from source YAML. Declaration establishes a source reference in code |
| 531 | Macros | Macro records parsed from Spellbook, including generic tests |
| 79,538 | Field records | Fields keyed by parent object and field path across documentation and source-derived records. A path can recur under multiple parents |
| 22,913 | Static dependency edges | Dependency records found through source declarations, model references, macro-expanded references, and limited SQL inference. The count retains unresolved records |
| 12 | Path-based business categories | Categories observed when applying the study's path classification rules. Unmatched models are excluded from this category count |
| 0 | Production-verified tables | Tables independently confirmed against the running service in this study |

The identity review used chain IDs and catalog titles, with documented network relationships where evidence supported them. It collapsed confirmed aliases, retained known testnets and other distinct networks under their chain identities, and excluded unconfirmed labels from normalized counts. For example, Ethereum Beacon is a separate network with the same chain identity in this method. The 79-chain figure depends on these rules and the available evidence.

## From execution records to business facts

**Raw, Decoded, Curated.** Raw data describes chain execution through objects such as blocks, transactions, logs and traces. Decoded data interprets contract events and calls using ABI definitions where applicable. Curated datasets align protocol-specific records into business concepts. A transaction is an execution record. A trade can represent one leg of a multi-hop route, so analysts must establish the curated table's grain before counting trades or joining them to transactions. [Dune Data Catalog](https://docs.dune.com/data-catalog/overview)

**Cross-chain reuse.** In the reviewed source, `dex.trades` illustrates a common pattern: protocol-specific transformations produce aligned facts, chain-level models collect them, and a sector-level model unions the results. Shared macros carry reusable transformations while the upper layers impose a common shape and preserve chain provenance. [Spellbook snapshot](https://github.com/duneanalytics/spellbook/tree/7b03f9a6c903374db96e758ede97b3ab6524cfc5)

**Incremental computation and materialization.** The trade example declares an incremental merge. Stable keys help identify rows to update, and time bounds limit how much data a refresh reads. The reviewed tree also defines views and intermediate materializations, reflecting different refresh and access needs. Static configuration establishes intended behavior. Actual refresh frequency, storage and performance require production evidence.

**External sources.** `tokens.transfers` illustrates how a common schema can combine local models with source relations. Price feeds are another example of input supplied outside the model that consumes it. Reproducing a business dataset in a different warehouse therefore requires the upstream coverage, update rules, and grain as well as the visible transformation.

## Evidence levels

Documentation shows which relations and definitions the catalog describes. Source declarations and static analysis show what the pinned code references, configures or may expose. Dynamic Jinja, macro expansion, and DuneSQL-specific syntax limit static resolution. A resolved static edge identifies a code relationship. An inferred or unresolved edge carries weaker evidence. A deployed dependency requires runtime or deployment evidence. Static edges do not establish foreign keys, active deployment, or production lineage.

Spellbook can be read publicly under **Business Source License 1.1**, with Dune Analytics AS as licensor. Access to public queries and dashboards can support research even when execution and API access are unavailable on the Free plan. Reuse, data access, and deployment verification each have separate conditions. See the [publication review](dune_publication_review.md) and the [2026-12-01 access comparison](dune_accessibility_2026-12-01.md).
