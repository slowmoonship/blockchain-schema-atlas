# 公链协议模型与数仓结构

协议标签与数仓观察分列。具备真实表 Schema 的链进入建模；协议没有在 V0.2 独立核验时保留 V0.1 标签和证据级别。同一链可以同时属于多个模型类别。

[返回综合报告](../../reports/blockchain_data_modeling_v0.2.md) · [图谱索引](../../diagrams/modeling/index.md)

| 链 | 协议标签 | 协议证据 | 代表入口的发布结构标签 | 代表入口 |
| --- | --- | --- | --- | --- |
| [Algorand](algorand.md) | ACCOUNT_BASED | V0_1_TAXONOMY_NOT_REVALIDATED | BLOCK_CONSENSUS、TRANSACTION、ACCOUNT_STATE、CONTRACT、BALANCE_STATE | `nodely-data-pub.algorand_mainnet_daily` |
| [Aptos](aptos.md) | MOVE_BASED、RESOURCE_BASED、ACCOUNT_BASED | DOCUMENTED | BLOCK_CONSENSUS、TRANSACTION、EVENT_LOG、RESOURCE_STATE、STATE_CHANGE、CONTRACT | `bigquery-public-data.crypto_aptos_mainnet_us` |
| [Arbitrum](arbitrum.md) | EVM、ACCOUNT_BASED | V0_1_TAXONOMY_NOT_REVALIDATED | BLOCK_CONSENSUS、TRANSACTION、EXECUTION_RESULT、EVENT_LOG | `bigquery-public-data.goog_blockchain_arbitrum_one_us` |
| [Avalanche](avalanche.md) | EVM、ACCOUNT_BASED | DOCUMENTED | BLOCK_CONSENSUS、TRANSACTION、EXECUTION_RESULT、EVENT_LOG | `bigquery-public-data.goog_blockchain_avalanche_contract_chain_us` |
| [Band Protocol](band.md) | ACCOUNT_BASED | V0_1_TAXONOMY_NOT_REVALIDATED | BLOCK_CONSENSUS、TRANSACTION、OPERATION、EVENT_LOG | `bigquery-public-data.crypto_band` |
| [Bitcoin](bitcoin.md) | UTXO | DOCUMENTED | BLOCK_CONSENSUS、TRANSACTION、UTXO_INPUT、UTXO_OUTPUT | `bigquery-public-data.crypto_bitcoin` |
| [Bitcoin Cash](bitcoin_cash.md) | BITCOIN_LIKE、UTXO | V0_1_TAXONOMY_NOT_REVALIDATED | BLOCK_CONSENSUS、TRANSACTION、UTXO_INPUT、UTXO_OUTPUT | `bigquery-public-data.crypto_bitcoin_cash` |
| [Cronos](cronos.md) | EVM、ACCOUNT_BASED | V0_1_TAXONOMY_NOT_REVALIDATED | BLOCK_CONSENSUS、TRANSACTION、EXECUTION_RESULT、EVENT_LOG | `bigquery-public-data.goog_blockchain_cronos_mainnet_us` |
| [Dash](dash.md) | BITCOIN_LIKE、UTXO | V0_1_TAXONOMY_NOT_REVALIDATED | BLOCK_CONSENSUS、TRANSACTION、UTXO_INPUT、UTXO_OUTPUT | `bigquery-public-data.crypto_dash` |
| [Dogecoin](dogecoin.md) | BITCOIN_LIKE、UTXO | V0_1_TAXONOMY_NOT_REVALIDATED | BLOCK_CONSENSUS、TRANSACTION、UTXO_INPUT、UTXO_OUTPUT | `bigquery-public-data.crypto_dogecoin` |
| [Ethereum](ethereum.md) | EVM、ACCOUNT_BASED | DOCUMENTED | BLOCK_CONSENSUS、TRANSACTION、EXECUTION_RESULT、EVENT_LOG、INTERNAL_CALL、ASSET_TRANSFER、ACCOUNT_STATE | `bigquery-public-data.goog_blockchain_ethereum_mainnet_us` |
| [Ethereum Classic](ethereum_classic.md) | EVM、ACCOUNT_BASED | V0_1_TAXONOMY_NOT_REVALIDATED | BLOCK_CONSENSUS、TRANSACTION、EVENT_LOG、INTERNAL_CALL、ASSET_TRANSFER、CONTRACT、BALANCE_STATE | `bigquery-public-data.crypto_ethereum_classic` |
| [Fantom](fantom.md) | EVM、ACCOUNT_BASED | V0_1_TAXONOMY_NOT_REVALIDATED | BLOCK_CONSENSUS、TRANSACTION、EXECUTION_RESULT、EVENT_LOG | `bigquery-public-data.goog_blockchain_fantom_opera_us` |
| [Hedera](hedera.md) | ACCOUNT_BASED | V0_1_TAXONOMY_NOT_REVALIDATED | TRANSACTION | `hedera-etl.mainnet` |
| [IoTeX](iotex.md) | EVM、ACCOUNT_BASED | V0_1_TAXONOMY_NOT_REVALIDATED | BLOCK_CONSENSUS、OPERATION、EVENT_LOG、BALANCE_STATE | `bigquery-public-data.crypto_iotex` |
| [Klaytn / Kaia](klaytn.md) | EVM、ACCOUNT_BASED | V0_1_TAXONOMY_NOT_REVALIDATED | BLOCK_CONSENSUS、TRANSACTION、EXECUTION_RESULT、EVENT_LOG、INTERNAL_CALL、ASSET_TRANSFER、CONTRACT | `public-data-finance.crypto_klaytn` |
| [Litecoin](litecoin.md) | BITCOIN_LIKE、UTXO | V0_1_TAXONOMY_NOT_REVALIDATED | BLOCK_CONSENSUS、TRANSACTION、UTXO_INPUT、UTXO_OUTPUT | `bigquery-public-data.crypto_litecoin` |
| [MultiversX](multiversx.md) | ACCOUNT_BASED、SHARDED_ASYNC | DOCUMENTED | BLOCK_CONSENSUS、TRANSACTION、OPERATION、EXECUTION_RESULT、EVENT_LOG、ACCOUNT_STATE、VALIDATOR、CONTRACT、BALANCE_STATE | `bigquery-public-data.crypto_multiversx_mainnet_eu` |
| [NEAR](near.md) | ACCOUNT_BASED、ASYNCHRONOUS_RECEIPTS | DOCUMENTED | BLOCK_CONSENSUS、TRANSACTION、OPERATION、EXECUTION_RESULT、EVENT_LOG、ACCOUNT_STATE、STATE_CHANGE、BALANCE_STATE | `bigquery-public-data.crypto_near_mainnet_us` |
| [Optimism](optimism.md) | EVM、ACCOUNT_BASED | V0_1_TAXONOMY_NOT_REVALIDATED | BLOCK_CONSENSUS、TRANSACTION、EXECUTION_RESULT、EVENT_LOG | `bigquery-public-data.goog_blockchain_optimism_mainnet_us` |
| [Polygon](polygon.md) | EVM、ACCOUNT_BASED | V0_1_TAXONOMY_NOT_REVALIDATED | BLOCK_CONSENSUS、TRANSACTION、EVENT_LOG、INTERNAL_CALL、ASSET_TRANSFER、CONTRACT | `bigquery-public-data.crypto_polygon` |
| [Solana](solana.md) | INSTRUCTION_BASED、ACCOUNT_BASED | DOCUMENTED | BLOCK_CONSENSUS、TRANSACTION、INTERNAL_CALL、ASSET_TRANSFER、ACCOUNT_STATE、BALANCE_CHANGE、VALIDATOR | `bigquery-public-data.crypto_solana_mainnet_us` |
| [Stellar](stellar.md) | ACCOUNT_BASED、OPERATION_BASED | DOCUMENTED | BLOCK_CONSENSUS、TRANSACTION、OPERATION、EXECUTION_RESULT、EVENT_LOG、ASSET_TRANSFER、ACCOUNT_STATE、RESOURCE_STATE、CONTRACT、BALANCE_STATE | `crypto-stellar.crypto_stellar` |
| [Sui](sui.md) | MOVE_BASED、OBJECT_BASED | DOCUMENTED | BLOCK_CONSENSUS、TRANSACTION、EVENT_LOG、INTERNAL_CALL、OBJECT_STATE、STATE_CHANGE、CONTRACT | `bigquery-public-data.crypto_sui_mainnet_us` |
| [Tezos](tezos.md) | ACCOUNT_BASED、OPERATION_BASED | DOCUMENTED | BLOCK_CONSENSUS、OPERATION、STATE_CHANGE、BALANCE_CHANGE、VALIDATOR、CONTRACT | `bigquery-public-data.crypto_tezos` |
| [Theta](theta.md) | EVM、ACCOUNT_BASED | V0_1_TAXONOMY_NOT_REVALIDATED | BLOCK_CONSENSUS、TRANSACTION | `bigquery-public-data.crypto_theta` |
| [TRON](tron.md) | TVM、EVM_COMPATIBLE、ACCOUNT_BASED | DOCUMENTED | BLOCK_CONSENSUS、TRANSACTION、EXECUTION_RESULT、EVENT_LOG、INTERNAL_CALL | `bigquery-public-data.goog_blockchain_tron_mainnet_us` |
| [XRP Ledger](xrp.md) | ACCOUNT_BASED | V0_1_TAXONOMY_NOT_REVALIDATED | BLOCK_CONSENSUS、TRANSACTION | `xrpledgerdata.fullhistory` |
| [Zcash](zcash.md) | UTXO、PRIVACY_TRANSACTION | DOCUMENTED | BLOCK_CONSENSUS、TRANSACTION、UTXO_INPUT、UTXO_OUTPUT | `bigquery-public-data.crypto_zcash` |
| [Zilliqa](zilliqa.md) | ACCOUNT_BASED、SCILLA_TRANSITIONS | DOCUMENTED | BLOCK_CONSENSUS、TRANSACTION、EVENT_LOG、INTERNAL_CALL | `bigquery-public-data.crypto_zilliqa` |

## V0.3 独立分析模型

新增 [Native、Common 和 Analytical 模型目录](../cross_platform/README.md)，覆盖 Bitcoin、Ethereum 与 Solana 的三项业务产品。
