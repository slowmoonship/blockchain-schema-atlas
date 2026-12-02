-- Single read of transaction headers and only the required nested leaf fields.
SELECT block_hash AS block_id, `hash` AS tx_id, block_timestamp, is_coinbase,
       input_count, output_count, CAST(input_value AS STRING) AS input_raw,
       CAST(output_value AS STRING) AS output_raw, CAST(fee AS STRING) AS reported_fee_raw,
       ARRAY(SELECT AS STRUCT i.`index` AS vin, i.spent_transaction_hash AS spent_tx_id,
                    i.spent_output_index AS spent_vout, CAST(i.value AS STRING) AS value_raw
             FROM UNNEST(t.inputs) AS i ORDER BY vin) AS inputs,
       ARRAY(SELECT AS STRUCT o.`index` AS vout, CAST(o.value AS STRING) AS value_raw
             FROM UNNEST(t.outputs) AS o ORDER BY vout) AS outputs
FROM `bigquery-public-data.crypto_bitcoin.transactions` AS t
WHERE block_timestamp_month = DATE '2024-04-01'
  AND block_timestamp = TIMESTAMP '2024-04-20 00:09:27+00'
  AND block_number = 840000
  AND `hash` IN UNNEST(@tx_ids)
