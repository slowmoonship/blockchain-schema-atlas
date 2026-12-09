# Research V0.5 review

Reviewed on 2026-12-09 against the movement fact, the DuckDB decoder, the BigQuery decoder, the product queries, and the sanitized evidence files.

## Checks

- ERC-20 and ERC-721 are not separated by topic alone. The ambiguous fixture stays `AMBIGUOUS`, and the ERC-721 amount stays 1 while the token id stays independent.
- The ERC-1155 batch fixture expands to two detail rows, one transaction, and stable batch indexes. Arrays that disagree or are empty stay invalid or empty instead of being dropped.
- Classic SPL uses the Tokenkeg program id. Token-2022 uses its own program id. The live Token-2022 transfer is unverified for extensions.
- Token account, owner, authority, and mint are different columns.
- Explicit MintTo and Burn are mint and burn. ERC zero-address flows are candidates. Zero amounts stay in the fact.
- uint256 max, a 78-digit value, and uint64 max remain decimal strings through JSON, CSV, and Parquet.
- Failed and removed execution is `NOT_EXECUTED` and is absent from the completed products.
- DuckDB and BigQuery each matched the Python fact on all 48 rows and matched the four product outputs.
- The historical USDC dry run was over cap and was not submitted. The report does not call the RPC sample a BigQuery verification.
- Schema Watch confirmed 16 new Stellar tables after a complete dataset listing. It confirmed no deletions. The missed 2026-12-08 schedule is recorded as not triggered.

## Limits that remain

- ERC-1155 TransferBatch was not found in the recent RPC windows. SPL MintTo and Burn were not found in the sampled signatures. Those paths are synthetic-only.
- Solana RPC rows were not cross-checked on a second provider.
- Token-2022 confidential transfer and transfer hooks are unsupported.
- Historical token metadata is not inferred from a current account read.
- The 30 MiB billed figure is a Sandbox statistic. No invoice was checked.

## Release position

The core gates for this cut are met with those limits stated. The public files omit raw RPC bodies, query job ids, and local paths.
