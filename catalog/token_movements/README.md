# Token movement model contract

Research V0.5 records Ethereum and Solana token movements as event or instruction evidence. A row is not a complete balance change, an economic payment, or a wallet identity.

The physical model is one movement fact. Four products are filters and aggregations over that fact:

- Fungible token transfers
- NFT and multi-token movements
- Mint and burn activity
- Account flow evidence

Native ETH and SOL stay in the V0.3 native-asset model. This cut does not decode them again.

## Standards

| Standard | Recognition | Limit |
| --- | --- | --- |
| ERC-20 | `Transfer` with three topics and one 32-byte word | Topic alone is not enough. Interface conflict is `AMBIGUOUS`. |
| ERC-721 | `Transfer` with four topics and empty data | `token_id` is separate from `amount_raw`. One unit is recorded only beside the token id. |
| ERC-1155 | `TransferSingle` and `TransferBatch` | A batch becomes detail rows with `batch_item_index` and stays one transaction. Arrays longer than four items are unsupported. |
| SPL Token | Program `TokenkegQfeZyiNwAJbNbGKPFXCWuBvf9Ss623VQ5DA` | Transfer, TransferChecked, MintTo, MintToChecked, Burn, and BurnChecked. Close, sync, and initialize are not amounts. |
| Token-2022 | Program `TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb` | Base transfer and a synthetic transfer-fee formula are modeled. Confidential transfer and transfer hooks are unsupported. A live parsed transfer without historical fee configuration stays unverified. |

Checked on 2026-12-09 against the Ethereum ERC documents and the Solana Token program layouts used by the decoder. Zero-address ERC flows are mint or burn candidates, not automatic proof of economic destruction. A zero amount is kept.

## Evidence grades

`INTERFACE_CONFIRMED` and `LAYOUT_ONLY` are observed Ethereum layouts. `INSTRUCTION_OBSERVED` is a classic SPL success. `FEE_MODEL_APPLIED` means the synthetic or historical fee inputs were supplied. `TOKEN2022_EXTENSIONS_UNVERIFIED`, `UNSUPPORTED_CONFIDENTIAL_TRANSFER`, `UNSUPPORTED_TRANSFER_HOOK`, `INVALID_ABI`, `AMBIGUOUS`, `NOT_EXECUTED`, and `UNKNOWN_STANDARD` stay in the fact and are excluded from the completed products.

## Amounts

Raw amounts are decimal strings. The model does not store them as floating-point numbers and does not silently cast them to INT64. Display text is empty when decimals are absent. DuckDB converts words with decimal-string arithmetic. BigQuery uses JavaScript `BigInt` for the same conversion and for exact product sums, because GoogleSQL has no UINT256 type. Classification stays SQL in both engines.

## Products

Completed products require `execution_status = success`, a known movement type, and an evidence grade listed above. Reverted, removed, ambiguous, duplicate, and invalid rows remain in the fact.

Account flow separates Ethereum addresses from Solana token accounts and owners. Net flow is inflow minus outflow. A balance observation can leave an unexplained remainder. Sample net flow is not a complete holding.

## Offline replay

The public test loads `scripts/token_movements` and compares the Python decoder with `sql/duckdb/token_movements/decode.sql` on the synthetic fixture. Expected amounts in the test are literals, not values printed by the decoder and then reused as the oracle.
