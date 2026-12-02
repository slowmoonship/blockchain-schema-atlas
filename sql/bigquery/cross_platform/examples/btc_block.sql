SELECT `hash` AS block_id, number AS block_height, timestamp AS block_timestamp,
       transaction_count AS reported_tx_count
FROM `bigquery-public-data.crypto_bitcoin.blocks`
WHERE timestamp_month = DATE '2024-04-01'
  AND timestamp = TIMESTAMP '2024-04-20 00:09:27+00'
  AND number = 840000
