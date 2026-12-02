-- Candidate historical UTC window. LIMIT bounds returned rows only.
SELECT `hash` AS block_id, number AS block_height,
       timestamp AS block_timestamp, transaction_count AS reported_tx_count
FROM `bigquery-public-data.crypto_bitcoin.blocks`
WHERE timestamp >= TIMESTAMP '2024-04-20 00:00:00+00'
  AND timestamp < TIMESTAMP '2024-04-20 00:15:00+00'
  AND timestamp_month = DATE '2024-04-01'
  AND number = 840000
ORDER BY block_id
LIMIT 200
