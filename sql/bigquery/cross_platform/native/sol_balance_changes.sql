-- Candidate historical UTC window. LIMIT bounds returned rows only.
SELECT block_hash AS block_id, signature AS tx_id, block_slot AS slot, block_timestamp,
       balance_offset, change.account AS address,
       CAST(change.before AS STRING) AS pre_raw, CAST(change.after AS STRING) AS post_raw
FROM `bigquery-public-data.crypto_solana_mainnet_us.Transactions`
CROSS JOIN UNNEST(balance_changes) AS change WITH OFFSET AS balance_offset
WHERE block_timestamp >= TIMESTAMP '2024-04-20 00:00:00+00'
  AND block_timestamp < TIMESTAMP '2024-04-20 00:15:00+00'
ORDER BY slot, tx_id, balance_offset
LIMIT 200
