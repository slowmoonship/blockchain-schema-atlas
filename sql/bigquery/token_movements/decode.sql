-- Independent BigQuery decoder for raw Ethereum logs and Solana token instructions.
-- Classification, account roles, and evidence status are GoogleSQL.
-- hex_to_dec, transfer_fee, and dec_sub use JavaScript BigInt because GoogleSQL
-- has no UINT256 or unsigned UINT64 type. Those functions do not use floating point.
-- This script reads JSON parameters @logs and @instructions. It does not scan a table.

CREATE TEMP FUNCTION hex_to_dec(h STRING)
RETURNS STRING
LANGUAGE js AS r"""
  if (h === null || h === undefined) return null;
  let value = 0n;
  const text = String(h).toLowerCase().replace(/^0x/, '');
  if (text.length === 0) return '0';
  for (const character of text) {
    const digit = '0123456789abcdef'.indexOf(character);
    if (digit < 0) return null;
    value = value * 16n + BigInt(digit);
  }
  return value.toString();
""";

CREATE TEMP FUNCTION transfer_fee(amount STRING, basis_points INT64, maximum_fee INT64)
RETURNS STRING
LANGUAGE js AS r"""
  if (amount === null || basis_points === null || maximum_fee === null) return null;
  const raw = BigInt(amount);
  const points = BigInt(basis_points);
  const cap = BigInt(maximum_fee);
  let fee = (raw * points + 9999n) / 10000n;
  if (fee > cap) fee = cap;
  return fee.toString();
""";

CREATE TEMP FUNCTION dec_sub(left_value STRING, right_value STRING)
RETURNS STRING
LANGUAGE js AS r"""
  if (left_value === null || right_value === null) return null;
  return (BigInt(left_value) - BigInt(right_value)).toString();
""";

CREATE TEMP FUNCTION topic_addr(topic STRING) AS (
  '0x' || RIGHT(LOWER(REPLACE(topic, '0x', '')), 40)
);

CREATE TEMP FUNCTION topic_ok(topic STRING) AS (
  LEFT(LOWER(REPLACE(topic, '0x', '')), 24) = REPEAT('0', 24)
);

CREATE TEMP FUNCTION has_iface(interfaces STRING, name STRING) AS (
  (',' || IFNULL(interfaces, '') || ',') LIKE ('%,' || name || ',%')
);

CREATE TEMP FUNCTION flow_type(source STRING, destination STRING, amount STRING) AS (
  CASE
    WHEN amount = '0' THEN 'ZERO_AMOUNT'
    WHEN source = '0x0000000000000000000000000000000000000000'
      AND destination <> '0x0000000000000000000000000000000000000000' THEN 'MINT_CANDIDATE'
    WHEN destination = '0x0000000000000000000000000000000000000000'
      AND source <> '0x0000000000000000000000000000000000000000' THEN 'BURN_CANDIDATE'
    WHEN source = destination THEN 'SELF_TRANSFER'
    ELSE 'TRANSFER'
  END
);

CREATE TEMP FUNCTION acct_at(accounts_json STRING, loaded_json STRING, idx INT64) AS (
  CASE
    WHEN idx IS NULL OR idx < 0 THEN NULL
    WHEN idx < ARRAY_LENGTH(JSON_QUERY_ARRAY(IFNULL(accounts_json, '[]')))
      THEN JSON_VALUE(JSON_QUERY_ARRAY(IFNULL(accounts_json, '[]'))[SAFE_OFFSET(idx)], '$')
    WHEN idx < ARRAY_LENGTH(JSON_QUERY_ARRAY(IFNULL(accounts_json, '[]'))) + ARRAY_LENGTH(JSON_QUERY_ARRAY(IFNULL(loaded_json, '[]')))
      THEN JSON_VALUE(
        JSON_QUERY_ARRAY(IFNULL(loaded_json, '[]'))[SAFE_OFFSET(idx - ARRAY_LENGTH(JSON_QUERY_ARRAY(IFNULL(accounts_json, '[]'))))], '$')
    ELSE NULL
  END
);

CREATE TEMP FUNCTION acct_pos(accounts_json STRING, loaded_json STRING, indexes_json STRING, pos INT64) AS (
  acct_at(
    accounts_json,
    loaded_json,
    SAFE_CAST(JSON_VALUE(JSON_QUERY_ARRAY(IFNULL(indexes_json, '[]'))[SAFE_OFFSET(pos)], '$') AS INT64))
);

CREATE TEMP FUNCTION le64(payload STRING) AS (
  hex_to_dec(
    SUBSTR(payload, 15, 2) || SUBSTR(payload, 13, 2) || SUBSTR(payload, 11, 2) || SUBSTR(payload, 9, 2) ||
    SUBSTR(payload, 7, 2) || SUBSTR(payload, 5, 2) || SUBSTR(payload, 3, 2) || SUBSTR(payload, 1, 2))
);

CREATE TEMP FUNCTION scale_amount(raw STRING, decimals INT64) AS (
  CASE
    WHEN raw IS NULL OR decimals IS NULL THEN NULL
    WHEN decimals = 0 THEN raw
    WHEN LENGTH(raw) <= decimals THEN
      CASE
        WHEN RTRIM(REPEAT('0', CAST(decimals - LENGTH(raw) AS INT64)) || raw, '0') = '' THEN '0'
        ELSE '0.' || RTRIM(REPEAT('0', CAST(decimals - LENGTH(raw) AS INT64)) || raw, '0')
      END
    WHEN RTRIM(RIGHT(raw, CAST(decimals AS INT64)), '0') = '' THEN LEFT(raw, CAST(LENGTH(raw) - decimals AS INT64))
    ELSE LEFT(raw, CAST(LENGTH(raw) - decimals AS INT64)) || '.' || RTRIM(RIGHT(raw, CAST(decimals AS INT64)), '0')
  END
);

