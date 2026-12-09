-- Business products over the decoded movement view.
-- Amount sums use decimal strings. They are not cast to DOUBLE, INT64, or HUGEINT.

CREATE OR REPLACE MACRO dec_add(a, b) AS (
  (WITH RECURSIVE dig AS (
    SELECT 1 AS i, reverse(a) AS x, reverse(b) AS y, 0 AS carry, '' AS built
    UNION ALL
    SELECT i + 1, x, y,
      (COALESCE(TRY_CAST(substr(x, i, 1) AS INTEGER), 0)
        + COALESCE(TRY_CAST(substr(y, i, 1) AS INTEGER), 0) + carry) // 10,
      printf('%d', (COALESCE(TRY_CAST(substr(x, i, 1) AS INTEGER), 0)
        + COALESCE(TRY_CAST(substr(y, i, 1) AS INTEGER), 0) + carry) % 10) || built
    FROM dig
    WHERE i <= greatest(length(x), length(y)) OR carry <> 0
  )
  SELECT COALESCE(NULLIF(ltrim(built, '0'), ''), '0') FROM dig ORDER BY i DESC LIMIT 1)
);

CREATE OR REPLACE MACRO dec_cmp(a, b) AS (
  CASE
    WHEN length(a) <> length(b) THEN length(a) - length(b)
    WHEN a = b THEN 0
    WHEN a > b THEN 1
    ELSE -1
  END
);

CREATE OR REPLACE MACRO dec_sub_pos(a, b) AS (
  (WITH RECURSIVE dig AS (
    SELECT 1 AS i, reverse(a) AS x, reverse(b) AS y, 0 AS borrow, '' AS built
    UNION ALL
    SELECT i + 1, x, y,
      CASE WHEN COALESCE(TRY_CAST(substr(x, i, 1) AS INTEGER), 0) - borrow
        < COALESCE(TRY_CAST(substr(y, i, 1) AS INTEGER), 0) THEN 1 ELSE 0 END,
      printf('%d',
        (COALESCE(TRY_CAST(substr(x, i, 1) AS INTEGER), 0) - borrow
          + CASE WHEN COALESCE(TRY_CAST(substr(x, i, 1) AS INTEGER), 0) - borrow
            < COALESCE(TRY_CAST(substr(y, i, 1) AS INTEGER), 0) THEN 10 ELSE 0 END
          - COALESCE(TRY_CAST(substr(y, i, 1) AS INTEGER), 0))) || built
    FROM dig
    WHERE i <= greatest(length(x), length(y))
  )
  SELECT COALESCE(NULLIF(ltrim(built, '0'), ''), '0') FROM dig ORDER BY i DESC LIMIT 1)
);

CREATE OR REPLACE MACRO dec_sub(a, b) AS (
  CASE
    WHEN left(b, 1) = '-' AND left(a, 1) <> '-' THEN dec_add(a, substr(b, 2))
    WHEN left(a, 1) = '-' AND left(b, 1) = '-' THEN
      CASE
        WHEN dec_cmp(substr(b, 2), substr(a, 2)) = 0 THEN '0'
        WHEN dec_cmp(substr(b, 2), substr(a, 2)) > 0 THEN dec_sub_pos(substr(b, 2), substr(a, 2))
        ELSE '-' || dec_sub_pos(substr(a, 2), substr(b, 2))
      END
    WHEN left(a, 1) = '-' THEN '-' || dec_add(substr(a, 2), b)
    WHEN dec_cmp(a, b) = 0 THEN '0'
    WHEN dec_cmp(a, b) > 0 THEN dec_sub_pos(a, b)
    ELSE '-' || dec_sub_pos(b, a)
  END
);

CREATE OR REPLACE TEMP VIEW completed AS
SELECT * FROM movements
WHERE execution_status = 'success'
  AND amount_raw IS NOT NULL
  AND movement_type IN ('TRANSFER', 'SELF_TRANSFER', 'ZERO_AMOUNT', 'MINT_CANDIDATE', 'BURN_CANDIDATE', 'MINT', 'BURN')
  AND (
    (asset_standard IN ('ERC20', 'SPL_TOKEN', 'TOKEN2022')
      AND verification_status IN ('INTERFACE_CONFIRMED', 'LAYOUT_ONLY', 'INSTRUCTION_OBSERVED', 'FEE_MODEL_APPLIED'))
    OR (asset_standard IN ('ERC721', 'ERC1155')
      AND verification_status IN ('INTERFACE_CONFIRMED', 'LAYOUT_ONLY'))
  );

CREATE OR REPLACE TEMP VIEW product_fungible AS
SELECT * FROM completed WHERE asset_standard IN ('ERC20', 'SPL_TOKEN', 'TOKEN2022');

CREATE OR REPLACE TEMP VIEW product_nft AS
SELECT * FROM completed WHERE asset_standard IN ('ERC721', 'ERC1155');

