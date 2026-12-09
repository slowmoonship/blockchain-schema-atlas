# Research V0.5 — Independent Token Transfer and Asset Movement

This cut models Ethereum mainnet ERC-20, ERC-721, and ERC-1155 logs, and Solana mainnet SPL Token instructions. Token-2022 is separated from classic SPL. Native ETH and SOL remain the V0.3 native-asset movements.

A decoded row is evidence about an event or instruction. It is not, by itself, a full balance change or an economic payment.

## What was built

One movement fact carries the chain-specific columns. Four products sit on top of it: fungible transfers, NFT and multi-token movements, mint and burn candidates, and account-flow evidence. The field contract is in the [model catalog](../catalog/token_movements/README.md).

ERC-20 and ERC-721 share a topic. The decoder also requires topic count and data length, then marks a conflicting interface as `AMBIGUOUS`. An ERC-721 token id is stored apart from the amount. An ERC-1155 `TransferBatch` expands to detail rows and keeps one transaction id. Classic SPL distinguishes the token account, owner, authority, and mint. Close, native sync, and account initialization are not treated as token amounts.

The Token-2022 fee used in the synthetic fixture is `min(ceil(amount * basis_points / 10000), maximum_fee)`. The sender amount and the recipient amount are separate. Confidential transfer and transfer hooks are unsupported. A live Token-2022 transfer without a historical fee configuration is marked unverified rather than forced through the classic rule.

## Synthetic and engine evidence

The fixture has 45 cases and 48 movement rows. The handwritten checks cover the uint256 maximum, a 78-digit integer, the Solana uint64 maximum, a zero amount, missing decimals, an NFT id of 42 against an amount of 1, a two-item ERC-1155 batch, a Token-2022 fee of 100 on an amount of 10000, and a balance gap whose unexplained remainder is -40.

DuckDB SQL and BigQuery SQL both reproduced the 48 Python rows with zero field differences. Both engines then reproduced the four products: 21 fungible rows, 7 NFT or multi-token rows, 4 mint or burn rows, and 17 account-flow rows. DuckDB sums with decimal-string arithmetic. BigQuery sums with JavaScript `BigInt`. The classification in both engines is SQL.

## Real samples

Recent public RPC observations, each checked against a second Ethereum endpoint:

| Case | Block | Result |
| --- | ---: | --- |
| USDC ERC-20 transfer | 26589508 | Amount 101590000. The two endpoints agreed. |
| BAYC ERC-721 transfer | 26589348 | Token id 7349 and amount 1. The two endpoints agreed. |
| ERC-1155 TransferSingle | 26589287 | Amount 1. The two endpoints agreed. |
| ERC-1155 TransferBatch | — | Not found in the sampled windows. |

Block 21000000 USDC transfer amount 7534659460 matched on two archive endpoints, dRPC and MEVblocker, and matched an independent hex decode. The BigQuery dry run for that single block and contract estimated 308,491,355 bytes. That is above the 256 MiB cap, so the query was not submitted. This is not BigQuery log verification.

Solana public RPC, without a second-provider field check and without a BigQuery instruction scan:

| Case | Amount | Program |
| --- | ---: | --- |
| Transfer | 475390 | Tokenkeg |
| TransferChecked | 200000000 | Tokenkeg, decimals 9 |
| Inner transfer | 3394987 | Tokenkeg |
| MintTo and Burn | — | Not found in the sampled signatures |
| Token-2022 TransferChecked | 968892758 | Extensions unverified |

## Query budget

The Sandbox remained unbound. Completed synthetic jobs billed 31,457,280 bytes, from an earlier script form that BigQuery metered at 30 MiB. The later parameter-only decoder and product queries billed 0 bytes. The historical public-table query was dry-run only. No invoice was read. Schema Watch metadata reads are not included in this total.

## Boundaries

Fee-on-transfer tokens, rebasing tokens, proxy upgrades, and balance changes without a transfer event are recorded as unsupported or deferred. They are not decoded as token movements. Mint and burn rows are candidates or explicit instruction types. They are not a reconstructed total supply. Account flow does not label wallets or entities.

## Figures

- [Token transfer overview](../assets/social/token_movements/01-overview.png)
- [Ethereum and Solana movement](../assets/social/token_movements/02-chains.png)
- [From raw events to facts](../assets/social/token_movements/03-facts.png)
- [Validation coverage](../assets/social/token_movements/04-validation.png)
