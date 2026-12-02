-- Candidate historical UTC window. LIMIT bounds returned rows only.
SELECT block_hash AS block_id, transaction_hash AS tx_id, block_timestamp,
       `index` AS vout, CAST(value AS STRING) AS value_raw, addresses, type AS script_type
FROM `bigquery-public-data.crypto_bitcoin.outputs`
WHERE block_timestamp >= TIMESTAMP '2024-04-20 00:00:00+00'
  AND block_timestamp < TIMESTAMP '2024-04-20 00:15:00+00'
  AND block_number = 840000
ORDER BY block_id, tx_id, vout
LIMIT 200
