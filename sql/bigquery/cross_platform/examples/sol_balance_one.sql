-- One independently identified transaction with inner calls. Read only balance leaves.
SELECT signature AS tx_id,
       ARRAY(SELECT AS STRUCT pos AS balance_offset, change.account AS subject_address,
                    CAST(change.before AS STRING) AS pre_raw, CAST(change.after AS STRING) AS post_raw
             FROM UNNEST(t.balance_changes) AS change WITH OFFSET AS pos ORDER BY pos) AS balance_changes
FROM `bigquery-public-data.crypto_solana_mainnet_us.Transactions` AS t
WHERE block_timestamp = TIMESTAMP '2024-04-14 02:13:44+00'
  AND signature = @sample_tx_id
