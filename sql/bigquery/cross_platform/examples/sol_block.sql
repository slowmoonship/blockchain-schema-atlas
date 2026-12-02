SELECT block_hash AS block_id, slot, height AS block_height, block_timestamp
FROM `bigquery-public-data.crypto_solana_mainnet_us.Blocks`
WHERE block_timestamp >= TIMESTAMP '2024-04-14 02:13:00+00'
  AND block_timestamp < TIMESTAMP '2024-04-14 02:14:00+00'
  AND slot = 260000101