-- GoogleSQL requires a constant JSON path. Owner keys come from account columns,
-- so this lookup is JavaScript. It does not interpret token amounts.
CREATE TEMP FUNCTION owner_of(owners_json STRING, account STRING)
RETURNS STRING
LANGUAGE js AS r"""
  if (owners_json === null || account === null) return null;
  const parsed = JSON.parse(owners_json);
  if (parsed === null || typeof parsed !== 'object' || Array.isArray(parsed)) return null;
  const value = parsed[account];
  return value === undefined || value === null ? null : String(value);
""";

WITH raw_logs AS (
SELECT
  JSON_VALUE(item, '$.case_id') AS case_id,
  SAFE_CAST(JSON_VALUE(item, '$.block_number') AS INT64) AS block_number,
  JSON_VALUE(item, '$.block_hash') AS block_hash,
  JSON_VALUE(item, '$.transaction_hash') AS transaction_hash,
  SAFE_CAST(JSON_VALUE(item, '$.log_index') AS INT64) AS log_index,
  SAFE_CAST(JSON_VALUE(item, '$.removed') AS BOOL) AS removed,
  JSON_VALUE(item, '$.transaction_status') AS transaction_status,
  JSON_VALUE(item, '$.address') AS address,
  JSON_VALUE(item, '$.topic0') AS topic0,
  JSON_VALUE(item, '$.topic1') AS topic1,
  JSON_VALUE(item, '$.topic2') AS topic2,
  JSON_VALUE(item, '$.topic3') AS topic3,
  JSON_VALUE(item, '$.data') AS data,
  JSON_VALUE(item, '$.interfaces') AS interfaces,
  SAFE_CAST(JSON_VALUE(item, '$.decimals') AS INT64) AS decimals,
  JSON_VALUE(item, '$.decimals_scope') AS decimals_scope
FROM UNNEST(JSON_QUERY_ARRAY(@logs)) AS item
), raw_instructions AS (
SELECT
  JSON_VALUE(item, '$.case_id') AS case_id,
  SAFE_CAST(JSON_VALUE(item, '$.slot') AS INT64) AS slot,
  JSON_VALUE(item, '$.block_hash') AS block_hash,
  JSON_VALUE(item, '$.signature') AS signature,
  JSON_VALUE(item, '$.transaction_status') AS transaction_status,
  SAFE_CAST(JSON_VALUE(item, '$.instruction_index') AS INT64) AS instruction_index,
  SAFE_CAST(JSON_VALUE(item, '$.inner_instruction_index') AS INT64) AS inner_instruction_index,
  SAFE_CAST(JSON_VALUE(item, '$.parent_instruction_index') AS INT64) AS parent_instruction_index,
  JSON_VALUE(item, '$.program_id') AS program_id,
  SAFE_CAST(JSON_VALUE(item, '$.program_id_index') AS INT64) AS program_id_index,
  JSON_QUERY(item, '$.accounts') AS accounts_json,
  JSON_QUERY(item, '$.loaded') AS loaded_json,
  JSON_QUERY(item, '$.indexes') AS indexes_json,
  JSON_VALUE(item, '$.data_hex') AS data_hex,
  JSON_QUERY(item, '$.owners') AS owners_json,
  SAFE_CAST(JSON_VALUE(item, '$.confidential') AS BOOL) AS confidential,
  SAFE_CAST(JSON_VALUE(item, '$.hook') AS BOOL) AS hook,
  SAFE_CAST(JSON_VALUE(item, '$.fee_bps') AS INT64) AS fee_bps,
  SAFE_CAST(JSON_VALUE(item, '$.fee_max') AS INT64) AS fee_max,
  JSON_VALUE(item, '$.fee_scope') AS fee_scope,
  SAFE_CAST(JSON_VALUE(item, '$.decimals') AS INT64) AS decimals,
  JSON_VALUE(item, '$.decimals_scope') AS decimals_scope
FROM UNNEST(JSON_QUERY_ARRAY(@instructions)) AS item
), logs AS (
  SELECT *, LOWER(REPLACE(data, '0x', '')) AS body,
    LOWER(topic0) AS t0, LOWER(topic1) AS t1, LOWER(topic2) AS t2, LOWER(topic3) AS t3,
    COUNT(*) OVER (PARTITION BY LOWER(transaction_hash), log_index) AS copies
  FROM raw_logs
), shaped AS (
  SELECT *,
    CASE
      WHEN t0 = '0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef'
        AND t1 IS NOT NULL AND t2 IS NOT NULL AND t3 IS NULL AND LENGTH(body) = 64 THEN 'ERC20'
      WHEN t0 = '0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef'
        AND t1 IS NOT NULL AND t2 IS NOT NULL AND t3 IS NOT NULL AND body = '' THEN 'ERC721'
      WHEN t0 = '0xc3d58168c5ae7397731d063d5bbf3d657854427343f4c083240f7aacaa2d0f62'
        AND t1 IS NOT NULL AND t2 IS NOT NULL AND t3 IS NOT NULL AND LENGTH(body) = 128 THEN 'ERC1155_SINGLE'
      WHEN t0 = '0x4a39dc06d4c0dbc64b70af90fd698a233a518aa5d07e595d983b8c0526c8f7fb'
        AND t1 IS NOT NULL AND t2 IS NOT NULL AND t3 IS NOT NULL THEN 'ERC1155_BATCH'
      ELSE NULL
    END AS layout,
    CASE
      WHEN removed THEN 'removed'
      WHEN transaction_status = 'success' THEN 'success'
      WHEN transaction_status = 'reverted' THEN 'reverted'
      ELSE 'failed'
    END AS execution_status
  FROM logs
), batch AS (
  SELECT *,
    CASE WHEN layout = 'ERC1155_BATCH' AND LENGTH(body) >= 128 AND MOD(LENGTH(body), 64) = 0
      THEN SAFE_CAST(hex_to_dec(SUBSTR(body, 1, 64)) AS INT64) END AS ids_off,
    CASE WHEN layout = 'ERC1155_BATCH' AND LENGTH(body) >= 128 AND MOD(LENGTH(body), 64) = 0
      THEN SAFE_CAST(hex_to_dec(SUBSTR(body, 65, 64)) AS INT64) END AS vals_off
  FROM shaped
), batch_len AS (
  SELECT *,
    CASE WHEN ids_off IS NOT NULL AND ids_off >= 0 AND (ids_off * 2 + 64) <= LENGTH(body)
      THEN SAFE_CAST(hex_to_dec(SUBSTR(body, ids_off * 2 + 1, 64)) AS INT64) END AS ids_len,
    CASE WHEN vals_off IS NOT NULL AND vals_off >= 0 AND (vals_off * 2 + 64) <= LENGTH(body)
      THEN SAFE_CAST(hex_to_dec(SUBSTR(body, vals_off * 2 + 1, 64)) AS INT64) END AS vals_len
  FROM batch
), eth AS (
  SELECT case_id, 'ethereum' AS blockchain, 'mainnet' AS network, LOWER(transaction_hash) AS transaction_id,
    CAST(block_number AS STRING) AS block_reference, LOWER(block_hash) AS block_hash,
    CASE WHEN layout = 'ERC1155_SINGLE' THEN CAST(log_index AS STRING) || ':0'
      WHEN layout = 'ERC1155_BATCH' AND ids_len = vals_len AND ids_len > 0 THEN CAST(log_index AS STRING) || ':' || CAST(item AS STRING)
      ELSE CAST(log_index AS STRING) END AS event_reference,
    CASE
      WHEN layout IS NULL AND t0 IN (
        '0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef',
        '0xc3d58168c5ae7397731d063d5bbf3d657854427343f4c083240f7aacaa2d0f62',
        '0x4a39dc06d4c0dbc64b70af90fd698a233a518aa5d07e595d983b8c0526c8f7fb') THEN 'UNKNOWN'
      WHEN layout IS NULL THEN 'UNKNOWN'
      WHEN layout = 'ERC20' AND (has_iface(interfaces, 'ERC721') OR has_iface(interfaces, 'ERC1155')) AND NOT has_iface(interfaces, 'ERC20') THEN 'AMBIGUOUS'
      WHEN layout = 'ERC721' AND (has_iface(interfaces, 'ERC20') OR has_iface(interfaces, 'ERC1155')) AND NOT has_iface(interfaces, 'ERC721') THEN 'AMBIGUOUS'
      WHEN layout IN ('ERC1155_SINGLE', 'ERC1155_BATCH') AND (has_iface(interfaces, 'ERC20') OR has_iface(interfaces, 'ERC721')) AND NOT has_iface(interfaces, 'ERC1155') THEN 'AMBIGUOUS'
      WHEN layout = 'ERC20' THEN 'ERC20'
      WHEN layout = 'ERC721' THEN 'ERC721'
      ELSE 'ERC1155'
    END AS asset_standard,
    CASE
      WHEN layout = 'ERC20' THEN 'ERC20'
      WHEN layout = 'ERC721' THEN 'ERC721'
      WHEN layout IN ('ERC1155_SINGLE', 'ERC1155_BATCH') THEN 'ERC1155'
      ELSE NULL
    END AS candidate_standard,
    CASE WHEN LENGTH(LOWER(REPLACE(address, '0x', ''))) = 40 THEN '0x' || LOWER(REPLACE(address, '0x', '')) END AS asset_id,
    CASE
      WHEN layout = 'ERC721' THEN hex_to_dec(REPLACE(t3, '0x', ''))
      WHEN layout = 'ERC1155_SINGLE' THEN hex_to_dec(SUBSTR(body, 1, 64))
      WHEN layout = 'ERC1155_BATCH' AND ids_len = vals_len AND item < ids_len THEN hex_to_dec(SUBSTR(body, (ids_off + 32 + item * 32) * 2 + 1, 64))
      ELSE NULL
    END AS token_id,
    CASE WHEN layout IS NOT NULL THEN topic_addr(t1) END AS operator_or_source,
    CASE WHEN layout IS NOT NULL THEN topic_addr(t2) END AS second_addr,
    CASE WHEN layout IN ('ERC1155_SINGLE', 'ERC1155_BATCH') THEN topic_addr(t3) END AS third_addr,
    CASE
      WHEN layout = 'ERC20' THEN hex_to_dec(body)
      WHEN layout = 'ERC721' THEN '1'
      WHEN layout = 'ERC1155_SINGLE' THEN hex_to_dec(SUBSTR(body, 65, 64))
      WHEN layout = 'ERC1155_BATCH' AND ids_len = vals_len AND item < ids_len THEN hex_to_dec(SUBSTR(body, (vals_off + 32 + item * 32) * 2 + 1, 64))
      ELSE NULL
    END AS amount_raw,
    CASE WHEN layout = 'ERC721' THEN 'nft_unit' WHEN layout IS NOT NULL AND NOT (
      layout = 'ERC1155_BATCH' AND (ids_len IS NULL OR vals_len IS NULL OR ids_len <> vals_len OR ids_len = 0 OR ids_len > 4 OR vals_len > 4)
    ) THEN 'token_base_units' END AS amount_unit,
    CASE WHEN decimals_scope IN ('synthetic_defined', 'historical_block') THEN decimals END AS scoped_decimals,
    execution_status, copies, layout, interfaces, t0, t1, t2, t3, ids_len, vals_len, item, log_index,
    CASE
      WHEN layout = 'ERC1155_BATCH' AND (LENGTH(body) < 128 OR MOD(LENGTH(body), 64) <> 0 OR ids_off IS NULL OR vals_off IS NULL) THEN 'MALFORMED_DYNAMIC_ARRAY'
      WHEN layout = 'ERC1155_BATCH' AND (ids_len IS NULL OR vals_len IS NULL) THEN 'MALFORMED_DYNAMIC_ARRAY'
      WHEN layout = 'ERC1155_BATCH' AND (ids_len > 4 OR vals_len > 4) THEN 'ARRAY_LENGTH_UNSUPPORTED'
      WHEN layout = 'ERC1155_BATCH' AND ids_len <> vals_len THEN 'ARRAY_LENGTH_MISMATCH'
      WHEN layout IS NULL AND t0 IN (
        '0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef',
        '0xc3d58168c5ae7397731d063d5bbf3d657854427343f4c083240f7aacaa2d0f62',
        '0x4a39dc06d4c0dbc64b70af90fd698a233a518aa5d07e595d983b8c0526c8f7fb') THEN 'RECOGNIZED_SIGNATURE_BAD_LAYOUT'
      WHEN layout IS NULL THEN 'NO_RECOGNIZED_LAYOUT'
      WHEN layout = 'ERC721' THEN 'TOKEN_ID_IS_NOT_AN_AMOUNT'
      ELSE NULL
    END AS diagnostic
  FROM batch_len
  LEFT JOIN UNNEST(GENERATE_ARRAY(0, 3)) AS item
    ON layout = 'ERC1155_BATCH' AND ids_len = vals_len AND ids_len > 0 AND item < ids_len AND ids_len <= 4
  WHERE layout IS DISTINCT FROM 'ERC1155_BATCH' OR item IS NOT NULL OR ids_len IS NULL OR vals_len IS NULL OR ids_len <> vals_len OR ids_len = 0 OR ids_len > 4
), eth_rows AS (
  SELECT case_id, blockchain, network, transaction_id, block_reference, block_hash, event_reference, asset_standard,
    candidate_standard, asset_id, token_id,
    CASE WHEN layout IN ('ERC1155_SINGLE', 'ERC1155_BATCH') THEN second_addr ELSE operator_or_source END AS source_account,
    CASE WHEN layout IN ('ERC1155_SINGLE', 'ERC1155_BATCH') THEN third_addr ELSE second_addr END AS destination_account,
    CAST(NULL AS STRING) AS source_owner, CAST(NULL AS STRING) AS destination_owner, CAST(NULL AS STRING) AS authority,
    CASE WHEN layout IN ('ERC1155_SINGLE', 'ERC1155_BATCH') THEN operator_or_source END AS operator,
    CASE
      WHEN diagnostic IN ('MALFORMED_DYNAMIC_ARRAY', 'ARRAY_LENGTH_MISMATCH', 'ARRAY_LENGTH_UNSUPPORTED', 'RECOGNIZED_SIGNATURE_BAD_LAYOUT', 'NO_RECOGNIZED_LAYOUT') THEN NULL
      WHEN layout = 'ERC1155_BATCH' AND ids_len = 0 THEN 'EMPTY_BATCH'
      ELSE flow_type(
        CASE WHEN layout IN ('ERC1155_SINGLE', 'ERC1155_BATCH') THEN second_addr ELSE operator_or_source END,
        CASE WHEN layout IN ('ERC1155_SINGLE', 'ERC1155_BATCH') THEN third_addr ELSE second_addr END,
        COALESCE(amount_raw, '1'))
    END AS movement_type,
    CASE WHEN diagnostic IN ('MALFORMED_DYNAMIC_ARRAY', 'ARRAY_LENGTH_MISMATCH', 'ARRAY_LENGTH_UNSUPPORTED', 'RECOGNIZED_SIGNATURE_BAD_LAYOUT', 'NO_RECOGNIZED_LAYOUT') OR (layout = 'ERC1155_BATCH' AND ids_len = 0) THEN NULL ELSE amount_raw END AS amount_raw,
    CASE WHEN diagnostic IN ('MALFORMED_DYNAMIC_ARRAY', 'ARRAY_LENGTH_MISMATCH', 'ARRAY_LENGTH_UNSUPPORTED', 'RECOGNIZED_SIGNATURE_BAD_LAYOUT', 'NO_RECOGNIZED_LAYOUT') OR (layout = 'ERC1155_BATCH' AND ids_len = 0) THEN NULL ELSE amount_unit END AS amount_unit,
    CASE WHEN candidate_standard = 'ERC20'
      AND diagnostic IS DISTINCT FROM 'RECOGNIZED_SIGNATURE_BAD_LAYOUT'
      AND scoped_decimals IS NOT NULL THEN scoped_decimals END AS decimals,
    CAST(NULL AS STRING) AS amount_display,
    CAST(NULL AS STRING) AS origin_amount_raw, CAST(NULL AS STRING) AS recipient_amount_raw, CAST(NULL AS STRING) AS fee_raw,
    'event' AS evidence_type,
    CASE
      WHEN execution_status <> 'success' THEN 'NOT_EXECUTED'
      WHEN layout IN ('ERC20', 'ERC721') AND NOT (topic_ok(t1) AND topic_ok(t2)) THEN 'NON_CANONICAL_ADDRESS'
      WHEN layout IN ('ERC1155_SINGLE', 'ERC1155_BATCH') AND NOT (topic_ok(t1) AND topic_ok(t2) AND topic_ok(t3)) THEN 'NON_CANONICAL_ADDRESS'
      WHEN diagnostic = 'RECOGNIZED_SIGNATURE_BAD_LAYOUT' THEN 'INVALID_ABI'
      WHEN diagnostic IN ('MALFORMED_DYNAMIC_ARRAY', 'ARRAY_LENGTH_MISMATCH', 'ARRAY_LENGTH_UNSUPPORTED') THEN 'INVALID_ABI'
      WHEN layout IS NULL THEN 'UNKNOWN_STANDARD'
      WHEN layout = 'ERC1155_BATCH' AND ids_len = 0 THEN 'EMPTY_BATCH'
      WHEN asset_standard = 'AMBIGUOUS' THEN 'AMBIGUOUS'
      WHEN copies > 1 THEN 'DUPLICATE_EVENT'
      WHEN has_iface(interfaces, candidate_standard) THEN 'INTERFACE_CONFIRMED'
      ELSE 'LAYOUT_ONLY'
    END AS verification_status,
    execution_status,
    CASE WHEN layout = 'ERC1155_SINGLE' THEN 0 WHEN layout = 'ERC1155_BATCH' AND ids_len = vals_len AND ids_len > 0 THEN item END AS batch_item_index,
    CAST(NULL AS INT64) AS instruction_index, CAST(NULL AS INT64) AS inner_instruction_index,
    CAST(NULL AS INT64) AS parent_instruction_index, CAST(NULL AS STRING) AS program_id, CAST(NULL AS STRING) AS instruction_type,
    CASE
      WHEN copies > 1 AND execution_status = 'success' AND asset_standard <> 'AMBIGUOUS' AND layout IS NOT NULL
        AND NOT (layout IN ('ERC20', 'ERC721') AND NOT (topic_ok(t1) AND topic_ok(t2)))
        THEN 'DUPLICATE_EVENT_IDENTITY'
      WHEN layout IN ('ERC20', 'ERC721') AND NOT (topic_ok(t1) AND topic_ok(t2)) THEN 'NON_CANONICAL_INDEXED_ADDRESS'
      WHEN layout IN ('ERC1155_SINGLE', 'ERC1155_BATCH') AND NOT (topic_ok(t1) AND topic_ok(t2) AND topic_ok(t3)) THEN 'NON_CANONICAL_INDEXED_ADDRESS'
      WHEN layout = 'ERC1155_BATCH' AND ids_len = 0 THEN 'EMPTY_BATCH'
      WHEN layout = 'ERC1155_BATCH' AND ids_len = vals_len AND ids_len > 0
        AND COUNT(*) OVER (PARTITION BY transaction_id, log_index, token_id) > 1 THEN 'DUPLICATE_TOKEN_ID_IN_BATCH'
      ELSE diagnostic
    END AS diagnostic
  FROM eth
), sol AS (
  SELECT i.*, LOWER(data_hex) AS raw_data,
    CASE WHEN transaction_status = 'success' THEN 'success' ELSE 'failed' END AS execution_status,
    CASE WHEN program_id_index IS NULL THEN program_id ELSE acct_at(accounts_json, loaded_json, program_id_index) END AS resolved_program,
    acct_pos(accounts_json, loaded_json, indexes_json, 0) AS a0,
    acct_pos(accounts_json, loaded_json, indexes_json, 1) AS a1,
    acct_pos(accounts_json, loaded_json, indexes_json, 2) AS a2,
    acct_pos(accounts_json, loaded_json, indexes_json, 3) AS a3,
    ARRAY_LENGTH(JSON_QUERY_ARRAY(indexes_json)) AS account_count,
    SAFE_CAST(hex_to_dec(SUBSTR(LOWER(data_hex), 1, 2)) AS INT64) AS discriminator,
    SUBSTR(LOWER(data_hex), 3) AS payload
  FROM raw_instructions i
), sol_rows AS (
  SELECT case_id, 'solana' AS blockchain, 'mainnet' AS network, signature AS transaction_id,
    CAST(slot AS STRING) AS block_reference, block_hash,
    FORMAT('%d.%d', instruction_index, IFNULL(inner_instruction_index, -1)) AS event_reference,
    CASE
      WHEN resolved_program = 'TokenkegQfeZyiNwAJbNbGKPFXCWuBvf9Ss623VQ5DA' THEN 'SPL_TOKEN'
      WHEN resolved_program = 'TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb' THEN 'TOKEN2022'
      ELSE 'UNKNOWN'
    END AS asset_standard,
    CASE
      WHEN resolved_program = 'TokenkegQfeZyiNwAJbNbGKPFXCWuBvf9Ss623VQ5DA' THEN 'SPL_TOKEN'
      WHEN resolved_program = 'TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb' THEN 'TOKEN2022'
      ELSE NULL
    END AS candidate_standard,
    CASE discriminator
      WHEN 12 THEN a1 WHEN 14 THEN a0 WHEN 7 THEN a0 WHEN 8 THEN a1 WHEN 15 THEN a1 WHEN 1 THEN a1
      ELSE NULL
    END AS asset_id,
    CAST(NULL AS STRING) AS token_id,
    CASE discriminator
      WHEN 3 THEN a0 WHEN 12 THEN a0 WHEN 8 THEN a0 WHEN 15 THEN a0 WHEN 9 THEN a0 WHEN 17 THEN a0 WHEN 1 THEN a0
      ELSE NULL
    END AS source_account,
    CASE discriminator
      WHEN 3 THEN a1 WHEN 12 THEN a2 WHEN 7 THEN a1 WHEN 14 THEN a1 WHEN 9 THEN a1
      ELSE NULL
    END AS destination_account,
    CAST(NULL AS STRING) AS source_owner, CAST(NULL AS STRING) AS destination_owner,
    CASE discriminator
      WHEN 3 THEN a2 WHEN 12 THEN a3 WHEN 7 THEN a2 WHEN 14 THEN a2 WHEN 8 THEN a2 WHEN 15 THEN a2 WHEN 9 THEN a2
      ELSE NULL
    END AS authority,
    CAST(NULL AS STRING) AS operator,
    CASE discriminator
      WHEN 3 THEN CASE WHEN le64(payload) = '0' THEN 'ZERO_AMOUNT' ELSE 'TRANSFER' END
      WHEN 12 THEN CASE WHEN le64(payload) = '0' THEN 'ZERO_AMOUNT' ELSE 'TRANSFER' END
      WHEN 7 THEN 'MINT' WHEN 14 THEN 'MINT' WHEN 8 THEN 'BURN' WHEN 15 THEN 'BURN'
      WHEN 9 THEN 'ACCOUNT_CLOSE' WHEN 17 THEN 'SYNC_NATIVE' WHEN 1 THEN 'ACCOUNT_INIT'
      ELSE NULL
    END AS movement_type,
    CASE
      WHEN confidential OR discriminator NOT IN (3, 12, 7, 14, 8, 15) THEN NULL
      WHEN discriminator IN (3, 7, 8) AND LENGTH(payload) = 16 THEN le64(payload)
      WHEN discriminator IN (12, 14, 15) AND LENGTH(payload) = 18 THEN le64(payload)
      ELSE NULL
    END AS amount_raw,
    'token_base_units' AS amount_unit,
    decimals, decimals_scope, execution_status, resolved_program, discriminator, payload, account_count,
    confidential, hook, fee_bps, fee_max, fee_scope, owners_json, a0, a1, a2, a3, instruction_index,
    inner_instruction_index, parent_instruction_index, raw_data, indexes_json, program_id_index
  FROM sol
), sol_base AS (
  SELECT s.*,
    (ARRAY_LENGTH(JSON_QUERY_ARRAY(indexes_json)) > 4
      OR (ARRAY_LENGTH(JSON_QUERY_ARRAY(indexes_json)) > 0 AND a0 IS NULL)
      OR (ARRAY_LENGTH(JSON_QUERY_ARRAY(indexes_json)) > 1 AND a1 IS NULL)
      OR (ARRAY_LENGTH(JSON_QUERY_ARRAY(indexes_json)) > 2 AND a2 IS NULL)
      OR (ARRAY_LENGTH(JSON_QUERY_ARRAY(indexes_json)) > 3 AND a3 IS NULL)
      OR (program_id_index IS NOT NULL AND resolved_program IS NULL)) AS missing,
    resolved_program NOT IN ('TokenkegQfeZyiNwAJbNbGKPFXCWuBvf9Ss623VQ5DA', 'TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb') AS program_unknown,
    CASE discriminator
      WHEN 1 THEN 'InitializeAccount' WHEN 3 THEN 'Transfer' WHEN 7 THEN 'MintTo' WHEN 8 THEN 'Burn'
      WHEN 9 THEN 'CloseAccount' WHEN 12 THEN 'TransferChecked' WHEN 14 THEN 'MintToChecked'
      WHEN 15 THEN 'BurnChecked' WHEN 17 THEN 'SyncNative' ELSE NULL END AS instruction_name,
    CASE discriminator WHEN 1 THEN 3 WHEN 3 THEN 3 WHEN 7 THEN 3 WHEN 8 THEN 3 WHEN 9 THEN 3
      WHEN 12 THEN 4 WHEN 14 THEN 4 WHEN 15 THEN 4 WHEN 17 THEN 1 ELSE NULL END AS required_accounts,
    CASE WHEN discriminator IN (3, 7, 8) THEN 16 WHEN discriminator IN (12, 14, 15) THEN 18
      WHEN discriminator IN (1, 9, 17) THEN 0 ELSE NULL END AS required_payload
  FROM sol_rows s
), sol_calc AS (
  SELECT *,
    (instruction_name IS NULL OR account_count < required_accounts OR LENGTH(payload) <> required_payload
      OR (account_count > required_accounts AND resolved_program = 'TokenkegQfeZyiNwAJbNbGKPFXCWuBvf9Ss623VQ5DA')) AS bad_layout,
    CASE
      WHEN instruction_name IS NULL THEN 'DISCRIMINATOR_' || COALESCE(CAST(discriminator AS STRING), 'NONE')
      WHEN account_count < required_accounts OR LENGTH(payload) <> required_payload THEN 'ACCOUNT_OR_DATA_LAYOUT'
      WHEN account_count > required_accounts THEN 'UNEXPECTED_EXTRA_ACCOUNT'
      ELSE NULL
    END AS layout_diagnostic,
    CASE
      WHEN discriminator IN (3, 12) AND LENGTH(payload) = CASE WHEN discriminator = 3 THEN 16 ELSE 18 END AND le64(payload) = '0' THEN 'ZERO_AMOUNT'
      WHEN discriminator IN (3, 12) THEN 'TRANSFER'
      WHEN discriminator IN (7, 14) THEN 'MINT'
      WHEN discriminator IN (8, 15) THEN 'BURN'
      WHEN discriminator = 9 THEN 'ACCOUNT_CLOSE'
      WHEN discriminator = 17 THEN 'SYNC_NATIVE'
      WHEN discriminator = 1 THEN 'ACCOUNT_INIT'
      ELSE NULL
    END AS movement_name,
    CASE WHEN discriminator IN (3, 7, 8, 12, 14, 15) AND LENGTH(payload) >= 16 THEN le64(payload) END AS amount_value
  FROM sol_base
), sol_fee AS (
  SELECT *,
    CASE
      WHEN decimals_scope IN ('synthetic_defined', 'historical_block') AND decimals IS NOT NULL THEN decimals
      WHEN decimals_scope IN ('synthetic_defined', 'historical_block') AND discriminator IN (12, 14, 15) AND LENGTH(payload) = 18
        THEN SAFE_CAST(hex_to_dec(SUBSTR(payload, 17, 2)) AS INT64)
      ELSE NULL
    END AS shown_decimals,
    CASE
      WHEN resolved_program = 'TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb' AND confidential THEN 'UNSUPPORTED_CONFIDENTIAL_TRANSFER'
      WHEN resolved_program = 'TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb' AND (hook OR (account_count > required_accounts AND movement_name IN ('TRANSFER', 'ZERO_AMOUNT'))) THEN 'UNSUPPORTED_TRANSFER_HOOK'
      WHEN resolved_program = 'TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb' AND movement_name IN ('TRANSFER', 'ZERO_AMOUNT') AND fee_bps IS NOT NULL AND fee_scope IN ('synthetic_defined', 'historical_slot') THEN 'FEE_MODEL_APPLIED'
      WHEN resolved_program = 'TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb' AND movement_name IN ('TRANSFER', 'ZERO_AMOUNT') THEN 'TOKEN2022_EXTENSIONS_UNVERIFIED'
      WHEN resolved_program = 'TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb' AND movement_name IN ('ACCOUNT_CLOSE', 'SYNC_NATIVE', 'ACCOUNT_INIT') THEN 'NOT_A_TOKEN_AMOUNT'
      WHEN resolved_program = 'TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb' THEN 'TOKEN2022_EXTENSIONS_UNVERIFIED'
      WHEN movement_name IN ('ACCOUNT_CLOSE', 'SYNC_NATIVE', 'ACCOUNT_INIT') THEN 'NOT_A_TOKEN_AMOUNT'
      ELSE 'INSTRUCTION_OBSERVED'
    END AS status_name,
    CASE
      WHEN confidential THEN 'CONFIDENTIAL_AMOUNT_UNOBSERVED'
      WHEN hook OR (resolved_program = 'TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb' AND account_count > required_accounts AND movement_name IN ('TRANSFER', 'ZERO_AMOUNT')) THEN 'EXTRA_ACCOUNTS_OR_HOOK'
      WHEN resolved_program = 'TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb' AND movement_name IN ('TRANSFER', 'ZERO_AMOUNT') AND fee_bps IS NOT NULL AND fee_scope IN ('synthetic_defined', 'historical_slot') THEN 'FEE_WITHHELD_FROM_TRANSFER_AMOUNT'
      WHEN resolved_program = 'TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb' AND movement_name IN ('TRANSFER', 'ZERO_AMOUNT') THEN 'RECIPIENT_AMOUNT_NOT_ASSUMED'
      WHEN resolved_program = 'TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb' THEN 'EXTENSIONS_NOT_VERIFIED'
      WHEN movement_name = 'ACCOUNT_CLOSE' THEN 'LAMPORT_DESTINATION_IS_NOT_A_TOKEN_TRANSFER'
      WHEN movement_name = 'SYNC_NATIVE' THEN 'NATIVE_BALANCE_SYNC_NOT_A_PEER_TRANSFER'
      WHEN movement_name = 'ACCOUNT_INIT' THEN 'INITIALIZATION_IS_NOT_A_TRANSFER'
      ELSE NULL
    END AS base_diagnostic,
    CASE
      WHEN resolved_program <> 'TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb' OR confidential OR hook OR fee_bps IS NULL
        OR fee_scope NOT IN ('synthetic_defined', 'historical_slot') OR movement_name NOT IN ('TRANSFER', 'ZERO_AMOUNT') THEN NULL
      ELSE transfer_fee(amount_value, fee_bps, fee_max)
    END AS fee_value
  FROM sol_calc
), sol_amounts AS (
  SELECT *,
    CASE WHEN movement_name IN ('TRANSFER', 'ZERO_AMOUNT', 'MINT', 'BURN') AND NOT confidential THEN amount_value END AS origin_amount,
    CASE
      WHEN confidential OR movement_name NOT IN ('TRANSFER', 'ZERO_AMOUNT', 'MINT', 'BURN') THEN NULL
      WHEN status_name = 'FEE_MODEL_APPLIED' THEN dec_sub(amount_value, fee_value)
      WHEN status_name IN ('TOKEN2022_EXTENSIONS_UNVERIFIED', 'UNSUPPORTED_TRANSFER_HOOK', 'FEE_CONFIG_NOT_HISTORICAL') THEN NULL
      WHEN movement_name = 'BURN' THEN '0'
      ELSE amount_value
    END AS recipient_amount,
    CASE
      WHEN status_name = 'FEE_MODEL_APPLIED' THEN fee_value
      WHEN movement_name IN ('TRANSFER', 'ZERO_AMOUNT', 'MINT', 'BURN') AND resolved_program = 'TokenkegQfeZyiNwAJbNbGKPFXCWuBvf9Ss623VQ5DA' AND NOT confidential THEN '0'
      ELSE NULL
    END AS fee_amount
  FROM sol_fee
)
SELECT case_id, blockchain, network, transaction_id, block_reference, block_hash, event_reference,
  asset_standard, candidate_standard, asset_id, token_id, source_account, destination_account,
  source_owner, destination_owner, authority, operator, movement_type, amount_raw, amount_unit, decimals,
  scale_amount(amount_raw, decimals) AS amount_display,
  origin_amount_raw, recipient_amount_raw, fee_raw, evidence_type, verification_status, execution_status,
  batch_item_index, instruction_index, inner_instruction_index, parent_instruction_index, program_id,
  instruction_type, diagnostic
