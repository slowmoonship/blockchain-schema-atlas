-- Candidate historical UTC window. LIMIT bounds returned rows only.
SELECT block_hash AS block_id, `hash` AS tx_id, block_timestamp,
       is_coinbase, input_count, output_count,
       CAST(input_value AS STRING) AS input_raw, CAST(output_value AS STRING) AS output_raw,
       CAST(fee AS STRING) AS reported_fee_raw
FROM `bigquery-public-data.crypto_bitcoin.transactions`
WHERE block_timestamp >= TIMESTAMP '2024-04-20 00:00:00+00'
  AND block_timestamp < TIMESTAMP '2024-04-20 00:15:00+00'
  AND block_number = 840000
  AND block_timestamp_month = DATE '2024-04-01'
ORDER BY block_id, tx_id
LIMIT 200
