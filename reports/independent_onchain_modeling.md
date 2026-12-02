# Independent onchain data modeling

Blockchain Schema Atlas V0.3 studies how to build analytical facts from Bitcoin, Ethereum, and Solana without a dependency on Dune production tables or Spellbook execution. The project moved from cataloging BigQuery schemas in [V0.1](schema_atlas_v0.1.md), through studying how [Dune organizes data](dune_data_architecture.md) in V0.2, to implementing and testing its own model contracts.

The review evaluated **27 table-level relationships and 55 field-level mappings**. Of the table-level candidates, 15 were partial, two were derivable, three were one-to-many, one was many-to-one, three had no direct counterpart in the studied scope, and three were unknown. **Zero whole-table equivalents were established.** These are reviewed candidate relationships, not published third-party dictionaries or counts of Dune production tables. [Aggregate evidence](../data/cross_platform/evidence/review_summary.json)

## 1. Native, Common, and Analytical layers

![Independent data architecture](../assets/social/cross_platform/02-independent-data-architecture.png)

The **Native** layer retains chain-specific identities, order, status and exact amounts. The **Common** layer provides comparable containers for blocks, transaction inclusions, fees, execution evidence and asset movement evidence. Each fact carries enough context to locate the inclusion and distinguish its meaning. The **Analytical** layer groups eligible facts or exposes evidence rows with their original units and scope. The catalog contains **13 native models, five common models and three products**. [Model catalog](../catalog/cross_platform/README.md) · [Column contracts and keys](../catalog/cross_platform/contracts.json)

Bitcoin identifies an output by transaction ID and output position. A transaction input points to an earlier output. The fee model requires complete, unique, contiguous input and output positions and checks the amounts against the transaction totals. Coinbase belongs in activity and output evidence. It is excluded from the fee calculation.

Ethereum separates a transaction’s intent from the receipt that records execution. A successful receipt supports committed external value when the value is nonzero. An execution fee can be charged on a failed transaction. Internal calls, logs, top-level value, and consensus or system operations have distinct grains.

Solana distinguishes a slot from a produced block’s height. Signatures identify transaction inclusions. A top-level instruction and a nested invocation require their position and parent context. A balance observation identifies the subject account and preserves the before/after amounts, even when a protocol-level transfer cannot be determined. [Native models](../assets/social/cross_platform/03-three-blockchain-models.png)

## 2. Three analytical products

| Product | Output and rules | Boundaries |
| --- | --- | --- |
| Network Activity | Per chain, network and UTC day in the input sample. Counts observed blocks, transaction inclusions, success, failure and unknown outcomes. | BTC has no execution receipt. SOL vote classification was outside the validated scope. Sample counts are unsuitable for whole-day metrics. |
| Transaction Fee Model | BTC sums resolved input and output satoshis. ETH uses gas used × effective gas price and can use the block base price to split base and priority components. SOL uses its reported fee, independently checked in lamports on the sampled transactions. | ETH Blob Fee is outside the verified scope. Fee distributions stay separate by chain, asset and fee method. |
| Native Asset Movement | One evidence item per BTC output, ETH committed external-value observation, or SOL signed account balance change. | BTC outputs may be change or coinbase. SOL balance changes may include transaction fees, rent or account lifecycle effects. These rows do not support cross-chain payment-volume comparisons. |

[Product contracts and local reproduction](../catalog/cross_platform/README.md) · [Synthetic product downloads](../data/cross_platform/products/)

## 3. Actual queries and sample reconciliation

The review selected historical mainnet samples for specific behaviors. BTC and ETH used the same 15-minute candidate window, and SOL used a separate historical slot. The public package contains aggregate counts and evidence states.

| Chain | Live BigQuery scope | Independent validation |
| --- | --- | --- |
| Bitcoin | 1 block, 4 transactions, 5 inputs and 7 outputs | Compared with mempool.space. Three non-coinbase fees also matched calculations from the provider’s nested inputs and outputs. |
| Ethereum | 1 block and 3 transaction/receipt pairs, including an ordinary transfer, a successful call, and a failed call | Compared header and execution values using PublicNode and Blockscout. Execution gas and base/priority components were tested. |
| Solana | 1 block, 3 transactions, and a balance projection for one transaction | Fees and status matched the official public RPC for all three transactions. Two changed accounts on the selected transaction matched before and after. Instruction evidence came from RPC alone. |

Aggregating the underlying statuses gives **18 of 21 models and products with live sample or live-input-derived evidence**. This includes 11 native models, four common models, and all three products. Native or common compositions can inherit evidence from a smaller set of physical inputs. [Model validation matrix](../data/cross_platform/evidence/model_validation.json)

Repeated public-table scans were avoided by projecting selected nested BTC fields once, joining only the selected ETH transaction and receipt keys, and separating the SOL fee and status projection from the single-signature balance projection. Time predicates, narrow columns, and clustering reduced costs. The Solana BigQuery instruction projections remained beyond the per-job cap even with a restricted program set. The reviewed extracts are available as [optional BigQuery examples](../sql/bigquery/cross_platform/examples/).

The review completed **14 BigQuery jobs**. Seven read public source tables, four executed synthetic or boundary checks, and three ran products over the same inlined real input. BigQuery reported 558,636,915 processed bytes and **555 MiB of billed bytes**. The existing Sandbox had no linked billing account. Billed bytes describe the execution statistic, and the review did not inspect an invoice amount. Query submissions used a 256 MiB per-job cap and a 1 GiB cumulative cap. [Resource and result summary](../data/cross_platform/evidence/review_summary.json)

## 4. DuckDB, matching inputs, and precision

![Dual-engine results](../assets/social/cross_platform/04-sql-portability.png)

The two dialects executed the same nominal input and business logic. Comparisons keyed each result at its declared grain, normalized transported date/time and integer types, and checked every result field along with missing, extra and duplicate rows. Results match over both reviewed inputs:

| Product | Synthetic rows per engine | Real-input rows per engine | Observed output differences |
| --- | ---: | ---: | ---: |
| Network Activity | 3 | 3 | 0 |
| Transaction Fee Model | 3 | 3 | 0 |
| Native Asset Movement | 12 | 11 | 0 |

Amounts use exact integer representations and explicit units. Arithmetic uses bounded decimal where it fits; a 78-digit UINT256 is carried as text. Presentation scaling preserves the underlying integer. Means and medians can retain exact numerators and denominators, and the specified quantile method uses nearest rank. Six executed boundary checks cover UINT256 text, INT64 overflow, exact decimal, empty versus null arrays, nested ordinal handling, and duplicate-index and coinbase exclusion. [Executable SQL](../sql/cross_platform/) · [Synthetic input and archived BigQuery outputs](../data/cross_platform/samples/)

## 5. Reproduction and limits

The synthetic inputs, expected results, archived synthetic BigQuery result rows and DuckDB runner are public. Reproducing all three products requires no cloud account, internal snapshot, or paid data service. The default tests run offline. BigQuery SQL is available for optional use with inputs and authorization you obtain independently. The archived BigQuery synthetic result is compared locally during reproduction, so the public command creates no cloud job. The live review results can be inspected as aggregates, while the live input rows and full audit remain outside the public package. [Run the reproduction](../catalog/cross_platform/README.md#offline-reproduction) · [Sources and licensing](../DATA_SOURCES.md#v03-independent-modeling-sources)

Useful open questions include budget-feasible complete SOL instruction projection, broader balance validation, ETH log and internal-call evidence, blob fee coverage, and wider temporal coverage. The equality observed here applies to the matched input, logic and output columns. It gives evidence for portability at the tested sizes and grains.
