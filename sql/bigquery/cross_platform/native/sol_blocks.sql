-- Candidate historical UTC window. LIMIT bounds returned rows only.
SELECT block_hash AS block_id, slot, height AS block_height, block_timestamp,
       transaction_count AS reported_tx_count
FROM `bigquery-public-data.crypto_solana_mainnet_us.Blocks`
WHERE block_timestamp >= TIMESTAMP '2024-04-20 00:00:00+00'
  AND block_timestamp < TIMESTAMP '2024-04-20 00:15:00+00'
ORDER BY slot, block_id
LIMIT 200
