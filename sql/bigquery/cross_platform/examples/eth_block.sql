SELECT block_hash AS block_id, block_number AS block_height, block_timestamp,
       transaction_count AS reported_tx_count, base_fee_per_gas
FROM `bigquery-public-data.goog_blockchain_ethereum_mainnet_us.blocks`
WHERE block_timestamp = TIMESTAMP '2024-04-20 00:07:59+00'
  AND block_number = 19692953
  AND block_hash = @block_id
