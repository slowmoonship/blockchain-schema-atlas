-- Exact historical timestamps and selected pool addresses are required.
SELECT block_number, block_hash, transaction_hash, transaction_index,
  log_index, address, data, topics, removed
FROM `bigquery-public-data.blockchain_analytics_ethereum_mainnet_us.logs`
WHERE block_timestamp BETWEEN @start_time AND @end_time
  AND block_number BETWEEN @first_block AND @last_block
  AND address IN UNNEST(@pools)
  AND topics[SAFE_OFFSET(0)] IN UNNEST(@signatures)
  AND removed IS NOT TRUE
ORDER BY block_number, log_index