FROM eth_rows
UNION ALL
SELECT case_id, blockchain, network, transaction_id, block_reference, block_hash, event_reference,
  CASE WHEN missing OR program_unknown THEN CASE WHEN program_unknown THEN 'UNKNOWN' ELSE NULL END ELSE asset_standard END,
  CASE WHEN missing OR program_unknown OR bad_layout THEN NULL ELSE candidate_standard END,
  CASE WHEN missing OR program_unknown OR bad_layout OR confidential THEN NULL ELSE asset_id END,
  NULL,
  CASE WHEN missing OR program_unknown OR bad_layout THEN NULL ELSE source_account END,
  CASE WHEN missing OR program_unknown OR bad_layout THEN NULL ELSE destination_account END,
  CASE WHEN instruction_name = 'InitializeAccount' THEN a2
    WHEN movement_name IN ('TRANSFER', 'ZERO_AMOUNT', 'MINT', 'BURN') THEN owner_of(owners_json, source_account)
    ELSE NULL END,
  CASE WHEN movement_name IN ('TRANSFER', 'ZERO_AMOUNT', 'MINT', 'BURN') AND instruction_name <> 'InitializeAccount'
    THEN owner_of(owners_json, destination_account) ELSE NULL END,
  CASE WHEN missing OR program_unknown OR bad_layout THEN NULL ELSE authority END,
  NULL,
  CASE WHEN missing OR program_unknown OR bad_layout THEN NULL
    WHEN confidential THEN 'UNSUPPORTED_EXTENSION' ELSE movement_name END,
  CASE WHEN missing OR program_unknown OR bad_layout OR confidential THEN NULL ELSE amount_value END,
  CASE WHEN missing OR program_unknown OR bad_layout OR confidential OR amount_value IS NULL THEN NULL ELSE 'token_base_units' END,
  CASE WHEN amount_value IS NULL OR confidential OR bad_layout OR missing OR program_unknown THEN NULL ELSE shown_decimals END,
  scale_amount(
    CASE WHEN missing OR program_unknown OR bad_layout OR confidential THEN NULL ELSE amount_value END,
    CASE WHEN amount_value IS NULL OR confidential OR bad_layout OR missing OR program_unknown THEN NULL ELSE shown_decimals END),
  CASE WHEN missing OR program_unknown OR bad_layout OR confidential THEN NULL ELSE origin_amount END,
  CASE WHEN missing OR program_unknown OR bad_layout OR confidential THEN NULL ELSE recipient_amount END,
  CASE WHEN missing OR program_unknown OR bad_layout OR confidential THEN NULL ELSE fee_amount END,
  'instruction',
  CASE
    WHEN LENGTH(COALESCE(raw_data, '')) < 2 OR MOD(LENGTH(raw_data), 2) <> 0 THEN 'INVALID_INSTRUCTION'
    WHEN missing THEN 'UNRESOLVED_ADDRESS'
    WHEN program_unknown THEN 'UNKNOWN_PROGRAM'
    WHEN bad_layout THEN 'INVALID_INSTRUCTION'
    WHEN execution_status <> 'success' THEN 'NOT_EXECUTED'
    ELSE status_name
  END,
  execution_status,
  NULL, instruction_index, inner_instruction_index, parent_instruction_index,
  resolved_program,
  CASE WHEN missing OR program_unknown OR LENGTH(COALESCE(raw_data, '')) < 2 THEN NULL ELSE instruction_name END,
  CASE
    WHEN LENGTH(COALESCE(raw_data, '')) < 2 OR MOD(LENGTH(raw_data), 2) <> 0 THEN 'MALFORMED_INSTRUCTION'
    WHEN missing THEN 'ADDRESS_LOOKUP_MISS'
    WHEN program_unknown THEN 'NOT_TOKEN_PROGRAM'
    WHEN bad_layout THEN layout_diagnostic
    WHEN execution_status <> 'success' THEN CASE WHEN base_diagnostic IS NULL THEN 'FAILED_TRANSACTION_IS_INTENT_ONLY' ELSE base_diagnostic || ';FAILED_TRANSACTION_IS_INTENT_ONLY' END
    ELSE base_diagnostic
  END
FROM sol_amounts
ORDER BY blockchain, case_id, event_reference, IFNULL(batch_item_index, -1), block_reference, transaction_id;
