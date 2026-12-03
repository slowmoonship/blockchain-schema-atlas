-- Input CTEs provide validated ABI words as exact decimal text.
joined AS (
  SELECT
    s.*, p.version, p.factory, p.token0, p.token1, p.fee_tier, p.tick_spacing,
    t0.decimals AS decimals0, t1.decimals AS decimals1,
    t0.symbol AS symbol0, t1.symbol AS symbol1
  FROM decoded_swaps s
  JOIN pool_registry p ON s.chain_id = p.chain_id AND s.pool = p.pool
  LEFT JOIN token_metadata t0 ON s.chain_id = t0.chain_id AND s.block_number = t0.block_number AND p.token0 = t0.token
  LEFT JOIN token_metadata t1 ON s.chain_id = t1.chain_id AND s.block_number = t1.block_number AND p.token1 = t1.token
),
directed AS (
  SELECT *, CASE
    WHEN amount0_in <> '0' AND amount1_out <> '0' AND amount1_in = '0' AND amount0_out = '0'
      THEN 'token0_to_token1'
    WHEN amount1_in <> '0' AND amount0_out <> '0' AND amount0_in = '0' AND amount1_out = '0'
      THEN 'token1_to_token0'
    WHEN amount0_in = '0' AND amount1_in = '0' AND amount0_out = '0' AND amount1_out = '0'
      THEN 'zero'
    ELSE 'complex'
  END AS direction
  FROM joined
),
legs AS (
  SELECT *,
    CASE direction WHEN 'token0_to_token1' THEN token0 WHEN 'token1_to_token0' THEN token1 END AS token_in,
    CASE direction WHEN 'token0_to_token1' THEN token1 WHEN 'token1_to_token0' THEN token0 END AS token_out,
    CASE direction WHEN 'token0_to_token1' THEN amount0_in WHEN 'token1_to_token0' THEN amount1_in END AS amount_in_raw,
    CASE direction WHEN 'token0_to_token1' THEN amount1_out WHEN 'token1_to_token0' THEN amount0_out END AS amount_out_raw,
    CASE direction WHEN 'token0_to_token1' THEN decimals0 WHEN 'token1_to_token0' THEN decimals1 END AS decimals_in,
    CASE direction WHEN 'token0_to_token1' THEN decimals1 WHEN 'token1_to_token0' THEN decimals0 END AS decimals_out
  FROM directed
),
swap_event_fact AS (
  SELECT *,
    CASE
      WHEN decimals_in IS NULL THEN NULL
      WHEN decimals_in = 0 THEN amount_in_raw
      WHEN LENGTH(amount_in_raw) <= decimals_in
        THEN CONCAT('0.', REPEAT('0', decimals_in - LENGTH(amount_in_raw)), amount_in_raw)
      ELSE CONCAT(SUBSTR(amount_in_raw,1,LENGTH(amount_in_raw)-decimals_in),'.',SUBSTR(amount_in_raw,LENGTH(amount_in_raw)-decimals_in+1))
    END AS amount_in_display,
    CASE
      WHEN decimals_out IS NULL THEN NULL
      WHEN decimals_out = 0 THEN amount_out_raw
      WHEN LENGTH(amount_out_raw) <= decimals_out
        THEN CONCAT('0.', REPEAT('0', decimals_out - LENGTH(amount_out_raw)), amount_out_raw)
      ELSE CONCAT(SUBSTR(amount_out_raw,1,LENGTH(amount_out_raw)-decimals_out),'.',SUBSTR(amount_out_raw,LENGTH(amount_out_raw)-decimals_out+1))
    END AS amount_out_display
  FROM legs
)
