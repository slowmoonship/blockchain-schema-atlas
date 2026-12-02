WITH exact_amount AS (
  SELECT '115792089237316195423570985008687907853269984665640564039457584007913129639935' AS amount
), nested AS (
  SELECT [{'parent_offset': 0, 'frames': [{'depth': 1}, {'depth': 2}]}] AS frame_groups
), indexed_input AS (
  SELECT 'duplicate' AS id, [0,0,1] AS indexes, FALSE AS coinbase UNION ALL
  SELECT 'coinbase', [0], TRUE UNION ALL
  SELECT 'valid', [0,1], FALSE
)
SELECT 'uint256_text' AS check_id, LENGTH(amount) = 78 AND TRY_CAST(amount AS DECIMAL(38,0)) IS NULL AS passed FROM exact_amount
UNION ALL
SELECT 'int64_overflow', TRY_CAST('9223372036854775808' AS BIGINT) IS NULL
UNION ALL
SELECT 'decimal_exact', CAST(CAST('12345678901234567890123456789012345678' AS DECIMAL(38,0)) AS VARCHAR) = '12345678901234567890123456789012345678'
UNION ALL
SELECT 'empty_vs_null_array', ARRAY_LENGTH([]::BIGINT[]) = 0 AND ARRAY_LENGTH(NULL::BIGINT[]) IS NULL
UNION ALL
SELECT 'nested_ordinal', ARRAY_AGG(f.depth ORDER BY f_offset)[2] = 2
FROM nested CROSS JOIN UNNEST(frame_groups) AS gs(g) CROSS JOIN UNNEST(g.frames) WITH ORDINALITY AS frames(f,f_offset)
UNION ALL
SELECT 'duplicate_and_coinbase_exclusion', COUNT(*) FILTER (WHERE NOT coinbase AND ARRAY_LENGTH(indexes) =
        (SELECT COUNT(DISTINCT p) FROM UNNEST(indexes) AS ps(p))) = 1
FROM indexed_input
