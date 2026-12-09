-- Business products over a movement-fact JSON parameter.
-- Row filters are GoogleSQL. Exact sums and subtraction use JavaScript BigInt
-- because GoogleSQL cannot aggregate UINT256 values.

CREATE TEMP FUNCTION exact_sum(values ARRAY<STRING>)
RETURNS STRING
LANGUAGE js AS r"""
  let total = 0n;
  for (const value of values || []) {
    if (value !== null) total += BigInt(value);
  }
  return total.toString();
""";

CREATE TEMP FUNCTION dec_sub(left_value STRING, right_value STRING)
RETURNS STRING
LANGUAGE js AS r"""
  return (BigInt(left_value) - BigInt(right_value)).toString();
""";

WITH movements AS (
  SELECT
    JSON_VALUE(item, '$.case_id') AS case_id,
    JSON_VALUE(item, '$.event_reference') AS event_reference,
    JSON_VALUE(item, '$.blockchain') AS blockchain,
    JSON_VALUE(item, '$.asset_standard') AS asset_standard,
    JSON_VALUE(item, '$.verification_status') AS verification_status,
    JSON_VALUE(item, '$.execution_status') AS execution_status,
    JSON_VALUE(item, '$.movement_type') AS movement_type,
    JSON_VALUE(item, '$.amount_raw') AS amount_raw,
    JSON_VALUE(item, '$.amount_unit') AS amount_unit,
    JSON_VALUE(item, '$.asset_id') AS asset_id,
    JSON_VALUE(item, '$.source_account') AS source_account,
    JSON_VALUE(item, '$.destination_account') AS destination_account,
    JSON_VALUE(item, '$.source_owner') AS source_owner,
    JSON_VALUE(item, '$.destination_owner') AS destination_owner,
    JSON_VALUE(item, '$.transaction_id') AS transaction_id,
    SAFE_CAST(JSON_VALUE(item, '$.batch_item_index') AS INT64) AS batch_item_index
  FROM UNNEST(JSON_QUERY_ARRAY(@movements)) AS item
), balances AS (
  SELECT
    JSON_VALUE(item, '$.level') AS level,
    JSON_VALUE(item, '$.account') AS account,
    JSON_VALUE(item, '$.asset_id') AS asset_id,
    JSON_VALUE(item, '$.pre_raw') AS pre_raw,
    JSON_VALUE(item, '$.post_raw') AS post_raw
  FROM UNNEST(JSON_QUERY_ARRAY(@balances)) AS item
), completed AS (
  SELECT * FROM movements
  WHERE execution_status = 'success'
    AND amount_raw IS NOT NULL
    AND movement_type IN ('TRANSFER', 'SELF_TRANSFER', 'ZERO_AMOUNT', 'MINT_CANDIDATE', 'BURN_CANDIDATE', 'MINT', 'BURN')
    AND (
      (asset_standard IN ('ERC20', 'SPL_TOKEN', 'TOKEN2022')
        AND verification_status IN ('INTERFACE_CONFIRMED', 'LAYOUT_ONLY', 'INSTRUCTION_OBSERVED', 'FEE_MODEL_APPLIED'))
      OR (asset_standard IN ('ERC721', 'ERC1155')
        AND verification_status IN ('INTERFACE_CONFIRMED', 'LAYOUT_ONLY'))
    )
), legs AS (
  SELECT 'address' AS level, source_account AS account, asset_id, amount_unit, amount_raw, 'outflow' AS direction
  FROM completed WHERE blockchain = 'ethereum' AND source_account IS NOT NULL
  UNION ALL
  SELECT 'address', destination_account, asset_id, amount_unit, amount_raw, 'inflow'
  FROM completed WHERE blockchain = 'ethereum' AND destination_account IS NOT NULL
  UNION ALL
  SELECT 'token_account', source_account, asset_id, amount_unit, amount_raw, 'outflow'
  FROM completed WHERE blockchain = 'solana' AND source_account IS NOT NULL
  UNION ALL
  SELECT 'token_account', destination_account, asset_id, amount_unit, amount_raw, 'inflow'
  FROM completed WHERE blockchain = 'solana' AND destination_account IS NOT NULL AND movement_type <> 'ACCOUNT_CLOSE'
  UNION ALL
  SELECT 'owner', source_owner, asset_id, amount_unit, amount_raw, 'outflow'
  FROM completed WHERE blockchain = 'solana' AND source_owner IS NOT NULL
  UNION ALL
  SELECT 'owner', destination_owner, asset_id, amount_unit, amount_raw, 'inflow'
  FROM completed WHERE blockchain = 'solana' AND destination_owner IS NOT NULL
), grouped AS (
  SELECT level, account, asset_id, amount_unit,
    exact_sum(ARRAY_AGG(IF(direction = 'inflow', amount_raw, NULL) IGNORE NULLS)) AS inflow_raw,
    exact_sum(ARRAY_AGG(IF(direction = 'outflow', amount_raw, NULL) IGNORE NULLS)) AS outflow_raw
  FROM legs
  GROUP BY level, account, asset_id, amount_unit
)
SELECT 'fungible' AS product, case_id, event_reference, CAST(NULL AS STRING) AS level, CAST(NULL AS STRING) AS account,
  CAST(NULL AS STRING) AS asset_id, CAST(NULL AS STRING) AS amount_unit, CAST(NULL AS STRING) AS inflow_raw, CAST(NULL AS STRING) AS outflow_raw,
  CAST(NULL AS STRING) AS net_raw, CAST(NULL AS STRING) AS balance_delta_raw, CAST(NULL AS STRING) AS unexplained_raw,
  CAST(NULL AS STRING) AS balance_status
FROM completed
WHERE asset_standard IN ('ERC20', 'SPL_TOKEN', 'TOKEN2022')
UNION ALL
SELECT 'nft', case_id, event_reference, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL
FROM completed
WHERE asset_standard IN ('ERC721', 'ERC1155')
UNION ALL
SELECT 'mint', case_id, event_reference, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL
FROM completed
WHERE movement_type IN ('MINT_CANDIDATE', 'BURN_CANDIDATE', 'MINT', 'BURN')
UNION ALL
SELECT 'flow', NULL, NULL, grouped.level, grouped.account, grouped.asset_id, grouped.amount_unit,
  IFNULL(grouped.inflow_raw, '0'), IFNULL(grouped.outflow_raw, '0'),
  dec_sub(IFNULL(grouped.inflow_raw, '0'), IFNULL(grouped.outflow_raw, '0')),
  IF(balances.account IS NULL, NULL, dec_sub(balances.post_raw, balances.pre_raw)),
  IF(balances.account IS NULL, NULL, dec_sub(dec_sub(balances.post_raw, balances.pre_raw), dec_sub(IFNULL(grouped.inflow_raw, '0'), IFNULL(grouped.outflow_raw, '0')))),
  IF(balances.account IS NULL, 'NO_BALANCE_OBSERVATION', 'BALANCE_OBSERVED')
FROM grouped
LEFT JOIN balances
  ON balances.level = grouped.level
  AND balances.account = grouped.account
  AND balances.asset_id IS NOT DISTINCT FROM grouped.asset_id;
