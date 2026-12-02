# V0.3 model catalog

The [public research report](../../reports/independent_onchain_modeling.md) connects three native chain architectures to common facts and three analytical products. Each output in [the data contracts](contracts.json) has an explicit key and field type. The native input columns are in [the schema](native_schema.yaml) and common grains and boundaries are in [the registry](common_models.json).

| Layer | Models | Grain |
| --- | --- | --- |
| BTC native | `btc_blocks`, `btc_transactions`, `btc_transaction_inputs`, `btc_transaction_outputs` | Block, inclusion, input ordinal or output ordinal |
| ETH native | `eth_blocks`, `eth_transactions`, `eth_receipts`, `eth_logs`, `eth_native_movements` | Block, inclusion, receipt, log ordinal or committed external value |
| SOL native | `sol_blocks`, `sol_transactions`, `sol_instructions`, `sol_balance_changes` | Produced slot/block, signature inclusion, provider position and parent, or account-balance offset |
| Common | `common_blocks`, `common_transactions`, `common_transaction_fees`, `common_execution_events`, `common_asset_movements` | Chain-specific native identity enclosed in a normalized role and grain |
| Analytical | `dws_network_activity`, `dws_transaction_fees`, `dws_native_asset_movements` | Sample day per chain/network, sample day and fee method, or one asset evidence item |

The contracts use `int` for signed 64-bit fields, `str` for UTF-8 text (including exact integer amounts), and `json` for structured values. Timestamp text is an ISO UTC instant. In the exported CSV, a backslash followed by N denotes null. Activity counts refer to observed data in the input. Movement rows include type, evidence, coverage scope and limitations.

## Offline reproduction

Use Python 3.11 or newer. Install dependencies once, then run the product query and full suite without network access:

```bash
python -m pip install -e .
python scripts/cross_platform/reproduce.py
python -m unittest discover -s tests -v
```

Use `python scripts/cross_platform/reproduce.py --json` for complete product rows. The runner validates the [synthetic inputs](../../data/cross_platform/samples/synthetic_native.json), checks the generated form of both dialects, executes the local [DuckDB SQL](../../sql/duckdb/cross_platform/fixtures/), and compares every product result field with the [archived synthetic BigQuery rows](../../data/cross_platform/samples/synthetic_bigquery_results.json). It also checks the six boundary cases and the human-specified [expected fields](../../data/cross_platform/samples/synthetic_expected.json). The expected product sizes are 3 Network Activity, 3 Transaction Fee, and 12 Native Asset Movement rows.

## BigQuery experiment scope

[BigQuery fixture SQL](../../sql/bigquery/cross_platform/fixtures/) contains only public synthetic constants and does not run by default. [Native projections](../../sql/bigquery/cross_platform/native/) illustrate the initial extraction design. The [review examples](../../sql/bigquery/cross_platform/examples/) show the narrower public-source queries that were actually used in the research. Some examples require your own named transaction or block parameters. They provide SQL patterns rather than the original live inputs or a public job runner. Use [the aggregate validation summary](../../data/cross_platform/evidence/review_summary.json) and [per-model matrix](../../data/cross_platform/evidence/model_validation.json) to see the evidence boundaries.
