# Research V0.4 — Independent DEX Data Modeling

Scope is Ethereum mainnet Uniswap V2 and V3. The model records a swap at the granularity of a pool-emitted event, retains exact token amounts, and produces separate candidate edges for direct multi-hop transfers within the same transaction.

## Implementation and provenance

The model decodes static Ethereum ABI words from raw logs. It checks factory identity, event topics and word counts, canonical address padding, and the signed bounds of V3 amounts and ticks. V2 preserves the four original in/out values. V3 retains each signed pool delta and derives equivalent in/out components. The Python ABI layer carries full UINT256 and INT256 values as exact decimal text into both warehouses. BigQuery and DuckDB apply the same registry join, direction classification, presentation scaling, and route-edge rules.

Pool membership comes from official mainnet factory registrations. V2 `PairCreated` supplies ordered tokens, pair address and factory pair ordinal. V3 `PoolCreated` supplies ordered tokens, fee tier, tick spacing and pool address. Token metadata is resolved by token address at the event block. Missing decimals retain the raw integer and leave scaled presentation empty.

The Swap Event Fact key is `(chain_id, block_hash, log_index)`. `tx_hash` groups those facts within an inclusion and can repeat. The [model contracts](../catalog/dex_modeling/README.md) document all fields, amount units and route criteria.

Implementation references:

- [Solidity ABI specification](https://docs.soliditylang.org/en/latest/abi-spec.html) and [Ethereum JSON-RPC specification](https://ethereum.org/developers/docs/apis/json-rpc/)
- [V2 mainnet deployment](https://developers.uniswap.org/docs/protocols/v2/deployments), [V2 pair interface](https://github.com/Uniswap/v2-core/blob/6a9e7c97860676e0992f22a49665760444c1cdf5/contracts/interfaces/IUniswapV2Pair.sol), and [V2 factory interface](https://github.com/Uniswap/v2-core/blob/6a9e7c97860676e0992f22a49665760444c1cdf5/contracts/interfaces/IUniswapV2Factory.sol)
- [V3 mainnet deployment](https://developers.uniswap.org/docs/protocols/v3/deployments/v3-ethereum-deployments), [V3 pool events](https://github.com/Uniswap/v3-core/blob/5ea68a77cb541c6b3812df783be71ba8c081e25f/contracts/interfaces/pool/IUniswapV3PoolEvents.sol), and [V3 factory interface](https://github.com/Uniswap/v3-core/blob/5ea68a77cb541c6b3812df783be71ba8c081e25f/contracts/interfaces/IUniswapV3Factory.sol)

## Validation evidence

The fixed live query covers Ethereum blocks 20,000,000–20,000,005 and two registered USDC/WETH pools. Five blocks contain matching events. The sample includes four V2 and four V3 swaps across eight transactions. dRPC supplied the raw logs. Nodies supplied independent receipts, block headers and pool/factory lookups. The eight swap logs and two factory events matched on location, emitter, topics and payload. Both resolved registration lookups matched. Token metadata was available for all ten token/block observations. The same eight log entries matched a bounded BigQuery public-table read. There were zero duplicate, removed or unknown-pool entries in this selected live input. [RPC evidence](../data/dex_modeling/rpc_evidence.json)

| Input | Swap facts per engine | Route edges per engine | Fields or rows with differences |
| --- | ---: | ---: | ---: |
| Synthetic | 9 | 4 | 0 |
| Historical | 8 | 0 | 0 |

The synthetic facts span four transactions and include a three-swap path with two direct links. Two other edges deliberately share a predecessor and have ambiguous status. The tests cover maximum UINT256, minimum INT256, canonical negative INT24 extension, V2 complex flow, V3 zero movements, missing precision, duplicate and removed logs, unknown emitters, conflicting duplicate observations, and malformed ABI input. An independent decoder checked four Keccak event signatures, all 17 Swap payloads and all indexed and non-indexed arguments of five factory events. [Quality summary](../data/dex_modeling/quality_summary.json)

The sampled live state has no direct multi-hop edge under the current rule. Attribution for router custody, reverse-ordered events, unsupported pools and ambiguous routes remains outside the verified scope. This sample does not estimate coverage, route frequency, price, or USD volume.

## Query resource use

The existing Sandbox was verified as unbound before every dry run and again before each submission. The four inlined fixture and matched-input queries processed zero table bytes. The public-log query's dry run estimated 255,466,683 bytes. Completion reported 128,919,423 processed bytes and 128,974,848 billed bytes (123 MiB). The maximum per job was 256 MiB, with a 1 GiB stage limit. Five jobs completed, and the audit has no unresolved submission. The billed-byte value is an execution statistic from an unbound Sandbox. No invoice amount was queried. [Query evidence](../data/dex_modeling/query_evidence.json)

## Publication boundary and review

The implementation and SQL were written directly from the protocol interfaces and Ethereum ABI. The candidate contains no Spellbook SQL or Dune extracts. The [reproduction guide](../catalog/dex_modeling/README.md#offline-replay) uses synthetic inputs and results from the test run. The public-release proposal may include the original code, synthetic data, contracts and reviewed aggregate measurements. Raw RPC and BigQuery logs, transaction-level results, and the job journal stay in the ignored internal evidence directory. Project and job identifiers stay outside the committed evidence.

The [independent review](dex_review_v0.4.md) documents the fixes, evidence limits and release checks. The [publication manifest](../catalog/dex_modeling/release_manifest.csv) lists each approved asset and its hash.

## Research figures

- [Factory identity and event decoding](../assets/social/dex/01-identity.png)
- [Exact amounts and historical token metadata](../assets/social/dex/02-amounts.png)
- [Candidate edge evidence](../assets/social/dex/03-edges.png)
- [Archived cross-engine validation](../assets/social/dex/04-validation.png)
