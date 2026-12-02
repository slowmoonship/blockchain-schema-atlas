-- Candidate historical UTC window. LIMIT bounds returned rows only.
SELECT block_hash AS block_id, transaction_hash AS tx_id, block_timestamp,
       `index` AS vin, spent_transaction_hash AS spent_tx_id,
       spent_output_index AS spent_vout, CAST(value AS STRING) AS value_raw, addresses
FROM `bigquery-public-data.crypto_bitcoin.inputs`
WHERE block_timestamp >= TIMESTAMP '2024-04-20 00:00:00+00'
  AND block_timestamp < TIMESTAMP '2024-04-20 00:15:00+00'
  AND block_number = 840000
ORDER BY block_id, tx_id, vin
LIMIT 200