CREATE OR REPLACE TEMP VIEW product_mint AS
SELECT * FROM completed
WHERE movement_type IN ('MINT_CANDIDATE', 'BURN_CANDIDATE', 'MINT', 'BURN');

CREATE OR REPLACE TEMP VIEW flow_legs AS
SELECT 'address' AS level, source_account AS account, asset_id, amount_unit, amount_raw, 'outflow' AS direction,
  transaction_id, event_reference, COALESCE(batch_item_index, -1) AS batch_item_index
FROM completed
WHERE blockchain = 'ethereum' AND source_account IS NOT NULL
UNION ALL
SELECT 'address', destination_account, asset_id, amount_unit, amount_raw, 'inflow',
  transaction_id, event_reference, COALESCE(batch_item_index, -1)
FROM completed
WHERE blockchain = 'ethereum' AND destination_account IS NOT NULL
UNION ALL
SELECT 'token_account', source_account, asset_id, amount_unit, amount_raw, 'outflow',
  transaction_id, event_reference, COALESCE(batch_item_index, -1)
FROM completed
WHERE blockchain = 'solana' AND source_account IS NOT NULL
UNION ALL
SELECT 'token_account', destination_account, asset_id, amount_unit, amount_raw, 'inflow',
  transaction_id, event_reference, COALESCE(batch_item_index, -1)
FROM completed
WHERE blockchain = 'solana' AND destination_account IS NOT NULL AND movement_type <> 'ACCOUNT_CLOSE'
UNION ALL
SELECT 'owner', source_owner, asset_id, amount_unit, amount_raw, 'outflow',
  transaction_id, event_reference, COALESCE(batch_item_index, -1)
FROM completed
WHERE blockchain = 'solana' AND source_owner IS NOT NULL
UNION ALL
SELECT 'owner', destination_owner, asset_id, amount_unit, amount_raw, 'inflow',
  transaction_id, event_reference, COALESCE(batch_item_index, -1)
FROM completed
WHERE blockchain = 'solana' AND destination_owner IS NOT NULL;

CREATE OR REPLACE TEMP VIEW flow_numbered AS
SELECT *, row_number() OVER (
  PARTITION BY level, account, asset_id, amount_unit, direction
  ORDER BY transaction_id, event_reference, batch_item_index
) AS n
FROM flow_legs;

CREATE OR REPLACE TEMP VIEW flow_summed AS
WITH RECURSIVE run AS (
  SELECT level, account, asset_id, amount_unit, direction, n, amount_raw AS total
  FROM flow_numbered
  WHERE n = 1
  UNION ALL
  SELECT numbered.level, numbered.account, numbered.asset_id, numbered.amount_unit, numbered.direction,
    numbered.n, dec_add(run.total, numbered.amount_raw)
  FROM run
  JOIN flow_numbered numbered
    ON numbered.level = run.level
    AND numbered.account = run.account
    AND numbered.asset_id IS NOT DISTINCT FROM run.asset_id
    AND numbered.amount_unit IS NOT DISTINCT FROM run.amount_unit
    AND numbered.direction = run.direction
    AND numbered.n = run.n + 1
)
SELECT * EXCLUDE (n) FROM (
  SELECT *, max(n) OVER (PARTITION BY level, account, asset_id, amount_unit, direction) AS last_n
  FROM run
) WHERE n = last_n;

CREATE OR REPLACE TEMP VIEW product_flow AS
SELECT grouped.level, grouped.account, grouped.asset_id, grouped.amount_unit,
  grouped.inflow_raw, grouped.outflow_raw, dec_sub(grouped.inflow_raw, grouped.outflow_raw) AS net_raw,
  CASE WHEN balances.account IS NULL THEN NULL ELSE dec_sub(balances.post_raw, balances.pre_raw) END AS balance_delta_raw,
  CASE WHEN balances.account IS NULL THEN NULL
    ELSE dec_sub(dec_sub(balances.post_raw, balances.pre_raw), dec_sub(grouped.inflow_raw, grouped.outflow_raw)) END AS unexplained_raw,
  CASE WHEN balances.account IS NULL THEN 'NO_BALANCE_OBSERVATION' ELSE 'BALANCE_OBSERVED' END AS balance_status
FROM (
  SELECT level, account, asset_id, amount_unit,
    COALESCE(max(CASE WHEN direction = 'inflow' THEN total END), '0') AS inflow_raw,
    COALESCE(max(CASE WHEN direction = 'outflow' THEN total END), '0') AS outflow_raw
  FROM flow_summed
  GROUP BY level, account, asset_id, amount_unit
) grouped
LEFT JOIN raw_balances balances
  ON balances.level = grouped.level
  AND balances.account = grouped.account
  AND balances.asset_id IS NOT DISTINCT FROM grouped.asset_id;
