-- Candidate historical UTC window. LIMIT bounds returned rows only.
SELECT block_hash AS block_id, signature AS tx_id, block_slot AS slot, block_timestamp,
       `index` AS tx_index, CAST(fee AS STRING) AS reported_fee_raw, status AS provider_status, err AS provider_error
FROM `bigquery-public-data.crypto_solana_mainnet_us.Transactions`
WHERE block_timestamp >= TIMESTAMP '2024-04-20 00:00:00+00'
  AND block_timestamp < TIMESTAMP '2024-04-20 00:15:00+00'
ORDER BY slot, tx_index, tx_id
LIMIT 200
