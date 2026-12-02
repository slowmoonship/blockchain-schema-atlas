-- Candidate historical UTC window. LIMIT bounds returned rows only.
SELECT block_hash AS block_id, transaction_hash AS tx_id, block_timestamp,
       log_index, address, data, topics, removed
FROM `bigquery-public-data.goog_blockchain_ethereum_mainnet_us.logs`
WHERE block_timestamp >= TIMESTAMP '2024-04-20 00:00:00+00'
  AND block_timestamp < TIMESTAMP '2024-04-20 00:15:00+00'
ORDER BY block_id, tx_id, log_index
LIMIT 200
