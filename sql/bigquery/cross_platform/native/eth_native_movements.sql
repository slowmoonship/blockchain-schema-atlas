-- External value evidence. Type 3 blob fees and internal call transfers are outside this model.
WITH tx AS (
  SELECT block_hash, transaction_hash, block_timestamp, from_address, to_address, value_lossless
  FROM `bigquery-public-data.goog_blockchain_ethereum_mainnet_us.transactions`
  WHERE block_timestamp >= TIMESTAMP '2024-04-20 00:00:00+00'
    AND block_timestamp < TIMESTAMP '2024-04-20 00:15:00+00'
), receipts AS (
  SELECT block_hash, transaction_hash, status, contract_address
  FROM `bigquery-public-data.goog_blockchain_ethereum_mainnet_us.receipts`
  WHERE block_timestamp >= TIMESTAMP '2024-04-20 00:00:00+00'
    AND block_timestamp < TIMESTAMP '2024-04-20 00:15:00+00'
)
SELECT tx.block_hash AS block_id, tx.transaction_hash AS tx_id, tx.block_timestamp,
       tx.from_address, COALESCE(tx.to_address, r.contract_address) AS to_address,
       tx.value_lossless AS amount_raw
FROM tx
JOIN receipts AS r USING (block_hash, transaction_hash)
WHERE r.status = 1 AND REGEXP_CONTAINS(tx.value_lossless, r'^[1-9][0-9]{0,77}$')
ORDER BY block_id, tx_id
LIMIT 200
