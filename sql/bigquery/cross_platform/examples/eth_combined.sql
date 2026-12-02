-- Read one source projection and join only matched inclusions with the same source window.
WITH tx AS (
  SELECT block_hash, transaction_hash, block_timestamp, transaction_index AS tx_index,
         from_address, to_address, value_lossless AS value_raw, transaction_type
  FROM `bigquery-public-data.goog_blockchain_ethereum_mainnet_us.transactions`
  WHERE block_timestamp = TIMESTAMP '2024-04-20 00:07:59+00'
    AND block_number = 19692953 AND block_hash = @block_id
    AND transaction_hash IN UNNEST(@tx_ids)
), receipt AS (
  SELECT block_hash, transaction_hash, status, gas_used, effective_gas_price, contract_address
  FROM `bigquery-public-data.goog_blockchain_ethereum_mainnet_us.receipts`
  WHERE block_timestamp = TIMESTAMP '2024-04-20 00:07:59+00'
    AND block_number = 19692953 AND block_hash = @block_id
    AND transaction_hash IN UNNEST(@tx_ids)
)
SELECT block_hash AS block_id, transaction_hash AS tx_id, tx.block_timestamp,
       tx.tx_index, tx.from_address, tx.to_address, tx.value_raw, tx.transaction_type,
       receipt.status, receipt.gas_used, receipt.effective_gas_price, receipt.contract_address
FROM tx LEFT JOIN receipt USING (block_hash, transaction_hash)
