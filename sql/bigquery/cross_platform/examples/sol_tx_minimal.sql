-- Minimum Solana transaction identity, state and reported fee projection.
SELECT signature AS tx_id, block_slot AS slot,
       CAST(fee AS STRING) AS reported_fee_raw, status AS provider_status
FROM `bigquery-public-data.crypto_solana_mainnet_us.Transactions`
WHERE block_timestamp >= TIMESTAMP '2024-04-14 02:13:00+00'
  AND block_timestamp < TIMESTAMP '2024-04-14 02:14:00+00'
  AND block_slot = 260000101 AND signature IN UNNEST(@tx_ids)
