-- An edge requires same transaction, forward event order, and a direct pool recipient.
candidate_edges AS (
  SELECT a.chain_id, a.block_hash, a.tx_hash, a.log_index AS from_log_index,
    b.log_index AS to_log_index, a.pool AS from_pool, b.pool AS to_pool,
    a.token_out AS intermediate_token, a.amount_out_raw AS intermediate_amount_raw,
    COUNT(*) OVER (PARTITION BY a.chain_id,a.block_hash,a.log_index) AS candidate_successors,
    COUNT(*) OVER (PARTITION BY b.chain_id,b.block_hash,b.log_index) AS candidate_predecessors
  FROM swap_event_fact a
  JOIN swap_event_fact b ON a.chain_id=b.chain_id AND a.block_hash=b.block_hash AND a.tx_hash=b.tx_hash
    AND a.log_index < b.log_index AND a.pool <> b.pool
    AND a.recipient = b.pool AND a.token_out = b.token_in AND a.amount_out_raw = b.amount_in_raw
),
route_edges AS (
  SELECT chain_id,block_hash,tx_hash,from_log_index,to_log_index,from_pool,to_pool,
    intermediate_token,intermediate_amount_raw,
    CASE WHEN candidate_successors=1 AND candidate_predecessors=1 THEN 'direct_pool_link'
      ELSE 'ambiguous_direct_pool_link' END AS evidence
  FROM candidate_edges
)
