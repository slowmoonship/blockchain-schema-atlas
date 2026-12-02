-- Candidate historical UTC window. LIMIT bounds returned rows only.
SELECT block_hash AS block_id, tx_signature AS tx_id, block_slot AS slot, block_timestamp,
       `index` AS provider_index, parent_index AS provider_parent_index, program_id
FROM `bigquery-public-data.crypto_solana_mainnet_us.Instructions`
WHERE block_timestamp >= TIMESTAMP '2024-04-20 00:00:00+00'
  AND block_timestamp < TIMESTAMP '2024-04-20 00:15:00+00'
  AND program_id IN ('11111111111111111111111111111111', 'Vote111111111111111111111111111111111111111')
ORDER BY slot, tx_id, provider_index, provider_parent_index
LIMIT 200
