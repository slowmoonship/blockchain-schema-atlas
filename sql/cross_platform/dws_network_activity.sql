SELECT b.blockchain, b.network, CAST(b.block_timestamp AS DATE) AS utc_date,
       COUNT(DISTINCT b.block_id) AS sample_blocks,
       COUNT(t.tx_id) AS sample_transactions,
       SUM(CASE WHEN t.execution_status = 'success' THEN 1 ELSE 0 END) AS known_success,
       SUM(CASE WHEN t.execution_status = 'failure' THEN 1 ELSE 0 END) AS known_failure,
       SUM(CASE WHEN t.execution_status = 'unknown' THEN 1 ELSE 0 END) AS unknown_status,
       SUM(CASE WHEN t.execution_status = 'not_applicable' THEN 1 ELSE 0 END) AS non_execution_transactions,
       SUM(CASE WHEN t.tx_kind = 'coinbase' THEN 1 ELSE 0 END) AS coinbase_count,
       SUM(CASE WHEN t.tx_kind = 'vote_classification_unknown' THEN 1 ELSE 0 END) AS unclassified_solana_vote_count
FROM common_blocks AS b
LEFT JOIN common_transactions AS t USING (blockchain, network, block_id)
GROUP BY b.blockchain, b.network, utc_date
