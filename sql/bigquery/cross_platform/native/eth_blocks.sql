-- Candidate historical UTC window. LIMIT bounds returned rows only.
SELECT block_hash AS block_id, block_number AS block_height, block_timestamp,
       transaction_count AS reported_tx_count, base_fee_per_gas
FROM `bigquery-public-data.goog_blockchain_ethereum_mainnet_us.blocks`
WHERE block_timestamp >= TIMESTAMP '2024-04-20 00:00:00+00'
  AND block_timestamp < TIMESTAMP '2024-04-20 00:15:00+00'
ORDER BY block_timestamp, block_id
LIMIT 200
