-- Candidate historical UTC window. LIMIT bounds returned rows only.
SELECT block_hash AS block_id, transaction_hash AS tx_id, block_timestamp,
       transaction_index AS tx_index, from_address, to_address,
       value_lossless AS value_raw, transaction_type
FROM `bigquery-public-data.goog_blockchain_ethereum_mainnet_us.transactions`
WHERE block_timestamp >= TIMESTAMP '2024-04-20 00:00:00+00'
  AND block_timestamp < TIMESTAMP '2024-04-20 00:15:00+00'
ORDER BY block_id, tx_id
LIMIT 200
