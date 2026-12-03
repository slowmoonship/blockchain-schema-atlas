# Uniswap V2 and V3 model contracts

Ethereum mainnet chain ID is 1. Versions refer to Uniswap contracts, with registry membership established from the official factory for the version.

| Relation | Grain and key | Inputs |
| --- | --- | --- |
| Pool registration | One factory creation event per Ethereum pool. Key is `(chain_id, pool)`. The original log remains keyed by `(chain_id, block_hash, log_index)`. | V2 `PairCreated`, V3 `PoolCreated`. |
| Token metadata | One token per sampled block. Key is `(chain_id, block_number, token)`. | Historical ERC-20 `decimals()` and `symbol()` observations. |
| Swap Event Fact | One canonical included swap log. Key is `(chain_id, block_hash, log_index)`. | ABI-decoded Swap logs, registered pools, token metadata, and block timestamps. |
| Route Edge | One candidate for a compatible direct transfer of an intermediate token between two in-scope swap logs. Key is `(chain_id, block_hash, from_log_index, to_log_index)`. | Two compatible Swap Event Facts within the same transaction inclusion. |

## Swap Event Fact

| Field group | Type | Interpretation |
| --- | --- | --- |
| `chain_id`, `block_number`, `tx_index`, `log_index` | INT64 | Ethereum mainnet, inclusion block height, order in block and log order. |
| `block_hash`, `tx_hash`, `block_timestamp` | STRING | Block and transaction identifiers. Timestamp is ISO 8601 UTC text. |
| `pool`, `sender`, `recipient`, `factory`, `token0`, `token1` | STRING | Lowercase addresses. Sender and recipient are event roles. Economic owners may differ. |
| `version`, `fee_tier`, `tick_spacing` | STRING, INT64, INT64 | Version and V3 factory configuration. Fee tier is in millionths, and V2 has null values for the V3 attributes. |
| `amount0_in`, `amount1_in`, `amount0_out`, `amount1_out` | STRING | Exact unsigned raw token integers. V2 preserves all four ABI values, while V3 splits its signed deltas into positive IN and absolute negative OUT components. |
| `delta0`, `delta1` | STRING | Signed token balance changes from the pool's perspective. V2 computes input minus output for each token, and V3 retains the signed ABI arguments. |
| `sqrt_price_x96`, `liquidity`, `tick` | STRING, STRING, INT64 | V3 post-swap pool state. Price is encoded as Q64.96, and liquidity is protocol liquidity. All three are null for V2. |
| `decimals0`, `decimals1`, `symbol0`, `symbol1` | INT64 or STRING | Nullable metadata observed at the event block. Symbols are labels and token addresses are identifiers. Observations describe end-of-block contract state and can be unavailable for nonstandard tokens or archival gaps. Proxies and intra-block upgrades can make this state differ from the implementation at the individual log. There is no current metadata fallback. |
| `direction` | STRING | `token0_to_token1` or `token1_to_token0` for exactly one nonzero IN and one nonzero OUT on different token sides. Other observations are `zero` or `complex`. |
| `token_in`, `token_out`, `amount_in_raw`, `amount_out_raw`, `decimals_in`, `decimals_out` | STRING or INT64 | Directional attributes with nulls for zero or complex swaps. |
| `amount_in_display`, `amount_out_display` | STRING | Exact decimal presentation based on token decimals, including trailing zeros. Null if the directed amount or precision is unavailable. |

Removed logs never enter the facts. Exact duplicate event observations collapse by key. Conflicting observations stop processing. Pool creation must precede the swap in log order. A registration and Swap at the same height must share their block hash. The model consumes observations already verified for network, successful receipts and canonical history upstream. Conflicting observed forks fail the batch. Live reorg processing and finality tracking are outside this historical model. Call traces and transfers outside the modeled events are out of scope.

## Route Edge

A candidate connects two different pools in the same transaction and block. The earlier recipient must match the later pool, the output and input token addresses must match, and the raw intermediate amount must be identical. Multiple eligible predecessors or successors produce `ambiguous_direct_pool_link`. The edge is a traceable candidate for a direct hop. It omits routes that use intermediate router custody, reverse event emission order, transfer fees, or out-of-scope pools. A transaction can contain several swaps or unrelated routes.

## Offline replay

From the repository root in an environment with the project dependencies:

```sh
PYTHONPATH=src python -m unittest discover -s tests -p test_dex_modeling.py
python scripts/dex_modeling/verify.py
```

The synthetic replay executes DuckDB and compares every field against archived synthetic BigQuery rows. [Model SQL](../../sql/dex_modeling/swap_event_fact.sql) and [route SQL](../../sql/dex_modeling/route_edges.sql) share a portable transformation. [Research report](../../reports/independent_dex_modeling_v0.4.md) describes source provenance and evidence. The full audit was run with restricted existing sample evidence. The public command needs only the released synthetic input and archived synthetic BigQuery result.

[BigQuery standalone fixture SQL](../../sql/dex_modeling/bigquery_synthetic.sql) and [DuckDB standalone fixture SQL](../../sql/dex_modeling/duckdb_synthetic.sql) materialize the same synthetic fact. Run `verify.py` to reproduce both the fact and edge datasets.
