# Independent Review of DEX Modeling v0.4.0

Review input was internal commit `e6e007c`. The original research branch, inputs, BigQuery journal and history were preserved.

## Protocol and ABI

The official Ethereum deployments identify factories `0x5c69bee701ef814a2b6a3edd4b1652cb9cc5aa6f` and `0x1f98431c8ad98523631ae4a59f267346ea31f984`. Ordered token addresses and the V3 fee tier were checked against the registered pool getters and factory mapping. The bounded independent RPC recheck matched eight Swap and two registration logs, verified all ten receipt statuses, verified the sampled header hashes and timestamps, and reproduced ten historical token metadata observations. A matching event topic from an unregistered emitter is excluded. [V2 deployments](https://developers.uniswap.org/docs/protocols/v2/deployments) · [V3 deployments](https://developers.uniswap.org/docs/protocols/v3/deployments/v3-ethereum-deployments)

V2 Swap has three topics including its signature and four ABI words. V3 Swap has three topics including its signature and five ABI words. The four factory and Swap signatures were independently hashed, and all indexed addresses, fee fields and payloads were checked with a separate ABI decoder. Tightened canonical inclusion checks across registration and Swap logs and reject registration identity or log position collisions. Tests cover invalid topic count, word length, noncanonical address padding, signed extension, fork conflicts, pre-registration events, unsigned maximum, signed minimum, duplicates and removed logs.

## Fact and candidate edge results

| Validation input | Swap facts | Fields compared per fact | Candidate edges | Differences |
| --- | ---: | ---: | ---: | ---: |
| Historical sample of two pools and six blocks | 8 | 38 | 0 | 0 |
| Synthetic fixture | 9 | 38 | 4 | 0 |

The replay checked exact rows, nulls, integers, directions, display precision and unique event keys. It verified four executed model query hashes and the matching public table log payloads. Five original archived jobs completed with 123 MiB statistically billed on the unbound Sandbox. This review submitted zero BigQuery jobs.

V2 keeps all four independent in/out amounts. V3 signed amounts are from the pool perspective. The event key includes block identity and log index. Transaction counts are computed separately from event counts. Missing decimals produce a null display value and retain exact raw amounts. Historical metadata is an end-of-block observation with archive, proxy and nonstandard contract limitations.

Two synthetic edges have unique compatible counterparts and two have ambiguous counterparts. Additional fixtures cover single, two and three hops, unrelated swaps, amount mismatches, split and merge totals, and ambiguous convergence. Exact amount and recipient matches are candidate evidence. Call traces, router custody, reverse log order, transferable amounts with fees, coverage outside the selected pools and blocks, real observed multihop paths, price and USD volume remain outside verified scope.

## Publication review

The released files contain original analysis, Python, SQL and synthetic observations plus aggregate validation counts. V2 core, including interfaces at the cited commit, is distributed under GPL-3.0. The referenced V3 interfaces declare GPL-2.0-or-later. The V3 core BSL 1.1 license specifies a change to GPL-2.0-or-later by April 1, 2023. The Atlas independently implements ABI facts and publishes no copied Solidity, ABI artifacts, bytecode or Spellbook implementation. [V2 license](https://github.com/Uniswap/v2-core/blob/6a9e7c97860676e0992f22a49665760444c1cdf5/LICENSE) · [V3 license](https://github.com/Uniswap/v3-core/blob/5ea68a77cb541c6b3812df783be71ba8c081e25f/LICENSE)

The public tree excludes the historical input and result rows, full RPC responses, job journal, credential and private project configuration, third-party data with unclear redistribution terms, and the internal cache-based Spellbook regression. The public Dune tests retain synthetic static analysis and publication checks. The internal cache regression remains available in the research tree.
